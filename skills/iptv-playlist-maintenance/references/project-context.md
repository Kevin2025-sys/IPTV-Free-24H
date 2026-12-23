# IPTV-Free-24H 项目上下文与经验（2026-12-23）

## 1. 项目现状快照

- 频道分组顺序：`央视频道 → 港澳台频道 → 广东频道 → 卫视频道 → 地方频道 → 影视剧场 → 英文台 → 其他语种`
- 当前基线（本机 2026-12-23 16:26 更新并推送）：**459 个频道 / 505 条线路**；必需清单 **36 / 41 正常**（仅保留本轮实测通过线路后，`catvod` 候选 0、部分旧源/港澳台地域限制源被剔除；凤凰资讯单源复测通过已恢复）
- 当前缺失（`report.json.missing`）：`凤凰卫视香港台`、`港台电视31`、`港台电视32`、`澳门澳视澳门`、`广东经济科教`
- 已解决的历史缺口：`CCTV-16 奥林匹克`（catvod 直连补源）、`广东新闻`、`广东珠江`、`广东影视`、`广东少儿`、`广东公共`（匹配已更名的广东民生）、`大湾区卫视（海外版）`（均通过 GDTV 公网解析中继接入）、`凤凰卫视资讯台`（restream `34641` 单源复测通过后恢复）；`凤凰卫视资讯台`、`TVB Plus`、`TVB星河`、`明珠台`、`翡翠台/4K`、`凤凰卫视中文台` 已收录。
- 广东频道共 17 条 GDTV 线路均为公网中继 `https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/<code>.m3u8`（无 `127.0.0.1`）；全部 17 路已通过 ffprobe 与 ffmpeg 首帧亮度/方差抽帧检测（mean/std 非黑屏）。

## 2. 41 项必需频道检查清单（`local_update.py` 的 `REQUIRED`）

- 央视频道（19）：CCTV-1 综合、CCTV-2 财经、CCTV-3 综艺、CCTV-4 中文国际、CCTV-5 体育、CCTV-5+ 体育赛事、CCTV-6 电影、CCTV-7 国防军事、CCTV-8 电视剧、CCTV-9 纪录、CCTV-10 科教、CCTV-11 戏曲、CCTV-12 社会与法、CCTV-13 新闻、CCTV-14 少儿、CCTV-15 音乐、CCTV-16 奥林匹克、CCTV-17 农业农村
- 港澳台频道（11）：凤凰卫视中文台、凤凰卫视资讯台、凤凰卫视香港台、翡翠台、明珠台、无线新闻台、TVB Plus、TVB星河、港台电视31、港台电视32、澳门澳视澳门
- 广东频道（12）：广东卫视、深圳卫视、广东珠江、广东体育、广东新闻、广东公共、广东影视、广东少儿、广东经济科教、大湾区卫视、广州综合、广州新闻

## 3. `local_update.py` 逻辑要点

1. 读取仓库内上一版 `playlist_all.m3u` 作为 prev 基线。
2. 候选来源 `cands`：`CURATED` + prev + `UPSTREAM` + catvod 列表（`CATVOD_URL = https://live.catvod.com/?tk=b44af77f61b0d44124e437d28a455370`）。
   - `UPSTREAM`：MyTVB `output/channels.m3u8`、iptv-org `cn/hk/mo/tw.m3u`、Free-TV `playlist.m3u8`。
   - 已移除 `xJEYDAin/iptv-scraper/...xiweiwong-hk...m3u`（会把候选从 ~656 增到 1831，耗时翻倍，噪声大）。
3. URL 去重（保留首次出现，CURATED/prev 优先）；`ThreadPoolExecutor(max_workers=8)` 验证。
4. 验证 `probe(url, catvod=False)`：
   - 先拒绝非 http(s)、本机/内网 host（`127.0.0.1`、`localhost`、`0.0.0.0`、`::1`、`192.168.*`、`10.*`）和已知失效/占位主机；
   - 再 HTTP GET 播放列表：拒绝 `#EXT-X-ENDLIST` / `#EXT-X-PLAYLIST-TYPE:VOD`；
   - `ffprobe -v error -extension_picky 0 -user_agent UA -rw_timeout 12000000 -select_streams v:0 -show_entries stream=codec_name,width,height -of json URL`（公网 GDTV 中继 URL 超时放宽到 30 秒）；
   - **catvod 源**（URL 含 `catvod.com`）：再用 ffmpeg 抽 160x90 首帧，计算 dHash，与 `CATVOD_PHASH = 1267058320585654665556810373433048280783877347073581988365823743841602702361` 比较，汉明距离 ≤ 30 判为 catvod Logo 占位画面（不可用）。catvod 候选失败会重试一次。
