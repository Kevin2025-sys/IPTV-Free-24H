---
name: "iptv-playlist-maintenance"
description: "本机每日更新并推送 IPTV-24h 播放列表：源检测、去占位/失效、分组排序、GitHub 推送与计划任务排错。当用户要求更新/补充/修复 IPTV 直播源、检查 STATUS/report.json 或调整分组排序时使用。"
---

# IPTV-24h 直播源维护 Skill

## 适用场景

当用户提出以下需求时使用本 Skill：

- 更新、补充、修复 IPTV 直播源 / M3U 播放列表（央视、港澳台、广东、卫视、英文台等）
- 检查每日更新是否正常（STATUS.md / report.json / 计划任务 / GitHub 是否更新）
- 调整频道分组顺序、CCTV 序号排序、必需频道检查清单
- 处理直播源验证失败、播放器兼容性、GitHub 推送失败等问题
- 将本地更新结果同步到 GitHub 仓库 `Kevin2025-sys/IPTV-24h`

## 关键路径与资产

| 资产 | 路径 / 位置 |
|---|---|
| 工作区根目录 | `<workspace>` |
| 本地 Git 仓库（脚本主目录） | `<workspace>\IPTV-24h` |
| GitHub 仓库 | `https://github.com/Kevin2025-sys/IPTV-Free-24H`（分支 `main`） |
| 更新主脚本 | `IPTV-24h\local_update.py` |
| GDTV 公网解析中继源码 | `IPTV-24h\gdtv_cloud\`（Node.js 20 FunctionWeb：`server.mjs`、`signer.mjs`、`vendor_w.js`、`build.sh`、`run.sh`） |
| GDTV 公网解析中继地址 | `https://37rgxrlbwv370sk6f1s.traesite.cn`（`/health`、`/gdtv/channels.json`、`/gdtv/<code>.m3u8`） |
| 计划任务启动脚本 | `IPTV-24h\run_update.bat` |
| 计划任务注册脚本 | `IPTV-24h\install_daily_task.ps1` |
| 本机计划任务 | `IPTV-24h-LocalUpdate`（每天凌晨 03:00，错过后开机补跑）；原本地 GDTV 任务 `IPTV-GDTV-Resolver` 已删除 | 
| 运行日志 | `IPTV-24h\logs\update.log` |
| 本地订阅文件（脚本自动同步） | 根目录 `IPTV可用播放列表_精选.m3u`、`IPTV可用播放列表_全部线路.m3u`、`STATUS.md`、`report.json` |
| 历史交付文档（非脚本更新） | 根目录 `IPTV直播源检测明细.xlsx`、`IPTV源整理报告.html` |
| Skill 自带脚本备份 | 本目录 `scripts\`（与仓库主脚本保持一致） |
| 深搜补充源种子 | `IPTV-24h\seeds\extra.m3u`（2026-12-30 深搜实测通过线路，作为基线每轮复测） |
| 更新日志 | `IPTV-24h\CHANGELOG.md`（每次运行自动追加：规模、必需频道、新增/消失频道），README 顶部统计块同步更新；GitHub Release 说明从该文件摘取 |
| 每轮上游候选源 | `local_update.py` 的 `UPSTREAM`：iptv-org cn/hk/mo/tw、MyTVB-live-sources、Free-TV、vbskycn/iptv、suxuang/myIPTV（后两者为 2026-12-30 深搜筛出，suxuang 每轮限 400 条） |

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
6. **只保留本轮实测通过线路，禁止保留未验证旧线路**：用户明确要求“不得有黑屏、超时等无法播放”；每轮 `local_update.py` 重新探测全部候选（含上一版），最终只输出本轮 `probe()` 通过的线路；本机/内网地址（`127.0.0.1`、`localhost`、`192.168.*`、`10.*`）直接拒绝，已知失效/占位主机（`epg.pw`、`jdshipin`、`freetv.fun`、`163189.xyz`、`files4.ott.pm` 等）强制剔除；无法验证的频道记录到 `missing` 并继续重试补源。
7. **Git 推送**：使用本机已保存的 Git Credential Manager 凭据（`GCM_INTERACTIVE=never`）；访问 GitHub 时优先走本机代理 `http://127.0.0.1:7897`，失败回退直连。不要把 token 写进脚本、URL 或仓库。
8. **不要破坏本地交付文件**：`local_update.py` 结束会自动把 `playlist.m3u` / `playlist_all.m3u` / `STATUS.md` / `report.json` 复制到工作区根目录并 commit+push；手工修改时保持两边一致。
9. **广东台（GDTV）官方流必须走公网解析中继，禁止本机地址**：gdtv.cn 的 m3u8 带约 2 分钟短效 `t_token`，不能把官方直链写进静态播放列表；统一用公网 FunctionWeb 中继 `https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/<code>.m3u8`（源码 `IPTV-24h\gdtv_cloud\`，由 Trae deployment 部署）。服务端使用官方前端 WASM 签名器（`vendor_w.js`，在 Node `vm` 中加 Window/Location/HTMLElement 垫片）→ `getParam` → 官方 WebSocket `wss://tcdn-ws.itouchtv.cn:3800/connect` 发送 `{route:"getwsparam",message:node}` 取 `wsnode` → tvChannel 接口先发 `OPTIONS` 预检取 `acw_tc` Cookie、携带 Cookie 与 `Origin/Referer` 发起 GET 才能拿到有效长 token → 拉取 m3u8 并把相对分片地址补全为绝对 URL（如广东台纪录片）→ 返回 200 m3u8 内容，`Cache-Control: no-store`，缓存 token 60 秒。`local_update.py` 通过 `GDTV_CHANNELS` 写入 CURATED（17 个广东台频道，不含南方购物），`GDTV_PROXY` 默认公网地址（可用环境变量 `IPTV_GDTV_PROXY` 覆盖，但禁止设为 `127.0.0.1`）；`REQUIRED_ALIAS` 允许用“广东民生”匹配旧名“广东公共”。

