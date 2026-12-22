# IPTV 可用直播源（央视 / 卫视 / 凤凰 / TVB 港澳台）

自动检测并更新可在常见播放器（VLC、PotPlayer、IPTV Pro、TiviMate、Kodi 等）中直接使用的 M3U 播放列表。

<!-- STATS -->最近自动更新：2026-12-22 05:57 UTC ｜ 频道 467 个 ｜ 线路 480 条<!-- /STATS -->

## 播放列表地址（可直接复制到播放器）

| 文件 | 说明 | 原始链接（Raw） |
|---|---|---|
| `playlist.m3u` | **推荐**｜每个频道 1 条实测最优线路 | `https://raw.githubusercontent.com/Kevin2025-sys/iptv-playlist/main/playlist.m3u` |
| `playlist_all.m3u` | 含备用线路（同频道最多 3 条） | `https://raw.githubusercontent.com/Kevin2025-sys/iptv-playlist/main/playlist_all.m3u` |

> 把上面链接中的 `Kevin2025-sys`、`iptv-playlist` 替换为实际 GitHub 用户名与仓库名，或在仓库页面直接点击文件名后点 **Raw** 复制。

## 频道分组

- **央视频道**：CCTV-1 综合、CCTV-2 财经、CCTV-3 综艺、CCTV-4 中文国际、CCTV-5 体育、CCTV-5+ 体育赛事、CCTV-6 电影、CCTV-7 国防军事、CCTV-8 电视剧、CCTV-9 纪录、CCTV-10 科教、CCTV-11 戏曲、CCTV-12 社会与法、CCTV-13 新闻、CCTV-14 少儿、CCTV-15 音乐、CCTV-17 农业农村、CGTN 各语种、CCTV-4 欧洲源、CCTV+ 等。
- **卫视频道**：山西、辽宁、东方（含 4K）、江苏、浙江、安徽、江西、山东、河南、重庆、贵州、云南、西藏（中文/藏语）、甘肃、三沙、河北、内蒙古、延边等。
- **地方频道**：苏州、洛阳、宜昌、吉林、兰州、邯郸、广州等地方台。
- **港澳台频道**：凤凰卫视中文台、凤凰卫视资讯台、翡翠台、翡翠台 4K、明珠台、TVB Plus、TVB星河、人间卫视、Taiwan Indigenous TV、WXTV 等。
- **国际频道**：Free-TV 列表实测可用的国际台（按国家/类别分组 300+ 频道）。

## 自动更新

> 说明：GitHub Actions 运行在海外节点，能多验证到少量港澳台/地方频道（本仓库当前版本实测为 467 个频道、478 条线路）；与本地复检版（460 频道 / 472 线路）略有差异属正常现象，列表内容每次运行都会自动刷新。

- GitHub Actions 工作流：`.github/workflows/update.yml`，每 6 小时自动运行一次，也可在仓库 **Actions → 自动更新 IPTV 播放列表 → Run workflow** 手动触发。
- 每次运行会：拉取公开上游列表（MyTVB、iptv-org、Free-TV、xJEYDAin 聚合）→ 用 `ffprobe` 实测候选源（可解码、非点播 VOD）→ 重建两个 M3U 并提交。
- 对于仅在国内容易访问、GitHub Actions 海外节点无法验证但上一版存在的频道线路，脚本会保留上一版可用线路，避免误删。

## 已知限制与未收录频道

- **未找到稳定源**：无线新闻台（TVB News）、凤凰卫视香港台、澳门澳视/澳门资讯等 TDM 频道（官方主机在本机网络超时）。
- **港台电视 RTHK**：31 台官方源（`rthktv31-live.akamaized.net`）带地域限制，GitHub 云端节点验证通过时会保留在列表中（名称标注 Geo-blocked），国内直连可能 403；32~35 台返回 403，暂未收录。
- **CCTV-16 奥林匹克**：候选源连接被重置或返回空列表，暂未收录。
- **indevs 源的兼容性**：`cdn3.indevs.in` 的 TVB 频道分片是 MPEG-TS，但文件后缀为 `.jpg`。VLC、ExoPlayer/IJK（多数 Android IPTV 应用）可直接播放；对扩展名校验严格的 FFmpeg 系播放器可能报错，可在 `playlist_all.m3u` 中换用其他线路或使用 VLC。
- **restream 源**：`31.43.191.125:8080` 对高频请求会临时返回 403/5xx，凤凰资讯台、TVB星河若短时无法播放，请稍后重试或切换备用线路。
- 公开直播源时效性强，运营商、地区、时段不同可看性不同；本项目只整理公开链接，不托管、不转播任何流媒体内容，版权归原权利人所有。

## 播放方法

- **Windows**：VLC / PotPlayer 打开 `playlist.m3u`，或“打开网络串流”粘贴 Raw 链接。
- **Android / 电视盒子**：IPTV Pro、TiviMate、OTV、Kodi（PVR IPTV Simple Client）等导入 M3U 文件或 Raw 链接。
- 列表为 UTF-8 编码，按 `group-title` 自动分组；`tvg-logo` 部分频道有台标。
