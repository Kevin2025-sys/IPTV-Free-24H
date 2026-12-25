#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""本机每日定时更新 IPTV-24h 播放列表并推送到 GitHub：
1) 内置已抽帧核验的央视/卫视/港澳台/广东稳定源（CURATED）；
2) 拉取 MyTVB、iptv-org、Free-TV 等公开列表；catvod 列表为可选来源，令牌只从本机私有配置读取，不写入仓库；
3) 用 ffprobe + 首帧抽帧实测每条候选（可解码、非 VOD、非 catvod 占位画面），只保留实测可用线路；
4) 生成 playlist.m3u / playlist_all.m3u / STATUS.md / report.json，复制到本地订阅目录并 git 推送。
"""
import os, re, ssl, sys, json, time, subprocess, urllib.request, urllib.parse, collections, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = os.path.dirname(os.path.abspath(__file__))
DELIVER_DIR = os.path.dirname(ROOT)
PROXY_URL = os.environ.get('IPTV_PROXY', 'http://127.0.0.1:7897')
PROXY_HOSTS = ('githubusercontent.com', 'github.com', 'github.io')
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/124.0.0.0 Safari/537.36')
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE

GITV = 'https://shangyan-livod-cdn.cmsrict.com/gitv_live/{c}/{c}.m3u8'
# 广东台（GDTV/荔枝网）官方直播为短效 token，由公网解析中继服务动态刷新，
# 多终端可直接访问（源码见 gdtv_cloud/，部署地址 37rgxrlbwv370sk6f1s.traesite.cn）
GDTV_PROXY = os.environ.get('IPTV_GDTV_PROXY', 'https://37rgxrlbwv370sk6f1s.traesite.cn').rstrip('/')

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
    # 澳门莲花卫视：官方 hls（公网解析中继动态取官网签名地址，1080p）
    ('港澳台频道', '澳门莲花卫视', f'{GDTV_PROXY}/lotus/live.m3u8'),
    # 广东地区（2026-12-22 抽帧确认）
    ('广东频道', '广东卫视', GITV.format(c='G_GUANGDONG-HQ')),
    ('广东频道', '深圳卫视', GITV.format(c='G_SHENZHEN-HQ')),
    ('广东频道', '广州综合', 'https://tencentplaybusiness.gztv.com/live/zonghes.m3u8'),
    ('广东频道', '广州新闻', 'https://tencentplaybusiness.gztv.com/live/xinwen.m3u8'),
    ('广东频道', '广州南国都市', 'https://tencentplaybusiness.gztv.com/live/nanguodushi.m3u8'),
]

# 广东台（GDTV/荔枝网）17 个频道：通过公网解析中继动态刷新官方短效 token（所有终端可访问）
GDTV_CHANNELS = [
    ('广东卫视', 'gdws'), ('广东珠江', 'gdzj'), ('广东新闻', 'xwpd'), ('广东民生', 'gdgg'),
    ('广东体育', 'gdty'), ('大湾区卫视', 'nfws'), ('大湾区卫视（海外版）', 'gdgj'),
    ('广东影视', 'gdys'), ('广东4K超高清', 'gdzy'), ('广东少儿', 'gdse'), ('嘉佳卡通', 'jjkt'),
    ('岭南戏曲', 'lnxq'), ('广东移动', 'ydpd'), ('广东台经典剧', 'lizhi'), ('广东台纪录片', 'jilupian'),
    ('广东台健康', 'health'), ('GRTN生活', 'life'),
]
for name, code in GDTV_CHANNELS:
    CURATED.append(('广东频道', name, f'{GDTV_PROXY}/gdtv/{code}.m3u8'))

# catvod 直播源（可选）：令牌仅从本机私有配置或环境变量读取，严禁写入仓库
def _load_private_config():
    cfg_path = os.path.join(os.path.expanduser('~'), '.iptv-24h', 'config.json')
    try:
        with open(cfg_path, encoding='utf-8') as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}

_PRIVATE_CONFIG = _load_private_config()
CATVOD_URL = (os.environ.get('IPTV_CATVOD_URL') or os.environ.get('CATVOD_URL')
              or str(_PRIVATE_CONFIG.get('catvod_url') or '')).strip()
# catvod 自家占位画面的 dHash（www.catvod.com 猫头 Logo），用于识别不可用频道的占位流
CATVOD_PHASH = 1267058320585654665556810373433048280783877347073581988365823743841602702361

UPSTREAM = [
    'https://raw.githubusercontent.com/qianxuntudou-ops/MyTVB-live-sources/main/output/channels.m3u8',
    'https://iptv-org.github.io/iptv/countries/cn.m3u',
    'https://iptv-org.github.io/iptv/countries/hk.m3u',
    'https://iptv-org.github.io/iptv/countries/mo.m3u',
    'https://iptv-org.github.io/iptv/countries/tw.m3u',
    'https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8',
]
TARGET = re.compile(r'CCTV|央视|CGTN|凤凰|鳳凰|Phoenix|翡翠|Jade|明珠|Pearl|无线新闻|無綫新聞|TVB|RTHK|港台|'
                    r'澳门|澳門|澳视|澳視|澳廣視|TDM|Macau|广东|廣東|珠江|广州|廣州|深圳|大湾区|大灣區|南方卫视|南方衛視', re.I)
BAD_HOST = ('jdshipin', 'freetv.fun', 'ifeng.com', '163189.xyz', '223.110.',
            'hkdtmb', 'chinamobile', 'l68.fun', '101.35.240.114', '221.7.175.154',
            'epg.pw', 'files4.ott.pm')


def canon_name(name):
    """把上游名单里的同频道不同写法归并，避免重复频道。"""
    n = (name or '').strip()
    m = re.search(r'(RTHK\s*TV\s*3[1-5]|RHK\s*3[1-5]|港台電視3[1-5]|港台电视3[1-5])', n, re.I)
    if m:
        d = re.search(r'3[1-5]', m.group(1)).group(0)
        return f'港台电视{d}'
    if re.search(r'鳳凰資訊|凤凰资讯|鳳凰资讯', n):
        return '凤凰卫视资讯台'
    if re.search(r'鳳凰香港|凤凰香港', n):
        return '凤凰卫视香港台'
    if re.search(r'鳳凰中文|凤凰中文', n):
        return '凤凰卫视中文台'
    if re.search(r'^凤凰卫视$|^鳳凰衛視$', n):
        return '凤凰卫视中文台'
    if re.search(r'iNews|互動新聞|互动新闻', n, re.I):
        return '无线新闻台'
    if re.search(r'TVBS[\s\-]*Asia|TVBS亞洲|TVBS亚洲', n, re.I):
        return 'TVBS 亚洲'
    if re.search(r'^珍珠台$', n):
        return '明珠台'
    if re.search(r'8K', n, re.I) and re.search(r'CCTV', n, re.I):
        return 'CCTV-8K 超高清'
    if re.search(r'^CCTV[\s\-_]*16\s*[\(（]?\s*4K', n, re.I):
        return 'CCTV-16 4K'
    if re.search(r'^CCTV[\s\-_]*4K', n, re.I):
        return 'CCTV-4K 超高清'
    m = re.match(r'^CGTN', n, re.I)
    if m:
        rest = re.sub(r'^CGTN[\s\-_]*', '', n).strip()
        rest = re.sub(r'[\(（]?(外語|外语)?紀錄|纪录$', '纪录', rest)
        cmap = {'': '英语', '英语': '英语', '纪录': '记录', '记录': '记录', '西班牙语': '西语', '西语': '西语',
                '阿拉伯语': '阿语', '阿语': '阿语', '法语': '法语', '俄语': '俄语'}
        return 'CGTN' + cmap.get(rest, rest)
    if re.match(r'^CCTV[\s\-_]*第一剧场', n):
        return 'CCTV 第一剧场'
    if re.match(r'^CCTV[\s\-_]*风云剧场', n):
        return 'CCTV 风云剧场'
    if re.match(r'^CCTV[\s\-_]*怀旧剧场', n):
        return 'CCTV 怀旧剧场'
    if n in ('CETV1', 'CETV-1', '中国教育', '中国教育1', '中国教育电视台1'):
        return 'CETV-1 中国教育'
    if n in ('国学', '国学频道'):
        return '国学频道'
    if n in ('西藏卫视',):
        return '西藏卫视（中文）'
    m = re.match(r'^CCTV[\s\-_]*(\d+)(\+)?', n, re.I)
    if m:
        num, plus = m.group(1), m.group(2)
        if plus and num == '5':
            return 'CCTV-5+ 体育赛事'
        cmap = {'1': '综合', '2': '财经', '3': '综艺', '4': '中文国际', '5': '体育', '6': '电影', '7': '国防军事',
                '8': '电视剧', '9': '纪录', '10': '科教', '11': '戏曲', '12': '社会与法', '13': '新闻',
                '14': '少儿', '15': '音乐', '16': '奥林匹克', '17': '农业农村'}
        return f'CCTV-{num} {cmap[num]}' if num in cmap else n
    if re.search(r'大湾区.*海外|大灣區.*海外', n):
        return '大湾区卫视（海外版）'
    gd = [
        (r'^(广东|廣東)(卫视|衛視)', '广东卫视'), (r'珠江', '广东珠江'),
        (r'^(广东|廣東)(体育|體育)', '广东体育'), (r'^(广东|廣東)(新闻|新聞)', '广东新闻'),
        (r'^(广东|廣東)公共', '广东公共'), (r'^(广东|廣東)民生', '广东民生'),
        (r'^(广东|廣東)(影视|影視)', '广东影视'), (r'^(广东|廣東)(少儿|少兒)', '广东少儿'),
        (r'^(广东|廣東)(经视|經視|经济科教)', '广东经济科教'),
        (r'大湾区|大灣區|南方卫视|南方衛視|TVS2', '大湾区卫视'),
        (r'^深圳(卫视|衛視)', '深圳卫视'),
        (r'^广州\s*综合|^廣州綜合', '广州综合'), (r'^广州\s*新闻|^廣州新聞', '广州新闻'),
        (r'^广州影视|^廣州影視', '广州影视'), (r'^广州竞赛|^廣州競賽', '广州竞赛'),
    ]
    for pat, std in gd:
        if re.search(pat, n):
            return std
    return n


# 分组排列顺序：央视 → 港澳台 → 广东 → 卫视（中文）→ 地方/影视 → 英文台 → 其他语种
GROUP_ORDER = ['央视频道', '港澳台频道', '广东频道', '卫视频道', '地方频道', '影视剧场', '英文频道']
EN_GROUPS = {'英文频道', '国际·UK', '国际·USA', '国际·Canada', '国际·Australia', '国际·Ireland',
             '国际·News', '国际·Documentaries (EN)', '国际·Music (EN)'}


def natkey(s):
    return [int(t) if t.isdigit() else (t or '').lower() for t in re.split(r'(\d+)', s or '')]


CATVOD_SKIP_GROUPS = {'一起看', '原创IP', '轮播', '电视剧', '电影', '动漫', '解说', '综艺', '最新',
                      '📢 温馨提示', '体育赛事', '咪视通', '印尼甲', '孟加拉杯', '澳女篮'}


def catvod_group(raw_group, name):
    """把 catvod 直播源的分组映射到本项目分组；返回 None 表示不收录。"""
    g = raw_group or ''
    n = name or ''
    if n.startswith('CCTV ') and n.endswith('剧场'):
        return '影视剧场'
    if n in ('CETV-1 中国教育', '国学频道', '中国气象'):
        return '地方频道'
    if re.match(r'^(CCTV|CGTN)', n) or n.startswith(('中国教育', '中国气象')):
        return '央视频道'
    if re.search(r'凤凰|翡翠|明珠|无线|TVB|港台|澳门|ViuTV', n) or g in ('香港', '台湾'):
        return '港澳台频道'
    if re.search(r'广东|深圳|广州|珠江|大湾区', n) and (re.search(r'卫视|广东|深圳|广州|珠江|大湾区', n)):
        return '广东频道'
    if n.endswith('卫视'):
        return '卫视频道'
    if g in ('央视频道', '央视频', '央视', '央视APP', '央视APP2', '央视TV', '央视网', '央视频WEB'):
        if re.search(r'剧场|影院|电影|轮播|纪录', n):
            return None
        return '卫视频道'
    if g in ('卫视频道', '卫视'):
        return '卫视频道'
    if g in ('地方频道', '中国', '其它频道'):
        if re.search(r'轮播|影视|影厅|电影|CHC|剧场|巡礼|放映|经典|新片|赛事', n):
            return None
        return '地方频道'
    if g == '新闻频道':
        return '港澳台频道' if re.search(r'[\u4e00-\u9fff]', n) and not re.search(r'CCTV|CGTN', n) else '英文频道'
    if g in ('英国',):
        return '英文频道'
    if g in ('纪录频道', '电影频道', '儿童频道', '体育频道'):
        return '港澳台频道' if re.search(r'[\u4e00-\u9fff]', n) else '英文频道'
    if g in ('Singapore',):
        if re.search(r'Channel\s*5|CNA|NewsAsia|Channel\s*NewsAsia', n, re.I):
            return '英文频道'
        return '其他语种·新加坡'
    if g in ('新加坡', '马来西亚', '菲律宾', '印度尼西亚', '印度', '泰国', '韩国', '日本', '越南'):
        cmap = {'新加坡': '新加坡', '马来西亚': '马来西亚', '菲律宾': '菲律宾', '印度尼西亚': '印尼',
                '印度': '印度', '泰国': '泰国', '韩国': '韩国', '日本': '日本', '越南': '越南'}
        return f'其他语种·{cmap[g]}'
    return None


def parse_catvod(text):
    """从 catvod 大列表里筛选直播电视频道（排除点播/轮播/占位与备份线路），每个频道最多保留 2 条候选。"""
    out = []
    seen_key = collections.Counter()
    seen_url = set()
    for e in parse_m3u(text, 'catvod'):
        g = e.get('group', '')
        raw = e.get('name', '')
        if g in CATVOD_SKIP_GROUPS or not e.get('url'):
            continue
        if re.search(r'back\s*up|備\s*[:：]|备用|测试|轮播|影厅|点播', raw, re.I):
            continue
        name = canon_name(raw)
        tg = catvod_group(g, name)
        if not tg:
            continue
        k = (tg, name)
        if seen_key[k] >= 2 or e['url'] in seen_url:
            continue
        seen_key[k] += 1
        seen_url.add(e['url'])
        out.append({'group': tg, 'name': name, 'url': e['url'], 'src': 'catvod', 'raw_group': g})
    return out


def dhash_img(im):
    im = im.convert('L').resize((17, 16))
    px = list(im.getdata())
    bits = 0
    for r in range(16):
        for c in range(16):
            bits = (bits << 1) | (1 if px[r * 17 + c] > px[r * 17 + c + 1] else 0)
    return bits


def catvod_is_placeholder(url):
    """抽取 catvod 流首帧，判断是否为 catvod 自家 Logo 占位画面（不可用）。"""
    fd, tp = tempfile.mkstemp(suffix='.jpg')
    os.close(fd)
    try:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-user_agent', UA,
                        '-headers', 'Referer: https://live.catvod.com/\r\n', '-rw_timeout', '10000000',
                        '-i', url, '-frames:v', '1', '-vf', 'scale=160:90', '-q:v', '6', tp],
                       capture_output=True, timeout=18)
        if not os.path.exists(tp) or os.path.getsize(tp) < 500:
            return True
        from PIL import Image
        dist = bin(dhash_img(Image.open(tp)) ^ CATVOD_PHASH).count('1')
        return dist <= 30
    except Exception:
        return True
    finally:
        try:
            os.remove(tp)
        except Exception:
            pass

# 24 小时必需频道检查清单：每次运行都会确认下列频道是否有可播放线路；
# 缺失时会自动从上游公开列表补充搜索候选并实测，仍不可用的在 STATUS.md 中标记。
REQUIRED = (
    [('央视频道', f'CCTV-{i} {s}') for i, s in [
        (1, '综合'), (2, '财经'), (3, '综艺'), (4, '中文国际'), (5, '体育'), (6, '电影'), (7, '国防军事'),
        (8, '电视剧'), (9, '纪录'), (10, '科教'), (11, '戏曲'), (12, '社会与法'), (13, '新闻'), (14, '少儿'),
        (15, '音乐'), (16, '奥林匹克'), (17, '农业农村')]] + [('央视频道', 'CCTV-5+ 体育赛事')]
    + [('港澳台频道', n) for n in ['凤凰卫视中文台', '凤凰卫视资讯台', '凤凰卫视香港台', '翡翠台', '明珠台',
                                 '无线新闻台', 'TVB Plus', 'TVB星河', '港台电视31', '港台电视32', '澳门澳视澳门']]
    + [('广东频道', n) for n in ['广东卫视', '深圳卫视', '广东珠江', '广东体育', '广东新闻', '广东公共', '广东影视',
                                '广东少儿', '广东经济科教', '大湾区卫视', '广州综合', '广州新闻']]
)
# 广东公共频道已更名为广东民生频道，必需清单用旧名时允许用广东民生线路匹配
REQUIRED_ALIAS = {('广东频道', '广东公共'): ('广东频道', '广东民生')}


def _opener(proxy):
    if proxy:
        h = urllib.request.ProxyHandler({'http': proxy, 'https': proxy})
    else:
        h = urllib.request.ProxyHandler({})
    return urllib.request.build_opener(h, urllib.request.HTTPSHandler(context=CTX))


def http_get(url, timeout=10, maxb=300000):
    host = urllib.parse.urlparse(url).netloc
    tries = ([PROXY_URL, None] if any(x in host for x in PROXY_HOSTS) else [None, PROXY_URL])
    last = None
    for p in tries:
        try:
            r = _opener(p).open(urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': '*/*'}), timeout=timeout)
            return r.status, r.geturl(), r.read(maxb)
        except Exception as e:
            last = e
    raise last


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


def probe(url, catvod=False):
    """返回 (ok, width, height, codec, reason)"""
    if not url.startswith(('http://', 'https://')):
        return (False, 0, 0, '', 'scheme')
    host = (urllib.parse.urlparse(url).hostname or '').lower()
    if host in ('127.0.0.1', 'localhost', '0.0.0.0', '::1') or host.startswith('192.168.') or host.startswith('10.'):
        return (False, 0, 0, '', 'local-host')
    if any(b in url for b in BAD_HOST):
        return (False, 0, 0, '', 'blocked-host')
    try:
        # GDTV 公网解析中继首次可能冷启动并换取最新 token，放宽 HTTP 等待时间
        http_timeout = 90 if url.startswith(GDTV_PROXY + '/') else 10
        st, final, body = http_get(url, timeout=http_timeout, maxb=120000)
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
        ff_timeout = 30 if url.startswith(GDTV_PROXY + '/') else 22
        r = subprocess.run(['ffprobe', '-v', 'error', '-extension_picky', '0', '-user_agent', UA,
                            '-rw_timeout', '12000000', '-select_streams', 'v:0',
                            '-show_entries', 'stream=codec_name,width,height', '-of', 'json', url],
                           capture_output=True, timeout=ff_timeout)
        d = json.loads(r.stdout.decode('utf-8', 'ignore') or '{}')
        if d.get('streams') and d['streams'][0].get('width'):
            s = d['streams'][0]
            if (catvod or 'catvod.com' in url) and catvod_is_placeholder(url):
                return (False, 0, 0, '', 'catvod-placeholder')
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
    # catvod 直播源（可选）：未配置私有令牌时跳过，不影响其他公开源更新
    if CATVOD_URL:
        try:
            st, final_u, body = http_get(CATVOD_URL, timeout=30, maxb=6_000_000)
            ce = parse_catvod(body.decode('utf-8', 'ignore'))
            cands += ce
            print('fetched catvod candidates', len(ce), flush=True)
        except Exception as ex:
            print('fetch fail catvod', type(ex).__name__, flush=True)
    else:
        print('catvod skipped: private config not set', flush=True)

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
        is_cv = 'catvod.com' in u
        r = probe(u, catvod=is_cv)
        # catvod 与 restream 中转容易受瞬时限流/超时影响，失败后短暂等待重试一次
        if not r[0] and (is_cv or '31.43.191.125' in u or 'restream' in u):
            time.sleep(0.6 if is_cv else 1.2)
            r = probe(u, catvod=is_cv)
        return u, r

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
        if c.get('src') == 'catvod':
            g = c.get('group') or g
        elif c.get('src') == 'upstream':
            nm = c['name']
            if nm.startswith(('CCTV', 'CGTN')):
                g = '央视频道'
            elif re.search(r'广东|广州|深圳|珠江|大湾区', nm):
                g = '广东频道'
            elif nm.endswith('卫视'):
                g = '卫视频道'
            else:
                g = '港澳台频道'
        verified[(g, c['name'])].append({'group': g, 'name': c['name'], 'url': u, 'width': r[1], 'height': r[2],
                                         'codec': r[3], 'ms': 0})
    print('verified channels', len(verified), flush=True)

    # 只输出本轮实测通过验证的线路；无法验证/已失效的源不再沿用，避免黑屏或超时。
    final = {}
    for k, lst in verified.items():
        final[k] = sorted(lst, key=lambda x: (-(x['width'] * x['height']), x['name']))[:3]

    def cctv_rank(n):
        if n.startswith('CCTV-4K'):
            return (95, 0, natkey(n))
        if n.startswith('CCTV-8K'):
            return (96, 0, natkey(n))
        if n.startswith('CCTV+'):
            return (97, 0, natkey(n))
        m = re.match(r'^CCTV-(\d+)(\+)?', n)
        if m:
            num = int(m.group(1))
            var = 1 if m.group(2) else 0
            if ' 4K' in n or n.endswith('4K'):
                var = 2
            return (num, var, natkey(n))
        if n.startswith('CGTN'):
            return (200, 0, natkey(n))
        return (300, 0, natkey(n))

    def gkey(k):
        g, n = k[0], k[1]
        if g in GROUP_ORDER:
            return (0, GROUP_ORDER.index(g), cctv_rank(n) if g == '央视频道' else natkey(n))
        if g in EN_GROUPS or (g.startswith('英文')):
            return (1, 0 if g == '英文频道' else 1, g, natkey(n))
        if g.startswith('其他语种'):
            return (2, 1, g, natkey(n))
        if g.startswith('国际·'):
            return (2, 0, g, natkey(n))
        return (3, 0, g, natkey(n))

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

    # ---- 24 小时必需频道检查清单与运行状态（供其他 TRAE 终端读取） ----
    run_url = ''
    if os.environ.get('GITHUB_RUN_ID'):
        run_url = (f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/"
                   f"{os.environ.get('GITHUB_REPOSITORY', '')}/actions/runs/{os.environ['GITHUB_RUN_ID']}")
    req_rows, missing = [], []
    for g, n in REQUIRED:
        lst = final.get((g, n))
        if not lst:
            alias = REQUIRED_ALIAS.get((g, n))
            if alias:
                lst = final.get(alias)
        if not lst:  # 允许上游把同一频道归到别的分组（如广东卫视→卫视频道）
            alt = [v for k, v in final.items() if k[1] == n]
            lst = alt[0] if alt else None
        if lst:
            best = lst[0]
            req_rows.append({'group': g, 'name': n, 'ok': True, 'lines': len(lst), 'url': best['url'],
                             'host': urllib.parse.urlparse(best['url']).netloc,
                             'resolution': (f"{best['width']}x{best['height']}" if best['width'] else '沿用上次可用线路')})
        else:
            req_rows.append({'group': g, 'name': n, 'ok': False, 'lines': 0, 'url': '', 'host': '', 'resolution': ''})
            missing.append(n)
    ok_n = sum(1 for r in req_rows if r['ok'])
    ts_utc = time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())
    ts_cn = time.strftime('%Y-%m-%d %H:%M 北京时间', time.gmtime(time.time() + 8 * 3600))
    md = ['# IPTV-24h 运行状态', '',
          f'- 最近检测：{ts_utc}（{ts_cn}）',
          f'- 本次结果：频道 **{n_ch}** 个 ｜ 线路 **{n_line}** 条',
          f'- 必需清单：**{len(REQUIRED)}** 项，正常 **{ok_n}** 项，缺失 **{len(missing)}** 项',
          '- 运行方式：本机每日自动更新脚本 local_update.py（Windows 计划任务 IPTV-24h-LocalUpdate），更新后自动推送到 GitHub',
          '', '> 本文件由 local_update.py 自动生成。缺失频道会在下一次运行时继续从上游公开列表补充搜索并实测。',
          '', '## 必需频道检查清单', '',
          '| 分组 | 频道 | 状态 | 线路数 | 分辨率 | 主线路 |', '|---|---|---|---|---|---|']
    for r in req_rows:
        md.append(f"| {r['group']} | {r['name']} | {'✅ 正常' if r['ok'] else '❌ 缺失'} | {r['lines']} | "
                  f"{r['resolution'] or '—'} | {r['url'] or '未找到可用源，等待下次自动补充'} |")
    md += ['', '## 缺失频道', '']
    md += ([f'- {n}' for n in missing] if missing else ['- 无，必需频道全部有可播放线路。'])
    md += ['', '## 播放列表与状态文件', '',
           '- `playlist.m3u`：精选（每频道一条最优线路）',
           '- `playlist_all.m3u`：含备用线路',
           '- `report.json`：本页面对应的机器可读状态（供其他 TRAE 终端/脚本读取）', '']
    open(os.path.join(ROOT, 'STATUS.md'), 'w', encoding='utf-8').write('\n'.join(md))
    json.dump({'updated_at': ts_utc, 'updated_at_cn': ts_cn, 'run_mode': 'local-daily-schedule',
               'channels': n_ch, 'lines': n_line,
               'required_total': len(REQUIRED), 'required_ok': ok_n, 'missing': missing, 'required': req_rows},
              open(os.path.join(ROOT, 'report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('required ok', ok_n, '/', len(REQUIRED), 'missing:', missing, flush=True)

    # 同步一份到本地订阅目录（工作区根目录），并在有更新时提交推送到 GitHub
    try:
        for src, dst in [('playlist.m3u', 'IPTV可用播放列表_精选.m3u'), ('playlist_all.m3u', 'IPTV可用播放列表_全部线路.m3u')]:
            shutil.copy2(os.path.join(ROOT, src), os.path.join(DELIVER_DIR, dst))
        for src in ('STATUS.md', 'report.json'):
            shutil.copy2(os.path.join(ROOT, src), os.path.join(DELIVER_DIR, src))
        print('copied playlists to', DELIVER_DIR, flush=True)
    except Exception as ex:
        print('copy to deliver dir fail', ex, flush=True)
    git_commit_push(ts_cn)


def git_commit_push(ts_cn):
    env = os.environ.copy()
    env['GCM_INTERACTIVE'] = 'never'

    def run(args, timeout=180):
        try:
            return subprocess.run(['git'] + args, cwd=ROOT, capture_output=True, text=True,
                                  encoding='utf-8', errors='ignore', env=env, timeout=timeout)
        except Exception as e:
            class R: pass
            r = R(); r.returncode = -1; r.stdout = ''; r.stderr = str(e); return r

    run(['config', 'user.name', 'Kevin2025-sys'])
    run(['config', 'user.email', '199543508+Kevin2025-sys@users.noreply.github.com'])
    run(['add', 'playlist.m3u', 'playlist_all.m3u', 'README.md', 'STATUS.md', 'report.json'])
    if run(['diff', '--cached', '--quiet']).returncode == 0:
        print('git: 没有需要提交的更新', flush=True)
        return
    c = run(['commit', '-m', f'chore: 本机每日更新播放列表 {ts_cn}'])
    if c.returncode != 0:
        print('git commit fail:', c.stderr[-300:], flush=True)
        return
    tries = (['-c', f'http.proxy={PROXY_URL}', 'push', 'origin', 'main'],
             ['push', 'origin', 'main']) if PROXY_URL else (['push', 'origin', 'main'],)
    for args in tries:
        r = run(args, timeout=240)
        if r.returncode == 0:
            print('git: 已推送到 GitHub', flush=True)
            return
        print('git push retry:', r.stderr[-300:], flush=True)
    print('git: 推送失败，请检查网络代理或 GitHub 凭据（GCM）', flush=True)


if __name__ == '__main__':
    main()