## 标准操作流程

### 1. 立即运行一次更新

```bash
cd "<workspace>/IPTV-24h"
python local_update.py          # 约 13~15 分钟；或直接运行 run_update.bat
```

也可通过计划任务触发（会写日志到 `logs/update.log`）：

```powershell
Start-ScheduledTask -TaskName "IPTV-24h-LocalUpdate"
```

脚本结束后会自动 `git commit` 并 `git push origin main`。

### 2. 查看运行状态（不重跑）

- 本地：`IPTV-24h\report.json`（字段：`updated_at_cn`、`channels`、`lines`、`required_ok`、`required_total`、`missing`、`required[]`）与 `STATUS.md`
- 日志末尾：`Get-Content IPTV-24h\logs\update.log -Tail 30`
- 计划任务：`Get-ScheduledTask -TaskName "IPTV-24h-LocalUpdate"`、`Get-ScheduledTaskInfo -TaskName "IPTV-24h-LocalUpdate"`
- 校验仓库是否干净：`cd IPTV-24h && git status --short && git log --oneline -3`
- 校验远端：通过代理 `curl -x http://127.0.0.1:7897 https://raw.githubusercontent.com/Kevin2025-sys/IPTV-Free-24H/main/STATUS.md`

### 3. 修改/重新注册每日任务

```powershell
cd "<workspace>\IPTV-24h"
powershell -ExecutionPolicy Bypass -File .\install_daily_task.ps1          # 默认每天凌晨 03:00
powershell -ExecutionPolicy Bypass -File .\install_daily_task.ps1 -At "02:30"
```

注意：`.ps1` 若含中文必须保存为 **UTF-8 with BOM**，否则 Windows PowerShell 5.1 会报解析错误。

### 3.1 GDTV 公网解析中继（广东台短效 token，多终端可访问）

