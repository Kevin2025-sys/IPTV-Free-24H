#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""每日自动更新 IPTV 播放列表：
1) 内置已抽帧核验的央视/卫视/港澳台稳定源（CURATED）；
2) 拉取 MyTVB、iptv-org、Free-TV、xJEYDAin 等公开列表补充港澳台/凤凰/TVB 候选；
3) 用 ffprobe 实测每条候选（可解码 + 非 VOD），并保留原有可用线路；
4) 生成 playlist.m3u（每频道一条最优线路）和 playlist_all.m3u（含备用线路）。
"""
import os, re, ssl, sys, json, time, subprocess, urllib.request, urllib.parse, collections
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = os.path.dirname(os.path.abspath(__file__))
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/124.0.0.0 Safari/537.36')
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE

GITV = 'https://shangyan-livod-cdn.cmsrict.com/gitv_live/{c}/{c}.m3u8'

# ---- 已抽帧核对台标/节目内容的稳定线路（2026-12-22 验证） ----
CURATED = []
for name, code in [
    ('CCTV-1 综合', 'G_CCTV-1-HQ'), ('CCTV-2 财经', 'G_CCTV-2-HQ'), ('CCTV-3 综艺', 'G_CCTV-3-HQ'),
    ('CCTV-4 中文国际', 'G_CCTV-4-HQ'), ('CCTV-5 体育', 'G_CCTV-5-HQ'), ('CCTV-5+ 体育赛事', 'G_CCTV-5PLUS'),
    ('CCTV-6 电影', 'G_CCTV-6-HQ'), ('CCTV-7 国防军事', 'G_CCTV-7-HQ'), ('CCTV-8 电视剧', 'G_CCTV-8-HQ'),
    ('CCTV-9 纪录', 'G_CCTV-9-HQ'), ('CCTV-10 科教', 'G_CCTV-10-HQ'), ('CCTV-11 戏曲', 'G_CCTV-11-HQ'),
    ('CCTV-12 社会与法', 'G_CCTV-12-HQ'), ('CCTV-13 新闻', 'G_CCTV-13-HQ'), ('CCTV-14 少儿', 'G_CCTV-14-HQ'),
    ('CCTV-15 音乐', 'G_CCTV-15-HQ'), ('CCTV-17 农业农村', 'G_CCTV-17-HQ')]:
    CURATED.append(('央视频道', name, GITV.format(c=code)))

for name, code in [
    ('山西卫视', 'G_SHANXI-HQ'), ('辽宁卫视', 'G_LIAONING-HQ'), ('东方卫视', 'G_DONGFANG-HQ'),
    ('江苏卫视', 'G_JIANGSU-HQ'), ('浙江卫视', 'G_ZHEJIANG-HQ'), ('安徽卫视', 'G_ANHUI-HQ'),
    ('江西卫视', 'G_JIANGXI-HQ'), ('山东卫视', 'G_SHANDONG-HQ'), ('河南卫视', 'G_HENAN-HQ'),
    ('重庆卫视', 'G_CHONGQING-HQ'), ('贵州卫视', 'G_GUIZHOU-HQ'), ('云南卫视', 'G_YUNNAN-HQ')]:
    CURATED.append(('卫视频道', name, GITV.format(c=code)))

CURATED += [
    ('卫视频道', '东方卫视4K', 'https://bp-resource-dfl.bestv.cn/148/3/video.m3u8'),
    ('卫视频道', '西藏卫视（藏语）', 'https://live.vtibet.cn/live/ZYWS20261016.stream.m3u8'),
    ('卫视频道', '甘肃卫视', 'https://live.gstv.com.cn/live/oxfhvoy.m3u8'),
    ('卫视频道', '三沙卫视', 'https://livessws.hnntv.cn/live/ssws_260111hnntv.m3u8'),
    ('港澳台频道', '凤凰卫视中文台', 'https://cdn3.indevs.in/stream/live/fhzw/'),
    ('港澳台频道', '凤凰卫视资讯台', 'http://31.43.191.125:8080/restream/restream/34641'),
    ('港澳台频道', '翡翠台', 'https://cdn3.indevs.in/stream/tvb/fct/'),
    ('港澳台频道', '翡翠台 4K', 'https://cdn3.indevs.in/stream/tvb/fct4k/'),
    ('港澳台频道', '明珠台', 'https://cdn3.indevs.in/stream/tvb/mzt/'),
    ('港澳台频道', 'TVB Plus', 'https://cdn3.indevs.in/stream/tvb/tvbp/'),
    ('港澳台频道', 'TVB星河', 'https://cdn3.indevs.in/stream/live/tvbxh/'),
    ('港澳台频道', 'TVB星河', 'http://31.43.191.125:8080/restream/restream/34560'),
    ('港澳台频道', '凤凰卫视中文台', 'http://31.43.191.125:8080/restream/restream/34629'),
]

UPSTREAM = [
    'https://raw.githubusercontent.com/qianxuntudou-ops/MyTVB-live-sources/main/output/channels.m3u8',
    'https://iptv-org.github.io/iptv/countries/hk.m3u',
    'https://iptv-org.github.io/iptv/countries/mo.m3u',
    'https://iptv-org.github.io/iptv/countries/tw.m3u',
    'https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8',
    'https://raw.githubusercontent.com/xJEYDAin/iptv-scraper/master/filtered/xiweiwong-hk-iptv_20260530.m3u',
]
TARGET = re.compile(r'凤凰|鳳凰|Phoenix|翡翠|Jade|明珠|Pearl|无线新闻|無綫新聞|TVB|RTHK|港台|澳门|澳門|澳视|澳視|澳廣視|TDM|Macau|大湾区|广东卫视|广东珠江', re.I)
BAD_HOST = ('catvod.com', 'jdshipin', 'freetv.fun', 'ifeng.com', '163189.xyz', '223.110.',
            'hkdtmb', 'chinamobile', 'l68.fun', '101.35.240.114', '221.7.175.154',
            'epg.pw', 'files4.ott.pm')


def canon_name(name):
    """把上游名单里的同频道不同写法归并，避免重复频道。"""
    n = (name or '').strip()
    m = re.search(r'(RTHK\s*TV\s*3[1-5]|港台電視3[1-5]|港台电视3[1-5])', n, re.I)
    if m:
        d = re.search(r'3[1-5]', m.group(1)).group(0)
        return f'港台电视{d}'
    if re.search(r'鳳凰資訊|凤凰资讯', n):
        return '凤凰卫视资讯台'
    if re.search(r'鳳凰中文|凤凰中文', n):
        return '凤凰卫视中文台'
    if re.search(r'TVBS[\s\-]*Asia|TVBS亞洲|TVBS亚洲', n, re.I):
        return 'TVBS 亚洲'
    return n
GROUP_ORDER = ['央视频道', '卫视频道', '地方频道', '港澳台频道', '影视剧场']


def http_get(url, timeout=10, maxb=300000):
    r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': '*/*'}),
                               timeout=timeout, context=CTX)
    return r.status, r.geturl(), r.read(maxb)


def parse_m3u(text, src):
    out, cur = [], None
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith('#EXTINF'):
            name = s.rsplit(',', 1)[-1].strip() if ',' in s else ''
            g = re.search(r'group-title="([^"]*)"', s)
            cur = {'name': name, 'group': g.group(1) if g else '', 'src': src}
        elif s and not s.startswith('#') and cur is not None:
            cur['url'] = s; out.append(cur); cur = None
    return out


def probe(url):
    """返回 (ok, width, height, codec, reason)"""
    if not url.startswith(('http://', 'https://')):
        return (False, 0, 0, '', 'scheme')
    if any(b in url for b in BAD_HOST):
        return (False, 0, 0, '', 'blocked-host')
    try:
        st, final, body = http_get(url, timeout=10, maxb=120000)
        if st != 200:
            return (False, 0, 0, '', f'http {st}')
        head = body[:64].lstrip()
        if head.startswith(b'#EXTM3U') or b'#EXTINF' in body[:4096]:
            txt = body.decode('utf-8', 'ignore')
            if '#EXT-X-ENDLIST' in txt or '#EXT-X-PLAYLIST-TYPE:VOD' in txt:
                return (False, 0, 0, '', 'VOD')
            if 'nosignal' in txt.lower() or 'nosignal' in final.lower():
                return (False, 0, 0, '', 'nosignal-placeholder')
    except Exception as e:
        return (False, 0, 0, '', type(e).__name__)
    try:
        r = subprocess.run(['ffprobe', '-v', 'error', '-extension_picky', '0', '-user_agent', UA,
                            '-rw_timeout', '12000000', '-select_streams', 'v:0',
                            '-show_entries', 'stream=codec_name,width,height', '-of', 'json', url],
                           capture_output=True, timeout=22)
        d = json.loads(r.stdout.decode('utf-8', 'ignore') or '{}')
        if d.get('streams') and d['streams'][0].get('width'):
            s = d['streams'][0]
            return (True, int(s['width']), int(s['height']), s.get('codec_name', ''), 'ok')
        return (False, 0, 0, '', 'no video')
    except subprocess.TimeoutExpired:
        return (False, 0, 0, '', 'timeout')
    except Exception as e:
        return (False, 0, 0, '', type(e).__name__)


def main():
    prev_entries = []
    prev_path = os.path.join(ROOT, 'playlist_all.m3u')
    if os.path.exists(prev_path):
        prev_entries = parse_m3u(open(prev_path, encoding='utf-8', errors='ignore').read(), 'prev')
        # 归一化旧列表中的同频道写法，并剔除已知占位/失效主机（防止保底逻辑把坏源带回来）
        for e in prev_entries:
            e['name'] = canon_name(e['name'])
        prev_entries = [e for e in prev_entries if e.get('url') and not any(b in e['url'] for b in BAD_HOST)]

    cands = []
    for g, n, u in CURATED:
        cands.append({'group': g, 'name': n, 'url': u, 'src': 'curated'})
    for e in prev_entries:
        cands.append({'group': e['group'], 'name': e['name'], 'url': e['url'], 'src': 'prev'})
    for url in UPSTREAM:
        try:
            st, final, body = http_get(url, timeout=20, maxb=3_000_000)
            for e in parse_m3u(body.decode('utf-8', 'ignore'), 'upstream'):
                if e.get('url') and TARGET.search(e['name']):
                    e['name'] = canon_name(e['name'])
                    cands.append(e)
            print('fetched', url, len(cands), flush=True)
        except Exception as ex:
            print('fetch fail', url, type(ex).__name__, ex, flush=True)

    # 按 URL 去重，优先采用 CURATED / 已有标签名
    by_url = collections.OrderedDict()
    for c in cands:
        if c['url'] not in by_url:
            by_url[c['url']] = c
    urls = list(by_url)
    print('verify', len(urls), 'unique candidate urls', flush=True)

    results = {}

    def work(u):
        time.sleep(0.02)
        return u, probe(u)

    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(work, u) for u in urls]
        for i, f in enumerate(as_completed(futs), 1):
            u, r = f.result(); results[u] = r
            if i % 25 == 0:
                print(f'  {i}/{len(urls)} ok={sum(1 for x in results.values() if x[0])}', flush=True)

    verified = collections.defaultdict(list)  # (group,name) -> [entry]
    for u, r in results.items():
        if not r[0]:
            continue
        c = by_url[u]
        g = c['group'] or '其他频道'
        if c.get('src') == 'upstream':
            # 上游名单统一归入港澳台频道（均为港澳台/凤凰/TVB/广东相关）
            g = '地方频道' if re.search(r'大湾区|广东', c['name']) else '港澳台频道'
        verified[(g, c['name'])].append({'group': g, 'name': c['name'], 'url': u, 'width': r[1], 'height': r[2],
                                         'codec': r[3], 'ms': 0})
    print('verified channels', len(verified), flush=True)

    # 合并上一版频道：本轮无法验证到新源的频道继续保留原线路
    prev_by_key = collections.defaultdict(list)
    for e in prev_entries:
        prev_by_key[(e['group'], e['name'])].append(e)
    final = {}
    for k, lst in verified.items():
        final[k] = sorted(lst, key=lambda x: (-(x['width'] * x['height']), x['name']))[:3]
    for k, lst in prev_by_key.items():
        if k not in final:
            final[k] = [{'group': k[0], 'name': k[1], 'url': e['url'], 'width': 0, 'height': 0, 'codec': '', 'ms': 0}
                        for e in lst[:3]]

    def gkey(k):
        g = k[0]
        if g in GROUP_ORDER:
            return (0, GROUP_ORDER.index(g), k[1])
        if g.startswith('国际·'):
            return (1, 0, g, k[1])
        return (2, 0, g, k[1])

    keys = sorted(final, key=gkey)

    def esc(x):
        return (x or '').replace('"', "'").strip()

    sel, alll = ['#EXTM3U'], ['#EXTM3U']
    for k in keys:
        lines = final[k][:3]
        for idx, e in enumerate(lines):
            item = [f'#EXTINF:-1 tvg-name="{esc(e["name"])}" group-title="{esc(e["group"])}",{e["name"]}', e['url']]
            alll += item
            if idx == 0:
                sel += item
    open(os.path.join(ROOT, 'playlist.m3u'), 'w', encoding='utf-8').write('\n'.join(sel) + '\n')
    open(os.path.join(ROOT, 'playlist_all.m3u'), 'w', encoding='utf-8').write('\n'.join(alll) + '\n')
    n_ch = len(keys)
    n_line = sum(len(final[k][:3]) for k in keys)
    print('written', n_ch, 'channels', n_line, 'lines', flush=True)

    readme_path = os.path.join(ROOT, 'README.md')
    if os.path.exists(readme_path):
        rd = open(readme_path, encoding='utf-8').read()
        stats = (f'最近自动更新：{time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())} ｜ '
                 f'频道 {n_ch} 个 ｜ 线路 {n_line} 条')
        rd = re.sub(r'<!-- STATS -->.*?<!-- /STATS -->', f'<!-- STATS -->{stats}<!-- /STATS -->', rd, flags=re.S)
        open(readme_path, 'w', encoding='utf-8').write(rd)


if __name__ == '__main__':
    main()