5. `verified` 按 `(group, name)` 归并，每组最多保留 3 条（按分辨率降序，稳定排序让原有首选优先）；上游名称经 `canon_name()`、`catvod_group()` 归一化。最终只输出本轮验证通过的线路；未通过的旧线路不再保留（避免黑屏/超时假可用）。
6. 排序：`GROUP_ORDER = ['央视频道','港澳台频道','广东频道','卫视频道','地方频道','影视剧场','英文频道']`；`EN_GROUPS = {'英文频道','国际·UK','国际·USA','国际·Canada','国际·Australia','国际·Ireland','国际·News','国际·Documentaries (EN)','国际·Music (EN)'}`；`gkey()` 中中文组 `(0, index)`，英语 `(1, ...)`，其他语种/非英语国际 `(2, ...)`；`cctv_rank()` 自定义：4K→(95)、8K→(96)、CCTV+→(97)、CCTV-N→(N, 变体)、CGTN→(200)。
7. 输出：`playlist.m3u`、`playlist_all.m3u`、`STATUS.md`、`report.json`；更新 `README.md` 中 `<!-- STATS -->...<!-- /STATS -->`；复制到上一级目录 `IPTV可用播放列表_精选.m3u`、`IPTV可用播放列表_全部线路.m3u`、`STATUS.md`、`report.json`。
8. `git_commit_push()`：`git config user.name/email` 本地设置；`git add playlist.m3u playlist_all.m3u README.md STATUS.md report.json`；无变化则跳过；`git commit`；优先 `git -c http.proxy=http://127.0.0.1:7897 push origin main`，失败尝试直连；环境 `GCM_INTERACTIVE=never`；使用 Windows 凭据管理器已存 token（不要读取/硬编码 token）。
9. 代理：`http_get()` 对 `githubusercontent.com/github.com/github.io` 先走 `http://127.0.0.1:7897`（可用环境变量 `IPTV_PROXY` 覆盖），再回退直连。

## 4. 内置已核验源（`CURATED` 摘要）

- 央视/卫视 Gitv：`https://shangyan-livod-cdn.cmsrict.com/gitv_live/{CODE}/{CODE}.m3u8`
  - CCTV：`G_CCTV-1-HQ` … `G_CCTV-15-HQ`、`G_CCTV-17-HQ`、`G_CCTV-5PLUS`
  - 卫视：`G_SHANXI-HQ`、`G_LIAONING-HQ`、`G_DONGFANG-HQ`、`G_JIANGSU-HQ`、`G_ZHEJIANG-HQ`、`G_ANHUI-HQ`、`G_JIANGXI-HQ`、`G_SHANDONG-HQ`、`G_HENAN-HQ`、`G_CHONGQING-HQ`、`G_GUIZHOU-HQ`、`G_YUNNAN-HQ`、`G_GUANGDONG-HQ`、`G_SHENZHEN-HQ`
  - 其他：东方卫视4K `https://bp-resource-dfl.bestv.cn/148/3/video.m3u8`、西藏 `https://live.vtibet.cn/live/ZYWS20261016.stream.m3u8`、甘肃 `https://live.gstv.com.cn/live/oxfhvoy.m3u8`、三沙 `https://livessws.hnntv.cn/live/ssws_260111hnntv.m3u8`