- 状态检查：`curl https://37rgxrlbwv370sk6f1s.traesite.cn/health`、`curl https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/channels.json`。
- 单频道验证：`ffprobe -v error -extension_picky 0 -user_agent "Mozilla/5.0" -rw_timeout 30000000 -select_streams v:0 -show_entries stream=codec_name,width,height -of csv=p=0 "https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdzj.m3u8"`。
- 17 路批量验证：循环 `GDTV_CHANNELS` 请求公网 `/gdtv/<code>.m3u8` 检查 HTTP 200、`#EXTM3U`、分片可访问。
- 说明：中继由 Trae deployment 部署为 FunctionWeb（Node.js 20，站点 `gdtv-relay`/站点 ID `37rgxrlbwv370sk6f1s`，公开访问，单站点 QPS 100、出流量 10GB/天）；m3u8 内的分片地址指向官方 CDN，由播放器直接拉取，不经过中转；服务只在每次 m3u8 刷新时代理小文本，支持任意终端访问；不再需要本机常驻服务/计划任务/浏览器。
- 澳门莲花卫视（2026-12-25 新增）：官网首页 `iframe#onlive` → `cloud.quklive.com` 直播间页 → `play-*.quklive.com/live/<room>.m3u8?token=&auth_key=`；中继 `/lotus/live.m3u8` 每次解析官网并把相对分片补全为绝对地址，返回 200 清单（1080p，普通播放器 UA 可直连分片，中继只走清单流量）。源码 `gdtv_cloud/lotus.mjs`。
- 引用项目 `akiralereal/iptv`（2026-12-25 实测结论）：其静态 `IPTV.m3u`/`IPTV-overseas.m3u` 只含国际台，未覆盖本清单缺口；凤凰秀凤凰香港（`api.fengshows.cn` 游客 `live_qa=hd` 可拿到签名 FLV，但 `dispatch.fengshows.cn:8484` 在本网被重置）、澳广视澳视澳门（`www.tdm.com.mo/api/v1/common/get-domain` 与 live3/live5 在本网全部超时，仅代理可用）、香港卫视（`hkstv.tv` 官方 HLS 可达但仅接受 VLC/浏览器 UA，ExoPlayer/okhttp 一律 403，直链无法满足多终端）均未收录；GDTV 频道表与该仓库一致，无额外广东台。
- 重新部署：修改 `gdtv_cloud\signer.mjs` 或 `server.mjs` 后，把 `gdtv_cloud\` 中 `package.json`、`package-lock.json`、`server.mjs`、`signer.mjs`、`vendor_w.js`、`build.sh`、`run.sh` 复制到系统临时目录的独立源目录（保留脚本可执行权限），写 `execution-config.json`（`schema_version:1`，build/runtime 均为 `nodejs20`，build script `build.sh`、output_dir `dist`、start_script `run.sh`、port `8000`），用 Trae deployment CLI 在站点 `37rgxrlbwv370sk6f1s` 上创建 FunctionWeb 部署并等待终态成功；同站点只保留一个 active 部署。

### 4. 新增或替换直播源

- 已抽帧核验的稳定源：编辑 `local_update.py` 的 `CURATED` 列表。
- 公开列表上游：编辑 `UPSTREAM`。**注意**：`xJEYDAin` 的大列表会引入 1000+ 噪声候选（本地测试由 656 增至 1831 条，耗时翻倍），已移除；如需加入请先评估数量。
- 名称归一化：`canon_name()`（已保护“大湾区卫视（海外版）”，并识别广东公共/广东民生）；catvod 分组映射：`catvod_group()` / `parse_catvod()`；缓存占位判定：`CATVOD_PHASH` + `catvod_is_placeholder()`。
- 广东台 GDTV：修改 `gdtv_cloud\signer.mjs` 的 `CHANNELS`（code/pk/name）与 `local_update.py` 的 `GDTV_CHANNELS` 保持一致后重新部署中继；pk 来源 `https://gdtv-api.gdtv.cn/api/tv/v2/tvChannel?category=0`（需签名）或官方页面缓存。
- 修改后至少本地跑通一次，或至少用 `python -m py_compile local_update.py` 并手工验证新增 URL（ffprobe + 抽帧）。

### 5. 修改分组顺序 / 排序

- 分组顺序：`GROUP_ORDER`、`EN_GROUPS`、`gkey()`
- CCTV 序号：`cctv_rank()`（`natkey()` 处理一般数字）
- 修改后重跑生成脚本（或调用 `local_update.py` 的相关函数），抽查：
  - `grep '^#EXTINF' playlist.m3u | head` 分组顺序
  - 央视频道顺序应为 `CCTV-1 综合 … CCTV-17 农业农村`，之后才是 4K/8K/CGTN

### 6. 同步 Skill 脚本备份

仓库里的 `local_update.py` / `run_update.bat` / `install_daily_task.ps1` 更新后，同步到本 Skill 的 `scripts\`，并把本 Skill 同步到仓库 `skills\iptv-playlist-maintenance\` 后推送；`gdtv_cloud\` 源码以仓库为准，Skill 仅记录部署说明。

## 交付前验证清单

1. `python -m py_compile local_update.py` 通过；
2. `report.json` 中 `required_total == 41`，`channels`、`lines` 与本轮实测结果一致（检查 `missing`；不得用未验证旧线路凑数）；
3. 播放列表可被解析：EXTINF 数与 URL 数匹配，无 `#EXTINF` 后缺 URL；`grep -E '127\\.0\\.0\\.1|localhost' playlist.m3u playlist_all.m3u` 无输出（禁止本机地址）；
4. 分组顺序为新的 7 级顺序，CCTV 序号为 1~17 自然顺序；
5. 本地根目录两份 M3U 与仓库内一致；
6. `git status` 干净，远端 `STATUS.md`/`playlist.m3u` 已更新（raw 链接可用）；
7. 确认 `.github/workflows` 不存在、计划任务为 Ready 且 NextRunTime 正确。

