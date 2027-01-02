# IPTV-24h

本机每日自动检测更新的 IPTV 直播源：央视 / 港澳台 / 广东 / 卫视 / 地方 / 英文 / 其他语种。  
更新方式：**本地电脑运行更新脚本 → 自动提交并推送到 GitHub**（不使用 GitHub Actions）。  
说明：项目目录与文档名称统一为 `IPTV-24h`；GitHub 仓库名与 Raw 订阅地址保持原样，以确保原订阅链接继续有效。

<!-- STATS -->最近自动更新：2027-01-02 18:49 北京时间 ｜ 频道 494 个 ｜ 线路 544 条 ｜ 必需频道 26/41<!-- /STATS -->

## 更新记录（自动维护，最近 10 次）

| 更新时间 | 频道 | 线路 | 必需 | 新增频道 | 消失频道 |
|---|---:|---:|---:|---|---|
<!-- HISTORY -->
| 2027-01-02 18:49 北京时间 | 494 | 544 | 26/41 | Astro 欢喜台、Discovery Asia Taiwan | BRTV Kaku Childrens Channel、东森美洲卫视、海峡卫视 |
| 2027-01-02 18:35 北京时间 | 495 | 559 | 26/41 | Good TV (Taiwan)、RT Arabic（阿语）、RT Balkan （塞尔维亚语）等 13 个 | Astro 欢喜台、RT Français（法语）、TVBS-Asia |
| 2027-01-02 18:22 北京时间 | 485 | 528 | 26/41 | Changsha News Channel、Chuxiong News Channel、NTD TV Asia-Pacific等 7 个 | Astra、Good 2、Good TV (Taiwan)等 7 个 |
| 2027-01-02 16:39 北京时间 | 485 | 526 | 27/41 | BRTV Kaku Childrens Channel、Good TV (Taiwan)、TVBS-Asia等 4 个 | Hunan Politics & Law Channel、RT DE（德语）、RT Français（法语）等 15 个 |
| 2027-01-02 16:30 北京时间 | 496 | 539 | 33/41 | Anhui TV、CCTV16、Good 2 等 17 个 | 内网源频道 417 个（按要求取消） |
<!-- /HISTORY -->


## 本次改动记录（2027-01-02）

| 改动项 | 具体内容 | 影响 |
|---|---|---|
| 取消内网源 | 移除内网订阅源 `192.168.3.60`；`192.168.*` / `10.*` / `127.*` / `localhost` 地址一律不收录 | 清单只保留公网线路，手机/电视/任意网络均可播放 |
| 体验优先排序 | 新增体验分：可播放 > 响应速度 > 分辨率；响应超过 8 秒的线路大幅降权 | 同一频道优先选快速、高清线路，减少卡顿与等待 |
| 失效自动换线 | 某条线路实测失败时，自动改用该频道其它已验证线路，全部失效才暂时下架 | 播放不中断，避免选中失效地址 |
| 广东台修复 | 中继改为**分片转发**：官方 m3u8 内分片地址统一改写为 `https://<中继>/gdtv/seg?u=...`，由中继出口拉取官方 CDN | 官方 CDN 在本机网络不可达时仍可播放，17 个广东频道恢复 |
| 浙江/湖南卫视 | 实测 40+ 公开候选（iptv-org 主仓、移动/联通 IPTV CDN、中国蓝官方、LR 中转、私有 catvod 源）均不可播，已移除失效线路 | 暂缺，继续每日自动重试 |
| README 自动维护 | 顶部统计块 + 下方「更新记录」表格每轮自动重写 | GitHub 上直接看到最新结果 |
| 更新日志 | `CHANGELOG.md` 每轮追加（新增/消失频道明细） | 改动可追溯，Release 说明由此摘取 |


## 快速使用

| 文件 | 说明 | Raw 订阅链接（粘贴到播放器） |
|---|---|---|
| `playlist.m3u` | **推荐**｜每频道 1 条实测最优线路 | `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist.m3u` |
| `playlist_all.m3u` | 含备用线路（同频道最多 3 条） | `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist_all.m3u` |

播放器：VLC / PotPlayer 打开网络串流；IPTV Pro、TiviMate、Kodi（PVR IPTV Simple Client）等导入 M3U 或订阅链接。

更新日志（每次自动更新后追加，含新增/消失频道）：`CHANGELOG.md`，对应 GitHub Release：`https://github.com/Kevin2025-sys/IPTV-Free-24H/releases`

运行状态页（41 项必需频道检查清单）：

- `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/STATUS.md`
- 机器可读状态：`https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/report.json`

## 本机每日自动更新（推荐方案）

仓库中已包含本机更新脚本：

| 文件 | 作用 |
|---|---|
| `local_update.py` | 更新主程序：拉取上游公开列表 + 内置已核验源 → 逐条实测（ffprobe + 首帧抽帧去占位）→ 生成两个 M3U、STATUS.md、report.json → 复制到本地订阅目录 → `git commit` 并推送到本仓库 |
| `run_update.bat` | 供 Windows 计划任务调用的启动脚本，日志写入 `logs\update.log` |
| `install_daily_task.ps1` | 一键注册每天定时任务（任务名 `IPTV-24h-LocalUpdate`，默认每天凌晨 03:00，开机后自动补跑） |

