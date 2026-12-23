// 广东台官方接口签名与播放地址解析（纯 Node.js，不依赖浏览器）
// 官方前端签名器含运行环境检测；这里在独立 vm 上下文中用最小浏览器环境垫片运行官方 WASM。
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import tls from 'node:tls';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36';
const CACHE_TTL_MS = parseInt(process.env.GDTV_TOKEN_TTL_MS || '60000', 10);
const FETCH_TIMEOUT_MS = parseInt(process.env.GDTV_FETCH_TIMEOUT_MS || '12000', 10);
const DEVICE_ID = 'WEB_' + crypto.randomUUID();

let signerPromise = null;
const tokenCache = new Map(); // pk -> { url, ts }
const tokenInflight = new Map();

function extractModuleCode(src, key) {
  const i = src.indexOf(key);
  if (i < 0) throw new Error('官方签名模块未找到');
  const start = i + key.indexOf('function(');
  let depth = 0;
  let p = start;
  let inStr = null;
  let esc = false;
  let started = false;
  for (; p < src.length; p++) {
    const c = src.charAt(p);
    if (inStr) {
      if (esc) esc = false;
      else if (c === '\\') esc = true;
      else if (c === inStr) inStr = null;
      continue;
    }
    if (c === '"' || c === "'" || c === '`') { inStr = c; continue; }
    if (c === '{') { depth++; started = true; }
    else if (c === '}') {
      depth--;
      if (started && depth === 0) { p++; break; }
    }
  }
  return src.slice(start, p);
}

async function initSigner() {
  const src = fs.readFileSync(path.join(__dirname, 'vendor_w.js'), 'utf8');
  const wm = src.match(/data:application\/wasm;base64,([A-Za-z0-9+/=]+)/);
  if (!wm) throw new Error('官方 WASM 数据未找到');
  const wasmBuf = new Uint8Array(Buffer.from(wm[1], 'base64'));

  const fakeLoc = {
    href: 'https://www.gdtv.cn/tvChannelDetail/43',
    host: 'www.gdtv.cn', hostname: 'www.gdtv.cn', origin: 'https://www.gdtv.cn',
    protocol: 'https:', pathname: '/tvChannelDetail/43', search: '', hash: '', port: '',
  };
  const fakeDoc = {
    location: fakeLoc, href: fakeLoc.href, cookie: '', title: '', documentElement: {},
    createElement() { return {}; }, getElementsByTagName() { return []; },
  };
  const sandbox = {
    console: { log() {}, warn() {}, error() {}, info() {}, debug() {} },
    URL, URLSearchParams, TextEncoder, TextDecoder, atob, btoa,
    crypto, performance, setTimeout, clearTimeout,
    location: fakeLoc, document: fakeDoc, __wasmBuf: wasmBuf,
  };
  const ctx = vm.createContext(sandbox);
  vm.runInContext(`
    this.window = this; this.self = this; this.globalThis = this;
    this.Window = function() {};
    Object.defineProperty(this.Window, Symbol.hasInstance, { value: function(x) { return x === globalThis || x === window || x === self; } });
    this.Location = function() {};
    Object.defineProperty(this.Location, Symbol.hasInstance, { value: function() { return true; } });
    this.XMLHttpRequest = function() {};
    this.HTMLElement = function() {};
    Object.defineProperty(this.HTMLElement, Symbol.hasInstance, { value: function() { return true; } });
  `, ctx);

  const code = extractModuleCode(src, '265:function(');
  const factory = vm.runInContext('(' + code + ')', ctx);
  sandbox.__factory = factory;
  return vm.runInContext(`(async function() {
    const mod = { exports: {} };
    __factory(mod, mod.exports, function(n) {
      return n === 42 ? globalThis : (n === 146 ? mod : {});
    });
    await mod.exports.default(__wasmBuf);
    return function(method, url, dev, client, body, extra) {
      const r = mod.exports.a(method, url, dev, client, body, extra);
      const o = {};
      if (r && typeof r.forEach === 'function') r.forEach(function(v, k) { o[String(k)] = String(v); });
      else if (r && typeof r === 'object') for (const k of Object.keys(r)) o[k] = String(r[k]);
      return o;
    };
  })()`, ctx);
}

