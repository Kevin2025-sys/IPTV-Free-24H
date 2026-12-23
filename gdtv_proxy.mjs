#!/usr/bin/env node
// 广东台（GDTV / 荔枝网）本地常驻解析服务：
// 官方 m3u8 带短效 t_token，无法静态写入播放列表；本服务按需启动无头浏览器访问官方页面，
// 捕获最新 playUrl 后由服务端拉取并返回最新 m3u8 内容。播放器每次刷新 m3u8 都会回到本服务，
// 由服务端换取新 token，避免播放器缓存短效跳转地址。
//
// 用法：node gdtv_proxy.mjs
// 端口：环境变量 GDTV_PORT，默认 8765（仅绑定 127.0.0.1）
// 频道：GET /gdtv/<code或pk>.m3u8  -> 返回最新官方 m3u8 内容
// 状态：GET /health、GET /gdtv/channels.json、GET /gdtv/playlist.m3u

import http from 'node:http';
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PORT = parseInt(process.env.GDTV_PORT || '8765', 10);
const HOST = '127.0.0.1';
const CACHE_TTL_MS = parseInt(process.env.GDTV_CACHE_TTL || '30000', 10);
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36';
const LOG_DIR = path.join(__dirname, 'logs');
const PROFILE_DIR = path.join(LOG_DIR, `gdtv-chrome-profile-${process.pid}`);

const CHANNELS = {
  gdws: { pk: 43, name: '广东卫视' },
  gdzj: { pk: 44, name: '广东珠江' },
  xwpd: { pk: 45, name: '广东新闻' },
  gdgg: { pk: 48, name: '广东民生' },
  gdty: { pk: 47, name: '广东体育' },
  nfws: { pk: 51, name: '大湾区卫视' },
  gdgj: { pk: 46, name: '大湾区卫视（海外版）' },
  gdys: { pk: 53, name: '广东影视' },
  gdzy: { pk: 16, name: '广东4K超高清' },
  gdse: { pk: 54, name: '广东少儿' },
  jjkt: { pk: 66, name: '嘉佳卡通' },
  lnxq: { pk: 15, name: '岭南戏曲' },
  ydpd: { pk: 74, name: '广东移动' },
  lizhi: { pk: 100, name: '广东台经典剧' },
  jilupian: { pk: 94, name: '广东台纪录片' },
  health: { pk: 99, name: '广东台健康' },
  life: { pk: 102, name: 'GRTN生活' },
};
const PK_TO_CODE = Object.fromEntries(Object.entries(CHANNELS).map(([c, v]) => [String(v.pk), c]));

function log(...args) {
  console.log(new Date().toISOString(), ...args);
}
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
  ];
  return candidates.find((p) => p && fs.existsSync(p));
}

class GdtvBrowser {
  constructor() {
    this.proc = null;
    this.ws = null;
    this.seq = 0;
    this.pending = new Map();
    this.reqs = new Map();
    this.waiters = new Map();
    this.startP = null;
    this.navChain = Promise.resolve();
  }

  async start() {
    if (this.ws && this.ws.readyState === 1) return;
    if (this.startP) return this.startP;
    this.startP = this._start().finally(() => { this.startP = null; });
    return this.startP;
  }