- 广东：`https://tencentplaybusiness.gztv.com/live/{zonghes,xinwen,nanguodushi}.m3u8`（广州综合/广州新闻/广州南国都市，官方源抽帧确认）
- 香港 indevs：`https://cdn3.indevs.in/stream/live/fhzw/`（凤凰中文）、`/stream/live/tvbxh/`（TVB星河）、`/stream/tvb/fct/`（翡翠）、`/stream/tvb/fct4k/`（翡翠4K）、`/stream/tvb/mzt/`（明珠）、`/stream/tvb/tvbp/`（TVB Plus）
- restream：`http://31.43.191.125:8080/restream/restream/{34629 凤凰中文, 34641 凤凰资讯, 34560 TVB星河}`
- 兼容性：indevs 分片实际 MPEG-TS、`.jpg` 后缀 → ffprobe 需 `-extension_picky 0`；restream 高频会 403/5xx。

## 5. 已知源陷阱 / 不可用源

- **catvod**：
  - 列表 `https://live.catvod.com/?tk=b44af77f61b0d44124e437d28a455370` 初始解析：4087 条 / 45 组，多数是点播/轮播/赛事等（一起看、原创IP、轮播、电视剧、电影、动漫、解说、综艺、最新、体育赛事、咪视通、印尼甲、孟加拉杯、澳女篮等，应跳过）。
  - 直播频道中大量为 catvod Logo 占位或不可达；令牌高频访问后，网关会把所有请求重定向到 `https://www.catvod.com/backup.m3u8`（10 秒占位视频，`#EXT-X-ENDLIST`）。`live.catvod.com` 的 LR 中继（`/lr/...` 加密载荷）无法在限流后验证，已全部排除；只保留 `id=fx:base64(上游URL)` 解码出的直连线路。
  - 实测：fx 直连 219 条候选 → 88 条可用，合并 75 条、新增 25 频道（CCTV-16 奥林匹克、CCTV-16 4K、CCTV-4K/8K 超高清、CGTN 俄/法/西/阿/记录等、CCTV 第一/风云/怀旧剧场、CETV-1 中国教育、国学频道、湖南/北京/湖北/海南/吉林/宁夏/广西/天津/青海/黑龙江/陕西/东南/新疆/四川卫视等）。`bklive` 的 `exp=` 链接约 7 天过期。
  - 另一历史陷阱：`iptv.catvod.com` 旧 70 条“CCTV”全是占位 Logo；`epg.pw` 的 鳳凰香港台是 `files4.ott.pm/.../nosignal_h264` 无信号占位。均已过滤。
- **GRTN / 广东地面台**：旧域名 `nclive.grtn.cn` 已停止解析；`grtn.cn` 官方直播页无可直接提取流；广东珠江/体育/公共/影视/少儿/经济科教/大湾区卫视及广州影视/竞赛暂无实测可用源（继续在 REQUIRED 里每日重试）。抖音/快手类 `kwimgs`、`txmov2` 为 VOD 片段，禁止收录。
- **香港/澳门未解决**：
  - 无线新闻台（TVB News）、凤凰卫视香港台：仅见 jdshipin / freetv.fun / l68.fun / epg.pw 等中转，均超时/失效/占位；MyTVB `phenix.php?id=fhhk` 404；restream 邻近 ID 未确认。
  - 港台 RTHK：官方 Akamai `rthktv31-live.akamaized.net/...` 本机曾短暂可播（抽帧确认）后 403 地域限制；32~35 返回 403；`cdn5.163189.xyz` 中转已不可达。云端历史曾验证收录过 31，当前本机清单可能因地域失败但仍保留/缺失。
  - 澳门 TDM：`live3.tdm.com.mo`、`61.244.22.4/5` 本机超时。
  - `haititivi.com` 的“無綫新聞”实为海地 iNews；`liveopen.siliconweb.com` 的 HOY 实为希腊 Open TV；`indevs` 的 `/stream/live/hlt/` 抽帧为 Astro 英超。均不采用。
- **其他不可用**：`iTV`/`ifeng` 官方流超时、`cdn.hkdtmb.com` 超时；`sz.l68.fun` 域名失效；`stream1.freetv.fun` 网络劫持。`61.221.215.25:8800` 系列从本机不可达。

## 5.1 GDTV / 荔枝网官方直播（2026-12-23 新增）

