// 广东台公网解析中继服务（Node.js 20，无第三方依赖）
// 播放列表入口：GET /gdtv/<频道代码或pk>.m3u8
// 每次请求在服务端向官方接口签名换取最新 t_token，并返回最新 m3u8 内容；
// m3u8 内的分片地址由官方 CDN 提供，可由任意终端直接访问。
import http from 'node:http';
import { CHANNELS, lookupChannel, fetchPlaylist, warmupSigner } from './signer.mjs';
import { fetchLotusPlaylist } from './lotus.mjs';

const PORT = parseInt(process.env.PORT || '8000', 10);
const HOST = '0.0.0.0';
const PLAYLIST_INFLIGHT = new Map();

function log(...args) {
  console.log(new Date().toISOString(), ...args);
}

function baseUrl(req) {
  const proto = String(req.headers['x-forwarded-proto'] || '').split(',')[0].trim() || 'https';
  const host = String(req.headers['x-forwarded-host'] || req.headers.host || 'localhost').split(',')[0].trim();
  return `${proto}://${host}`;
}

function channelsPayload(base) {
  const out = {};
  for (const [code, ch] of Object.entries(CHANNELS)) {
    out[code] = { pk: ch.pk, name: ch.name, url: `${base}/gdtv/${code}.m3u8` };
  }
  return out;
}

function m3uForAll(base) {
  const lines = ['#EXTM3U'];
  for (const [code, ch] of Object.entries(CHANNELS)) {
    lines.push(`#EXTINF:-1 tvg-name="${ch.name}" group-title="广东频道",${ch.name}`);
    lines.push(`${base}/gdtv/${code}.m3u8`);
  }
  return lines.join('\n') + '\n';
}

const SEG_UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36';

// 官方 CDN 对部分网络不可达：把清单内的分片/密钥地址改写为经由本中继转发，
// 客户端只需访问中继域名即可播放（中继出口能访问官方 CDN）。
function proxyPlaylist(txt, base) {
  // 始终使用 https 的分片地址，避免 https 播放器拦截混合内容
  const segBase = base.replace(/^http:\/\//i, 'https://');
  const wrap = (abs) => `${segBase}/gdtv/seg?u=${encodeURIComponent(abs)}`;
  const abs = (ref) => {
    try {
      return new URL(ref, 'https://tx-zjlizhi.gdtv.cn/').toString();
    } catch {
      return ref;
    }
  };
  return txt.split('\n').map((line) => {
    const t = line.trim();
    if (!t) return line;
    if (t.startsWith('#')) {
      return line.replace(/URI="([^"]+)"/g, (m, p1) => `URI="${wrap(abs(p1))}"`);
    }
    return wrap(abs(t));
  }).join('\n');
}