  async _start() {
    const chrome = findChrome();
    if (!chrome) throw new Error('未找到 Chrome/Edge 可执行文件（可设置 CHROME_PATH）');
    fs.mkdirSync(LOG_DIR, { recursive: true });
    try {
      for (const name of fs.readdirSync(LOG_DIR)) {
        if (!name.startsWith('gdtv-chrome-profile') || name.endsWith(`-${process.pid}`)) continue;
        const p = path.join(LOG_DIR, name);
        try {
          const st = fs.statSync(p);
          if (Date.now() - st.mtimeMs > 3600000) fs.rmSync(p, { recursive: true, force: true });
        } catch (e) {}
      }
    } catch (e) {}
    fs.rmSync(PROFILE_DIR, { recursive: true, force: true });
    fs.mkdirSync(PROFILE_DIR, { recursive: true });
    const args = [
      '--headless=new', '--disable-gpu', '--no-sandbox', '--ignore-certificate-errors',
      '--mute-audio', '--autoplay-policy=user-gesture-required',
      '--disable-background-timer-throttling', '--disable-renderer-backgrounding',
      '--disable-backgrounding-occluded-windows', '--remote-debugging-port=0',
      `--user-data-dir=${PROFILE_DIR}`,
      'https://www.gdtv.cn/tvChannelDetail/43',
    ];
    const child = spawn(chrome, args, { stdio: 'ignore', windowsHide: true });
    this.proc = child;
    let port = null;
    const devFile = path.join(PROFILE_DIR, 'DevToolsActivePort');
    for (let i = 0; i < 100; i++) {
      if (fs.existsSync(devFile)) {
        try {
          const lines = fs.readFileSync(devFile, 'utf8').split(/\r?\n/).filter(Boolean);
          if (lines[0]) { port = parseInt(lines[0], 10); break; }
        } catch (e) {}
      }
      await sleep(200);
    }
    if (!port) throw new Error('Chrome DevTools 端口未就绪');
    let page = null;
    for (let i = 0; i < 60; i++) {
      try {
        const list = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
        page = list.find((t) => t.type === 'page');
        if (page) break;
      } catch (e) {}
      await sleep(250);
    }
    if (!page) {
      try {
        const r = await fetch(`http://127.0.0.1:${port}/json/new?https://www.gdtv.cn/tvChannelDetail/43`, { method: 'PUT' });
        if (r.ok) page = await r.json();
      } catch (e) {}
    }
    if (!page) throw new Error('Chrome 页面目标未找到');
    await this._connect(page.webSocketDebuggerUrl);
    await this._send('Network.enable');
    await this._send('Page.enable');
    await this._send('Network.setBlockedURLs', {
      urls: ['*tcdn.itouchtv.cn/live/*', '*tx-wslizhi.gdtv.cn/*', '*lbplay.grtn.cn/*'],
    });
    log('headless browser ready on port', port);
  }

  _connect(url) {
    return new Promise((resolve, reject) => {
      const ws = new WebSocket(url);
      this.ws = ws;
      ws.onopen = () => resolve();
      ws.onerror = () => reject(new Error('CDP WebSocket 连接失败'));
      ws.onmessage = (ev) => this._onMessage(ev);
      ws.onclose = () => {
        if (this.ws === ws) this.ws = null;
        for (const [, p] of this.pending) { clearTimeout(p.timer); p.reject(new Error('CDP 连接断开')); }
        this.pending.clear();
      };
    });
  }

  _onMessage(ev) {
    const m = JSON.parse(ev.data);
    if (m.id && this.pending.has(m.id)) {
      const p = this.pending.get(m.id);
      clearTimeout(p.timer);
      this.pending.delete(m.id);
      if (m.error) p.reject(new Error(m.error.message || 'CDP error'));
      else p.resolve(m.result);
      return;
    }
    if (m.method === 'Network.requestWillBeSent') {
      const url = m.params.request.url;
      const mm = url.match(/\/api\/tv\/v2\/tvChannel\/(\d+)\?/);
      if (mm) this.reqs.set(m.params.requestId, { pk: parseInt(mm[1], 10) });
    }
    if (m.method === 'Network.loadingFinished') {
      const info = this.reqs.get(m.params.requestId);
      if (info && !info.done) {
        info.done = true;
        this._send('Network.getResponseBody', { requestId: m.params.requestId }).then((r) => {
          if (!r || !r.body) return;
          let d;
          try { d = JSON.parse(r.body); } catch (e) { return; }
          if (d && d.pk && d.playUrl) {
            const w = this.waiters.get(d.pk);
            if (w) { this.waiters.delete(d.pk); w.resolve(d); }
          }
        }).catch(() => {});
      }
    }
  }

