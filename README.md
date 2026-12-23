# IPTV-Free-24H

本机每日自动检测更新的 IPTV 直播源：央视 / 港澳台 / 广东 / 卫视 / 地方 / 英文 / 其他语种。  
更新方式：**本地电脑运行更新脚本 → 自动提交并推送到 GitHub**（不使用 GitHub Actions）。

<!-- STATS -->最近自动更新：2026-12-23 07:07 UTC ｜ 频道 524 个 ｜ 线路 576 条<!-- /STATS -->

## 快速使用

| 文件 | 说明 | Raw 订阅链接（粘贴到播放器） |
|---|---|---|
| `playlist.m3u` | **推荐**｜每频道 1 条实测最优线路 | `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist.m3u` |
| `playlist_all.m3u` | 含备用线路（同频道最多 3 条） | `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist_all.m3u` |

播放器：VLC / PotPlayer 打开网络串流；IPTV Pro、TiviMate、Kodi（PVR IPTV Simple Client）等导入 M3U 或订阅链接。

运行状态页（41 项必需频道检查清单）：

- `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/STATUS.md`
- 机器可读状态：`https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/report.json`

## 本机每日自动更新（推荐方案）

仓库中已包含本机更新脚本：

| 文件 | 作用 |
|---|---|
| `local_update.py` | 更新主程序：拉取上游公开列表 + 内置已核验源 → 逐条实测（ffprobe + 首帧抽帧去占位）→ 生成两个 M3U、STATUS.md、report.json → 复制到本地订阅目录 → `git commit` 并推送到本仓库 |
| `gdtv_proxy.mjs` | 广东台（GDTV/荔枝网）本地常驻解析服务（默认 `http://127.0.0.1:8765`）：官方 m3u8 带短效 `t_token`，服务按需用无头浏览器访问 gdtv.cn 换取最新地址并拉取返回最新 m3u8 内容；提供 `/gdtv/<code>.m3u8` 稳定本地入口、`/health` 状态 |
| `run_gdtv_proxy.bat` / `start_gdtv_proxy.vbs` | 启动 GDTV 解析服务（隐藏窗口），日志写入 `logs\gdtv_proxy.log` |
| `install_gdtv_task.ps1` | 注册并启动登录自启任务（任务名 `IPTV-GDTV-Resolver`，端口 8765） |
| `run_update.bat` | 供 Windows 计划任务调用的启动脚本，日志写入 `logs\update.log` |
| `install_daily_task.ps1` | 一键注册每天定时任务（任务名 `IPTV-Free-24H-LocalUpdate`，默认每天 08:00，开机后自动补跑） |

### 首次配置（在本机 PowerShell 中执行一次）

```powershell
powershell -ExecutionPolicy Bypass -File .\install_gdtv_task.ps1
powershell -ExecutionPolicy Bypass -File .\install_daily_task.ps1
```

- 默认每天 **08:00** 自动运行；如需其他时间：`.\install_daily_task.ps1 -At "09:30"`。
- 手动立即运行：`.\run_update.bat`（或 `schtasks /Run /TN "IPTV-Free-24H-LocalUpdate"`）。
- GDTV 解析服务登录自启；立即启动：`schtasks /Run /TN "IPTV-GDTV-Resolver"`；状态检查：`http://127.0.0.1:8765/health`。
- 运行日志：`IPTV-Free-24H\logs\update.log`、`logs\gdtv_proxy.log`；本地订阅文件同步输出到上级目录的 `IPTV可用播放列表_精选.m3u`、`IPTV可用播放列表_全部线路.m3u`。
- 推送依赖本机已保存的 GitHub 凭据（Git Credential Manager）；本机网络访问 GitHub 时脚本会自动尝试代理 `http://127.0.0.1:7897`（可用环境变量 `IPTV_PROXY` 修改），失败时回退直连。

### 广东台（GDTV）本地解析服务

- 覆盖 17 个广东台频道：广东卫视、广东珠江、广东新闻、广东民生、广东体育、大湾区卫视、大湾区卫视（海外版）、广东影视、广东4K超高清、广东少儿、嘉佳卡通、岭南戏曲、广东移动、广东台经典剧、广东台纪录片、广东台健康、GRTN生活（购物频道不收录）。
- 播放列表中的广东台线路指向 `http://127.0.0.1:8765/gdtv/<code>.m3u8`，**仅在本机（或可访问本机 127.0.0.1 的环境）播放有效**；其他设备请使用列表中已有的非本机线路。
- 服务依赖本机已安装的 Node.js 与 Chrome/Edge（可用环境变量 `CHROME_PATH` 指定浏览器路径）；端口可用 `GDTV_PORT` 修改，token 缓存 30 秒自动刷新。

### 每次更新做什么

1. 读取上一版本地列表作为基线；
2. 拉取公开上游列表（MyTVB、iptv-org cn/hk/mo/tw、Free-TV）与内置已抽帧核验源（CURATED）、catvod 令牌列表、本机 GDTV 解析入口；
3. 过滤点播/轮播/备份条目，名称归一化，用 `ffprobe` + 首帧抽帧检测（可解码、非 VOD、非 catvod Logo 占位画面）；
4. 某频道本次未验证到新源时保留上一版线路，避免本机网络波动把可用源误删；
5. 生成 `playlist.m3u`、`playlist_all.m3u`、`STATUS.md`、`report.json`，更新 README 统计并推送到 GitHub。

## 频道分组与排列顺序

1. **央视频道**：CCTV-1~17（自然排序 1、2、3…17，含 CCTV-5+、CCTV-16 奥林匹克、CCTV-4K/8K 超高清、CGTN 各语种）。
2. **港澳台频道**：凤凰卫视中文台、凤凰卫视资讯台、翡翠台、翡翠台 4K、明珠台、TVB Plus、TVB星河等。
3. **广东频道**：广东卫视、广东珠江、广东新闻、广东民生、广东体育、大湾区卫视、广东影视、广东少儿、深圳卫视、广州综合、广州新闻、广州南国都市等（含通过本机 GDTV 解析服务接入的广东台 17 个频道）。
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

- **广东台（GDTV）官方流**：gdtv.cn 的 m3u8 带约 2 分钟短效 `t_token`，官方页面通过动态签名刷新；静态列表无法直接收录，因此由本机 `gdtv_proxy.mjs` 常驻服务实时换取最新地址。播放列表中这些线路为本机地址 `http://127.0.0.1:8765/...`，在其他设备上不可用；服务关闭时这些频道不可播放，但每日更新会保留已有条目。
- **无线新闻台、凤凰卫视香港台、澳门 TDM 频道、部分广东地面频道**：公开候选多为不可达中转；catvod 的 LR 中转流受令牌限流返回 catvod Logo 占位画面，已按“不可用视频”清理，状态页会持续标记并自动重试。
- **港台电视 31/32**：官方源有地域限制，本机网络直连可能 403，若能验证通过则收录。
- **catvod 直连源**：仅保留实测可用的直连线路（含 CCTV-16、CCTV-4K/8K、CGTN 系列等）；其中带 `exp=` 的 bklive 链接有时效，每天更新时会尝试重新拉取刷新。
- **indevs 的 TVB 源**：分片是 MPEG-TS 但后缀为 `.jpg`，VLC、ExoPlayer/IJK 可播；严格校验扩展名的 FFmpeg 系播放器请改用备用线路。
- **restream 源**：高频请求会临时 403/5xx，短时打不开请稍后重试或切备用线路。
- 本项目只整理公开链接，不托管、不转播任何流媒体内容，版权归原权利人所有。
