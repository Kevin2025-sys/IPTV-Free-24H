#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IPTV 播放列表每日更新脚本（本地实测 -> 合并 -> 推送 GitHub）

1) 拉取仓库既有 playlist.m3u / playlist_all.m3u 与自定义 interface.m3u 订阅源
2) 逐条实测（HLS 清单 + 首分片下载 + ffprobe 视频流解码），剔除 VOD、占位、失效源
3) 合并去重、按固定分组顺序与 CCTV 自然序号排序，内网线路标注【内网】
4) 输出 playlist.m3u（精选）、playlist_all.m3u（全部线路）、STATUS.md、report.json
5) 自动 git commit + push 到当前仓库的 origin main

运行：python local_update.py
网络代理：优先 IPTV_PROXY 环境变量；未设置时自动读取系统代理配置；不硬编码任何主机地址或凭据。
"""

import collections
import concurrent.futures
import datetime
import glob
import hashlib
import json
import os
import re
import shutil
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

REPO_RAW = "https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main"
SEEDS = ROOT / "seeds" / "extra.m3u"
# 内网订阅源（192.168.3.60）已按要求取消：清单只保留公网可直接播放的线路
SOURCES = [
    ("local", str(ROOT / "playlist.m3u")),
    ("local_all", str(ROOT / "playlist_all.m3u")),
    ("seeds", str(SEEDS)),
]
# 基线来源（参与频道名归并与失败重试）；其余为每轮候选
BASELINE_TAGS = ("local", "local_all", "seeds")
# 每轮追加的公开上游候选源：只补充候选，全部照常实测，失败不影响本轮
# 第三项为该源每轮最多取多少条（0 表示不限制），用于控制实测耗时
UPSTREAM = [
    ("up_cn", "https://iptv-org.github.io/iptv/countries/cn.m3u", 0),
    ("up_hk", "https://iptv-org.github.io/iptv/countries/hk.m3u", 0),
    ("up_mo", "https://iptv-org.github.io/iptv/countries/mo.m3u", 0),
    ("up_tw", "https://iptv-org.github.io/iptv/countries/tw.m3u", 0),
    ("up_mytvb", "https://raw.githubusercontent.com/qianxuntudou-ops/MyTVB-live-sources/main/output/channels.m3u8", 0),
    ("up_freetv", "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8", 0),
    ("up_vbskycn", "https://raw.githubusercontent.com/vbskycn/iptv/master/tv/iptv4.m3u", 0),
    ("up_suxuang", "https://raw.githubusercontent.com/suxuang/myIPTV/main/ipv4.m3u", 400),
]
# 上游用英文频道名时映射到本列表的中文频道名，保证同一频道不会重复出现
UPSTREAM_ALIAS = {
    "PHOENIXCHINESECHANNEL": "凤凰卫视中文台",
    "PHOENIXINFONEWSCHANNEL": "凤凰卫视资讯台",
    "JADE": "翡翠台",
    "TVBJADE": "翡翠台",
    "PEARL": "明珠台",
    "TVBPEARL": "明珠台",
    "TVBPLUS": "TVB Plus",
    "TVBNEWS": "无线新闻台",
}
# Free-TV 为全球大列表（2000+ 条），只保留中文相关频道，避免无关候选拖慢实测
UPSTREAM_TARGET = re.compile(
    r"CCTV|CGTN|央视|凤凰|鳳凰|Phoenix|翡翠|Jade|明珠|Pearl|无线|無綫|TVB|RTHK|港台|"
    r"澳门|澳門|澳视|澳視|TDM|Macau|广东|廣東|珠江|广州|廣州|深圳|大湾区|大灣區|"
    r"卫视|衛視|中国|中國|China|华语|華語", re.I)
BRANCH = "main"
# 实测并发数与总时长上限（分钟级卡死源不能让每日任务无限等待）
PROBE_WORKERS = 40
PROBE_BUDGET_SEC = 1500
# 与本机另一台电脑同时更新导致分叉时置位：本轮只更新本地文件，不向远端推送
PUSH_BLOCKED = False

# 只保留本轮实测通过线路；拒绝回环/本机地址；内网订阅源地址按配置保留并标注
BAD_HOSTS = {"epg.pw", "jdshipin", "freetv.fun", "163189.xyz", "files4.ott.pm"}
# 163189.xyz 多数路径是占位画面，但 rthk31/32 经抽帧核验为真实港台频道，单独放行
BAD_URL_ALLOW = ("cdn5.163189.xyz/live/rthk31/", "cdn5.163189.xyz/live/rthk32/")
BAD_URL_PARTS = ("backup.m3u8", "announcement.mp4", "/assets/")
VIDEO_CODECS = {"h264", "hevc", "mpeg2video", "mpeg4", "vp8", "vp9", "av1", "h263", "wmv1", "wmv2", "wmv3"}

GROUP_ORDER = [
    "央视频道", "港澳台频道", "广东频道", "卫视频道", "地方频道", "影视剧场",
    "英文台", "其他语种", "体育频道", "新闻资讯", "少儿动画", "纪实景观",
    "体育回看", "其他频道",
]

# 41 项必需频道检查清单（沿用既有维护规范，不得删减）
REQUIRED = [
    ("央视频道", "CCTV-1 综合"), ("央视频道", "CCTV-2 财经"), ("央视频道", "CCTV-3 综艺"),
    ("央视频道", "CCTV-4 中文国际"), ("央视频道", "CCTV-5 体育"), ("央视频道", "CCTV-6 电影"),
    ("央视频道", "CCTV-7 国防军事"), ("央视频道", "CCTV-8 电视剧"), ("央视频道", "CCTV-9 纪录"),
    ("央视频道", "CCTV-10 科教"), ("央视频道", "CCTV-11 戏曲"), ("央视频道", "CCTV-12 社会与法"),
    ("央视频道", "CCTV-13 新闻"), ("央视频道", "CCTV-14 少儿"), ("央视频道", "CCTV-15 音乐"),
    ("央视频道", "CCTV-16 奥林匹克"), ("央视频道", "CCTV-17 农业农村"), ("央视频道", "CCTV-5+ 体育赛事"),
    ("港澳台频道", "凤凰卫视中文台"), ("港澳台频道", "凤凰卫视资讯台"), ("港澳台频道", "凤凰卫视香港台"),
    ("港澳台频道", "翡翠台"), ("港澳台频道", "明珠台"), ("港澳台频道", "无线新闻台"),
    ("港澳台频道", "TVB Plus"), ("港澳台频道", "TVB星河"), ("港澳台频道", "港台电视31"),
    ("港澳台频道", "港台电视32"), ("港澳台频道", "澳门澳视澳门"),
    ("广东频道", "广东卫视"), ("广东频道", "深圳卫视"), ("广东频道", "广东珠江"),
    ("广东频道", "广东体育"), ("广东频道", "广东新闻"), ("广东频道", "广东公共"),
    ("广东频道", "广东影视"), ("广东频道", "广东少儿"), ("广东频道", "广东经济科教"),
    ("广东频道", "大湾区卫视"), ("广东频道", "广州综合"), ("广东频道", "广州新闻"),
]
REQUIRED_ALIAS = {
    "广东公共": ["广东民生"],
    "澳门澳视澳门": ["澳视澳门"],
    "凤凰卫视香港台": ["凤凰香港"],
    "CCTV-16 奥林匹克": ["CCTV16", "CCTV-16"],
    "CCTV-5+ 体育赛事": ["CCTV5+", "CCTV-5+"],
}

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

PROVINCES = (
    "北京", "上海", "天津", "重庆", "河北", "山西", "辽宁", "吉林", "黑龙江",
    "江苏", "浙江", "安徽", "福建", "江西", "山东", "河南", "湖北", "湖南",
    "广东", "海南", "四川", "贵州", "云南", "陕西", "甘肃", "青海", "内蒙古",
    "广西", "西藏", "宁夏", "新疆", "香港", "澳门", "台湾",
)


def detect_proxy():
    """从环境变量或系统代理设置读取代理，不硬编码任何地址。"""
    p = os.environ.get("IPTV_PROXY") or os.environ.get("GIT_PROXY") or ""
    if p:
        return p
    try:
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Internet Settings",
        )
        server, _ = winreg.QueryValueEx(key, "ProxyServer")
        winreg.CloseKey(key)
        if server:
            server = server.split(";")[0].strip()
            if not server.startswith(("http://", "https://")):
                server = "http://" + server
            return server
    except Exception:
        pass
    return ""


GIT_PROXY = detect_proxy()


def log(msg):
    line = "[%s] %s" % (datetime.datetime.now().strftime("%H:%M:%S"), msg)
    print(line, flush=True)
    try:
        with open(LOG_DIR / "update.log", "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def is_lan(url):
    """内网/回环地址一律不收录：清单需在任意终端直接播放。"""
    host = urllib.parse.urlparse(url).hostname or ""
    return host.startswith(("192.168.", "10.", "127.", "169.254.")) or host == "localhost"


def is_bad_url(url):
    low = url.lower()
    if any(p in low for p in BAD_URL_ALLOW):
        return any(p in low for p in BAD_URL_PARTS)
    host = (urllib.parse.urlparse(url).hostname or "").lower()
    if host in BAD_HOSTS:
        return True
    return any(p in low for p in BAD_URL_PARTS)


def http_get(url, timeout=9, max_bytes=262144, prefer_proxy=False, allow_proxy=True):
    """返回 (status, headers, data, final_url)。内网直连；公网直连失败可回退代理。"""
    lan = is_lan(url)
    if lan or not allow_proxy:
        modes = [None]
    elif prefer_proxy and GIT_PROXY:
        modes = [GIT_PROXY, None]
    else:
        modes = [None, GIT_PROXY] if GIT_PROXY else [None]

    last_err = None
    last_status = None
    for proxy in modes:
        handlers = [urllib.request.ProxyHandler(
            {"http": proxy, "https": proxy}) if proxy else urllib.request.ProxyHandler({}),
            urllib.request.HTTPSHandler(context=SSL_CTX)]
        opener = urllib.request.build_opener(*handlers)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
            with opener.open(req, timeout=timeout) as resp:
                # 分块读取并设总时长预算：避免个别源以极慢速度持续吐数据导致线程长期阻塞
                chunks = []
                got = 0
                t_end = time.time() + timeout
                while got < max_bytes:
                    part = resp.read(min(65536, max_bytes - got))
                    if not part:
                        break
                    chunks.append(part)
                    got += len(part)
                    if time.time() > t_end:
                        break
                data = b"".join(chunks)
                status, headers, final_url = resp.status, dict(resp.headers), resp.geturl()
                if status == 200 or not modes[1:] or proxy == modes[-1]:
                    return status, headers, data, final_url
                last_status, last_err = status, None
        except Exception as e:
            last_err = e
    if last_status is not None:
        return last_status, {}, b"", url
    raise last_err if last_err else RuntimeError("empty response")


def find_ffprobe():
    """查找可用 ffprobe：环境变量 -> PATH -> 常见软件安装目录（不硬编码用户目录）。"""
    env = os.environ.get("IPTV_FFPROBE")
    if env and Path(env).is_file():
        return env
    which = shutil.which("ffprobe")
    if which:
        return which
    patterns = [
        os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "*", "resources", "app", "bin", "ffprobe.exe"),
        os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "*", "*", "app", "bin", "ffprobe.exe"),
        os.path.join(os.environ.get("APPDATA", ""), "*", "ModularData", "ai-agent", "vm", "tools", "app", "ffmpeg", "ffprobe.exe"),
        os.path.join(os.path.expanduser("~"), ".marscode", "*", "modules", "ai-agent", "ffprobe.exe"),
        "/usr/bin/ffprobe", "/usr/local/bin/ffprobe",
    ]
    for pat in patterns:
        for p in glob.glob(pat):
            if os.path.isfile(p):
                return p
    return None


FFPROBE = find_ffprobe()


def ffprobe_video(data):
    """用本地 ffprobe 检查下载到的分片是否含可解码视频流，返回 (codec, w, h) 或 None。"""
    if not FFPROBE or len(data) < 256:
        return None
    suffix = ".mp4" if data[:4] == b"\x00\x00\x00 " or data[4:8] == b"ftyp" else ".ts"
    fd, tmp = tempfile.mkstemp(prefix="iptv_probe_", suffix=suffix)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        try:
            out = subprocess.run(
                [FFPROBE, "-v", "error", "-show_entries", "stream=codec_name,width,height",
                 "-of", "csv=p=0", tmp],
                capture_output=True, text=True, timeout=8,
            ).stdout
        except Exception:
            return None
        for line in out.splitlines():
            parts = [x.strip() for x in line.split(",")]
            if len(parts) >= 3 and parts[0] in VIDEO_CODECS:
                try:
                    w, h = int(float(parts[1])), int(float(parts[2]))
                    if w >= 160 and h >= 90:
                        return (parts[0], w, h)
                except ValueError:
                    continue
        return None
    finally:
        try:
            os.unlink(tmp)
        except OSError:
            pass


def probe_url(url, depth=0):
    """实测单条线路，返回诊断字典。"""
    t0 = time.time()
    res = {"ok": False, "reason": "", "codec": "", "width": 0, "height": 0,
           "elapsed": 0.0, "seg_hash": "", "final_url": ""}
    if is_bad_url(url):
        res["reason"] = "bad_host_or_asset"
        return res
    if is_lan(url):
        res["reason"] = "lan_excluded"
        return res
    try:
        status, headers, data, final_url = http_get(
            url, timeout=9, max_bytes=262144,
            prefer_proxy=("githubusercontent.com" in url),
        )
        res["final_url"] = final_url
        if status != 200 or not data:
            res["reason"] = "http_%s" % status
            return res
        if is_bad_url(final_url) or is_lan(final_url):
            res["reason"] = "redirect_to_bad"
            return res

        head = data[:2048].lstrip()
        if head.startswith(b"#EXTM3U") or "mpegurl" in headers.get("Content-Type", "").lower():
            text = data.decode("utf-8", "replace")
            up = text.upper()
            if "#EXT-X-ENDLIST" in up or "PLAYLIST-TYPE:VOD" in up:
                res["reason"] = "VOD"
                return res
            lines = [l.strip() for l in text.splitlines() if l.strip()]
            uris = [l for l in lines if not l.startswith("#")]
            if "#EXT-X-STREAM-INF" in up:
                if depth >= 2 or not uris:
                    res["reason"] = "master_no_variant"
                    return res
                return probe_url(urllib.parse.urljoin(final_url, uris[0]), depth + 1)
            if not uris:
                res["reason"] = "empty_playlist"
                return res
            init_data = b""
            m = re.search(r'#EXT-X-MAP:URI="([^"]+)"', text, re.I)
            if m:
                try:
                    is_, _, idata, _ = http_get(
                        urllib.parse.urljoin(final_url, m.group(1)), timeout=9,
                        max_bytes=131072, prefer_proxy=("githubusercontent.com" in final_url))
                    if is_ == 200:
                        init_data = idata
                except Exception:
                    pass
            for seg in uris[:2]:
                seg_url = urllib.parse.urljoin(final_url, seg)
                try:
                    ss, _, sdata, _ = http_get(seg_url, timeout=9, max_bytes=262144,
                                               prefer_proxy=("githubusercontent.com" in final_url))
                    if ss != 200 or len(sdata) < 256:
                        continue
                    info = ffprobe_video(init_data + sdata if init_data else sdata)
                    if info:
                        res.update(ok=True, codec=info[0], width=info[1], height=info[2],
                                   seg_hash=hashlib.sha1(sdata[:32768]).hexdigest()[:16],
                                   reason="ok")
                        return res
                except Exception:
                    continue
            res["reason"] = "segment_decode_failed"
            return res

        info = ffprobe_video(data)
        if info:
            res.update(ok=True, codec=info[0], width=info[1], height=info[2],
                       seg_hash=hashlib.sha1(data[:32768]).hexdigest()[:16], reason="ok")
        else:
            res["reason"] = "not_decodable_video"
        return res
    except Exception as e:
        res["reason"] = "%s:%s" % (type(e).__name__, str(e)[:60])
        return res
    finally:
        res["elapsed"] = round(time.time() - t0, 2)


ATTR_RE = re.compile(r'([\w-]+)="([^"]*)"')


def parse_m3u(text, source_tag):
    items = []
    info = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            attrs = dict(ATTR_RE.findall(line))
            comma = line.rfind(",")
            display = line[comma + 1:].strip() if comma >= 0 else attrs.get("tvg-name", "")
            info = {
                "name": display or attrs.get("tvg-name", ""),
                "tvg_name": attrs.get("tvg-name", display),
                "tvg_id": attrs.get("tvg-id", ""),
                "tvg_logo": attrs.get("tvg-logo", ""),
                "group": attrs.get("group-title", "其他频道"),
                "source": source_tag,
            }
        elif not line.startswith("#"):
            if info.get("name"):
                items.append(dict(info, url=line))
            info = {}
    return items


def canon_name(s):
    s = re.sub(r"【(内网|LAN|公网)】", "", s or "")
    m = (re.search(r"(?:RTHK|RHK)\s*(?:TV\s*)?3[1-5]", s, re.I)
         or re.search(r"港台(?:电视|電視)\s*3[1-5]", s))
    if m:
        return "港台电视" + re.search(r"3[1-5]", m.group(0)).group(0)
    s = re.sub(r"[\s\u3000·\-_—]+", "", s)
    return s.upper()


def map_group(group, name):
    g = group or ""
    n = name or ""
    if "英文" in g or "英语" in g or "ENGLISH" in n.upper() or re.search(
            r"国际·(USA|UK|Canada|Australia|News|Documentaries \(EN\)|Music \(EN\))", g, re.I):
        return "英文台"
    if "国际·" in g or (g.startswith("国际") and "英文" not in g and "英语" not in g):
        return "其他语种"
    if "央视" in g or "CCTV" in n.upper() or "CGTN" in n.upper():
        return "央视频道"
    if any(k in g for k in ("港澳台", "香港", "澳门", "台湾")) or any(
            k in n for k in ("凤凰卫视", "翡翠台", "明珠台", "TVB", "港台电视", "澳视", "澳门")):
        return "港澳台频道"
    if g == "广东" or any(n.startswith(k) for k in ("广东", "广州", "深圳", "大湾区", "南方")):
        return "广东频道"
    if "卫视" in g:
        return "卫视频道"
    if re.search(r"体育[-·](今天|昨天|明天)", g):
        return "体育回看"
    if "体育" in g:
        return "体育频道"
    if any(k in g for k in ("影视", "电影", "电视剧", "剧场")):
        return "影视剧场"
    if any(k in g for k in ("少儿", "动漫", "动画")):
        return "少儿动画"
    if any(k in g for k in ("纪实", "景观", "纪录", "iPanda")):
        return "纪实景观"
    if any(k in g for k in ("新闻", "财经", "资讯")):
        return "新闻资讯"
    if any(p in g for p in PROVINCES) or g == "地方频道":
        return "地方频道"
    return "其他频道"


def cctv_rank(name):
    """CCTV-1..17 自然顺序在前，4K/8K/CCTV+/剧场类排在 17 之后。"""
    m = re.search(r"CCTV[-\s]?(\d+)", name, re.I)
    if m:
        special = 1 if (re.search(r"4K|8K|超高清|怀旧|剧场|风云", name, re.I)
                        or re.search(r"CCTV\s*\+", name, re.I)) else 0
        return (0, special, int(m.group(1)), name)
    return (1, 1, 999, name)


def natkey(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s or "")]


def group_key(g):
    return (GROUP_ORDER.index(g) if g in GROUP_ORDER else len(GROUP_ORDER), g)


def quality_rank(item):
    """体验优先的打分（越小越好）：可播放 > 速度 > 清晰度；响应超过 8 秒的线路大幅降权。"""
    p = item["probe"]
    h = p.get("height", 0) or 0
    e = p.get("elapsed", 99) or 99
    speed = 0 if e <= 2 else 1 if e <= 4 else 2 if e <= 8 else 3
    res = 0 if h >= 1080 else 1 if h >= 720 else 2 if h >= 480 else 3
    return res + speed + (5 if speed >= 3 else 0)


def line_rank(item):
    """同一频道多条线路的优先级：公网 > 体验分（速度/清晰度）> 实测耗时 > 地址。"""
    return (
        1 if is_lan(item["url"]) else 0,
        quality_rank(item),
        item["probe"].get("elapsed", 99),
        item["url"],
    )


def extinf_line(item, mark_lan=True):
    attrs = []
    if item.get("tvg_id"):
        attrs.append('tvg-id="%s"' % item["tvg_id"])
    if item.get("tvg_name"):
        attrs.append('tvg-name="%s"' % item["tvg_name"])
    logo = item.get("tvg_logo") or ""
    if logo and not is_lan(logo):
        attrs.append('tvg-logo="%s"' % logo)
    attrs.append('group-title="%s"' % item["group"])
    lan = is_lan(item["url"])
    if lan:
        attrs.append('x-origin="LAN"')
        if mark_lan:
            attrs.append('x-note="仅局域网可播"')
    name = item["name"]
    if lan and mark_lan and "【内网】" not in name:
        name = "【内网】" + name
    return "#EXTINF:-1 " + " ".join(attrs) + "," + name


def write_m3u(path, items, mark_lan=True):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("#EXTM3U\n")
        for it in items:
            f.write(extinf_line(it, mark_lan=mark_lan) + "\n")
            f.write(it["url"] + "\n")


def git_env():
    env = os.environ.copy()
    env["GCM_INTERACTIVE"] = "never"
    env["GIT_TERMINAL_PROMPT"] = "0"
    for k in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
        env.pop(k, None)
    return env


def git_run(args):
    return subprocess.run(args, cwd=str(ROOT), env=git_env(), capture_output=True,
                          text=True, timeout=240)


def git_sync():
    """更新前先同步远端（仅允许快进），避免多台电脑并行更新导致播放列表版本混乱。"""
    if not (ROOT / ".git").exists():
        return True
    fetched = False
    for proxy in ([GIT_PROXY, ""] if GIT_PROXY else [""]):
        cmd = ["git"] + (["-c", "http.proxy=" + proxy] if proxy else [])
        cmd += ["fetch", "origin", BRANCH]
        r = git_run(cmd)
        if r.returncode == 0:
            fetched = True
            break
    if not fetched:
        log("git fetch 失败：本轮继续更新，但推送前会再次校验，绝不覆盖远端更新")
        return True
    rr = git_run(["git", "rev-list", "--left-right", "--count", "HEAD...origin/%s" % BRANCH])
    ahead = behind = 0
    if rr.returncode == 0 and len(rr.stdout.split()) == 2:
        ahead, behind = (int(x) for x in rr.stdout.split())
    if ahead and behind:
        global PUSH_BLOCKED
        PUSH_BLOCKED = True
        log("本地与远端已分叉（领先 %d / 落后 %d）：本轮照常更新本地文件，但跳过推送，待人工合并" % (ahead, behind))
        return True
    if behind:
        rm = git_run(["git", "merge", "--ff-only", "origin/%s" % BRANCH])
        if rm.returncode != 0:
            log("同步远端失败，本轮中止：" + rm.stderr.strip()[:200])
            return False
        log("已先同步远端最新提交 %d 个，再开始本轮更新" % behind)
    else:
        log("远端无新提交，基于当前版本更新")
    return True


def git_push(updated_cn):
    if not (ROOT / ".git").exists():
        log("跳过推送：当前目录尚未初始化 Git 仓库")
        return False
    # 推送前再次同步：另一台电脑可能在本轮运行期间推送了更新
    if not git_sync() or PUSH_BLOCKED:
        log("远端已变化或已分叉，本轮不推送，避免覆盖另一台电脑的更新")
        return False
    env = os.environ.copy()
    env["GCM_INTERACTIVE"] = "never"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env.pop("HTTP_PROXY", None)
    env.pop("HTTPS_PROXY", None)
    env.pop("http_proxy", None)
    env.pop("https_proxy", None)

    def run(args):
        return subprocess.run(args, cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=240)

    r = git_run(["git", "add", "-A"])
    if r.returncode != 0:
        log("git add 失败: " + r.stderr.strip()[:300])
        return False
    r = run(["git", "diff", "--cached", "--quiet"])
    if r.returncode == 0:
        log("无内容变化，跳过提交")
        return True
    msg = "chore: 每日更新播放列表 %s" % updated_cn
    r = run(["git", "commit", "-m", msg])
    if r.returncode != 0:
        log("git commit 失败: " + r.stderr.strip()[:300])
        return False
    for proxy in ([GIT_PROXY, ""] if GIT_PROXY else [""]):
        cmd = ["git"]
        if proxy:
            cmd += ["-c", "http.proxy=" + proxy]
        cmd += ["push", "origin", BRANCH]
        r = run(cmd)
        if r.returncode == 0:
            log("已推送到 GitHub: " + msg)
            return True
        log("git push 失败(%s): %s" % (proxy or "直连", r.stderr.strip()[:250]))
    return False


README_STATS_RE = re.compile(r"<!-- STATS -->.*?<!-- /STATS -->", re.S)
README_HISTORY_RE = re.compile(r"<!-- HISTORY -->.*?<!-- /HISTORY -->", re.S)
HISTORY_HEAD = ("\n\n## 更新记录（自动维护，最近 10 次）\n\n"
                "| 更新时间 | 频道 | 线路 | 必需 | 新增频道 | 消失频道 |\n"
                "|---|---:|---:|---:|---|---|\n"
                "<!-- HISTORY -->\n<!-- /HISTORY -->\n")
CHANGELOG_MARK = "<!-- ENTRIES -->"


def _brief(names, limit=20):
    if not names:
        return "无"
    shown = "、".join(names[:limit])
    return shown + ("等 %d 个" % len(names) if len(names) > limit else "")


def update_docs(updated_cn, channels, lines, pub, lan, req_ok, req_unver, missing, added, removed):
    """把本轮结果写进 README（统计块 + 更新记录表）与 CHANGELOG，便于在 GitHub 上直接查看。"""
    stats = "最近自动更新：%s ｜ 频道 %d 个 ｜ 线路 %d 条 ｜ 必需频道 %d/%d" % (
        updated_cn, channels, lines, req_ok, len(REQUIRED))
    lan_removed = [n for n in removed if "【内网】" in n]
    other_removed = [n for n in removed if "【内网】" not in n]
    rem_text = _brief(other_removed, 3)
    if lan_removed:
        rem_text += ("；" if other_removed else "") + "内网源频道 %d 个（已取消）" % len(lan_removed)
    row = "| %s | %d | %d | %d/%d | %s | %s |" % (
        updated_cn, channels, lines, req_ok, len(REQUIRED), _brief(added, 3), rem_text)
    try:
        p = ROOT / "README.md"
        text = p.read_text(encoding="utf-8")
        text = README_STATS_RE.sub("<!-- STATS -->%s<!-- /STATS -->" % stats, text, count=1)
        if "<!-- HISTORY -->" not in text:
            m = README_STATS_RE.search(text)
            text = (text[:m.end()] + HISTORY_HEAD + text[m.end():]) if m else (text + HISTORY_HEAD)
        block = README_HISTORY_RE.search(text).group(0)
        rows = [l for l in block.splitlines() if l.startswith("| 20")]
        rows = [r for r in rows if not r.startswith("| %s " % updated_cn)]
        new_block = "<!-- HISTORY -->\n" + "\n".join([row] + rows[:9]) + "\n<!-- /HISTORY -->"
        text = README_HISTORY_RE.sub(new_block, text, count=1)
        p.write_text(text, encoding="utf-8")
    except (OSError, AttributeError) as e:
        log("更新 README 失败: %s" % e)

    entry = ["## %s" % updated_cn, "",
             "- 规模：频道 %d ｜ 线路 %d（均为公网实测通过线路）" % (channels, lines),
             "- 必需频道：%d/%d 正常%s" % (
                 req_ok, len(REQUIRED),
                 ("；缺失：" + "、".join(missing)) if missing else ""),
             "- 新增频道（%d）：%s" % (len(added), _brief(added)),
             "- 消失频道（%d）：%s" % (len(removed), rem_text),
             ""]
    try:
        p = ROOT / "CHANGELOG.md"
        head = ("# 更新日志\n\n"
                "每次自动更新后由 `local_update.py` 自动追加（最新在最上方），"
                "GitHub Release 说明从本文件摘取。\n\n" + CHANGELOG_MARK + "\n")
        cur = p.read_text(encoding="utf-8") if p.exists() else head
        if CHANGELOG_MARK not in cur:
            cur = head + "\n" + cur
        cur = cur.replace(CHANGELOG_MARK, CHANGELOG_MARK + "\n" + "\n".join(entry), 1)
        p.write_text(cur, encoding="utf-8")
    except OSError as e:
        log("写入 CHANGELOG 失败: %s" % e)


def main():
    t_start = time.time()
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    updated_cn = now.strftime("%Y-%m-%d %H:%M 北京时间")
    log("开始更新播放列表")
    if os.environ.get("IPTV_NO_PUSH") != "1" and not git_sync():
        return 3
    if not FFPROBE:
        log("警告：未找到 ffprobe，无法实测视频流")

    candidates = []
    fetch_stats = {}
    for tag, url, cap in [(t, u, 0) for t, u in SOURCES] + UPSTREAM:
        try:
            if str(url).startswith("http"):
                _, _, data, _ = http_get(url, timeout=30, max_bytes=8 * 1024 * 1024,
                                         prefer_proxy=("githubusercontent.com" in url))
                text = data.decode("utf-8-sig", "replace")
            else:
                # 本地上一版播放列表作为基线（已在更新前与远端同步），避免网络受限时丢基线
                text = Path(url).read_text(encoding="utf-8-sig", errors="replace")
            parsed = parse_m3u(text, tag)
            if tag == "up_freetv":
                parsed = [it for it in parsed if UPSTREAM_TARGET.search(it["name"] + " " + it["group"])]
            if tag.startswith("up_"):
                # 上游频道名常带分辨率后缀与 [Geo-blocked] 等标注，去掉以保持与本列表命名一致
                for it in parsed:
                    name = re.sub(r"【(内网|公网|LAN)】", "", it["name"])
                    name = re.sub(r"\s*\[[^\]]*\]", "", name)
                    name = re.sub(r"\s*[\(（]\d{3,4}[pPiI][\)）]\s*$", "", name).strip()
                    it["name"] = name or it["name"]
            if cap:
                parsed = parsed[:cap]
            candidates.extend(parsed)
            fetch_stats[tag] = len(parsed)
            log("拉取 %s: %d 条" % (tag, len(parsed)))
        except Exception as e:
            fetch_stats[tag] = 0
            log("拉取 %s 失败: %s" % (tag, e))
    if not candidates:
        log("未获取到任何候选（本地基线与内网源均不可用），本轮中止，原播放列表保持不变")
        return 4
    if fetch_stats.get("local", 0) == 0:
        log("本地基线 playlist.m3u 读取为空，本轮中止，避免输出空列表")
        return 4

    # 上游频道名写法与基线不一致（如 CCTV-1 / CCTV-1 综合）：按唯一前缀归并，避免重复频道
    base_names = {}
    for it in candidates:
        if it["source"] in BASELINE_TAGS:
            base_names.setdefault(canon_name(it["name"]), it["name"])
    upstream_total = 0
    upstream_merged = 0
    upstream_dropped = 0
    kept = []
    for it in candidates:
        if it["source"] in BASELINE_TAGS:
            kept.append(it)
            continue
        upstream_total += 1
        c = canon_name(it["name"])
        if c in UPSTREAM_ALIAS:
            it["name"] = UPSTREAM_ALIAS[c]
            c = canon_name(it["name"])
        if c in base_names:
            it["name"] = base_names[c]
            it["canon"] = c
            upstream_merged += 1
            kept.append(it)
            continue
        hits = {b for b in base_names
                if (len(c) >= 4 and b.startswith(c)) or (len(b) >= 4 and c.startswith(b))}
        if len(hits) == 1:
            b = hits.pop()
            it["name"] = base_names[b]
            it["canon"] = b
            upstream_merged += 1
            kept.append(it)
        elif hits:
            # 与多个已有频道歧义（如“凤凰卫视”同时像中文台/资讯台）：丢弃，避免生成重复频道
            upstream_dropped += 1
        else:
            it["canon"] = c
            kept.append(it)
    candidates = kept
    log("上游候选 %d 条：与已有频道归并 %d 条，歧义丢弃 %d 条，新增频道 %d 条" % (
        upstream_total, upstream_merged, upstream_dropped, upstream_total - upstream_merged - upstream_dropped))

    by_url = {}
    skipped_non_ascii = 0
    for it in candidates:
        if is_bad_url(it["url"]):
            continue
        # urllib 无法处理含非 ASCII 字符的地址，直接跳过，避免整轮反复抛 UnicodeEncodeError
        if not str(it["url"]).isascii():
            skipped_non_ascii += 1
            continue
        if it["url"] not in by_url:
            it["group"] = map_group(it["group"], it["name"])
            it.setdefault("canon", canon_name(it["name"]))
            by_url[it["url"]] = it
    if skipped_non_ascii:
        log("跳过非 ASCII 地址 %d 条" % skipped_non_ascii)
    lan_skipped = 0
    all_items = list(by_url.values())
    # 中继域名对并发敏感：单独低并发实测（每条最多 3 次），避免整轮 40 并发把中继打满导致误判
    relay_items = [it for it in all_items if "traesite.cn" in it["url"]]
    to_probe = [it for it in all_items if "traesite.cn" not in it["url"]]
    log("待实测候选 %d 条（中继线路 %d 条单独低并发实测；内网/回环地址已全部剔除）" % (
        len(all_items), len(relay_items)))

    ok_items = []
    relay_deadline = time.time() + 420  # 中继整体最多等 7 分钟，避免域名不可达时整轮卡死
    for it in relay_items:
        if time.time() > relay_deadline:
            log("中继线路实测超时，剩余 %d 条按不可用处理" % len(relay_items))
            break
        p = probe_url(it["url"])
        tries = 1
        while not p.get("ok") and tries < 3:
            tries += 1
            time.sleep(4)
            p = probe_url(it["url"])
        it["probe"] = p
        if p.get("ok"):
            ok_items.append(it)
    if relay_items:
        log("中继线路实测完成：通过 %d/%d" % (
            sum(1 for it in relay_items if it["probe"].get("ok")), len(relay_items)))
    fail_reasons = collections.Counter()
    # 用守护线程 + 总时长上限并发实测：个别源会长时间不返回，不能让整轮更新卡死
    pending = collections.deque(to_probe)
    lock = threading.Lock()
    deadline = time.time() + PROBE_BUDGET_SEC
    state = {"done": 0}

    def worker():
        while True:
            with lock:
                if not pending or time.time() > deadline:
                    return
                it = pending.popleft()
            p = probe_url(it["url"])
            # 中继域名（traesite.cn）偶发不可达，多给两次机会，避免广东台被误判失效
            if not p.get("ok") and "traesite.cn" in it["url"]:
                for _ in range(2):
                    time.sleep(3)
                    p = probe_url(it["url"])
                    if p.get("ok"):
                        break
            # 基线线路失败后再给一次机会；上游候选只测一次，避免无效链接拖慢整轮
            if (not p.get("ok") and it["source"] in BASELINE_TAGS
                    and p.get("reason", "").split(":")[0] in (
                        "TimeoutError", "HTTPError", "URLError", "segment_decode_failed")):
                time.sleep(0.25)
                p = probe_url(it["url"])
            with lock:
                it["probe"] = p
                if p.get("ok"):
                    ok_items.append(it)
                else:
                    fail_reasons[p.get("reason", "unknown").split(":")[0]] += 1
                state["done"] += 1
                done = state["done"]
            if done % 50 == 0:
                log("实测进度 %d/%d，通过 %d" % (done, len(to_probe), len(ok_items)))

    workers = [threading.Thread(target=worker, daemon=True)
               for _ in range(min(PROBE_WORKERS, len(to_probe)))]
    for t in workers:
        t.start()
    for t in workers:
        t.join(max(0.0, deadline - time.time()) + 5)
    with lock:
        ok_items = list(ok_items)
        stuck = [it for it in to_probe if "probe" not in it]
    for it in stuck:
        it["probe"] = {"ok": False, "reason": "probe_deadline", "codec": "", "width": 0,
                       "height": 0, "elapsed": 0.0, "seg_hash": "", "final_url": it["url"]}
        fail_reasons["probe_deadline"] += 1
    if stuck:
        log("实测超时：%d 条未在 %d 秒内返回，按不可用处理（不影响其余线路）" % (
            len(stuck), PROBE_BUDGET_SEC))

    hash_names = collections.defaultdict(set)
    for it in ok_items:
        h = it["probe"].get("seg_hash")
        if h:
            hash_names[h].add(it["canon"])
    placeholder_hashes = {h for h, names in hash_names.items() if len(names) >= 12}
    if placeholder_hashes:
        before = len(ok_items)
        ok_items = [it for it in ok_items if it["probe"].get("seg_hash") not in placeholder_hashes]
        log("剔除占位指纹 %d 个，减少 %d 条" % (len(placeholder_hashes), before - len(ok_items)))

    best = {}
    for it in ok_items:
        key = it["canon"]
        if key not in best or line_rank(it) < line_rank(best[key]):
            best[key] = it

    def sort_key(it):
        return (
            group_key(it["group"]),
            cctv_rank(it["name"]) if it["group"] == "央视频道" else (1, 1, 999, it["name"]),
            natkey(it["name"]),
        )

    selected = sorted(best.values(), key=sort_key)
    all_lines = sorted(ok_items, key=lambda it: sort_key(it) + (line_rank(it),))
    line_count = collections.Counter(it["canon"] for it in all_lines)

    prev_names = {it["canon"]: it["name"] for it in candidates if it["source"] == "local"}
    new_names = {it["canon"]: it["name"] for it in selected}
    added_names = [new_names[k] for k in sorted(new_names) if k not in prev_names]
    removed_names = [prev_names[k] for k in sorted(prev_names) if k not in new_names]

    write_m3u(ROOT / "playlist.m3u", selected)
    write_m3u(ROOT / "playlist_all.m3u", all_lines)

    sel_by_canon = {it["canon"]: it for it in selected}

    def find_required(n):
        for alias in [n] + REQUIRED_ALIAS.get(n, []):
            hit = sel_by_canon.get(canon_name(alias))
            if hit:
                return hit
        return None

    req_rows = []
    missing = []
    req_unverified = 0
    for grp, name in REQUIRED:
        hit = find_required(name)
        if hit:
            p = hit["probe"]
            if p.get("reason") == "lan_skipped":
                req_unverified += 1
                req_rows.append((grp, name, "内网未测", "—", "内网",
                                 hit["url"]))
            else:
                req_rows.append((grp, name, "正常", "%dx%d" % (p["width"], p["height"]),
                                 "内网" if is_lan(hit["url"]) else "公网", hit["url"]))
        else:
            missing.append(name)
            req_rows.append((grp, name, "缺失", "—", "—", "未找到可用源"))

    # 全部频道状态清单（含缺失的必需频道）
    all_status = []
    for it in selected:
        p = it["probe"]
        untested = p.get("reason") == "lan_skipped"
        all_status.append({
            "group": it["group"], "name": it["name"], "ok": True,
            "lines": line_count[it["canon"]],
            "resolution": "内网未测" if untested else "%dx%d" % (p["width"], p["height"]),
            "origin": "内网" if is_lan(it["url"]) else "公网",
            "url": it["url"],
        })
    for grp, name in REQUIRED:
        if name in missing:
            all_status.append({
                "group": grp, "name": name, "ok": False, "lines": 0,
                "resolution": "—", "origin": "—", "url": "",
            })

    lan_count = sum(1 for it in selected if is_lan(it["url"]))
    pub_count = len(selected) - lan_count
    group_counts = collections.Counter(it["group"] for it in selected)
    report = {
        "updated_at": now.astimezone(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "updated_at_cn": updated_cn,
        "run_mode": "local-daily-schedule",
        "sources": SOURCES + [(t, u) for t, u, _ in UPSTREAM],
        "fetched": fetch_stats,
        "probed": len(to_probe),
        "channels": len(selected),
        "lines": len(all_lines),
        "public_channels": pub_count,
        "lan_channels": lan_count,
        "groups": dict(group_counts),
        "fail_reasons": dict(fail_reasons.most_common(12)),
        "lan_skipped": lan_skipped,
        "required_total": len(REQUIRED),
        "required_ok": len(REQUIRED) - len(missing) - req_unverified,
        "required_unverified": req_unverified,
        "missing": missing,
        "required": [
            {"group": g, "name": n,
             "ok": (n not in missing) and not any(
                 r[1] == n and r[2] == "内网未测" for r in req_rows),
             "unverified": any(r[1] == n and r[2] == "内网未测" for r in req_rows),
             "url": (find_required(n) or {}).get("url", "")}
            for g, n in REQUIRED
        ],
        "channels_status": all_status,
        "elapsed_sec": round(time.time() - t_start, 1),
    }
    (ROOT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

    status = [
        "# IPTV-24h 运行状态", "",
        "- 最近检测：%s" % updated_cn,
        "- 本次结果：频道 **%d** 个 ｜ 线路 **%d** 条（均为公网线路）" % (
            len(selected), len(all_lines)),
        "- 必需清单：**%d** 项，正常 **%d** 项，缺失 **%d** 项" % (
            len(REQUIRED), len(REQUIRED) - len(missing) - req_unverified, len(missing)),
        "- 运行方式：本机每日定时更新脚本 local_update.py，仅输出本轮实测通过的线路，更新后自动推送 GitHub",
        "- 内网源：已按用户要求取消，`192.168.*` / `10.*` / 回环地址不再合并进清单。",
        "- 实测优先级：可播放（ffprobe 可解码 + 首帧非占位）> 响应速度 > 分辨率清晰度。",
        "", "> 本文件由 local_update.py 自动生成，检查清单逐个列出全部频道的实测状态。",
        "", "## 分组统计", "", "| 分组 | 频道数 |", "|---|---:|",
    ]
    for g in GROUP_ORDER:
        if group_counts.get(g):
            status.append("| %s | %d |" % (g, group_counts[g]))
    status += ["", "## 必需频道检查清单", "",
               "| 分组 | 频道 | 状态 | 分辨率 | 来源 | 主线路 |", "|---|---|---|---|---|---|"]
    for grp, name, st, res_, src, url in req_rows:
        status.append("| %s | %s | %s | %s | %s | %s |" % (
            grp, name, {"正常": "✅ 正常", "内网未测": "🏠 内网未测"}.get(st, "❌ 缺失"),
            res_, src, url[:120]))
    status += ["", "## 全部频道状态清单（共 %d 项）" % len(all_status), "",
               "| 序号 | 分组 | 频道 | 状态 | 线路数 | 分辨率 | 来源 | 主线路 |",
               "|---:|---|---|---|---:|---|---|---|"]
    for i, s in enumerate(all_status, 1):
        st_txt = "🏠 内网未测" if s["resolution"] == "内网未测" else ("✅ 正常" if s["ok"] else "❌ 缺失")
        status.append("| %d | %s | %s | %s | %d | %s | %s | %s |" % (
            i, s["group"], s["name"], st_txt,
            s["lines"], s["resolution"], s["origin"], s["url"][:120] or "未找到可用源，等待下次自动补充"))
    status += ["", "## 缺失频道", ""]
    status += (["- " + m for m in missing] if missing else ["- 无，必需频道全部有可播放线路。"])
    status += ["", "## 播放列表与状态文件", "",
               "- `playlist.m3u`：精选（每频道一条最优线路）",
               "- `playlist_all.m3u`：含备用线路",
               "- `report.json`：本页面对应的机器可读状态（含全部频道状态）", ""]
    (ROOT / "STATUS.md").write_text("\n".join(status) + "\n", encoding="utf-8")

    log("完成：频道 %d，线路 %d，公网 %d / 内网 %d（跳过实测 %d），必需 %d/%d（内网未测 %d），耗时 %.1fs" % (
        len(selected), len(all_lines), pub_count, lan_count, lan_skipped,
        len(REQUIRED) - len(missing) - req_unverified, len(REQUIRED), req_unverified,
        report["elapsed_sec"]))

    update_docs(updated_cn, len(selected), len(all_lines), pub_count, lan_count,
                len(REQUIRED) - len(missing) - req_unverified, req_unverified, missing,
                added_names, removed_names)

    # 同步交付文件到上级目录（本地播放器订阅用），失败不影响主流程
    for src, dst in (
        ("playlist.m3u", "IPTV可用播放列表_精选.m3u"),
        ("playlist_all.m3u", "IPTV可用播放列表_全部线路.m3u"),
        ("STATUS.md", "STATUS.md"),
        ("report.json", "report.json"),
    ):
        try:
            shutil.copyfile(ROOT / src, ROOT.parent / dst)
        except OSError as e:
            log("同步交付文件 %s 失败: %s" % (dst, e))

    if os.environ.get("IPTV_NO_PUSH") != "1":
        git_push(updated_cn)
    return 0


if __name__ == "__main__":
    sys.exit(main())