export function warmupSigner() {
  if (!signerPromise) {
    signerPromise = initSigner().catch((e) => {
      signerPromise = null;
      throw e;
    });
  }
  return signerPromise;
}

async function getSigner() {
  return warmupSigner();
}

async function fetchTimed(url, opts = {}, timeoutMs = FETCH_TIMEOUT_MS) {
  return fetch(url, { ...opts, signal: AbortSignal.timeout(timeoutMs) });
}

function baseHeaders(pk) {
  return {
    'User-Agent': UA,
    'Referer': `https://www.gdtv.cn/tvChannelDetail/${pk}`,
    'Origin': 'https://www.gdtv.cn',
    'Accept': '*/*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'sec-ch-ua': '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-site': 'same-site',
    'sec-fetch-mode': 'cors',
    'sec-fetch-dest': 'empty',
    'Content-Type': 'application/json',
  };
}

// 通过官方 WebSocket（tcdn-ws）换取 wsnode；官方接口只接受 wsnode 生成的播放 token。
function wsGetNode(node, timeoutMs = 8000) {
  return new Promise((resolve, reject) => {
    const host = 'tcdn-ws.itouchtv.cn';
    const port = 3800;
    const key = crypto.randomBytes(16).toString('base64');
    const sock = tls.connect({ host, port, servername: host, rejectUnauthorized: true, ALPNProtocols: ['http/1.1'], minVersion: 'TLSv1.2', maxVersion: 'TLSv1.3', ciphers: 'TLS_AES_128_GCM_SHA256:TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:ECDHE-RSA-AES128-SHA:ECDHE-RSA-AES256-SHA:AES128-GCM-SHA256:AES256-GCM-SHA384:AES128-SHA:AES256-SHA', ecdhCurve: 'X25519:P-256:P-384', sigalgs: 'ecdsa_secp256r1_sha256:rsa_pss_rsae_sha256:rsa_pkcs1_sha256:ecdsa_secp384r1_sha384:rsa_pss_rsae_sha384:rsa_pkcs1_sha384:rsa_pss_rsae_sha512:rsa_pkcs1_sha512' });
    let handshaken = false;
    let buf = Buffer.alloc(0);
    let done = false;
    const finish = (err, val) => {
      if (done) return;
      done = true;
      clearTimeout(timer);
      try { sock.destroy(); } catch (e) {}
      if (err) reject(err); else resolve(val);
    };
    const timer = setTimeout(() => finish(new Error('wsnode 获取超时')), timeoutMs);
    sock.on('error', (e) => finish(e));
    sock.on('close', () => { if (!done) finish(new Error('WebSocket 提前关闭')); });
    sock.on('connect', () => {
      const lines = [
        'GET /connect HTTP/1.1',
        `Host: ${host}:${port}`,
        'Connection: Upgrade',
        'Pragma: no-cache',
        'Cache-Control: no-cache',
        `User-Agent: ${UA}`,
        'Upgrade: websocket',
        'Origin: https://www.gdtv.cn',
        'Sec-WebSocket-Version: 13',
        'Accept-Encoding: gzip, deflate, br, zstd',
        'Accept-Language: zh-CN,zh;q=0.9',
        `Sec-WebSocket-Key: ${key}`,
        'Sec-WebSocket-Extensions: permessage-deflate; client_max_window_bits',
        '', '',
      ];
      sock.write(lines.join('\r\n'));
    });
    function sendFrame(opcode, payload) {
      const mask = crypto.randomBytes(4);
      const len = payload.length;
      let head;
      if (len < 126) head = Buffer.from([0x80 | opcode, 0x80 | len]);
      else if (len < 65536) {
        head = Buffer.alloc(4);
        head[0] = 0x80 | opcode; head[1] = 0x80 | 126; head.writeUInt16BE(len, 2);
      } else {
        head = Buffer.alloc(10);
        head[0] = 0x80 | opcode; head[1] = 0x80 | 127; head.writeBigUInt64BE(BigInt(len), 2);
      }
      const masked = Buffer.alloc(len);
      for (let i = 0; i < len; i++) masked[i] = payload[i] ^ mask[i & 3];
      sock.write(Buffer.concat([head, mask, masked]));
    }
    sock.on('data', (chunk) => {
      buf = Buffer.concat([buf, chunk]);
      if (!handshaken) {
        const idx = buf.indexOf('\r\n\r\n');
        if (idx < 0) return;
        const head = buf.slice(0, idx).toString('utf8');
        buf = buf.slice(idx + 4);
        if (!/ 101 /.test(head)) {
          finish(new Error('WebSocket 握手失败: ' + head.split('\r\n')[0]));
          return;
        }
        handshaken = true;
        sendFrame(1, Buffer.from(JSON.stringify({ route: 'getwsparam', message: node }), 'utf8'));
      }
      while (buf.length >= 2) {
        const b0 = buf[0];
        const b1 = buf[1];
        const opcode = b0 & 0x0f;
        const masked = (b1 & 0x80) !== 0;
        let len = b1 & 0x7f;
        let off = 2;
        if (len === 126) {
          if (buf.length < 4) return;
          len = buf.readUInt16BE(2); off = 4;
        } else if (len === 127) {
          if (buf.length < 10) return;
          len = Number(buf.readBigUInt64BE(2)); off = 10;
        }
        let mask = null;
        if (masked) {
          if (buf.length < off + 4) return;
          mask = buf.slice(off, off + 4); off += 4;
        }
        if (buf.length < off + len) return;
        let payload = buf.slice(off, off + len);
        buf = buf.slice(off + len);
        if (mask) for (let i = 0; i < payload.length; i++) payload[i] ^= mask[i & 3];
        if (opcode === 0x9) { sendFrame(0xA, payload); continue; }
        if (opcode === 0x8) { finish(new Error('WebSocket 已关闭')); return; }
        if (opcode === 0x1) {
          try {
            const j = JSON.parse(payload.toString('utf8'));
            if (j && j.status === 201 && j.wsnode) {
              finish(null, String(j.wsnode));
              return;
            }
          } catch (e) {}
        }
      }
    });
  });
}