- 页面：`https://www.gdtv.cn/tvChannelDetail/43`（43 = 广东卫视）；`tvChannel?category=0` 共 18 路。
- 链路：`GET https://tcdn-api.itouchtv.cn/getParam`（返回 `node`，去掉结尾 `-1` 后 base64）→ `GET https://gdtv-api.gdtv.cn/api/tv/v2/tvChannel/{pk}?tvChannelPk={pk}&node=<b64>`（带 `X-ITOUCHTV-CLIENT/DEVICE-ID/Ca-Timestamp/Ca-Key/Ca-Signature` 签名头，WASM 模块 265）→ `playUrl.hd` 为 `https://tcdn.itouchtv.cn/live/{code}.m3u8?t_token=...`。
- **`t_token` 是短效鉴权（约 132 秒；curl/ffprobe 重放约 66~115 秒后 403），不能静态写入 M3U/GitHub 列表**；另一个频道 94 的 `lbplay.grtn.cn/...?auth_key=` 有效约 30 分钟。浏览器内持续播放由页面自行刷新 token。
- 官方 18 路（排除南方购物 pk42/nfgw，共收录 17 路）：

| pk | code | 名称（播放列表名） |
|---:|---|---|
| 43 | gdws | 广东卫视 |
| 44 | gdzj | 广东珠江 |
| 45 | xwpd | 广东新闻 |
| 48 | gdgg | 广东民生（原广东公共，`REQUIRED_ALIAS` 用其匹配“广东公共”） |
| 47 | gdty | 广东体育 |
| 51 | nfws | 大湾区卫视 |
| 46 | gdgj | 大湾区卫视（海外版） |
| 53 | gdys | 广东影视 |
| 16 | gdzy | 广东4K超高清 |
| 54 | gdse | 广东少儿 |
| 66 | jjkt | 嘉佳卡通 |
| 15 | lnxq | 岭南戏曲 |
| 74 | ydpd | 广东移动 |
| 100 | lizhi | 广东台经典剧 |
| 94 | jilupian | 广东台纪录片（官方名“纪录片”） |
| 99 | health | 广东台健康（官方名“健康”） |
| 102 | life | GRTN生活 |
| 42 | nfgw | 南方购物（不收录） |

- 公网解决方案（替代已废弃的本机 `127.0.0.1:8765` 常驻服务）：源码 `IPTV-Free-24H\gdtv_cloud\`，使用 Trae deployment 部署为 FunctionWeb（Node.js 20，公开站点 `gdtv-relay`，站点 ID `37rgxrlbwv370sk6f1s`，地址 `https://37rgxrlbwv370sk6f1s.traesite.cn`，单站点 QPS 100、出流量 10GB/天）。
  - 服务端 `signer.mjs` 纯 Node 复现官方签名：`vendor_w.js`（原 `vendor_w_1bf3e7ba.js`，即官方 webpack chunk 5 / module 265）+ VM 垫片（Window/Location/HTMLElement 的 `Symbol.hasInstance`、XMLHttpRequest、location/document 等；VM 内不暴露 `process/global`）→ `getParam`（Referer 详情页/Origin gdtv）→ 自定义 TLS WebSocket 连接 `tcdn-ws.itouchtv.cn:3800/connect` 发送 `{route:"getwsparam",message:node}` 收到 `status:201,wsnode` → tvChannel URL 的 node 为 `btoa(wsnode)`（URL 编码）；发送 GET 前必须先发 `OPTIONS` 预检（`Origin: https://www.gdtv.cn`、`Access-Control-Request-Method/Headers`），保存 `set-cookie` 的 `acw_tc` 并在 GET 携带 Cookie。缺少预检/Cookie 或 Referer 不是详情页时，接口仍返回 200 但 token 只有约 160 字符（CDN 403）；正确流程返回约 440+ 字符 token，m3u8 200。
  - 上游 m3u8：多数为绝对地址；广东台纪录片（pk94，`lbplay.grtn.cn/live/jilupian.m3u8`）返回相对分片路径，`fetchPlaylist()` 必须用 `new URL(line, tokenUrl)` 补全为绝对 URL，否则其他终端会请求到中继站点 404。
  - 路由：`/health`、`/gdtv/channels.json`、`/gdtv/playlist.m3u`、`/gdtv/<code或pk>.m3u8`；token 内存缓存 60 秒（`GDTV_TOKEN_TTL_MS`），上游 403 时强制刷新重试一次；`/gdtv/*.m3u8` 返回 200 最新 m3u8 内容、`Cache-Control: no-store`，不 302 跳转（避免播放器缓存短效地址）；m3u8 内分片由官方 CDN 直接给播放器，不经过中继。
  - 部署：`gdtv_cloud` 无第三方运行时依赖，`build.sh` 复制 `server.mjs/signer.mjs/vendor_w.js/run.sh` 到 `dist/`，`run.sh` 执行 `node server.mjs`（监听 `0.0.0.0:8000`）。每次修改后在系统临时目录准备独立源目录 + `execution-config.json`（runtime/build 均 `nodejs20`、build `build.sh`、output `dist`、start `run.sh`、port `8000`），用 Trae deployment CLI 创建部署并等待成功；同站点保持单一 active 部署。旧本机 `gdtv_proxy.mjs`、`run_gdtv_proxy.bat`、`start_gdtv_proxy.vbs`、`install_gdtv_task.ps1` 与计划任务 `IPTV-GDTV-Resolver` 已删除。
