---
name: "iptv-playlist-maintenance"
description: "本机每日更新并推送 IPTV-Free-24H 播放列表：源检测、去占位/失效、分组排序、GitHub 推送与计划任务排错。当用户要求更新/补充/修复 IPTV 直播源、检查 STATUS/report.json 或调整分组排序时使用。"
---

# IPTV-Free-24H 直播源维护 Skill

## 适用场景

当用户提出以下需求时使用本 Skill：

- 更新、补充、修复 IPTV 直播源 / M3U 播放列表（央视、港澳台、广东、卫视、英文台等）
- 检查每日更新是否正常（STATUS.md / report.json / 计划任务 / GitHub 是否更新）
- 调整频道分组顺序、CCTV 序号排序、必需频道检查清单
- 处理直播源验证失败、播放器兼容性、GitHub 推送失败等问题
- 将本地更新结果同步到 GitHub 仓库 `Kevin2025-sys/IPTV-Free-24H`

## 关键路径与资产

| 资产 | 路径 / 位置 |
|---|---|
| 工作区根目录 | `e:\Users\QDL\Desktop\迈戈系统说明书` |
| 本地 Git 仓库（脚本主目录） | `e:\Users\QDL\Desktop\迈戈系统说明书\IPTV-Free-24H` |
| GitHub 仓库 | `https://github.com/Kevin2025-sys/IPTV-Free-24H`（分支 `main`） |
| 更新主脚本 | `IPTV-Free-24H\local_update.py` |
| GDTV 本地解析服务 | `IPTV-Free-24H\gdtv_proxy.mjs`（监听 `http://127.0.0.1:8765`，`/health` 状态） |
| GDTV 服务启动/注册 | `IPTV-Free-24H\run_gdtv_proxy.bat`、`start_gdtv_proxy.vbs`、`install_gdtv_task.ps1` |
| 计划任务启动脚本 | `IPTV-Free-24H\run_update.bat` |
| 计划任务注册脚本 | `IPTV-Free-24H\install_daily_task.ps1` |
| 本机计划任务 | `IPTV-Free-24H-LocalUpdate`（每天 08:00，错过后开机补跑）；`IPTV-GDTV-Resolver`（登录自启 GDTV 解析服务） |
| 运行日志 | `IPTV-Free-24H\logs\update.log`、`IPTV-Free-24H\logs\gdtv_proxy.log` |
| 本地订阅文件（脚本自动同步） | 根目录 `IPTV可用播放列表_精选.m3u`、`IPTV可用播放列表_全部线路.m3u`、`STATUS.md`、`report.json` |
| 历史交付文档（非脚本更新） | 根目录 `IPTV直播源检测明细.xlsx`、`IPTV源整理报告.html` |
| Skill 自带脚本备份 | 本目录 `scripts\`（与仓库主脚本保持一致） |

订阅链接（给播放器/其他设备）：

- `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist.m3u`
- `https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/playlist_all.m3u`
- 状态：`.../main/STATUS.md`、`.../main/report.json`

## 硬性约束（用户要求）

1. **本地更新优先，禁止重加 GitHub Actions 自动更新**：用户明确采用“本地跑脚本 → 推送 GitHub”的方案；仓库中的 `.github/workflows/` 已删除，不要重新创建 workflow，也不要用云端 Actions 替代。
2. **必须实测源，不能只看能打开列表**：用 `ffprobe` 确认可解码、非 VOD（`#EXT-X-ENDLIST` / `PLAYLIST-TYPE:VOD`），并对可疑源/所有 catvod 源抽首帧核对台标或做占位指纹比对。无法播放的源要剔除并继续从上游候选中查找，不要保留假源充数。
3. **分组顺序固定**：
   `央视频道 → 港澳台频道 → 广东频道 → 卫视频道 → 地方频道 → 影视剧场 → 英文台（英文频道 + 英语国际分组）→ 其他语种`
