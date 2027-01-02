// 澳门莲花卫视官方直播解析（官网首页内嵌趣看直播间，取当前带签名的 HLS 清单）
// 官网：https://www.lotustv.mo/ 首页 iframe#onlive → cloud.quklive.com 直播间页 → play-*.quklive.com/live/<room>.m3u8
import { log } from './log.mjs';

const HOME = 'https://www.lotustv.mo/';
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36';
const EMBED_RE = /cloud\.quklive\.com\/cloud\/a\/embed\/(\d+)/;
const MEDIA_RE = /https?:\/\/play-[a-z0-9-]+\.quklive\.com\/live\/\d+\.m3u8\?[^"'\s<>\\]+/i;
const CACHE_TTL_MS = parseInt(process.env.LOTUS_TTL_MS || '240000', 10);

let cache = { url: '', ts: 0 };
let inflight = null;

async function fetchText(url, timeoutMs = 12000) {
  const r = await fetch(url, {
    headers: { 'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml', 'Referer': HOME },
    signal: AbortSignal.timeout(timeoutMs),
    cache: 'no-store',
  });
  if (!r.ok) throw new Error('HTTP ' + r.status);
  return r.text();
}

async function resolveEntry() {
  const home = await fetchText(HOME);
  const m = EMBED_RE.exec(home);
  if (!m) throw new Error('官网首页未找到直播入口');
  const embed = await fetchText('https://cloud.quklive.com/cloud/a/embed/' + m[1]);
  const media = MEDIA_RE.exec(embed.replace(/&amp;/g, '&'));
  if (!media) throw new Error('直播间页未找到播放地址');
  return media[0];
}

function absolutize(text, base) {
  return text.split(/\r?\n/).map((line) => {
    const s = line.trim();
    if (!s || s.startsWith('#')) return line;
    if (/^[a-z][a-z0-9+.-]*:/i.test(s)) return line;
    try { return new URL(s, base).toString(); } catch (e) { return line; }
  }).join('\n');
}

export async function fetchLotusPlaylist() {
  const now = Date.now();
  if (cache.url && now - cache.ts < CACHE_TTL_MS) {
    try {
      return await pull(cache.url);
    } catch (e) {
      log('lotus cache pull failed, refresh entry', e && e.message ? e.message : String(e));
    }
  }
  if (inflight) return inflight;
  inflight = (async () => {
    const entry = await resolveEntry();
    const text = await pull(entry);
    cache = { url: entry, ts: Date.now() };
    return text;
  })();
  try {
    return await inflight;
  } finally {
    inflight = null;
  }
}

async function pull(entry) {
  const r = await fetch(entry, {
    headers: { 'User-Agent': UA, 'Accept': '*/*', 'Referer': 'https://cloud.quklive.com/' },
    signal: AbortSignal.timeout(12000),
    cache: 'no-store',
  });
  if (!r.ok) throw new Error('清单 HTTP ' + r.status);
  const text = await r.text();
  if (!text.trimStart().startsWith('#EXTM3U')) throw new Error('上游不是 HLS 清单');
  // 上游分片是相对文件名，必须按上游目录补全为绝对地址，否则播放器会请求到中继站点
  const base = entry.replace(/[^/]*$/, '');
  return absolutize(text, base);
}