### 首次配置（在本机 PowerShell 中执行一次）

```powershell
powershell -ExecutionPolicy Bypass -File .\install_daily_task.ps1
```

- 默认每天 **凌晨 03:00** 自动运行；如需其他时间：`.\install_daily_task.ps1 -At "02:30"`。
- 手动立即运行：`.\run_update.bat`（或 `schtasks /Run /TN "IPTV-24h-LocalUpdate"`）。
- GDTV 解析已改为公网中继服务，无需本机常驻进程或登录自启任务；状态检查：`https://37rgxrlbwv370sk6f1s.traesite.cn/health`。
- 运行日志：`IPTV-24h\logs\update.log`；本地订阅文件同步输出到上级目录的 `IPTV可用播放列表_精选.m3u`、`IPTV可用播放列表_全部线路.m3u`。
- 推送依赖本机已保存的 GitHub 凭据（Git Credential Manager）；访问 GitHub 时代理优先读取环境变量 `IPTV_PROXY`，未设置则自动读取系统代理配置，失败时回退直连。

### 广东台（GDTV）公网解析中继

- 覆盖 17 个广东台频道：广东卫视、广东珠江、广东新闻、广东民生、广东体育、大湾区卫视、大湾区卫视（海外版）、广东影视、广东4K超高清、广东少儿、嘉佳卡通、岭南戏曲、广东移动、广东台经典剧、广东台纪录片、广东台健康、GRTN生活（购物频道不收录）。
- 播放列表中的广东台线路指向公网中继 `https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/<code>.m3u8`，**手机、电视、电脑等任意终端均可直接访问**，不再包含 `127.0.0.1` 本机地址。
- 中继源码位于 `gdtv_cloud/`（Node.js 20 FunctionWeb，无第三方依赖，部署在 Trae deployment 公开站点 `gdtv-relay`）：服务端用官方前端 WASM 签名器 → `getParam` → 官方 WebSocket 获取 `wsnode` → 完成同源 `OPTIONS` 预检（携带 `acw_tc` Cookie）后调用频道接口换取最新 `play_token`，再拉取官方 m3u8 并以 `200` 返回（不返回 302，避免播放器缓存短效地址）；token 缓存 60 秒、上游 403 自动强制刷新重试；m3u8 内分片由官方 CDN 直接提供给播放器。
- 接口：`/health`、`/gdtv/channels.json`、`/gdtv/playlist.m3u`、`/gdtv/<code或pk>.m3u8`。

### 2027-01-02 临时状态说明

- **广东台已修复**：官方 CDN `tx-zjlizhi.gdtv.cn` 在本机网络 TCP 不可达，中继改为把 m3u8 内分片地址重写为 `/gdtv/seg?u=...` 由中继出口转发，实测 720p、约 0.9 秒可播，17 个广东频道恢复。
- **湖南卫视 / 浙江卫视暂缺**：本轮实测 40+ 公开候选（iptv-org 主仓 streams、移动/联通 IPTV CDN、中国蓝官方 `cztv`、LR 中转 `jdshipin`、私有 catvod 源）以及此前 `38.75.136.137` 线路，全部无法播放或已失效，已从清单移除；每日更新会继续重试。

### 每次更新做什么

1. **先同步远端**：`git fetch origin main` 后仅允许快进合并；若本机与远端已分叉（另一台电脑同时更新），本轮直接中止，避免播放列表版本混乱；
2. 以仓库上一版 `playlist.m3u` / `playlist_all.m3u`、深搜补充源 `seeds\extra.m3u` 为基线，追加每轮公开上游候选源（iptv-org 中国/香港/澳门/台湾、MyTVB-live-sources、Free-TV 中英文相关频道、vbskycn/iptv、suxuang/myIPTV）；上游频道名与已有频道按唯一前缀归并，避免重复频道；
3. 公网线路逐条实测（含上游新增候选）：`ffprobe` 校验可解码、非 VOD，并做分片抽样与占位指纹比对（同一分片指纹被 ≥12 个频道共用判为占位画面）；GDTV/莲花卫视公网中继线路同样验证 HTTP 与 ffprobe；实测并发 40 路，整体 25 分钟上限，超时未返回的线路按不可用处理，不会卡住整轮更新；
4. **内网源已取消**：`192.168.*` / `10.*` / `127.*` / `localhost` 等地址一律不收录，内网订阅源（192.168.3.60）不再合并，清单只保留任意终端都能访问的公网线路；
5. 只输出本轮实测通过的公网线路；某条线路失效时自动改用同频道的其它已验证线路，全部失效才暂时下架，避免黑屏、超时或假可用；
6. 生成 `playlist.m3u`、`playlist_all.m3u`、`STATUS.md`、`report.json`；推送前再次 `git fetch` 校验，远端有新提交则先快进，分叉则放弃本次推送。