4. **序号自然排序**：央视频道必须 `CCTV-1、CCTV-2、…、CCTV-15、CCTV-16 奥林匹克、CCTV-17`，然后 CCTV-4K/8K、CCTV+、CGTN；禁止字典序出现 `1、10、11、2`。排序函数在 `local_update.py` 的 `cctv_rank` / `natkey`（本地旧脚本 `gen2.py` 为 `_cctv_key`）。
5. **41 项必需频道检查清单**（每次运行都会生成在 `STATUS.md` / `report.json`）：央视 19 项（CCTV-1~17、CCTV-5+）、港澳台 11 项、广东 12 项。缺失频道记录在 `report.json.missing`，后续运行自动重试补源；不要私自删减清单。
6. **保底逻辑**：本机验证失败的已有频道保留上一版线路，避免本地网络差异误删其他网络可用源；已知失效/占位主机（`epg.pw`、`jdshipin`、`freetv.fun`、`163189.xyz`、`files4.ott.pm` 等）强制剔除。
7. **Git 推送**：使用本机已保存的 Git Credential Manager 凭据（`GCM_INTERACTIVE=never`）；访问 GitHub 时优先走本机代理 `http://127.0.0.1:7897`，失败回退直连。不要把 token 写进脚本、URL 或仓库。
8. **不要破坏本地交付文件**：`local_update.py` 结束会自动把 `playlist.m3u` / `playlist_all.m3u` / `STATUS.md` / `report.json` 复制到工作区根目录并 commit+push；手工修改时保持两边一致。
9. **广东台（GDTV）官方流必须走本机解析服务**：gdtv.cn 的 m3u8 带约 2 分钟短效 `t_token`，不能把官方直链写进静态播放列表；统一用 `gdtv_proxy.mjs` 提供的 `http://127.0.0.1:8765/gdtv/<code>.m3u8` 入口（仅本机可播）。`local_update.py` 通过 `GDTV_CHANNELS` 写入 CURATED（17 个广东台频道，不含南方购物），并对本机代理 URL 放宽 HTTP 探测超时；`REQUIRED_ALIAS` 允许用“广东民生”匹配旧名“广东公共”。

## 标准操作流程

### 1. 立即运行一次更新

```bash
cd "e:/Users/QDL/Desktop/迈戈系统说明书/IPTV-Free-24H"
python local_update.py          # 约 13~15 分钟；或直接运行 run_update.bat
```

也可通过计划任务触发（会写日志到 `logs/update.log`）：

```powershell
Start-ScheduledTask -TaskName "IPTV-Free-24H-LocalUpdate"
```

脚本结束后会自动 `git commit` 并 `git push origin main`。

### 2. 查看运行状态（不重跑）

- 本地：`IPTV-Free-24H\report.json`（字段：`updated_at_cn`、`channels`、`lines`、`required_ok`、`required_total`、`missing`、`required[]`）与 `STATUS.md`
- 日志末尾：`Get-Content IPTV-Free-24H\logs\update.log -Tail 30`
- 计划任务：`Get-ScheduledTask -TaskName "IPTV-Free-24H-LocalUpdate"`、`Get-ScheduledTaskInfo -TaskName "IPTV-Free-24H-LocalUpdate"`
- 校验仓库是否干净：`cd IPTV-Free-24H && git status --short && git log --oneline -3`
- 校验远端：通过代理 `curl -x http://127.0.0.1:7897 https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/STATUS.md`

### 3. 修改/重新注册每日任务

```powershell
cd "e:\Users\QDL\Desktop\迈戈系统说明书\IPTV-Free-24H"
powershell -ExecutionPolicy Bypass -File .\install_daily_task.ps1          # 默认每天 08:00
powershell -ExecutionPolicy Bypass -File .\install_daily_task.ps1 -At "09:30"
```

注意：`.ps1` 若含中文必须保存为 **UTF-8 with BOM**，否则 Windows PowerShell 5.1 会报解析错误。

### 3.1 GDTV 本地解析服务（广东台短效 token）

- 安装/自启：`powershell -ExecutionPolicy Bypass -File .\install_gdtv_task.ps1`（任务 `IPTV-GDTV-Resolver`，登录自启）。
- 立即启动：`Start-ScheduledTask -TaskName "IPTV-GDTV-Resolver"` 或运行 `start_gdtv_proxy.vbs` / `run_gdtv_proxy.bat`。
- 状态检查：`curl http://127.0.0.1:8765/health`、`curl http://127.0.0.1:8765/gdtv/channels.json`、`curl http://127.0.0.1:8765/gdtv/playlist.m3u`；日志 `logs\gdtv_proxy.log`。
- 单频道验证：`ffprobe -v error -extension_picky 0 -user_agent "Mozilla/5.0" -rw_timeout 30000000 -select_streams v:0 -show_entries stream=codec_name,width,height -of csv=p=0 "http://127.0.0.1:8765/gdtv/gdzj.m3u8"`。
- 说明：服务用无头 Chrome/Edge 访问 gdtv.cn 详情页并捕获最新 `playUrl`，30 秒缓存后自动刷新；`/gdtv/<code>.m3u8` 由服务端拉取并返回最新 m3u8 内容（不返回 302，避免播放器缓存短效跳转地址）。需要本机 Node.js 和 Chrome/Edge（`CHROME_PATH` 可覆盖）。播放列表中的 `127.0.0.1` 线路在其他设备上不可用。

