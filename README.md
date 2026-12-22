# IPTV-Free-24H

自动检测并更新的 IPTV 直播源：央视 / 卫视 / 广东地区 / 凤凰 / TVB 港澳台 / 国际台。

[![自动更新](https://github.com/Kevin2025-sys/IPTV-Free-24H/actions/workflows/update.yml/badge.svg)](https://github.com/Kevin2025-sys/IPTV-Free-24H/actions/workflows/update.yml)

<!-- STATS -->最近自动更新：2026-12-22 07:58 UTC ｜ 频道 487 个 ｜ 线路 541 条<!-- /STATS -->

## 快速使用

| 文件 | 说明 | Raw 订阅链接（粘贴到播放器） |
|---|---|---|
| `playlist.m3u` | **推荐**｜每频道 1 条实测最优线路 | `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist.m3u` |
| `playlist_all.m3u` | 含备用线路（同频道最多 3 条） | `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist_all.m3u` |

播放器：VLC / PotPlayer 打开网络串流；IPTV Pro、TiviMate、Kodi（PVR IPTV Simple Client）等导入 M3U 或订阅链接。

## 运行状态（供其他 TRAE 终端查看）

| 内容 | 链接 |
|---|---|
| **运行状态页（必需频道检查清单）** | [STATUS.md](https://github.com/Kevin2025-sys/IPTV-Free-24H/blob/main/STATUS.md) · [Raw](https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/STATUS.md) |
| 机器可读状态 JSON | `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/report.json` |
| 自动更新运行记录 | [Actions](https://github.com/Kevin2025-sys/IPTV-Free-24H/actions/workflows/update.yml) |

其他终端只需读取 `report.json` 即可获得：最近检测时间、频道/线路数、必需清单 40 项的逐项状态与缺失列表。

## 24 小时必需频道检查清单

每次运行（每 6 小时）都会逐项确认以下频道是否有可播放线路；**缺失时会自动从上游公开列表补充搜索候选并用 ffprobe 实测**，仍不可用的会在 `STATUS.md` 标记为缺失并持续重试：

- **央视（18 项）**：CCTV-1~15、CCTV-17、CCTV-5+。
- **港澳台（11 项）**：凤凰卫视中文台、凤凰卫视资讯台、凤凰卫视香港台、翡翠台、明珠台、无线新闻台、TVB Plus、TVB星河、港台电视31、港台电视32、澳门澳视澳门。
- **广东地区（12 项）**：广东卫视、深圳卫视、广东珠江、广东体育、广东新闻、广东公共、广东影视、广东少儿、广东经济科教、大湾区卫视、广州综合、广州新闻。

## 自动更新机制

- 工作流：`.github/workflows/update.yml`，每 6 小时一次（UTC 00/06/12/18 ≈ 北京时间 08/14/20/02 点），支持手动 **Run workflow**。
- 流程：拉取 MyTVB、iptv-org（cn/hk/mo/tw）、Free-TV、xJEYDAin 等公开列表 → 合并已抽帧核验的内置源（CURATED）→ 名称归一化 → ffprobe 实测（可解码、非 VOD、非 no-signal 占位）→ 重建 M3U、STATUS.md、report.json 并自动提交。
- **保底策略**：某频道本次未验证到新源时保留上一版线路，避免云端节点网络差异把国内可用源误删；已知失效/占位主机（catvod、epg.pw、jdshipin 等）会被强制剔除。

## 频道分组

央视频道 / 卫视频道 / 广东频道 / 地方频道 / 港澳台频道 / 影视剧场 / 国际频道（300+）。

## 已知限制

- **无线新闻台、凤凰卫视香港台、澳门 TDM 频道**：目前公开候选均为不可达中转或 no-signal 占位流，未找到实测可用源，状态页会持续标记并自动重试。
- **港台电视 31**：官方 Akamai 源有地域限制（云端可验证，国内直连可能 403）；32~35 返回 403。
- **indevs 的 TVB 源**：分片是 MPEG-TS 但后缀为 `.jpg`，VLC、ExoPlayer/IJK 可播；严格校验扩展名的 FFmpeg 系播放器请改用备用线路。
- **restream 源**：高频请求会临时 403/5xx，凤凰资讯台、TVB星河短时打不开请稍后重试或切备用线路。
- 本项目只整理公开链接，不托管、不转播任何流媒体内容，版权归原权利人所有。