async function proxySegment(req, res, cors, target, isHead) {
  const upstream = await fetch(target, {
    headers: { 'User-Agent': SEG_UA, Referer: 'https://www.gdtv.cn/' },
    redirect: 'follow',
  });
  if (!upstream.ok) {
    res.writeHead(upstream.status, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
    res.end(isHead ? undefined : 'segment upstream ' + upstream.status);
    return;
  }
  const ct = upstream.headers.get('content-type') || (/\.m4s(\?|$)/.test(target) ? 'video/iso.segment' : 'video/mp2t');
  res.writeHead(200, {
    ...cors,
    'Content-Type': ct,
    'Cache-Control': 'public, max-age=6',
  });
  if (isHead) {
    res.end();
    return;
  }
  const buf = Buffer.from(await upstream.arrayBuffer());
  res.end(buf);
}

async function getPlaylistShared(ch) {
  const key = ch.code;
  if (PLAYLIST_INFLIGHT.has(key)) return PLAYLIST_INFLIGHT.get(key);
  const p = fetchPlaylist(ch.pk);
  PLAYLIST_INFLIGHT.set(key, p);
  try {
    return await p;
  } finally {
    PLAYLIST_INFLIGHT.delete(key);
  }
}

const server = http.createServer(async (req, res) => {
  const isHead = req.method === 'HEAD';
  const cors = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': 'GET, HEAD, OPTIONS',
    'Access-Control-Allow-Headers': '*',
  };
  try {
    const base = baseUrl(req);
    const u = new URL(req.url || '/', base);
    if (req.method === 'OPTIONS') {
      res.writeHead(204, cors);
      res.end();
      return;
    }
    if (req.method !== 'GET' && req.method !== 'HEAD') {
      res.writeHead(405, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('method not allowed');
      return;
    }
    if (u.pathname === '/health' || u.pathname === '/healthz') {
      const body = JSON.stringify({
        ok: true,
        service: 'gdtv-relay',
        channels: Object.keys(CHANNELS).length,
        time: new Date().toISOString(),
      });
      res.writeHead(200, { ...cors, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(isHead ? undefined : body);
      return;
    }
    if (u.pathname === '/gdtv/channels.json') {
      const body = JSON.stringify(channelsPayload(base), null, 2);
      res.writeHead(200, { ...cors, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(isHead ? undefined : body);
      return;
    }
    if (u.pathname === '/gdtv/playlist.m3u' || u.pathname === '/gdtv/playlist.m3u8') {
      const body = m3uForAll(base);
      res.writeHead(200, { ...cors, 'Content-Type': 'application/x-mpegURL; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(isHead ? undefined : body);
      return;
    }
    if (u.pathname === '/lotus/live.m3u8') {
      try {
        const txt = await fetchLotusPlaylist();
        res.writeHead(200, {
          ...cors,
          'Content-Type': 'application/vnd.apple.mpegurl; charset=utf-8',
          'Cache-Control': 'no-store, max-age=0',
        });
        res.end(isHead ? undefined : txt);
      } catch (e) {
        log('lotus fail', e && e.message ? e.message : String(e));
        res.writeHead(502, { ...cors, 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' });
        res.end(isHead ? undefined : 'lotus resolve failed: ' + (e && e.message ? e.message : 'unknown error'));
      }
      return;
    }
    if (u.pathname === '/hls') {
      const target = u.searchParams.get('u') || '';
      if (!/^https?:\/\/[^\s]+$/i.test(target)) {
        res.writeHead(400, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
        res.end(isHead ? undefined : 'bad url');
        return;
      }
      try {
        const up = await fetch(target, { headers: { 'User-Agent': SEG_UA, Referer: 'https://www.gdtv.cn/' }, redirect: 'follow' });
        if (!up.ok) throw new Error('upstream ' + up.status);
        const txt = await up.text();
        const body = txt.trimStart().startsWith('#EXTM3U') ? proxyPlaylist(txt, base) : txt;
        res.writeHead(200, { ...cors, 'Content-Type': 'application/vnd.apple.mpegurl; charset=utf-8', 'Cache-Control': 'no-store' });
        res.end(isHead ? undefined : body);
      } catch (e) {
        log('hls fail', target.slice(0, 80), e && e.message ? e.message : String(e));
        res.writeHead(502, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
        res.end(isHead ? undefined : 'hls proxy failed');
      }
      return;
    }
    if (u.pathname === '/gdtv/seg') {
      const target = u.searchParams.get('u') || '';
      if (!/^https?:\/\/[^\s]+$/i.test(target)) {
        res.writeHead(400, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
        res.end(isHead ? undefined : 'bad url');
        return;
      }
      try {
        await proxySegment(req, res, cors, target, isHead);
      } catch (e) {
        log('segment fail', target.slice(0, 80), e && e.message ? e.message : String(e));
        if (!res.headersSent) {
          res.writeHead(502, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
        }
        res.end(isHead ? undefined : 'segment proxy failed');
      }
      return;
    }
    const m = u.pathname.match(/^\/gdtv\/([a-z0-9_]+)\.m3u8$/i);
    if (m) {
      const ch = lookupChannel(m[1]);
      if (!ch) {
        res.writeHead(404, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
        res.end(isHead ? undefined : 'unknown gdtv channel: ' + m[1]);
        return;
      }
      try {
        const txt = await getPlaylistShared(ch);
        const body = proxyPlaylist(txt, base);
        res.writeHead(200, {
          ...cors,
          'Content-Type': 'application/vnd.apple.mpegurl; charset=utf-8',
          'Cache-Control': 'no-store, max-age=0',
        });
        res.end(isHead ? undefined : body);
      } catch (e) {
        log('playlist fail', ch.code, e && e.message ? e.message : String(e));
        res.writeHead(502, { ...cors, 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' });
        res.end(isHead ? undefined : 'gdtv resolve failed: ' + (e && e.message ? e.message : 'unknown error'));
      }
      return;
    }
    if (u.pathname === '/' || u.pathname === '/index.html') {
      const body = JSON.stringify({
        ok: true,
        service: 'gdtv-relay',
        endpoints: {
          health: '/health',
          channels: '/gdtv/channels.json',
          playlist: '/gdtv/playlist.m3u',
          stream: '/gdtv/<channel>.m3u8',
        },
      });
      res.writeHead(200, { ...cors, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(isHead ? undefined : body);
      return;
    }
    res.writeHead(404, { ...cors, 'Content-Type': 'text/plain; charset=utf-8' });
    res.end(isHead ? undefined : 'not found');
  } catch (e) {
    log('request error', e && e.message ? e.message : String(e));
    try {
      res.writeHead(500, { ...cors, 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end('internal error');
    } catch (e2) {}
  }
});

server.listen(PORT, HOST, () => {
  log(`gdtv-relay listening on http://${HOST}:${PORT}`);
  setTimeout(() => {
    warmupSigner().then(() => log('signer ready')).catch((e) => log('signer warmup fail', e && e.message ? e.message : String(e)));
  }, 0);
});

function shutdown() {
  server.close(() => process.exit(0));
  setTimeout(() => process.exit(0), 1500).unref();
}
process.on('SIGINT', shutdown);
process.on('SIGTERM', shutdown);