async function resolvePlayUrl(pk) {
  const sign = await getSigner();
  const dev = DEVICE_ID;

  const u1 = 'https://tcdn-api.itouchtv.cn/getParam';
  const h1 = sign('GET', u1, dev, 'WEB_PC', '', undefined);
  const r1 = await fetchTimed(u1, { headers: { ...baseHeaders(pk), ...h1 }, cache: 'no-store' });
  if (!r1.ok) throw new Error('getParam HTTP ' + r1.status);
  const j1 = await r1.json();
  const node = String(j1 && j1.node || '');
  if (!node) throw new Error('getParam 缺少 node');

  const wsnode = await wsGetNode(node);
  const nodeB64 = Buffer.from(wsnode, 'utf8').toString('base64');
  const u2 = `https://gdtv-api.gdtv.cn/api/tv/v2/tvChannel/${pk}?tvChannelPk=${pk}&node=${encodeURIComponent(nodeB64)}`;
  const h2 = sign('GET', u2, dev, 'WEB_PC', '', undefined);

  // 官方接口需要浏览器同源预检流程：先发 OPTIONS（获取 acw_tc），再带该 Cookie 发起 GET。
  let cookie = '';
  try {
    const pre = await fetchTimed(u2, {
      method: 'OPTIONS',
      headers: {
        'Accept': '*/*',
        'Origin': 'https://www.gdtv.cn',
        'Access-Control-Request-Method': 'GET',
        'Access-Control-Request-Headers': 'content-type,x-itouchtv-ca-key,x-itouchtv-ca-signature,x-itouchtv-ca-timestamp,x-itouchtv-client,x-itouchtv-device-id',
        'User-Agent': UA,
        'Sec-Fetch-Mode': 'cors',
      },
    }, 8000);
    const sc = pre.headers.get('set-cookie');
    if (sc) cookie = sc.split(';')[0];
  } catch (e) {}

  const apiHeaders = { ...baseHeaders(pk), ...h2 };
  if (cookie) apiHeaders.Cookie = cookie;
  const r2 = await fetchTimed(u2, { headers: apiHeaders, cache: 'no-store' });
  if (!r2.ok) throw new Error('tvChannel HTTP ' + r2.status);
  const d = await r2.json();
  let pu = d && d.playUrl;
  if (typeof pu === 'string') {
    try { pu = JSON.parse(pu); } catch (e) { pu = null; }
  }
  const url = pu && (pu.hd || pu.uhd || pu.sd || pu.ld || pu.hls);
  if (!url) throw new Error('tvChannel 缺少 playUrl');
  return url;
}