### 4. 新增或替换直播源

- 已抽帧核验的稳定源：编辑 `local_update.py` 的 `CURATED` 列表。
- 公开列表上游：编辑 `UPSTREAM`。**注意**：`xJEYDAin` 的大列表会引入 1000+ 噪声候选（本地测试由 656 增至 1831 条，耗时翻倍），已移除；如需加入请先评估数量。
- 名称归一化：`canon_name()`（已保护“大湾区卫视（海外版）”，并识别广东公共/广东民生）；catvod 分组映射：`catvod_group()` / `parse_catvod()`；缓存占位判定：`CATVOD_PHASH` + `catvod_is_placeholder()`。
- 广东台 GDTV：修改 `gdtv_proxy.mjs` 的 `CHANNELS`（code/pk/name）与 `local_update.py` 的 `GDTV_CHANNELS` 保持一致；pk 来源 `https://gdtv-api.gdtv.cn/api/tv/v2/tvChannel?category=0`（需签名）或浏览器捕获。
- 修改后至少本地跑通一次，或至少用 `python -m py_compile local_update.py` 并手工验证新增 URL（ffprobe + 抽帧）。

### 5. 修改分组顺序 / 排序

- 分组顺序：`GROUP_ORDER`、`EN_GROUPS`、`gkey()`
- CCTV 序号：`cctv_rank()`（`natkey()` 处理一般数字）
- 修改后重跑生成脚本（或调用 `local_update.py` 的相关函数），抽查：
  - `grep '^#EXTINF' playlist.m3u | head` 分组顺序
  - 央视频道顺序应为 `CCTV-1 综合 … CCTV-17 农业农村`，之后才是 4K/8K/CGTN

### 6. 同步 Skill 脚本备份

仓库里的 `local_update.py` / `gdtv_proxy.mjs` / `run_update.bat` / `install_daily_task.ps1` / `run_gdtv_proxy.bat` / `start_gdtv_proxy.vbs` / `install_gdtv_task.ps1` 更新后，同步到本 Skill 的 `scripts\`，并把本 Skill 同步到仓库 `skills\iptv-playlist-maintenance\` 后推送。

## 交付前验证清单

1. `python -m py_compile local_update.py` 通过；
2. `report.json` 中 `required_total == 41`，`channels`、`lines` 合理（当前基线 524 频道 / 576 线路，37/41 正常，缺失 4 项：凤凰卫视香港台、港台电视32、澳门澳视澳门、广东经济科教）；
3. 播放列表可被解析：EXTINF 数与 URL 数匹配，无 `#EXTINF` 后缺 URL；
4. 分组顺序为新的 7 级顺序，CCTV 序号为 1~17 自然顺序；
5. 本地根目录两份 M3U 与仓库内一致；
6. `git status` 干净，远端 `STATUS.md`/`playlist.m3u` 已更新（raw 链接可用）；
7. 确认 `.github/workflows` 不存在、计划任务为 Ready 且 NextRunTime 正确。

## 常见问题速查

- **catvod 全部返回 catvod Logo / 无法播放**：令牌被限流后 `live.catvod.com` 会 302 到 `https://www.catvod.com/backup.m3u8`（占位视频）；LR 中继流不可用，仅 `fx:` 解码出的直连 URL 可用。详见 `references/project-context.md`。
- **ffprobe 对 indevs 源报错**：分片是 MPEG-TS 但后缀 `.jpg`，需加 `-extension_picky 0`；VLC/ExoPlayer 可播，严格 FFmpeg 播放器可能报错。
- **restream 403**：`31.43.191.125:8080` 高频请求会临时 403/5xx，脚本保留备用线路，稍后重试。
- **GDTV 频道 403 / 无法播放**：gdtv.cn 官方 m3u8 的 `t_token` 只有约 2 分钟有效期；确认 `http://127.0.0.1:8765/health` 正常、任务 `IPTV-GDTV-Resolver` 在运行、Chrome/Edge 可用，并查看 `logs\gdtv_proxy.log`；不要把官方直链直接写入 M3U。
- **git push 失败**：确认代理 `127.0.0.1:7897` 在线，`GCM_INTERACTIVE=never git -c http.proxy=http://127.0.0.1:7897 push origin main` 可手动测试；凭据来自 Windows 凭据管理器，不要重新生成/写入 token。
- **计划任务没跑/中文乱码**：检查 `logs\update.log`；`.ps1` 必须是 UTF-8 BOM；`run_update.bat` 已设置 `chcp 65001` 与 `PYTHONUTF8=1`。
- **详情与历史经验**：读取本目录 `references/project-context.md`。