  _send(method, params = {}, timeoutMs = 20000) {
    return new Promise((resolve, reject) => {
      if (!this.ws || this.ws.readyState !== 1) {
        reject(new Error('CDP 未连接'));
        return;
      }
      const id = ++this.seq;
      const timer = setTimeout(() => {
        if (this.pending.has(id)) {
          this.pending.delete(id);
          reject(new Error(`CDP 超时: ${method}`));
        }
      }, timeoutMs);
      this.pending.set(id, { resolve, reject, timer });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }

  async resolve(pk) {
    return this._enqueue(async () => {
      await this.start();
      if (this.waiters.has(pk)) return this.waiters.get(pk).promise;
      let resolveWaiter, rejectWaiter;
      const promise = new Promise((res, rej) => { resolveWaiter = res; rejectWaiter = rej; });
      const timer = setTimeout(() => {
        if (this.waiters.has(pk)) {
          this.waiters.delete(pk);
          rejectWaiter(new Error(`解析超时 pk=${pk}`));
        }
      }, 20000);
      this.waiters.set(pk, {
        promise,
        resolve: (d) => { clearTimeout(timer); resolveWaiter(d); },
      });
      try {
        await this._send('Page.navigate', { url: `https://www.gdtv.cn/tvChannelDetail/${pk}` });
      } catch (e) {
        clearTimeout(timer);
        this.waiters.delete(pk);
        rejectWaiter(e);
      }
      const d = await promise;
      const pu = typeof d.playUrl === 'string' ? JSON.parse(d.playUrl) : d.playUrl;
      const url = pu && (pu.hd || pu.uhd || pu.sd || pu.ld || pu.hls);
      if (!url) throw new Error(`无 playUrl pk=${pk}`);
      return { url, name: d.name || '' };
    });
  }

  _enqueue(fn) {
    const p = this.navChain.then(fn, fn);
    this.navChain = p.catch(() => {});
    return p;
  }

  stop() {
    try { if (this.ws) this.ws.close(); } catch (e) {}
    try {
      if (this.proc && this.proc.pid) {
        if (process.platform === 'win32') {
          spawn('taskkill', ['/PID', String(this.proc.pid), '/T', '/F'], { stdio: 'ignore', windowsHide: true });
        } else {
          this.proc.kill();
        }
      }
    } catch (e) {}
  }
}

const browser = new GdtvBrowser();
const cache = new Map(); // pk -> { url, ts }
const inflight = new Map();

async function getFreshUrl(pk) {
  const now = Date.now();
  const cached = cache.get(pk);
  if (cached && now - cached.ts < CACHE_TTL_MS) return cached.url;
  if (inflight.has(pk)) return inflight.get(pk);
  const p = (async () => {
    let lastErr;
    for (let attempt = 0; attempt < 2; attempt++) {
      try {
        const r = await browser.resolve(pk);
        cache.set(pk, { url: r.url, ts: Date.now() });
        log('resolved', pk, r.name, 'len', r.url.length);
        return r.url;
      } catch (e) {
        lastErr = e;
        log('resolve fail', pk, 'attempt', attempt + 1, e.message);
        if (/未连接|断开|端口|目标/.test(e.message)) {
          try { browser.ws = null; browser.proc = null; } catch (e2) {}
        }
      }
    }
    throw lastErr;
  })();
  inflight.set(pk, p);
  try { return await p; } finally { inflight.delete(pk); }
}

function lookupChannel(key) {
  const k = String(key || '').toLowerCase();
  if (CHANNELS[k]) return { key: k, ...CHANNELS[k] };
  if (PK_TO_CODE[k]) return { key: PK_TO_CODE[k], ...CHANNELS[PK_TO_CODE[k]] };
  return null;
}

function m3uForAll() {
  const lines = ['#EXTM3U'];
  for (const [code, ch] of Object.entries(CHANNELS)) {
    lines.push(`#EXTINF:-1 tvg-name="${ch.name}" group-title="广东频道",${ch.name}`);
    lines.push(`http://${HOST}:${PORT}/gdtv/${code}.m3u8`);
  }
  return lines.join('\n') + '\n';
}

const server = http.createServer(async (req, res) => {
  try {
    const u = new URL(req.url, `http://${HOST}:${PORT}`);
    if (u.pathname === '/health') {
      const body = JSON.stringify({
        ok: true, service: 'gdtv-proxy', port: PORT, cache_ttl_s: Math.round(CACHE_TTL_MS / 1000),
        channels: Object.fromEntries(Object.entries(CHANNELS).map(([c, v]) => [c, {
          name: v.name, pk: v.pk, cached_age_s: cache.get(v.pk) ? Math.round((Date.now() - cache.get(v.pk).ts) / 1000) : null,
        }])),
      });
      res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(body);
      return;
    }
    if (u.pathname === '/gdtv/channels.json') {
      res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(JSON.stringify(Object.fromEntries(Object.entries(CHANNELS).map(([c, v]) => [c, {
        ...v, local_url: `http://${HOST}:${PORT}/gdtv/${c}.m3u8`,
      }])), null, 2));
      return;
    }
    const pm = u.pathname.match(/^\/gdtv\/(?:playlist|list)\.m3u8?$/i) || u.pathname === '/gdtv/playlist.m3u';
    if (pm) {
      res.writeHead(200, { 'Content-Type': 'application/x-mpegURL; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(m3uForAll());
      return;
    }
    const m = u.pathname.match(/^\/gdtv\/([a-z0-9_]+)\.m3u8$/i);
    if (m) {
      const ch = lookupChannel(m[1]);
      if (!ch) {
        res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('unknown gdtv channel: ' + m[1]);
        return;
      }
      try {
        // 返回最新 m3u8 内容（200）而不是 302：部分播放器会缓存跳转后的短效地址，
        // 导致 token 过期后不再回源；直接返回内容可让播放器每次刷新都回到本服务。
        let lastErr = null;
        for (let attempt = 0; attempt < 2; attempt++) {
          const tokenUrl = await getFreshUrl(ch.pk);
          try {
            const upstream = await fetch(tokenUrl, {
              headers: { 'User-Agent': UA, 'Referer': 'https://www.gdtv.cn/' },
              cache: 'no-store',
            });
            if (upstream.ok) {
              const txt = await upstream.text();
              if (txt.trimStart().startsWith('#EXTM3U')) {
                res.writeHead(200, {
                  'Content-Type': 'application/vnd.apple.mpegurl; charset=utf-8',
                  'Cache-Control': 'no-store, max-age=0',
                  'Access-Control-Allow-Origin': '*',
                });
                res.end(txt);
                return;
              }
              lastErr = new Error('upstream 非 m3u8 内容');
            } else {
              lastErr = new Error('upstream HTTP ' + upstream.status);
            }
          } catch (e) {
            lastErr = e;
          }
          cache.delete(ch.pk); // 当前缓存 token 失效，强制重新解析后重试一次
        }
        throw lastErr || new Error('upstream fetch failed');
      } catch (e) {
        log('request fail', ch.name, e.message);
        res.writeHead(502, { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' });
        res.end('gdtv resolve failed: ' + e.message);
      }
      return;
    }
    res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('not found');
  } catch (e) {
    try { res.writeHead(500); res.end('error'); } catch (e2) {}
  }
});

server.listen(PORT, HOST, () => {
  log(`GDTV proxy listening on http://${HOST}:${PORT}`);
  browser.start().catch((e) => log('browser start fail (will retry on demand):', e.message));
});

function shutdown() {
  browser.stop();
  server.close(() => process.exit(0));
  setTimeout(() => process.exit(0), 1500).unref();
}
process.on('SIGINT', shutdown);
process.on('SIGTERM', shutdown);
process.on('exit', () => browser.stop());