export async function getTokenUrl(pk, forceFresh = false) {
  const key = String(pk);
  const now = Date.now();
  const cached = tokenCache.get(key);
  if (!forceFresh && cached && now - cached.ts < CACHE_TTL_MS) return cached.url;
  if (tokenInflight.has(key)) return tokenInflight.get(key);
  const p = (async () => {
    const url = await resolvePlayUrl(key);
    tokenCache.set(key, { url, ts: Date.now() });
    return url;
  })();
  tokenInflight.set(key, p);
  try {
    return await p;
  } finally {
    tokenInflight.delete(key);
  }
}

export function clearToken(pk, url) {
  const key = String(pk);
  const cached = tokenCache.get(key);
  if (cached && (!url || cached.url === url)) tokenCache.delete(key);
}

export async function fetchPlaylist(pk) {
  let lastErr = null;
  for (let attempt = 0; attempt < 2; attempt++) {
    let tokenUrl = null;
    try {
      tokenUrl = await getTokenUrl(pk, attempt > 0);
      const upstream = await fetchTimed(tokenUrl, {
        headers: { 'User-Agent': UA, 'Referer': `https://www.gdtv.cn/tvChannelDetail/${pk}` },
        cache: 'no-store',
      });
      if (upstream.ok) {
        const txt = await upstream.text();
        if (txt.trimStart().startsWith('#EXTM3U')) {
          // 部分频道（如广东台纪录片）返回相对分片路径，需要按上游 m3u8 地址补全为绝对地址。
          const fixed = txt.split(/\r?\n/).map((line) => {
            const s = line.trim();
            if (!s || s.startsWith('#')) return line;
            if (/^[a-z][a-z0-9+.-]*:/i.test(s)) return line;
            try { return new URL(s, tokenUrl).toString(); } catch (e) { return line; }
          }).join('\n');
          return fixed;
        }
        lastErr = new Error('上游返回非 m3u8 内容');
      } else {
        lastErr = new Error('上游 m3u8 HTTP ' + upstream.status);
      }
    } catch (e) {
      lastErr = e;
    }
    if (tokenUrl) clearToken(pk, tokenUrl);
  }
  throw lastErr || new Error('m3u8 获取失败');
}

export const CHANNELS = {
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

export const PK_TO_CODE = Object.fromEntries(
  Object.entries(CHANNELS).map(([code, v]) => [String(v.pk), code])
);

export function lookupChannel(key) {
  const k = String(key || '').toLowerCase();
  if (CHANNELS[k]) return { code: k, ...CHANNELS[k] };
  if (PK_TO_CODE[k]) return { code: PK_TO_CODE[k], ...CHANNELS[PK_TO_CODE[k]] };
  return null;
}