## 常见问题速查

- **catvod 全部返回 catvod Logo / 无法播放**：令牌被限流后 `live.catvod.com` 会 302 到 `https://www.catvod.com/backup.m3u8`（占位视频）；LR 中继流不可用，仅 `fx:` 解码出的直连 URL 可用。详见 `references/project-context.md`。
- **ffprobe 对 indevs 源报错**：分片是 MPEG-TS 但后缀 `.jpg`，需加 `-extension_picky 0`；VLC/ExoPlayer 可播，严格 FFmpeg 播放器可能报错。
- **restream 403/超时**：`31.43.191.125:8080` 高频请求会临时 403/5xx/timeout；`local_update.py` 对 restream 中转失败会自动等待 1.2 秒重试一次（catvod 源重试一次）；若仍失败会剔除该线路并在下一轮继续尝试，避免假可用。
- **GDTV 频道 403 / 502 / 无法播放**：确认公网中继 `https://37rgxrlbwv370sk6f1s.traesite.cn/health` 正常，再单测 `/gdtv/gdzj.m3u8` 是否 200 且含分片地址；若中继异常，检查 `gdtv_cloud` 部署日志并按 3.1 重新部署。纯 Node 复现官方 token 时必须同时满足：WASM 签名器 VM 垫片、`getParam` → WebSocket `wsnode`、tvChannel 先 `OPTIONS` 拿 `acw_tc` Cookie 再 GET 且带 `Origin: https://www.gdtv.cn` 与详情页 Referer；缺少预检/Cookie 会返回 200 但只有约 160 字符的无效短 token（CDN 403）。上游 m3u8 若出现相对分片路径（广东台纪录片），必须按上游地址转为绝对 URL。不要把本机 `127.0.0.1` 入口或官方短效直链写入 M3U。
- **git push 失败**：确认代理 `127.0.0.1:7897` 在线，`GCM_INTERACTIVE=never git -c http.proxy=http://127.0.0.1:7897 push origin main` 可手动测试；凭据来自 Windows 凭据管理器，不要重新生成/写入 token。
- **计划任务没跑/中文乱码**：检查 `logs\update.log`；`.ps1` 必须是 UTF-8 BOM；`run_update.bat` 已设置 `chcp 65001` 与 `PYTHONUTF8=1`。
- **详情与历史经验**：读取本目录 `references/project-context.md`。

## 多机协同与内网源（2026-12-25 更新）

- **更新前必须先同步远端**：`local_update.py` 启动时执行 `git fetch origin main`；落后则 `git merge --ff-only` 快进后再更新；若本地与远端分叉（两台电脑同时更新），置位 `PUSH_BLOCKED`，本轮只更新本地文件、不推送，绝不强推覆盖。
- **基线来源改为本地文件**：`SOURCES = [local playlist.m3u, local playlist_all.m3u, interface(192.168.3.60:1905)]`。避免网络受限（raw.githubusercontent.com 被阻断）时丢失基线；若本地基线与内网源都取不到候选，脚本中止（退出码 4），不写空列表。
- **内网线路跳过实测、原样保留**：`192.168.*`、`10.*`、`127.*`、`169.254.*` 视为内网。内网订阅源可达时才实测；不可达（本机不在该局域网）时给这些线路打 `reason=lan_skipped`，`ok=True` 保留，写入 `x-origin="LAN"`、`x-note="仅局域网可播"`、名称加 `【内网】`，并在 `STATUS.md`/`report.json` 标记 `🏠 内网未测`（`required_unverified` 计数），不得因探测失败而误删。
- **排序与筛选**：`line_rank` 中公网优先（`1 if is_lan else 0`），因此内网线路不会顶掉已验证的公网线路；占位指纹检测只依赖实测分片哈希，内网跳过项不参与。
- **网络受限时的同步替代方案**：github.com 被阻断但 api.github.com 可用时，可 `git remote add mirror https://gh-proxy.com/https://github.com/Kevin2025-sys/IPTV-Free-24H.git` 后 `git fetch mirror main` 并 `git merge --ff-only mirror/main` 同步；推送仍需 github.com 可达（镜像只读）。