- `local_update.py`：`GDTV_PROXY` 默认 `https://37rgxrlbwv370sk6f1s.traesite.cn`（可用 `IPTV_GDTV_PROXY` 覆盖），`GDTV_CHANNELS` 将 17 路以 `{GDTV_PROXY}/gdtv/{code}.m3u8` 加入 `CURATED`（广东频道）；`probe()` 对中继 URL 放宽 HTTP 等待至 90 秒、ffprobe 30 秒，并拒绝 `127.0.0.1/localhost/192.168.*/10.*`；最终只输出本轮验证通过的线路，不再保留未验证旧线路。
- 已知限制：中继站点为公开访问；`广东经济科教` 不在 gdtv 官网 18 路中，仍需其他长期源；`南方购物` 已排除；`凤凰卫视香港台`、`港台电视32`、`澳门澳视澳门` 本机网络下官方/公开候选 403/超时，继续在每日更新中重试。
- 外部分析参考：`djiaoshu/XingShiTV docs/live-source-analysis/GDTV_ANALYSIS.md`、`adminouyang/231006 TV_JS/guangdong.js`（WASM 签名器复现思路）。

## 6. 历史交付文档（未由 local_update.py 自动重写）

- 根目录 `IPTV直播源检测明细.xlsx`：5 个表 + “24小时必需频道检查清单”（41 项，更新于 2026-12-22/23，本地 28 项正常时生成；如需要可据 `report.json` 重新生成）。
- 根目录 `IPTV源整理报告.html`：2026-12-22 生成，含 GitHub 链接、分组说明、catvod 分析与兼容性提示。
- 临时脚本目录 `C:\Users\jiang\AppData\Local\Temp\iptvwork`（可能被清理）：历史抓源/抽取脚本（`gen2.py`、`gen_report.py`、`catvod_*.py` 等）；持久化逻辑以 `IPTV-Free-24H\local_update.py` 为准。

## 7. 常用排错命令

```bash
# 查看最新状态
python -c "import json;d=json.load(open(r'e:/Users/QDL/Desktop/迈戈系统说明书/IPTV-Free-24H/report.json',encoding='utf-8'));print(d['updated_at_cn'],d['channels'],d['lines'],d['required_ok'],'/',d['required_total'],d['missing'])"

# 查看最近日志与计划任务
tail -20 "e:/Users/QDL/Desktop/迈戈系统说明书/IPTV-Free-24H/logs/update.log"
powershell -NoProfile -Command "Get-ScheduledTask -TaskName 'IPTV-Free-24H-LocalUpdate' | Select TaskName,State; (Get-ScheduledTaskInfo -TaskName 'IPTV-Free-24H-LocalUpdate').NextRunTime"

# 校验播放列表结构
grep -c '^#EXTINF' "e:/Users/QDL/Desktop/迈戈系统说明书/IPTV-Free-24H/playlist.m3u"
python -c "
import re
t=open(r'e:/Users/QDL/Desktop/迈戈系统说明书/IPTV-Free-24H/playlist.m3u',encoding='utf-8').read().splitlines()
print('bad', sum(1 for i,l in enumerate(t) if l.startswith('#EXTINF') and (i+1>=len(t) or t[i+1].startswith('#'))))"
```