### 深搜补充源（`seeds\extra.m3u`）

- 2026-12-30 对 GitHub 中文 IPTV 生态做了一轮深搜 + 全量实测（约 2800 条候选），筛出 39 条可用线路写入 `seeds\extra.m3u`，覆盖地方台 17、其他语种 10、其他 7、卫视 3、港澳台 2。
- 该文件作为**基线**参与每日更新：每轮重新实测，失效即自动剔除，不会把不可播线路长期留在列表里。
- 其中 `港台电视31`、`港台电视32` 来自 `cdn5.163189.xyz`（该域名其它路径多为占位画面，已按单路径白名单放行），并已抽帧核验为真实 RTHK 直播画面（含 RTHK31/32 台标与实时字幕）。
- 新增两个持续补给的上游源：`vbskycn/iptv`（305 条/轮）、`suxuang/myIPTV`（400 条/轮，超出的按顺序截断以控制实测时长）。

## 频道分组与排列顺序

1. **央视频道**：CCTV-1~17（自然排序 1、2、3…17，含 CCTV-5+、CCTV-16 奥林匹克、CCTV-4K/8K 超高清、CGTN 各语种）。
2. **港澳台频道**：凤凰卫视中文台、凤凰卫视资讯台、翡翠台、翡翠台 4K、明珠台、TVB Plus、TVB星河等。
3. **广东频道**：广东卫视、广东珠江、广东新闻、广东民生、广东体育、大湾区卫视、广东影视、广东少儿、深圳卫视、广州综合、广州新闻、广州南国都市等（含通过 GDTV 公网解析中继接入的广东台 17 个频道）。
4. **卫视频道**：北京、湖南、湖北、江苏、浙江、东方（含 4K）等 30+ 卫视。
5. **地方频道 / 影视剧场**。
6. **英文台**：英文频道及国际英语分组（UK/USA/Canada/Australia/News 等）。
7. **其他语种**：其余国际/小语种分组，排在最后。

## 24 小时必需频道检查清单（41 项）

每次运行都会逐项确认以下频道是否有可播放线路；缺失时自动从上游公开列表补充搜索候选并实测，仍不可用的在 `STATUS.md` 标记并持续重试：

- **央视（19 项）**：CCTV-1~17、CCTV-5+（含 CCTV-16 奥林匹克）。
- **港澳台（11 项）**：凤凰卫视中文台、凤凰卫视资讯台、凤凰卫视香港台、翡翠台、明珠台、无线新闻台、TVB Plus、TVB星河、港台电视31、港台电视32、澳门澳视澳门。
- **广东地区（12 项）**：广东卫视、深圳卫视、广东珠江、广东体育、广东新闻、广东公共、广东影视、广东少儿、广东经济科教、大湾区卫视、广州综合、广州新闻。

## 已知限制

- **广东台（GDTV）官方流**：gdtv.cn 的 m3u8 带约 2 分钟短效 `t_token`，静态列表无法直接收录，因此由公网 FunctionWeb 中继 `gdtv_cloud/` 实时换取最新地址并返回 m3u8 内容；播放列表中为公网 `https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/...` 地址，任意终端可访问。若官方签名/接口变化或中继不可用，当日更新实测失败会自动剔除对应线路并在 `STATUS.md`/`report.json` 反映。
- **无线新闻台、凤凰卫视香港台、澳门 TDM 频道、部分广东地面频道**：公开候选多为不可达中转或地域限制（官方 RTHK 32、TDM、凤凰香港候选在本机网络 403/超时）；catvod 的 LR 中转流受服务方限流时返回 Logo 占位画面，已按“不可用视频”清理，状态页会持续标记并自动重试。
- **港台电视 31/32**：官方源有地域限制，本机网络直连可能 403，若能验证通过则收录。
- **catvod 直连源**：可选来源，仅在配置了本机私有令牌时拉取；仅保留实测可用的直连线路（含 CCTV-16、CCTV-4K/8K、CGTN 系列等）；其中带 `exp=` 的 bklive 链接有时效，每天更新时会尝试重新拉取刷新。私有令牌与配置文件不得提交到仓库。
- **indevs 的 TVB 源**：分片是 MPEG-TS 但后缀为 `.jpg`，VLC、ExoPlayer/IJK 可播；严格校验扩展名的 FFmpeg 系播放器请改用备用线路。
- **restream 源**：高频请求会临时 403/5xx，短时打不开请稍后重试或切备用线路。
- **中继部署维护**：修改 `gdtv_cloud/` 后需按 Skill `iptv-playlist-maintenance` 的 3.1 节重新部署到同一 Trae deployment 站点；`local_update.py` 的 `GDTV_PROXY` 可用 `IPTV_GDTV_PROXY` 覆盖为新的公网地址。
- 本项目只整理公开链接，不托管、不转播任何流媒体内容，版权归原权利人所有。
