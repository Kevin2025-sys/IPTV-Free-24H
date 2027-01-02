# IPTV-24h 运行状态

- 最近检测：2027-01-02 16:30 北京时间
- 本次结果：频道 **496** 个 ｜ 线路 **539** 条（均为公网线路）
- 必需清单：**41** 项，正常 **33** 项，缺失 **8** 项
- 运行方式：本机每日定时更新脚本 local_update.py，仅输出本轮实测通过的线路，更新后自动推送 GitHub
- 内网源：已按用户要求取消，`192.168.*` / `10.*` / 回环地址不再合并进清单。
- 实测优先级：可播放（ffprobe 可解码 + 首帧非占位）> 响应速度 > 分辨率清晰度。

> 本文件由 local_update.py 自动生成，检查清单逐个列出全部频道的实测状态。

## 分组统计

| 分组 | 频道数 |
|---|---:|
| 央视频道 | 47 |
| 港澳台频道 | 9 |
| 广东频道 | 16 |
| 卫视频道 | 26 |
| 地方频道 | 73 |
| 影视剧场 | 6 |
| 英文台 | 18 |
| 少儿动画 | 2 |
| 纪实景观 | 31 |
| 其他频道 | 268 |

## 必需频道检查清单

| 分组 | 频道 | 状态 | 分辨率 | 来源 | 主线路 |
|---|---|---|---|---|---|
| 央视频道 | CCTV-1 综合 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-1-HQ/G_CCTV-1-HQ.m3u8 |
| 央视频道 | CCTV-2 财经 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-2-HQ/G_CCTV-2-HQ.m3u8 |
| 央视频道 | CCTV-3 综艺 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-3-HQ/G_CCTV-3-HQ.m3u8 |
| 央视频道 | CCTV-4 中文国际 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-4-HQ/G_CCTV-4-HQ.m3u8 |
| 央视频道 | CCTV-5 体育 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-5-HQ/G_CCTV-5-HQ.m3u8 |
| 央视频道 | CCTV-6 电影 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-6-HQ/G_CCTV-6-HQ.m3u8 |
| 央视频道 | CCTV-7 国防军事 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-7-HQ/G_CCTV-7-HQ.m3u8 |
| 央视频道 | CCTV-8 电视剧 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-8-HQ/G_CCTV-8-HQ.m3u8 |
| 央视频道 | CCTV-9 纪录 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-9-HQ/G_CCTV-9-HQ.m3u8 |
| 央视频道 | CCTV-10 科教 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-10-HQ/G_CCTV-10-HQ.m3u8 |
| 央视频道 | CCTV-11 戏曲 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-11-HQ/G_CCTV-11-HQ.m3u8 |
| 央视频道 | CCTV-12 社会与法 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-12-HQ/G_CCTV-12-HQ.m3u8 |
| 央视频道 | CCTV-13 新闻 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-13-HQ/G_CCTV-13-HQ.m3u8 |
| 央视频道 | CCTV-14 少儿 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-14-HQ/G_CCTV-14-HQ.m3u8 |
| 央视频道 | CCTV-15 音乐 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-15-HQ/G_CCTV-15-HQ.m3u8 |
| 央视频道 | CCTV-16 奥林匹克 | ❌ 缺失 | — | — | 未找到可用源 |
| 央视频道 | CCTV-17 农业农村 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-17-HQ/G_CCTV-17-HQ.m3u8 |
| 央视频道 | CCTV-5+ 体育赛事 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-5PLUS/G_CCTV-5PLUS.m3u8 |
| 港澳台频道 | 凤凰卫视中文台 | ❌ 缺失 | — | — | 未找到可用源 |
| 港澳台频道 | 凤凰卫视资讯台 | ❌ 缺失 | — | — | 未找到可用源 |
| 港澳台频道 | 凤凰卫视香港台 | ❌ 缺失 | — | — | 未找到可用源 |
| 港澳台频道 | 翡翠台 | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/fct/ |
| 港澳台频道 | 明珠台 | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/mzt/ |
| 港澳台频道 | 无线新闻台 | ❌ 缺失 | — | — | 未找到可用源 |
| 港澳台频道 | TVB Plus | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/tvbp/ |
| 港澳台频道 | TVB星河 | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/live/tvbxh/ |
| 港澳台频道 | 港台电视31 | ✅ 正常 | 640x360 | 公网 | https://rthktv31-live.akamaized.net/hls/live/2036818/RTHKTV31/master.m3u8 |
| 港澳台频道 | 港台电视32 | ✅ 正常 | 640x360 | 公网 | https://rthktv32-live.akamaized.net/hls/live/2036819/RTHKTV32/master.m3u8 |
| 港澳台频道 | 澳门澳视澳门 | ❌ 缺失 | — | — | 未找到可用源 |
| 广东频道 | 广东卫视 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_GUANGDONG-HQ/G_GUANGDONG-HQ.m3u8 |
| 广东频道 | 深圳卫视 | ✅ 正常 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_SHENZHEN-HQ/G_SHENZHEN-HQ.m3u8 |
| 广东频道 | 广东珠江 | ✅ 正常 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdzj.m3u8 |
| 广东频道 | 广东体育 | ✅ 正常 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdty.m3u8 |
| 广东频道 | 广东新闻 | ✅ 正常 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/xwpd.m3u8 |
| 广东频道 | 广东公共 | ✅ 正常 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdgg.m3u8 |
| 广东频道 | 广东影视 | ✅ 正常 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdys.m3u8 |
| 广东频道 | 广东少儿 | ✅ 正常 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdse.m3u8 |
| 广东频道 | 广东经济科教 | ❌ 缺失 | — | — | 未找到可用源 |
| 广东频道 | 大湾区卫视 | ✅ 正常 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/nfws.m3u8 |
| 广东频道 | 广州综合 | ✅ 正常 | 1280x720 | 公网 | https://tencentplay.gztv.com/live/zonghes.m3u8?txSecret=439b0fd2cf766b363c93a59cbcbe1370&txTime=18d00acf488 |
| 广东频道 | 广州新闻 | ❌ 缺失 | — | — | 未找到可用源 |

## 全部频道状态清单（共 504 项）

| 序号 | 分组 | 频道 | 状态 | 线路数 | 分辨率 | 来源 | 主线路 |
|---:|---|---|---|---:|---|---|---|
| 1 | 央视频道 | CCTV-1 综合 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-1-HQ/G_CCTV-1-HQ.m3u8 |
| 2 | 央视频道 | CCTV-2 财经 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-2-HQ/G_CCTV-2-HQ.m3u8 |
| 3 | 央视频道 | CCTV-3 综艺 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-3-HQ/G_CCTV-3-HQ.m3u8 |
| 4 | 央视频道 | CCTV-4 中文国际 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-4-HQ/G_CCTV-4-HQ.m3u8 |
| 5 | 央视频道 | CCTV-5 体育 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-5-HQ/G_CCTV-5-HQ.m3u8 |
| 6 | 央视频道 | CCTV-5+ 体育赛事 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-5PLUS/G_CCTV-5PLUS.m3u8 |
| 7 | 央视频道 | CCTV-6 HD | ✅ 正常 | 1 | 1280x720 | 公网 | http://69.30.245.50/live/cctv6.m3u8 |
| 8 | 央视频道 | CCTV-6 电影 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-6-HQ/G_CCTV-6-HQ.m3u8 |
| 9 | 央视频道 | CCTV-7 国防军事 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-7-HQ/G_CCTV-7-HQ.m3u8 |
| 10 | 央视频道 | CCTV-8 电视剧 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-8-HQ/G_CCTV-8-HQ.m3u8 |
| 11 | 央视频道 | CCTV-9 纪录 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-9-HQ/G_CCTV-9-HQ.m3u8 |
| 12 | 央视频道 | CCTV-10 科教 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-10-HQ/G_CCTV-10-HQ.m3u8 |
| 13 | 央视频道 | CCTV-11 戏曲 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-11-HQ/G_CCTV-11-HQ.m3u8 |
| 14 | 央视频道 | CCTV-12 社会与法 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-12-HQ/G_CCTV-12-HQ.m3u8 |
| 15 | 央视频道 | CCTV-13 新闻 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-13-HQ/G_CCTV-13-HQ.m3u8 |
| 16 | 央视频道 | CCTV-14 HD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://74.91.26.218:82/live/cctv14hd.m3u8 |
| 17 | 央视频道 | CCTV-14 少儿 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-14-HQ/G_CCTV-14-HQ.m3u8 |
| 18 | 央视频道 | CCTV-15 音乐 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-15-HQ/G_CCTV-15-HQ.m3u8 |
| 19 | 央视频道 | CCTV16 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://173.208.212.130:8181/1080p/cctv16.m3u8 |
| 20 | 央视频道 | CCTV-17 HD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://74.91.26.218:82/live/cctv17hd.m3u8 |
| 21 | 央视频道 | CCTV-17 农业农村 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-17-HQ/G_CCTV-17-HQ.m3u8 |
| 22 | 央视频道 | CCTV-8K HD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://192.151.150.154/live/cctv8k.m3u8 |
| 23 | 央视频道 | CCTV+ 1 (600p) [Not 24/7] | ✅ 正常 | 1 | 426x240 | 公网 | https://cd-live-stream.news.cctvplus.com/live/smil:CHANNEL1.smil/playlist.m3u8 |
| 24 | 央视频道 | CCTV+ 2 | ✅ 正常 | 1 | 426x240 | 公网 | https://cd-live-stream.news.cctvplus.com/live/smil:CHANNEL2.smil/playlist.m3u8 |
| 25 | 央视频道 | CCTV-Billiards | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/ystq.m3u8?auth=testpub |
| 26 | 央视频道 | CCTV-Culture of Quality SD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/ysjp.m3u8?auth=testpub |
| 27 | 央视频道 | CCTV-Golf & Tennis | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/gefwq.m3u8?auth=testpub |
| 28 | 央视频道 | CCTV-Health | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/wsjk.m3u8?auth=testpub |
| 29 | 央视频道 | CCTV-Nostalgia Theater | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/hjjc.m3u8?auth=testpub |
| 30 | 央视频道 | CCTV-Storm Football | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/fyzq.m3u8?auth=testpub |
| 31 | 央视频道 | CCTV-Storm Music | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/fyyy.m3u8?auth=testpub |
| 32 | 央视频道 | CCTV-Storm Theater | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/fyjc.m3u8?auth=testpub |
| 33 | 央视频道 | CCTV-The First Theater | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/dyjc.m3u8?auth=testpub |
| 34 | 央视频道 | CCTV-Weapon & Technology | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/gfjs.m3u8?auth=testpub |
| 35 | 央视频道 | CCTV-Women's Fashion SD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/nxss.m3u8?auth=testpub |
| 36 | 央视频道 | CCTV-World Geography SD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/sjdl.m3u8?auth=testpub |
| 37 | 央视频道 | CGTN | ✅ 正常 | 1 | 1920x1080 | 公网 | https://english-livebkali.cgtn.com/live/encgtn_0.m3u8 |
| 38 | 央视频道 | CGTN Documentary | ✅ 正常 | 1 | 1920x1080 | 公网 | https://english-livebkali.cgtn.com/live/doccgtn_0.m3u8 |
| 39 | 央视频道 | CGTN Español | ✅ 正常 | 1 | 1920x1080 | 公网 | https://espanol-liveali.cgtn.com/hls/LSveOGBaBw41Ea7ukkVAUdKQ220802LSTexu6xAuFH8VZNBLE1ZNEa220802cd/playlist.m3u8 |
| 40 | 央视频道 | CGTN Русский | ✅ 正常 | 1 | 1920x1080 | 公网 | https://russian-liveali.cgtn.com/hls/LSvexABhNipibK5KRuUkvHZ7220802LSTeze9o8tdFXMHsb1VosgoT220802cd/playlist.m3u8 |
| 41 | 央视频道 | CGTN العربية | ✅ 正常 | 1 | 1920x1080 | 公网 | https://arabic-liveali.cgtn.com/hls/LSveq57bErWLinBnxosqjisZ220802LSTefTAS9zc9mpU08y3np9TH220802cd/playlist.m3u8 |
| 42 | 央视频道 | CGTN英语 | ✅ 正常 | 1 | 1280x720 | 公网 | https://0472.org/hls/cgtn.m3u8 |
| 43 | 央视频道 | CGTN西语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://0472.org/hls/cgtnx.m3u8 |
| 44 | 央视频道 | CGTN记录 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://english-livebkali.cgtn.com/live/doccgtn.m3u8 |
| 45 | 央视频道 | CGTN阿语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://0472.org/hls/cgtna.m3u8 |
| 46 | 央视频道 | 央视台球 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://107.150.60.122/live/ystq.m3u8 |
| 47 | 央视频道 | 央视文化精品 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://192.151.150.154/live/ysjp.m3u8 |
| 48 | 港澳台频道 | TVB Plus | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/tvbp/ |
| 49 | 港澳台频道 | TVB星河 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/live/tvbxh/ |
| 50 | 港澳台频道 | WXTV (480p) | ✅ 正常 | 1 | 854x480 | 公网 | https://mobile.ccdntech.com/transcoder/_definst_/vod164_Live/live/chunklist_w1177047531.m3u8 |
| 51 | 港澳台频道 | 明珠台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/mzt/ |
| 52 | 港澳台频道 | 港台电视31 | ✅ 正常 | 1 | 640x360 | 公网 | https://rthktv31-live.akamaized.net/hls/live/2036818/RTHKTV31/master.m3u8 |
| 53 | 港澳台频道 | 港台电视32 | ✅ 正常 | 1 | 640x360 | 公网 | https://rthktv32-live.akamaized.net/hls/live/2036819/RTHKTV32/master.m3u8 |
| 54 | 港澳台频道 | 澳门莲花卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/lotus/live.m3u8 |
| 55 | 港澳台频道 | 翡翠台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/fct/ |
| 56 | 港澳台频道 | 翡翠台 4K | ✅ 正常 | 1 | 3840x2160 | 公网 | https://cdn3.indevs.in/stream/tvb/fct4k/ |
| 57 | 广东频道 | 大湾区卫视 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/nfws.m3u8 |
| 58 | 广东频道 | 大湾区卫视（海外版） | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdgj.m3u8 |
| 59 | 广东频道 | 广东4K超高清 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdzy.m3u8 |
| 60 | 广东频道 | 广东体育 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdty.m3u8 |
| 61 | 广东频道 | 广东卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_GUANGDONG-HQ/G_GUANGDONG-HQ.m3u8 |
| 62 | 广东频道 | 广东台健康 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/health.m3u8 |
| 63 | 广东频道 | 广东台纪录片 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/jilupian.m3u8 |
| 64 | 广东频道 | 广东台经典剧 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/lizhi.m3u8 |
| 65 | 广东频道 | 广东少儿 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdse.m3u8 |
| 66 | 广东频道 | 广东影视 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdys.m3u8 |
| 67 | 广东频道 | 广东新闻 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/xwpd.m3u8 |
| 68 | 广东频道 | 广东民生 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdgg.m3u8 |
| 69 | 广东频道 | 广东珠江 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdzj.m3u8 |
| 70 | 广东频道 | 广东移动 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/ydpd.m3u8 |
| 71 | 广东频道 | 广州综合 | ✅ 正常 | 3 | 1280x720 | 公网 | https://tencentplay.gztv.com/live/zonghes.m3u8?txSecret=439b0fd2cf766b363c93a59cbcbe1370&txTime=18d00acf488 |
| 72 | 广东频道 | 深圳卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_SHENZHEN-HQ/G_SHENZHEN-HQ.m3u8 |
| 73 | 卫视频道 | 【内网】三沙卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/ssws.m3u8?auth=testpub |
| 74 | 卫视频道 | 【内网】江苏卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://sagrad.org:8181/3m1080p/jswshd.m3u8 |
| 75 | 卫视频道 | 【内网】海峡卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://107.150.60.122/live/hxws.m3u8 |
| 76 | 卫视频道 | 【内网】湖北卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://sagrad.org:8181/3m1080p/hbws.m3u8 |
| 77 | 卫视频道 | 东方卫视4K | ✅ 正常 | 1 | 1920x1080 | 公网 | https://bp-resource-dfl.bestv.cn/148/3/video.m3u8 |
| 78 | 卫视频道 | 东森美洲卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.64.72.148/hls/modn/list/2015/playlist.m3u8 |
| 79 | 卫视频道 | 人间卫视 | ✅ 正常 | 3 | 1280x720 | 公网 | http://61.216.67.119:1935/bltvhd/bltv1/chunklist_w1266569526.m3u |
| 80 | 卫视频道 | 兵团卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://107.150.60.122/live/btws.m3u8 |
| 81 | 卫视频道 | 内蒙古卫视 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/NeigMGL/HLSv3-FTA/NeigMGL.m3u8 |
| 82 | 卫视频道 | 农林卫视 | ✅ 正常 | 4 | 1920x1080 | 公网 | https://cdn.jsdelivr.net/gh/Meroser/Media_Coll@main/Meroser.mp4 |
| 83 | 卫视频道 | 北京卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | http://192.151.150.154/live/bjwshd.m3u8 |
| 84 | 卫视频道 | 宁夏卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://107.150.60.122/live/nxws.m3u8 |
| 85 | 卫视频道 | 安徽卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://173.208.212.130:8181/720p/ahws.m3u8 |
| 86 | 卫视频道 | 山东卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://sagrad.org:8181/3m1080p/sdws.m3u8 |
| 87 | 卫视频道 | 延边卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://srs.iyb983.cn:443/video/CYS/index.m3u8 |
| 88 | 卫视频道 | 新疆卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqbv/xjws.m3u8?auth=test20251009 |
| 89 | 卫视频道 | 江西卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://sagrad.org:8181/3m1080p/jxws.m3u8 |
| 90 | 卫视频道 | 河北卫视 | ✅ 正常 | 1 | 3840x2160 | 公网 | https://event.pull.hebtv.com/live/live101.m3u8 |
| 91 | 卫视频道 | 浙江卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/zjwshd.m3u8?auth=testpub |
| 92 | 卫视频道 | 湖南卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/hnwshd.m3u8?auth=testpub |
| 93 | 卫视频道 | 甘肃卫视 | ✅ 正常 | 3 | 1280x720 | 公网 | https://live.gstv.com.cn/live/oxfhvoy.m3u8 |
| 94 | 卫视频道 | 西藏卫视（中文） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://pili-live-hls-zdzz-tv.zzxwcm.cn/zdzz-tv/nqzh.m3u8 |
| 95 | 卫视频道 | 西藏卫视（藏语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.vtibet.cn/live/ZYWS20261016.stream.m3u8 |
| 96 | 卫视频道 | 辽宁卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://sagrad.org:8181/3m1080p/lnws.m3u8 |
| 97 | 卫视频道 | 重庆卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqbv/cqwshd.m3u8?auth=test20251009 |
| 98 | 卫视频道 | 黑龙江卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://idclive.hljtv.com:4430/live/hljws_own.m3u8 |
| 99 | 地方频道 | GRTN生活 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/life.m3u8 |
| 100 | 地方频道 | 东莞新闻综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.sun0769.com/dgrtv1/mp4tv1_800/index.m3u8 |
| 101 | 地方频道 | 云南娱乐 | ✅ 正常 | 1 | 1280x720 | 公网 | https://hwapi.yntv.net/62hdvf/q9vs1b.m3u8 |
| 102 | 地方频道 | 云南都市 | ✅ 正常 | 1 | 1280x720 | 公网 | https://hwapi.yntv.net/62hdvf/rjwt14.m3u8 |
| 103 | 地方频道 | 云霄综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zzyxxw.com:2443/live/xwzh.m3u8 |
| 104 | 地方频道 | 任丘综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/rqtv1/1500k/tzwj_video.m3u8 |
| 105 | 地方频道 | 兰州文旅 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplus.lzr.com.cn/wlpd/HD/live.m3u8 |
| 106 | 地方频道 | 兰州新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplus.lzr.com.cn/xwzh/HD/live.m3u8 |
| 107 | 地方频道 | 兴隆综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/xlzh/1500k/tzwj_video.m3u8 |
| 108 | 地方频道 | 剑阁综合 | ✅ 正常 | 1 | 960x528 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel105549/playlist.m3u8 |
| 109 | 地方频道 | 南京十八·生活 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive2.nbs.cn/hls/5ebd57e4-805b-4afa-a3db-17869e66fd13/index.m3u8 |
| 110 | 地方频道 | 南京文旅纪录 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive.nbs.cn/hls/cf27b244-95c1-4335-b78c-e9aac337f18d/index.m3u8 |
| 111 | 地方频道 | 南京新闻综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive1.nbs.cn/hls/0070b6da-9498-4a82-b76d-814dc663c686/index.m3u8 |
| 112 | 地方频道 | 古县综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://l2fpdktp.live.sxmty.com/live/hls/e4c3b363cc4549788e2d983f403e07db/d99ce1eb686e41b9afc888110bd95aa7.m3u8?zshanxd |
| 113 | 地方频道 | 名山综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://m3u8channel-bx.yunxya.com/nmip-media/channellive/channel104666/playlist.m3u8 |
| 114 | 地方频道 | 嘉佳卡通 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/jjkt.m3u8 |
| 115 | 地方频道 | 天祝综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://play.kankanlive.com/live/1656487214793905.m3u8 |
| 116 | 地方频道 | 太谷新闻综合 | ✅ 正常 | 2 | 1024x768 | 公网 | https://p2.vzan.com/slowlive/596867413819827251/live.m3u8?zbid=1725814272&amp;amp;tpid=1516989100&amp;amp;type=0 |
| 117 | 地方频道 | 宁德文化旅游 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.0593tv.cn/live/d1znvar7tabf.m3u8 |
| 118 | 地方频道 | 宁德新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.0593tv.cn/live/aedcnbnyl2jd.m3u8 |
| 119 | 地方频道 | 宜昌三峡文旅生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplay.ycrmt.cn/sxgd/lysh.m3u8 |
| 120 | 地方频道 | 宜昌三峡综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplay.ycrmt.cn/sxgd/zhpd.m3u8 |
| 121 | 地方频道 | 岭南戏曲 | ✅ 正常 | 1 | 960x540 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/lnxq.m3u8 |
| 122 | 地方频道 | 平泉综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://jwcdnqx.hebyun.com.cn/live/pqzh/1500k/tzwj_video.m3u8 |
| 123 | 地方频道 | 广元公共 | ✅ 正常 | 1 | 1280x720 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel101257/playlist.m3u8 |
| 124 | 地方频道 | 广元综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel100999/playlist.m3u8 |
| 125 | 地方频道 | 广德生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.gdtv.ah.cn/live/newsTV.m3u8 |
| 126 | 地方频道 | 广西国际 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://hlscdn.liangtv.cn/live/0234c48e0bc24fe1b41b9999a253e581/1075ee38e04f490690f6a36a16e09c79.m3u8 |
| 127 | 地方频道 | 延边新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://srs.iybtv.cn/video/YBTV11/index.m3u8 |
| 128 | 地方频道 | 张掖新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://play.kankanlive.com/live/1720583434627241.m3u8 |
| 129 | 地方频道 | 怀仁综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://1yp7hc5p.live.sxmty.com/live/hls/bff8529922344209985b6e49baa9555a/efa2543628fc4a7ea93d3d6c975f77dc-1.m3u8 |
| 130 | 地方频道 | 扬州新闻 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://yztv-wshls.yzbtv.cn/live/8bb.m3u8 |
| 131 | 地方频道 | 扬州民生 | ✅ 正常 | 1 | 1280x720 | 公网 | https://yztv-wshls.yzbtv.cn/live/8bd.m3u8 |
| 132 | 地方频道 | 昌黎综合 | ✅ 正常 | 2 | 1280x720 | 公网 | https://jwcdnqx.hebyun.com.cn/live/clzhpd/1500k/tzwj_video.m3u8?zhebd |
| 133 | 地方频道 | 晋江电视台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.ijjnews.com/jjtv/sd/live.m3u8 |
| 134 | 地方频道 | 普陀电视台 | ✅ 正常 | 1 | 1280x720 | 公网 | https://l.cztvcloud.com/channels/lantian/SXputuo1/720p.m3u8 |
| 135 | 地方频道 | 朝天综合 | ✅ 正常 | 1 | 960x528 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel104601/playlist.m3u8 |
| 136 | 地方频道 | 松原新闻综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream2.jlntv.cn/sytv/sd/live.m3u8 |
| 137 | 地方频道 | 格尔木新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://miku-live-hls-gemwkl-tv.geermurmt.cn/gemwkl-tv/xwzh.m3u8?sign=bd290c67d513b07aa49842b8aedd02c2&t=1876791311 |
| 138 | 地方频道 | 梅州客家生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://livepull.hellohakka.cn/live/ch_kejiashenghuo.m3u8 |
| 139 | 地方频道 | 梨园频道 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://dxtx.hntv.tv/live/lypd.m3u8?txSecret=10c771842a0be59e8b575d765173ec96&txTime=7B923E0A&wsSecret=41543190cdf375f1c |
| 140 | 地方频道 | 武进新闻 | ✅ 正常 | 1 | 720x576 | 公网 | https://live.wjyanghu.com/live/CH1.m3u8 |
| 141 | 地方频道 | 江都频道 | ✅ 正常 | 1 | 1280x720 | 公网 | https://yztv-wshls.yzbtv.cn/live/8c1.m3u8 |
| 142 | 地方频道 | 汾西综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://qmmqvzoz.live.sxmty.com/live/hls/f24f8a390c084386a564074c9260100c/be3fdf07606145739ab2c4b80fe0136a.m3u8?zshanxd |
| 143 | 地方频道 | 津南一套 | ✅ 正常 | 1 | 720x576 | 公网 | http://play.jinnantv.top/live/JNTV1.m3u8?ztianjd |
| 144 | 地方频道 | 海宁新闻综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://p2hs.vzan.com/slowlive/317913155078575177/live.m3u8 |
| 145 | 地方频道 | 清河经济综艺 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/qinghe1/1500k/tzwj_video.m3u8 |
| 146 | 地方频道 | 湖南经视 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://p8.vzan.com/slowlive/415983998730568937/live.m3u8 |
| 147 | 地方频道 | 甘孜综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://m3u8channel.ganzitv.com/nmip-media/channellive/channel1/playlist.m3u8 |
| 148 | 地方频道 | 白城电视台 | ✅ 正常 | 1 | 720x576 | 公网 | https://stream2.jlntv.cn/baicheng1/sd/live.m3u8 |
| 149 | 地方频道 | 石狮新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-new.chinashishi.net/SSTV/sd/live.m3u8 |
| 150 | 地方频道 | 福州生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zohi.tv/video/s10001-fztv-3/index.m3u8 |
| 151 | 地方频道 | 福州综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zohi.tv/video/s10001-fztv-1/index.m3u8 |
| 152 | 地方频道 | 福建综合 | ✅ 正常 | 1 | 640x360 | 公网 | http://8.138.7.223/tv/fjtv1.php?id=fjzh |
| 153 | 地方频道 | 苏州4K | ✅ 正常 | 3 | 3840x2160 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv4k_4k.m3u8 |
| 154 | 地方频道 | 苏州文化生活 | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv3.m3u8 |
| 155 | 地方频道 | 苏州新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv1.m3u8 |
| 156 | 地方频道 | 苏州生活资讯 | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv5.m3u8 |
| 157 | 地方频道 | 苏州电影娱乐 | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv4.m3u8 |
| 158 | 地方频道 | 苏州社会经济 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv2.m3u8 |
| 159 | 地方频道 | 荆门新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.jmtv.com.cn/xwzh/sd/live.m3u8?_upt=341f4b8e1791883036 |
| 160 | 地方频道 | 荥经综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://m3u8channel-yj.yunxya.com/nmip-media/channellive/channel101140/playlist.m3u8 |
| 161 | 地方频道 | 西峰综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://play.kankanlive.com/live/1683944827526991.m3u8 |
| 162 | 地方频道 | 邗江频道 | ✅ 正常 | 1 | 1280x720 | 公网 | https://yztv-wshls.yzbtv.cn/live/8c3.m3u8 |
| 163 | 地方频道 | 邢台生活 | ✅ 正常 | 1 | 1280x720 | 公网 | https://jwcdnqx.hebyun.com.cn/live/xtcsshpd/1500k/tzwj_video.m3u8 |
| 164 | 地方频道 | 邢台综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://jwplay.hebyun.com.cn:443/live/xtsrmtzs/1500k/tzwj_video.m3u8 |
| 165 | 地方频道 | 邯郸公共 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/hdgg/1500k/tzwj_video.m3u8 |
| 166 | 地方频道 | 邯郸新闻 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/hdxwzh/1500k/tzwj_video.m3u8 |
| 167 | 地方频道 | 邯郸科技教育 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/hdkj/1500k/tzwj_video.m3u8 |
| 168 | 地方频道 | 长子综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://www.wxhcgbds.com:8081/channelTv/WXTV_1.m3u8?zshanxd |
| 169 | 地方频道 | 雅安新闻综合 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://m3u8channel.yunxya.com/nmip-media/channellive/channel100028/playlist.m3u8 |
| 170 | 地方频道 | 黑龙江文体 | ✅ 正常 | 1 | 1280x720 | 公网 | https://idclive.hljtv.com:4430/live/hljwy_hd.m3u8 |
| 171 | 地方频道 | 黑龙江都市 | ✅ 正常 | 1 | 1280x720 | 公网 | https://idclive.hljtv.com:4430/live/dushi_hd.m3u8 |
| 172 | 影视剧场 | Action Hollywood | ✅ 正常 | 1 | 640x360 | 公网 | https://cdn-apse1-prod.tsv2.amagi.tv/linear/amg01076-lightningintern-actionhollywood-samsungau/playlist.m3u8 |
| 173 | 影视剧场 | LG 1 Film | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.ads.ottera.tv/playlist.m3u8?network_id=15465&avod=1&coppa=0&td=6&is_lat=[LMT]&dnt=[DNS]&us_privacy=[US_PR |
| 174 | 影视剧场 | LG 1 Spotlight | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.ads.ottera.tv/playlist.m3u8?network_id=13959&avod=1&coppa=0&td=6&is_lat=[LMT]&dnt=[DNS]&us_privacy=[US_PR |
| 175 | 影视剧场 | Mytime Movie | ✅ 正常 | 1 | 640x360 | 公网 | https://appletree-mytimeau-samsung.amagi.tv/playlist.m3u8 |
| 176 | 影视剧场 | SBS Drama | ✅ 正常 | 1 | 1280x720 | 公网 | https://ads.its-newid.net/api/manifest.m3u8?tp=lg_channels&channel_name=sbsk-drama&channel_id=newid_008&mpf=c064f5f4-39a |
| 177 | 影视剧场 | 重温经典 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://8.138.7.223/tv/cwjd.php |
| 178 | 英文台 | 10 Bold | ✅ 正常 | 1 | 854x480 | 公网 | https://dce3793146fef017.mediapackage.us-west-2.amazonaws.com/out/v1/55cdf73af7894775ba6de8f57482b66a/CMAF_HLS/index.m3u |
| 179 | 英文台 | Al Hadath العربية | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.alarabiya.net/alarabiapublish/alhadath.smil/alarabiapublish/alhadath_1080p/chunks.m3u8 |
| 180 | 英文台 | Al Jazeera English | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-hls-web-aje-gcp.thehlive.com/AJE/index.m3u8 |
| 181 | 英文台 | BBC News | ✅ 正常 | 1 | 1280x720 | 公网 | https://vs-hls-push-ww-live.akamaized.net/x=4/i=urn:bbc:pips:service:bbc_news_channel_hd/t=3840/v=pv14/b=5070016/main.m3 |
| 182 | 英文台 | Botflix TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://hls.botflix.tv/tv/index.m3u8 |
| 183 | 英文台 | DW Español Ⓢ | ✅ 正常 | 1 | 1280x720 | 公网 | https://dwamdstream104.akamaized.net/hls/live/2015530/dwstream104/stream04/streamPlaylist.m3u8 |
| 184 | 英文台 | Global News | ✅ 正常 | 2 | 848x480 | 公网 | https://live.corusdigitaldev.com/groupd/live/49a91e7f-1023-430f-8d66-561055f3d0f7/live.isml/.m3u8 |
| 185 | 英文台 | ICI Montreal | ✅ 正常 | 1 | 1280x720 | 公网 | https://amdici.akamaized.net/hls/live/873426/ICI-Live-Stream/master.m3u8 |
| 186 | 英文台 | NOW Rock | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-now90s-samsungnz.amagi.tv/playlist.m3u8 |
| 187 | 英文台 | NTN | ✅ 正常 | 1 | 1280x720 | 公网 | https://cdn15.live-tv.cloud/ua_infinitas_tv/ntn-abr/playlist.m3u8 |
| 188 | 英文台 | Now 80's | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-now80s-samsungnz.amagi.tv/playlist.m3u8 |
| 189 | 英文台 | Now 80s | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-now80s-samsunguk.amagi.tv/playlist.m3u8 |
| 190 | 英文台 | Peer TV South Tyrol | ✅ 正常 | 1 | 1920x1080 | 公网 | https://iptv.peer.biz/live/peertv-en.m3u8 |
| 191 | 英文台 | Russia Today Ⓖ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-glb.rttv.com/live/rtnews/playlist.m3u8 |
| 192 | 英文台 | SABC News | ✅ 正常 | 1 | 426x240 | 公网 | https://sabconetanw.cdn.mangomolo.com/news/smil:news.stream.smil/chunklist_b250000_t64MjQwcA==.m3u8 |
| 193 | 英文台 | Savoir Média | ✅ 正常 | 1 | 640x360 | 公网 | https://hls.savoir.media/live/stream.m3u8 |
| 194 | 英文台 | TRT World | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/test_trt_world_atktv/playlist.m3u8 |
| 195 | 英文台 | ДІМ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/telekanal_dim/playlist.m3u8 |
| 196 | 少儿动画 | Kartoon Channel | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-fnf-samsungaus.amagi.tv/playlist.m3u8 |
| 197 | 少儿动画 | 福州少儿 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zohi.tv/video/s10001-fztv-4/index.m3u8 |
| 198 | 纪实景观 | 三汊河 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/e01482be-9a78-4c14-a76a-250f733fd993/index.m3u8 |
| 199 | 纪实景观 | 五四广场 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/aqdwsgc2022/manifest.m3u8 |
| 200 | 纪实景观 | 五马渡 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive1.nbs.cn/hls/019fe26e-5595-4330-a3be-df72d5e01e6b/index.m3u8 |
| 201 | 纪实景观 | 兵团五师双河影 | ✅ 正常 | 1 | 720x576 | 公网 | https://liveout.btzx.com.cn/62ds9e/6o77s4.m3u8?zxinjd |
| 202 | 纪实景观 | 北极阁 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/157b42cc-93a7-42aa-89e7-0a07452ad4c3/index.m3u8 |
| 203 | 纪实景观 | 南京南站 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/ed208474-9d66-48d1-adfe-55f0d783915c/index.m3u8 |
| 204 | 纪实景观 | 南京眼 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/2496cb32-fa2a-469b-bfd7-2d1991d671d5/index.m3u8 |
| 205 | 纪实景观 | 奥帆中心 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/aqdafzx2022/manifest.m3u8 |
| 206 | 纪实景观 | 快速路大润发方向 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/sxt1/manifest.m3u8 |
| 207 | 纪实景观 | 成都·一号别墅A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao09_2/index.m3u8 |
| 208 | 纪实景观 | 成都·一号别墅B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao10_2/index.m3u8 |
| 209 | 纪实景观 | 成都·成年园A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao01_2/index.m3u8 |
| 210 | 纪实景观 | 成都·成年园B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao02_2/index.m3u8 |
| 211 | 纪实景观 | 成都·母子园A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao07_2/index.m3u8 |
| 212 | 纪实景观 | 成都·母子园B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao08_2/index.m3u8 |
| 213 | 纪实景观 | 石臼湖 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive1.nbs.cn/hls/2a317dc5-f482-48ce-8bad-20a0b33926a3/index.m3u8 |
| 214 | 纪实景观 | 石象路 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://yunlive.nbs.cn/live/mzb_sxl_1/playlist.m3u8 |
| 215 | 纪实景观 | 紫金山 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/aff6d607-073a-4b4b-ab42-2f65f2b9ac4c/index.m3u8 |
| 216 | 纪实景观 | 胶宁高架福州路口 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/sxt3/manifest.m3u8 |
| 217 | 纪实景观 | 胶宁高架银川西路口 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/sxt2/manifest.m3u8 |
| 218 | 纪实景观 | 都江堰·优悠 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao15_2/index.m3u8 |
| 219 | 纪实景观 | 都江堰·吉福A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao11_2/index.m3u8 |
| 220 | 纪实景观 | 都江堰·吉福B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao18_2/index.m3u8 |
| 221 | 纪实景观 | 都江堰·新乔 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao13_2/index.m3u8 |
| 222 | 纪实景观 | 都江堰·春野、秋野 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao20_2/index.m3u8 |
| 223 | 纪实景观 | 都江堰·瑞喜、乔怡A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao12_2/index.m3u8 |
| 224 | 纪实景观 | 都江堰·瑞喜、乔怡B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao16_2/index.m3u8 |
| 225 | 纪实景观 | 都江堰·青灵 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao14_2/index.m3u8 |
| 226 | 纪实景观 | 长江大桥 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/292e69b9-9ca1-4908-bba0-32438dd7c464/index.m3u8 |
| 227 | 纪实景观 | 音乐台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive1.nbs.cn/hls/3c38d3ba-ee74-4b93-933c-da8e1e5418fa/index.m3u8 |
| 228 | 纪实景观 | 鼓楼广场 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/82df63bc-e231-4b84-a277-30f603dd44ca/index.m3u8 |
| 229 | 其他频道 | +Perfil | ✅ 正常 | 1 | 854x480 | 公网 | https://unlimited1-us.dps.live/perfiltv/perfiltv.smil/perfiltv/livestream2/chunks.m3u8 |
| 230 | 其他频道 | 12 Tv Parma | ✅ 正常 | 1 | 960x540 | 公网 | https://5929b138b139d.streamlock.net/12TVParma/livestream/playlist.m3u8 |
| 231 | 其他频道 | 16TV | ✅ 正常 | 1 | 640x360 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/16tv.sdp/playlist.m3u8 |
| 232 | 其他频道 | ABN China | ✅ 正常 | 1 | 640x360 | 公网 | https://mediaserver.abnvideos.com/streams/abnchina.m3u8 |
| 233 | 其他频道 | AM Terni Television | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream9.xdevel.com/video0s976364-1176/stream/playlist.m3u8 |
| 234 | 其他频道 | AMC音乐 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://AMChls.wns.live/hls/stream.m3u8 |
| 235 | 其他频道 | Advocate Broadcasting Network | ✅ 正常 | 1 | 854x480 | 公网 | https://viewmedia7219.bozztv.com/wmedia/viewmedia100/web_045/Stream/playlist.m3u8 |
| 236 | 其他频道 | Aghapy TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://5b622f07944df.streamlock.net/aghapy.tv/aghapy.smil/playlist.m3u8 |
| 237 | 其他频道 | Al Arabiya Business | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.alarabiya.net/alarabiapublish/aswaaq.smil/playlist.m3u8 |
| 238 | 其他频道 | Al Rayyan | ✅ 正常 | 1 | 640x360 | 公网 | https://alrayyancdn.vidgyor.com/pub-noalrayy3pwz0l/liveabr/playlist_dvr.m3u8 |
| 239 | 其他频道 | Al Rayyan Old TV | ✅ 正常 | 1 | 640x360 | 公网 | https://alrayyancdn.vidgyor.com/pub-nooldraybinbdh/liveabr/playlist_dvr.m3u8 |
| 240 | 其他频道 | Al Wousta | ✅ 正常 | 1 | 1920x1080 | 公网 | https://svs.itworkscdn.net/alwoustalive/alwoustatv.smil/playlist.m3u8 |
| 241 | 其他频道 | Alabbassia TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.alabbassia.com/live/alabbassia/index.m3u8 |
| 242 | 其他频道 | AlbKanale Music TV Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://albportal.net/albkanalemusic.m3u8 |
| 243 | 其他频道 | Alert | ✅ 正常 | 1 | 1024x576 | 公网 | https://itv.streams.ovh/ALEERT/ALEERT/playlist.m3u8 |
| 244 | 其他频道 | Alfa Ⓢ | ✅ 正常 | 1 | 1024x576 | 公网 | https://irrtv2.digitacdn.net/live/ott/irrtv/playlist.m3u8?organizationId=229401409&suiteItemId=230439940 |
| 245 | 其他频道 | Alpauno | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/alpaunotv/alpaunotv/playlist.m3u8 |
| 246 | 其他频道 | Angel TV Chinese (720p) | ✅ 正常 | 1 | 1280x720 | 公网 | https://janya-digimix.akamaized.net/vglive-sk-999451/chinese/ngrp:angelchinese_all/playlist.m3u8 |
| 247 | 其他频道 | Anhui TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://restream.pdtvhd.com/memfs/c1cd2ed0-3b2b-4c25-af98-a7fb0b1eb130.m3u8 |
| 248 | 其他频道 | Antena 3 CNN | ✅ 正常 | 1 | 640x360 | 公网 | https://live3vox.antenaplay.ro/a3free/a3free.m3u8 |
| 249 | 其他频道 | Antenna 2 Bergamo | ✅ 正常 | 1 | 1280x720 | 公网 | https://58f12ffd2447a.streamlock.net/Antenna2/livestream/playlist.m3u8 |
| 250 | 其他频道 | Arirang | ✅ 正常 | 1 | 640x360 | 公网 | https://amdlive-ch01-g-ctnd-com.akamaized.net/arirang_1gch/smil:arirang_1gch.smil/playlist.m3u8 |
| 251 | 其他频道 | Aristanis SuperTv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://video2.azotosolutions.com:1936/supertvoristano/supertvoristano/playlist.m3u8 |
| 252 | 其他频道 | Arte Network Orler | ✅ 正常 | 1 | 1280x720 | 公网 | https://tsw.streamingwebtv24.it:1936/artenetwork/artenetwork/playlist.m3u8 |
| 253 | 其他频道 | AsianBox | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/AsianBOX/HLSv3-FTA/AsianBOX.m3u8 |
| 254 | 其他频道 | Astra | ✅ 正常 | 1 | 1920x1080 | 公网 | https://server.gointernet.gr/live/livestream.m3u8 |
| 255 | 其他频道 | Astro 欢喜台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/live/hxt/ |
| 256 | 其他频道 | Auto TV (720p) | ✅ 正常 | 1 | 850x480 | 公网 | https://cdn4.skygo.mn/live/disk1/AutoTV/HLSv3-FTA/AutoTV.m3u8 |
| 257 | 其他频道 | BOM Channel | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/canale6/canale6/playlist.m3u8 |
| 258 | 其他频道 | BTB HD (720p) | ✅ 正常 | 1 | 1600x900 | 公网 | https://emisja.btb.j00r.us/iptv/session/1/live.m3u8 |
| 259 | 其他频道 | BX1 | ✅ 正常 | 1 | 1280x720 | 公网 | https://59959724487e3.streamlock.net/stream/live/playlist.m3u8 |
| 260 | 其他频道 | Bantan | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Popcorn/HLSv3-FTA/Popcorn.m3u8 |
| 261 | 其他频道 | BeJoy.Kids | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.paroledivita.org/bejoy.m3u8 |
| 262 | 其他频道 | Bella e Monella TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58d921499d3d3.streamlock.net/RadioBelllaemonellaTV/livestream/playlist.m3u8 |
| 263 | 其他频道 | Bergamo Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://db142859fd5541b09de25d6507f1f2d3.msvdn.net/live/S17501676/oIxAsgEEA46M/playlist.m3u8?DVR |
| 264 | 其他频道 | Bialogardzka Telewizja Kablowa (1080p) | ✅ 正常 | 1 | 800x450 | 公网 | https://bsmbialogard.pl/live/index.m3u8 |
| 265 | 其他频道 | Bloomberg TV Mongolia HD (720p) | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/BloombergMon/HLSv3-FTA/BloombergMon.m3u8 |
| 266 | 其他频道 | Budapest Európa TV | ✅ 正常 | 1 | 720x576 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/bpetv.sdp/playlist.m3u8 |
| 267 | 其他频道 | C1 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/C1/HLSv3-FTA/C1.m3u8 |
| 268 | 其他频道 | CGNTV Chinese | ✅ 正常 | 1 | 1920x1080 | 公网 | https://d3e05csss9c272.cloudfront.net/out/v1/f0bf71c57581470fb9379f603e8f5d83/CGNWebLiveCN.m3u8 |
| 269 | 其他频道 | CMC TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.cmctv.hr:49998/cmc/live.m3u8 |
| 270 | 其他频道 | CNA 亚洲新闻台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live1.mediadesk.al/cnatvlive.m3u8 |
| 271 | 其他频道 | Cafe Tv 24 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://srvx1.selftv.video/cafe/live/playlist.m3u8 |
| 272 | 其他频道 | Canal 1 | ✅ 正常 | 1 | 1280x720 | 公网 | https://vid.canal1cr.com:3424/multi_live/play_720.m3u8 |
| 273 | 其他频道 | Canal Once | ✅ 正常 | 1 | 1920x1080 | 公网 | https://vivo.canaloncelive.tv/secureoncedos/oncedigital/playlist.m3u8 |
| 274 | 其他频道 | Canale 10 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nrvideo1.newradio.it:1936/desxcerbht/desxcerbht/playlist.m3u8 |
| 275 | 其他频道 | Canale 21 Extra | ✅ 正常 | 1 | 640x360 | 公网 | https://ch21extra-cdn.encoders.immergo.tv/master.m3u8 |
| 276 | 其他频道 | Casa Sanremo Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://router.xdevel.com/video0s975911-633/stream/playlist_dvr.m3u8 |
| 277 | 其他频道 | China Travel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://fastlive.cctvplus.com/out/v1/ca6f9297b7314a63959435028af287fc/index.m3u8 |
| 278 | 其他频道 | Cittaceleste Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://sportitaliaamd.akamaized.net/live/Cittaceleste/hls/A990687F506536598442FC5CD12C97CB78873FBA/index.m3u8 |
| 279 | 其他频道 | CityTV (Belváros Lipótváros) | ✅ 正常 | 1 | 720x576 | 公网 | https://citytv.hu/playlist.m3u8 |
| 280 | 其他频道 | DTV Ⓖ | ✅ 正常 | 1 | 1280x720 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay44_1/livestream002.sdp/playlist.m3u8 |
| 281 | 其他频道 | Di.Tv 80 | ✅ 正常 | 1 | 720x576 | 公网 | https://5f22d76e220e1.streamlock.net/ditv80/ditv80/playlist.m3u8 |
| 282 | 其他频道 | Dragon TV International | ✅ 正常 | 1 | 1920x1080 | 公网 | https://restream.pdtvhd.com/memfs/0b1b95c9-3543-4af9-9fdb-cf45f1602f17.m3u8 |
| 283 | 其他频道 | Enjoy Television | ✅ 正常 | 1 | 1280x720 | 公网 | https://str27.fluid.stream/EnjoyTelevision/livestream/playlist.m3u8 |
| 284 | 其他频道 | Estrella TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://estrellatv-oando.amagi.tv/playlistR1080p.m3u8 |
| 285 | 其他频道 | Euro Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/eurotv/eurotv/playlist.m3u8 |
| 286 | 其他频道 | FehérvárTV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay44_1/HDE046.sdp/playlist.m3u8 |
| 287 | 其他频道 | Folketinget TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdnapi.kaltura.com/p/2158211/sp/327418300/playManifest/entryId/1_24gfa7qq/protocol/https/format/applehttp/a.m3u8 |
| 288 | 其他频道 | France 24 Español | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.france24.com/hls/live/2037220-b/F24_ES_HI_HLS/master_5000.m3u8 |
| 289 | 其他频道 | France 24 法语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.france24.com/hls/live/2037179-b/F24_FR_HI_HLS/master_5000.m3u8 |
| 290 | 其他频道 | France 24 英语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.france24.com/hls/live/2037218-b/F24_EN_HI_HLS/master_5000.m3u8 |
| 291 | 其他频道 | GB News | ✅ 正常 | 1 | 640x360 | 公网 | https://rakutenaa-lightning-gbnews-rakuten-ccoa9.amagi.tv/playlist/rakutenAA-lightning-gbnews-rakuten/playlist.m3u8 |
| 292 | 其他频道 | GO-TV Channel | ✅ 正常 | 1 | 1280x720 | 公网 | https://6zklxkbbdw9b-hls-live.mariatvcdn.it/msmotor/2f759512164fc6fe4acbed6a5648993a.sdp/playlist.m3u8 |
| 293 | 其他频道 | Globo Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://nrvideo1.newradio.it:1936/awrgaebshj/awrgaebshj/playlist.m3u8 |
| 294 | 其他频道 | Gnomi | ✅ 正常 | 1 | 1280x720 | 公网 | https://live.streams.ovh:8081/gnomitv/index.m3u8 |
| 295 | 其他频道 | Good 2 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.streamingfast.net/osmflivech2.m3u8 |
| 296 | 其他频道 | Graham Norton | ✅ 正常 | 1 | 1920x1080 | 公网 | https://amg00654-itv-amg00654c35-rakuten-gb-7598.playouts.now.amagi.tv/playlist1080_p.m3u8 |
| 297 | 其他频道 | Gyöngyös TV | ✅ 正常 | 1 | 720x420 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay44_1/HDE043.sdp/playlist.m3u8 |
| 298 | 其他频道 | Handicap TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://srv.webtvmanager.fr:3697/stream/play.m3u8 |
| 299 | 其他频道 | Hebei TV (540p) | ✅ 正常 | 1 | 960x540 | 公网 | https://restream.pdtvhd.com/memfs/1db8c005-9365-4b32-94a4-3736987b5646.m3u8 |
| 300 | 其他频道 | History Hit | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lds-timeline-rakuten.amagi.tv/1080p-cc/index.m3u8 |
| 301 | 其他频道 | Huda TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://cdn.bestream.io:19360/elfaro1/elfaro1.m3u8 |
| 302 | 其他频道 | Hunan Entertainment Channel | ✅ 正常 | 1 | 1280x720 | 公网 | http://192.151.150.154/live/hnyl.m3u8 |
| 303 | 其他频道 | Hunan Politics & Law Channel | ✅ 正常 | 1 | 1280x720 | 公网 | https://35848-live.hlsplay.aodianyun.com/guangdianyun_35848/tv_channel_348.m3u8?auth_key=1827562234-0-0-3a3362dd1bca568e |
| 304 | 其他频道 | Hír TV | ✅ 正常 | 1 | 1440x1080 | 公网 | https://video11.videa.hu/static/live/8.3754346.2530409.1.0.1.1/index.m3u8 |
| 305 | 其他频道 | Iraq Future Ⓢ | ✅ 正常 | 1 | 854x480 | 公网 | https://viewmedia7219.bozztv.com/wmedia/viewmedia100/web_040/Stream/playlist.m3u8 |
| 306 | 其他频道 | Itage TV | ✅ 正常 | 1 | 854x480 | 公网 | https://viewmedia7219.bozztv.com/wmedia/viewmedia100/web_011/Stream/playlist.m3u8 |
| 307 | 其他频道 | Iunior Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/iuniortv/iuniortv/playlist.m3u8 |
| 308 | 其他频道 | Jilin City Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/7e8474e6daea44ccaa5aa2300191439e/index.m3u8 |
| 309 | 其他频道 | Jilin Lifestyle Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/0a76740c72b74fabae611845aa21e06a/index.m3u8 |
| 310 | 其他频道 | Jilin Movie Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/906341e6f19b4c4bacdc89941eb85d12/index.m3u8 |
| 311 | 其他频道 | Jilin Rural Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/3ffc4824dce54b92be185555923ce382/index.m3u8 |
| 312 | 其他频道 | Kanizsa TV | ✅ 正常 | 1 | 700x400 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/kanizsavtv.sdp/playlist.m3u8 |
| 313 | 其他频道 | Kapos TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay01/broadcast004.sdp/playlist.m3u8 |
| 314 | 其他频道 | Klasik | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdnsk003.panaccess.com/local/Markiza_Klasik/index.m3u8 |
| 315 | 其他频道 | Komáromi Televízió | ✅ 正常 | 1 | 700x400 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay01/HDE017.sdp/playlist.m3u8 |
| 316 | 其他频道 | Kutonen | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-fi.tvkaista.net/kutonen/live.m3u8?src=freetv |
| 317 | 其他频道 | La 8 Mediterráneo | ✅ 正常 | 1 | 1920x1080 | 公网 | https://newscript.gestec-video.com/hls/8TVEVENTOS.m3u8 |
| 318 | 其他频道 | Latina | ✅ 正常 | 1 | 1920x1080 | 公网 | https://redirector.rudo.video/hls-video/567ffde3fa319fadf3419efda25619456231dfea/latina/latina.smil/playlist.m3u8 |
| 319 | 其他频道 | Libertas TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.libertas.tv/memfs/6767a62d-34ce-4756-8df5-0722b0475870.m3u8 |
| 320 | 其他频道 | Love Nature 4K | ✅ 正常 | 1 | 3840x2160 | 公网 | https://pb-ehs1glsha1juy.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-ehs1glsha1juy/f2141f37-1f |
| 321 | 其他频道 | MNB International | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/MNB_World/HLSv3-FTA/MNB_World.m3u8 |
| 322 | 其他频道 | MNB Sport | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.mnb.mn/hls/mnb_sport.stream.m3u8 |
| 323 | 其他频道 | MNB Гэр бүл | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/MNB_Family/HLSv3-FTA/MNB_Family.m3u8 |
| 324 | 其他频道 | MTV Ava | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-fi.tvkaista.net/ava/live.m3u8?src=freetv |
| 325 | 其他频道 | Made in BO | ✅ 正常 | 1 | 1920x1080 | 公网 | https://srvx1.selftv.video/dmchannel/live/playlist.m3u8 |
| 326 | 其他频道 | Malchin TV | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Malchin/HLSv3-FTA/Malchin.m3u8 |
| 327 | 其他频道 | Maria Vision | ✅ 正常 | 1 | 1920x1080 | 公网 | https://1601580044.rsc.cdn77.org/live/_jcn_/amls:CHANNEL_2/playlist.m3u8 |
| 328 | 其他频道 | Markíza | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdnsk003.panaccess.com/local/Markiza/index.m3u8 |
| 329 | 其他频道 | Medjugorje Italia Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/medjugorjeitaliatv/medjugorjeitaliatv/playlist.m3u8 |
| 330 | 其他频道 | Mega | ✅ 正常 | 1 | 1920x1080 | 公网 | https://unlimited2-cl-isp.dps.live/mega/mega.smil/playlist.m3u8 |
| 331 | 其他频道 | Moldova 1 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://v0.trm.md/static/streaming-playlists/hls/9b79338b-1870-4cd7-91d4-0f6ce5cac7ca/master.m3u8 |
| 332 | 其他频道 | Moldova 2 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://v0.trm.md/static/streaming-playlists/hls/d5fafab0-9c37-4746-9e7a-b2d6c0427015/master.m3u8 |
| 333 | 其他频道 | MonacoInfo | ✅ 正常 | 1 | 1920x1080 | 公网 | https://webtv.monacoinfo.com/live/prod/index.m3u8 |
| 334 | 其他频道 | Mongolia Music | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Khugjim/HLSv3-FTA/Khugjim.m3u8 |
| 335 | 其他频道 | Mongolian Plus1 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/VolumePlus/HLSv3-FTA/VolumePlus.m3u8 |
| 336 | 其他频道 | MovieBox | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Moviebox/HLSv3-FTA/Moviebox.m3u8 |
| 337 | 其他频道 | Mystery TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://aenetworks-mysterytv-rakuten.amagi.tv/1080p-vtt/index.m3u8 |
| 338 | 其他频道 | México Travel TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://5ca9af4645e15.streamlock.net/mexicotravel/videomexicotravel/playlist.m3u8 |
| 339 | 其他频道 | NEWS1 | ✅ 正常 | 1 | 1280x720 | 公网 | https://server1.streamssl.com/stream/news1_mid.m3u8 |
| 340 | 其他频道 | NH Nieuws | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rrr.sz.xlcdn.com/?account=nhnieuws&file=live&type=live&service=wowza&protocol=https&output=playlist.m3u8 |
| 341 | 其他频道 | Negocios | ✅ 正常 | 1 | 1280x720 | 公网 | https://streaming013.gestec-video.com/hls/negociostv.m3u8 |
| 342 | 其他频道 | NewTV (1080p) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://1409502578.rsc.cdn77.org/live/stream-1/chunklist.m3u8 |
| 343 | 其他频道 | News 24 Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://tv.balkanweb.com/news24/livestream/playlist.m3u8 |
| 344 | 其他频道 | Nour Al Koddas | ✅ 正常 | 1 | 1920x1080 | 公网 | https://svs.itworkscdn.net/nour1satlive/livestream/playlist.m3u8 |
| 345 | 其他频道 | Nour Al Sharq | ✅ 正常 | 1 | 1920x1080 | 公网 | https://svs.itworkscdn.net/nour8satlive/livestream/playlist.m3u8 |
| 346 | 其他频道 | NourSAT | ✅ 正常 | 1 | 1024x576 | 公网 | https://svs.itworkscdn.net/nour4satlive/livestream/playlist.m3u8 |
| 347 | 其他频道 | Nuova TV Nazionale | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream4.xdevel.com/video0s975955-782/stream/playlist.m3u8 |
| 348 | 其他频道 | När-TV Ⓢ | ✅ 正常 | 1 | 640x360 | 公网 | https://streaming.nartv.fi/live/ngrp:NAR_TV.stream_all/playlist.m3u8 |
| 349 | 其他频道 | OcioNews TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.ocionews.com/ocionews/index.m3u8 |
| 350 | 其他频道 | Onda Tv Sicilia | ✅ 正常 | 1 | 940x560 | 公网 | https://5926fc9c7c5b2.streamlock.net/9040/9040/playlist.m3u8 |
| 351 | 其他频道 | One Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://onechannel.siliconweb.com/one/stream/chunks_dvr.m3u8 |
| 352 | 其他频道 | OnniTV | ✅ 正常 | 1 | 854x480 | 公网 | https://onnitv.digitacdn.net/live/ott/onnitv/playlist.m3u8?organizationId=83459409&suiteItemId=83459780 |
| 353 | 其他频道 | Ora News | ✅ 正常 | 1 | 1280x720 | 公网 | https://live1.mediadesk.al/oranews.m3u8 |
| 354 | 其他频道 | Orler Tv | ✅ 正常 | 1 | 720x410 | 公网 | https://w1.mediastreaming.it/orlertv/livestream/playlist.m3u8 |
| 355 | 其他频道 | Oroszlányi Városi Televízió | ✅ 正常 | 1 | 1280x720 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay01/broadcast002.sdp/playlist.m3u8 |
| 356 | 其他频道 | Pac-12 Insider | ✅ 正常 | 1 | 1920x1080 | 公网 | https://pac12-firetv.amagi.tv/1080p-en-cc/index.m3u8 |
| 357 | 其他频道 | Padre Pio Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://600f07e114306.streamlock.net/PadrePioTV/livestream/playlist.m3u8 |
| 358 | 其他频道 | Parole di Vita | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.paroledivita.org/paroledivita.m3u8 |
| 359 | 其他频道 | Peer TV Südtirol | ✅ 正常 | 1 | 1920x1080 | 公网 | https://iptv.peer.biz/live/peertv.m3u8 |
| 360 | 其他频道 | Peer Tv Alto Adige | ✅ 正常 | 1 | 1920x1080 | 公网 | https://iptv.peer.biz/live/peertv-it.m3u8 |
| 361 | 其他频道 | Pella | ✅ 正常 | 1 | 1280x720 | 公网 | https://video.streams.ovh:1936/pellatv/pellatv/playlist.m3u8 |
| 362 | 其他频道 | Pet Club TV | ✅ 正常 | 1 | 640x360 | 公网 | https://petclub-samsungaus.amagi.tv/playlist.m3u8 |
| 363 | 其他频道 | Praha TV | ✅ 正常 | 1 | 640x360 | 公网 | https://1977134029.rsc.cdn77.org/1977134029/index.m3u8 |
| 364 | 其他频道 | Prima Tv Napoli | ✅ 正常 | 1 | 1280x720 | 公网 | https://57068da1deb21.streamlock.net/primatvnapoli/primatvnapoli/playlist.m3u8 |
| 365 | 其他频道 | PrimaFREE | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/primafree/primafree/playlist.m3u8 |
| 366 | 其他频道 | Primocanale | ✅ 正常 | 1 | 1920x1080 | 公网 | https://msh0203.stream.seeweb.it/live/flv:stream2.sdp/playlist.m3u8 |
| 367 | 其他频道 | Qello Concerts | ✅ 正常 | 1 | 640x360 | 公网 | https://lotus.stingray.com/manifest/qello-qello001-montreal/samsungtvplus/master.m3u8 |
| 368 | 其他频道 | RIK Sat | ✅ 正常 | 1 | 1280x720 | 公网 | https://l3.cloudskep.com/cybcsat/abr/playlist.m3u8 |
| 369 | 其他频道 | RT Arabic（阿语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-arb.rttv.com/dvr/rtarab/playlist_4500Kb.m3u8 |
| 370 | 其他频道 | RT Balkan （塞尔维亚语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-srb.rttv.com/dvr/rtbalkan/playlist_4500Kb.m3u8 |
| 371 | 其他频道 | RT DE（德语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-ger.rttv.com/dvr/rtdeutsch/playlist_4500Kb.m3u8 |
| 372 | 其他频道 | RT Doc-Русский（俄语纪录） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-doc.rttv.com/dvr/rtdru/rtdru1080.m3u8 |
| 373 | 其他频道 | RT Documentary | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-rtd.rttv.com/live/rtdoc/playlist_4500Kb.m3u8 |
| 374 | 其他频道 | RT Documentary（英语纪录） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-rtd.rttv.com/dvr/rtdoc/playlist_4500Kb.m3u8 |
| 375 | 其他频道 | RT Français（法语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-fra.rttv.com/dvr/rtfrance/playlist_4500Kb.m3u8 |
| 376 | 其他频道 | RT News（英语国际） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-glb.rttv.com/dvr/rtnews/playlist_4500Kb.m3u8 |
| 377 | 其他频道 | RTL 102.5 + Plus | ✅ 正常 | 1 | 1920x1080 | 公网 | https://streamcdng14-dd782ed59e2a4e86aabf6fc508674b59.msvdn.net/live/S82929343/cAcsSu4Wecc5/chunklist_b5256000.m3u8 |
| 378 | 其他频道 | RTL Télé Lëtzebuerg | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-edge.rtl.lu/channel1/smil:channel1/playlist.m3u8 |
| 379 | 其他频道 | RTN Napoli | ✅ 正常 | 1 | 1280x720 | 公网 | https://rst2.saiuzwebnetwork.it:8081/saiuz-2/index.m3u8 |
| 380 | 其他频道 | RTV BN | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream2.rtvbn.tv:8080/live_1935/bnstream/index.m3u8 |
| 381 | 其他频道 | Radio Arancia TV | ✅ 正常 | 1 | 1440x810 | 公网 | https://stream3.xdevel.com/video0s975447-164/stream/playlist.m3u8 |
| 382 | 其他频道 | Radio Birikina Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://tvd-bk.fluid.stream/RadioBirikinaTV/livestream/chunklist_w84398277.m3u8 |
| 383 | 其他频道 | Radio Delta 1 TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream6.xdevel.com/video0s976486-1271/stream/playlist.m3u8 |
| 384 | 其他频道 | Radio Ibiza | ✅ 正常 | 1 | 1280x720 | 公网 | https://str48.fluid.stream/RadioIbizaTV/livestream/playlist.m3u8 |
| 385 | 其他频道 | Radio Juke Box TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://5926fc9c7c5b2.streamlock.net/9108/9108/playlist.m3u8 |
| 386 | 其他频道 | Radio Kiss Kiss Italia TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58f12ffd2447a.streamlock.net/KKTV01/livestream/playlist.m3u8 |
| 387 | 其他频道 | Radio Kiss Kiss Napoli TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58f12ffd2447a.streamlock.net/KKTVNapoli/livestream/playlist.m3u8 |
| 388 | 其他频道 | Radio Monte Kronio Tv (R.M.K.) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://648026e87a75e.streamlock.net/rmktv/rmktv/playlist.m3u8 |
| 389 | 其他频道 | Radio Padova TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58d921499d3d3.streamlock.net/RadioPadova/livestream/playlist.m3u8 |
| 390 | 其他频道 | Radio Piter Pan Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://tvd-piter.fluid.stream/RadioPiterpanTV/livestream/chunklist_w1866496033.m3u8 |
| 391 | 其他频道 | Radio Punto Zero TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://58d921499d3d3.streamlock.net/RPZ/livestream/playlist.m3u8 |
| 392 | 其他频道 | Radio Radiosa Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream7.zivoli.it/radiosatv/radiosatv/playlist.m3u8 |
| 393 | 其他频道 | Radio Studio TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream10.xdevel.com/video0s978116-2477/stream/playlist.m3u8 |
| 394 | 其他频道 | Radio Taormina TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream2.xdevel.com/video1s3-7/stream/playlist.m3u8 |
| 395 | 其他频道 | Radio Tivù Azzurra | ✅ 正常 | 1 | 1280x720 | 公网 | https://video.azotosolutions.com:9553/radiotivuazzurralive/radiotivuazzurralive/playlist.m3u8 |
| 396 | 其他频道 | Radio24-IlSole24OreTV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://ilsole24ore-radiovisual.akamaized.net/hls/live/2035302/persidera/master.m3u8 |
| 397 | 其他频道 | Ran Friul | ✅ 正常 | 1 | 1280x720 | 公网 | https://load-balancer.azotosolutions.com/cdnedge34/ranfriul/playlist.m3u8 |
| 398 | 其他频道 | Rete 7 Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.ets-sistemi.it:2020/hls/rete7-live/rete7-live.m3u8 |
| 399 | 其他频道 | Rete Biella Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://sb.top-ix.org/retebiella/streaming/playlist.m3u8 |
| 400 | 其他频道 | Rete Oro Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5926fc9c7c5b2.streamlock.net/9094/9094/playlist.m3u8 |
| 401 | 其他频道 | Rete Sole | ✅ 正常 | 1 | 400x224 | 公网 | https://5926fc9c7c5b2.streamlock.net/9332/9332/playlist.m3u8 |
| 402 | 其他频道 | Rttr | ✅ 正常 | 1 | 1920x1080 | 公网 | https://5f204aff97bee.streamlock.net/RTTRlive/livestream/playlist.m3u8 |
| 403 | 其他频道 | Sat/Sun 18:00-22:00 KST) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.koryocdn.org/sports/index.m3u8 |
| 404 | 其他频道 | Set Tv Cilento | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream1.aswifi.it/settv/live/index.m3u8 |
| 405 | 其他频道 | Seven Channel | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/TV7/HLS-FTA/TV7.m3u8 |
| 406 | 其他频道 | Sfera TV (480p) [Not 24/7] Ⓢ | ✅ 正常 | 1 | 1024x576 | 公网 | https://stream.sferatv.pl/sferatvlive/live.m3u8 |
| 407 | 其他频道 | Sharjah TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.kwikmotion.com/smc1live/smc1tv.smil/playlist.m3u8 |
| 408 | 其他频道 | Sicilia 24 Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/sicilia24/sicilia24/playlist.m3u8 |
| 409 | 其他频道 | Sky Racing 1 | ✅ 正常 | 1 | 1280x720 | 公网 | https://636ffd31f0e12.streamlock.net/RacingStream1/RacingStream1/playlist.m3u8 |
| 410 | 其他频道 | Sky Racing 2 | ✅ 正常 | 1 | 1280x720 | 公网 | https://636ffd31f0e12.streamlock.net/RacingStream2/RacingStream2/playlist.m3u8 |
| 411 | 其他频道 | Smash TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.smashmalta.com/live/webplayer/livestream/1.m3u8 |
| 412 | 其他频道 | SoloTV | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.making.cl/memfs/ee909361-73e9-4e74-8391-5f1b0b8006c2.m3u8 |
| 413 | 其他频道 | SportsGrid | ✅ 正常 | 1 | 1920x1080 | 公网 | https://sportsgrid-tribal.amagi.tv/playlist1080p.m3u8 |
| 414 | 其他频道 | Star | ✅ 正常 | 1 | 1920x1080 | 公网 | https://livestar.siliconweb.com/starvod/star4/star4.m3u8 |
| 415 | 其他频道 | Star International | ✅ 正常 | 1 | 1920x1080 | 公网 | https://livestar.siliconweb.com/starvod/star_int/star_int.m3u8 |
| 416 | 其他频道 | Sundskanalen | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.sundskanalen.se/live/view/index.m3u8 |
| 417 | 其他频道 | Super! | ✅ 正常 | 1 | 1280x720 | 公网 | https://495c5a85d9074f29acffeaea9e0215eb.msvdn.net/super/super_main/super_main_hbbtv/playlist.m3u8 |
| 418 | 其他频道 | Supreme Master TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://lbs-us1.suprememastertv.com/720p.m3u8 |
| 419 | 其他频道 | Syri | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.syritv.al/live/syritv/playlist.m3u8 |
| 420 | 其他频道 | Syros TV1 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://eco.streams.ovh:1936/syrostv1/syrostv1/playlist.m3u8 |
| 421 | 其他频道 | TGS Telegiornale di Sicilia | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream9.xdevel.com/video1s975436-830/stream/playlist.m3u8 |
| 422 | 其他频道 | TLT Molise | ✅ 正常 | 1 | 854x480 | 公网 | https://5f22d76e220e1.streamlock.net/tltmolise/tltmolise/playlist.m3u8 |
| 423 | 其他频道 | TRT EBA Ortaokul | ✅ 正常 | 1 | 1280x720 | 公网 | https://tv-e-okul01.medya.trt.com.tr/master.m3u8 |
| 424 | 其他频道 | TSD Tv Arezzo(Tele San Domenico) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.mariatvcdn.com/tsd/7c59373bfdb38201b9215ff86f0ce6af.sdp/playlist.m3u8 |
| 425 | 其他频道 | TTV News | ✅ 正常 | 1 | 1920x1080 | 公网 | https://hzbq8pjnoxu7ez0.wcetv.com/hls/master-ttvnews.m3u8 |
| 426 | 其他频道 | TV 21 Ⓢ Ⓖ | ✅ 正常 | 1 | 640x360 | 公网 | https://t2.tvmak.com/tv/TV21MK.m3u8?QScgsh2FfM |
| 427 | 其他频道 | TV ASTA (720p) | ✅ 正常 | 1 | 1280x720 | 公网 | https://5cce8c6f0e84c.streamlock.net/LiveCast/smil:PlayStream9.smil/playlist.m3u8 |
| 428 | 其他频道 | TV Brics | ✅ 正常 | 2 | 1920x1080 | 公网 | https://chibrics.mediacdn.ru/cdn/brics/chinese/tracks-v1a1/mono.m3u8 |
| 429 | 其他频道 | TV Cultura | ✅ 正常 | 1 | 960x540 | 公网 | https://player-tvcultura.stream.uol.com.br/live/tvcultura.m3u8 |
| 430 | 其他频道 | TV Jadran | ✅ 正常 | 1 | 1280x720 | 公网 | https://tvjadran.stream.agatin.hr:3412/live/tvjadranlive.m3u8 |
| 431 | 其他频道 | TV Nova | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.agatin.hr:3727/live/tvnovalive.m3u8 |
| 432 | 其他频道 | TV5 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/TV5HD/HLSv3-FTA/TV5HD.m3u8 |
| 433 | 其他频道 | TV7 Békéscsaba | ✅ 正常 | 1 | 640x360 | 公网 | https://stream.y5.hu/stream/stream_bekescsaba/stream.m3u8 |
| 434 | 其他频道 | TV9 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/TV9HD/HLSv3-FTA/TV9HD.m3u8 |
| 435 | 其他频道 | TVK Stella (576p) Ⓢ | ✅ 正常 | 1 | 854x480 | 公网 | https://stream.tvkstella.pl/stella/stella.m3u8 |
| 436 | 其他频道 | TVL (TV Libera Pistoia) | ✅ 正常 | 1 | 1280x720 | 公网 | https://oj7lnw79lg82-hls-live.mariatvcdn.it/mariatvcdn/70564e1c6884c007c76f0c128d679eed.sdp/playlist.m3u8 |
| 437 | 其他频道 | TVP Info Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash4.antik.sk/live/test_tvp_info/playlist.m3u8 |
| 438 | 其他频道 | TVP Polonia Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/test_tvp_polonia/playlist.m3u8 |
| 439 | 其他频道 | TVP World Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/test_tvp_world/playlist.m3u8 |
| 440 | 其他频道 | TVR Craiova Ⓖ | ✅ 正常 | 1 | 426x240 | 公网 | https://tvr-craiova.lg.mncdn.com/tvrcraiova/smil:tvrcraiova.smil/playlist.m3u8 |
| 441 | 其他频道 | TVR Timișoara Ⓖ | ✅ 正常 | 1 | 426x240 | 公网 | https://tvr-timisoara.lg.mncdn.com/tvrtimisoara/smil:tvrtimisoara.smil/playlist.m3u8 |
| 442 | 其他频道 | Tcf Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream10.xdevel.com/video1s977294-1864/stream/playlist.m3u8 |
| 443 | 其他频道 | Tele Boario | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream7.xdevel.com/video0s976425-1244/stream/playlist_dvr.m3u8 |
| 444 | 其他频道 | Tele Bruzzano | ✅ 正常 | 1 | 1920x1080 | 公网 | https://playerssl.telemia.tv/fileadmin/hls/Telebruzzano/telebruzzano_mediachunks.m3u8 |
| 445 | 其他频道 | Tele Club Italia | ✅ 正常 | 1 | 1920x1080 | 公网 | https://www.theclubfactory.com/streaming/index.m3u8 |
| 446 | 其他频道 | Tele Friuli | ✅ 正常 | 1 | 1920x1080 | 公网 | https://5757bf2aa08e42248fb9b9d620f5d900.msvdn.net/live/S11646715/pE3ax0lT0rBd/playlist.m3u8 |
| 447 | 其他频道 | Tele Ischia | ✅ 正常 | 1 | 720x576 | 公网 | https://57068da1deb21.streamlock.net/livetv/livetv/playlist.m3u8 |
| 448 | 其他频道 | Tele Liban | ✅ 正常 | 1 | 1280x720 | 公网 | https://cdn.catiacast.video/abr/ed8f807e2548db4507d2a6f4ba0c4a06/playlist.m3u8 |
| 449 | 其他频道 | Tele Mantova | ✅ 正常 | 1 | 1280x720 | 公网 | https://5ce9406b73c33.streamlock.net/TeleMantova/livestream/playlist.m3u8 |
| 450 | 其他频道 | Tele Mia | ✅ 正常 | 1 | 1920x1080 | 公网 | https://playerssl.telemia.tv/fileadmin/hls/TelemiaHD/telemia85_mediachunks.m3u8 |
| 451 | 其他频道 | Tele Mistretta | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.mariatvcdn.com/telemistretta/8fbcd205ada81b295ee6c211c3a80dde.sdp/playlist.m3u8 |
| 452 | 其他频道 | Tele One | ✅ 正常 | 1 | 1920x1080 | 公网 | https://648026e87a75e.streamlock.net/teleone/teleone/playlist.m3u8 |
| 453 | 其他频道 | Tele Radio Ercolano | ✅ 正常 | 1 | 1280x720 | 公网 | https://rst2.saiuzwebnetwork.it:8081/teleradioercolano/index.m3u8 |
| 454 | 其他频道 | Tele Radio Pace 1 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jk3lz2bwlw79-hls-live.mariatvcdn.it/teleradiopace1/efcc8fc46cab26315ce3f5845d76008f.sdp/playlist.m3u8 |
| 455 | 其他频道 | Tele Radio Pace 2 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://zkpywrbgdbeg-hls-live.mariatvcdn.it/teleradiopace2/254c9b5c52a73a94ef0f6169cbd05dc2.sdp/playlist.m3u8 |
| 456 | 其他频道 | Tele Radio Pace 3 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://932y4273djv8-hls-live.mariatvcdn.it/teleradiopace3/d2274c22e9ee09eb2eda01ed0496f8f5.sdp/playlist.m3u8 |
| 457 | 其他频道 | Tele Ritmo | ✅ 正常 | 1 | 1920x1080 | 公网 | https://ed04.top-ix.org/avtvlive/teleritmo/streaming/playlist.m3u8 |
| 458 | 其他频道 | TeleRomaDue | ✅ 正常 | 1 | 1280x720 | 公网 | https://57068da1deb21.streamlock.net/teletibur/teletibur/playlist.m3u8 |
| 459 | 其他频道 | Telecolore Salerno | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream10.xdevel.com/video14s975955-1911/stream/playlist.m3u8 |
| 460 | 其他频道 | Telerama | ✅ 正常 | 1 | 720x576 | 公网 | https://58d921499d3d3.streamlock.net/TeleRama/livestream/playlist.m3u8 |
| 461 | 其他频道 | Telestar1 | ✅ 正常 | 1 | 640x360 | 公网 | https://dvb.tennet.ro/mobile_tv/telestar.m3u8 |
| 462 | 其他频道 | Teleticino | ✅ 正常 | 1 | 1280x720 | 公网 | https://vstream-cdn.ch/hls/teleticino_720p/index.m3u8 |
| 463 | 其他频道 | Televisión Canaria Ⓨ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rtvclive.flumotion.cloud/rtvc1live/smil:channel1PRG.smil/playlist.m3u8 |
| 464 | 其他频道 | Telewizja Regionalna Zary Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://tvregfull.mailfull.pl/tvregfull/memfs/e64b3e05-649c-4939-9ff6-584e79285ccd_output_0.m3u8 |
| 465 | 其他频道 | The First | ✅ 正常 | 1 | 426x240 | 公网 | https://thefirst-oando.amagi.tv/playlist.m3u8 |
| 466 | 其他频道 | Totalmusic Concerts | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn.40mediagroup.com/live/c7eds/Totalmusic_Concerts/SA_LIVE_hls_enc/master.m3u8 |
| 467 | 其他频道 | Trace Sport Stars | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lightning-tracesport-samsungau.amagi.tv/playlist1080p.m3u8 |
| 468 | 其他频道 | Tv Prato | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.mariatvcdn.com/tvprato/2db0dd5674586686a867ec52c3aa8e06.sdp/mono.m3u8 |
| 469 | 其他频道 | UlZii | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/UlziiTV/HLSv3-FTA/UlziiTV.m3u8 |
| 470 | 其他频道 | UniNettuno University TV Ⓖ | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream6-rai-it.akamaized.net/live/uninettuno/playlist.m3u8 |
| 471 | 其他频道 | Uno4 Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn.uno4.it/index.m3u8 |
| 472 | 其他频道 | Video Calabria | ✅ 正常 | 1 | 1024x576 | 公网 | https://a8a02dd9a49a4fc9810743615c65ab73.msvdn.net/live/S76734991/i6NeNqLYaspb/playlist.m3u8 |
| 473 | 其他频道 | Videonovara | ✅ 正常 | 1 | 1920x1080 | 公网 | https://ed04.top-ix.org/avtvlive/videonovara/streaming/playlist.m3u8 |
| 474 | 其他频道 | ViuTV | ✅ 正常 | 1 | 1920x1080 | 公网 | http://php.jdshipin.com/TVOD/iptv.php?id=viutv |
| 475 | 其他频道 | VoA TV China (1080p) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://voa-ingest.akamaized.net/hls/live/2033878/tvmc08/playlist.m3u8 |
| 476 | 其他频道 | Vocea Basarabiei | ✅ 正常 | 1 | 1920x1080 | 公网 | https://media.voceabasarabiei.md/vocea/bitrate_1080p.m3u8 |
| 477 | 其他频道 | W Polsce PL (720p) | ✅ 正常 | 1 | 1280x720 | 公网 | https://str.onnetwork.tv/hls/onnet-358726_hi/index.m3u8 |
| 478 | 其他频道 | WildEarth | ✅ 正常 | 1 | 1920x1080 | 公网 | https://wildearth-plex.amagi.tv/masterR1080p.m3u8 |
| 479 | 其他频道 | World of Freesports | ✅ 正常 | 1 | 1920x1080 | 公网 | https://mainstreammedia-worldoffreesportsintl-rakuten.amagi.tv/1080p-en/index.m3u8 |
| 480 | 其他频道 | Zalaegerszeg TV | ✅ 正常 | 1 | 720x480 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/zegtv.sdp/playlist.m3u8 |
| 481 | 其他频道 | beIN Sports Xtra | ✅ 正常 | 1 | 1920x1080 | 公网 | https://bein-xtra-bein.amagi.tv/playlistR1080p.m3u8 |
| 482 | 其他频道 | inter TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://streamtv.intervenhosting.net:3439/hybrid/play.m3u8 |
| 483 | 其他频道 | Óčko Expres Ⓢ | ✅ 正常 | 1 | 720x400 | 公网 | https://ocko-live.ssl.cdn.cra.cz/channels/ocko_expres/playlist.m3u8 |
| 484 | 其他频道 | Óčko Star Ⓢ | ✅ 正常 | 1 | 720x400 | 公网 | https://ocko-live.ssl.cdn.cra.cz/channels/ocko_gold/playlist.m3u8 |
| 485 | 其他频道 | Óčko Ⓢ | ✅ 正常 | 1 | 720x400 | 公网 | https://ocko-live.ssl.cdn.cra.cz/channels/ocko/playlist.m3u8 |
| 486 | 其他频道 | Министерство Идей | ✅ 正常 | 1 | 720x576 | 公网 | https://live-minidey.cdnvideo.ru/minidey-srt/minidey/playlist.m3u8 |
| 487 | 其他频道 | Наша ТВ | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.nasatv.com.mk/hls/nasatv_live.m3u8 |
| 488 | 其他频道 | СТВ | ✅ 正常 | 1 | 1280x720 | 公网 | https://ctv.dc.beltelecom.by/ctv/ctv.stream/playlist.m3u8 |
| 489 | 其他频道 | ערוץ 14 | ✅ 正常 | 1 | 960x540 | 公网 | https://r.il.cdn-redge.media/livehls/oil/ch14/live/ch14/live.livx/playlist.m3u8 |
| 490 | 其他频道 | 【内网】凤凰资讯 | ✅ 正常 | 1 | 1280x720 | 公网 | http://43.152.224.209/qctv.fengshows.cn/live/0701pin72.flv |
| 491 | 其他频道 | ショップチャンネル | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream3.shopch.jp/HLS/master.m3u8 |
| 492 | 其他频道 | 南京教育科技 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive.nbs.cn/hls/18f88094-0532-427e-8933-e29a481942a0/index.m3u8 |
| 493 | 其他频道 | 南国都市 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://tencentplay.gztv.com/live/nanguodushi.m3u8?txSecret=550af55c0ea34ce492748481415b6dfa&txTime=1903e7b17de |
| 494 | 其他频道 | 河北4K | ✅ 正常 | 1 | 3840x2160 | 公网 | https://event.pull.hebtv.com:443/live/live101.m3u8 |
| 495 | 其他频道 | 韩国EBS少儿 | ✅ 正常 | 1 | 640x360 | 公网 | http://ebsonairios.ebs.co.kr/ebsutablet500k/tablet500k/playlist.m3u8 |
| 496 | 其他频道 | 音乐欣赏 | ✅ 正常 | 1 | 1280x720 | 公网 | http://61.221.215.25:8800/hls/49/index.m3u8 |
| 497 | 央视频道 | CCTV-16 奥林匹克 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 498 | 港澳台频道 | 凤凰卫视中文台 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 499 | 港澳台频道 | 凤凰卫视资讯台 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 500 | 港澳台频道 | 凤凰卫视香港台 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 501 | 港澳台频道 | 无线新闻台 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 502 | 港澳台频道 | 澳门澳视澳门 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 503 | 广东频道 | 广东经济科教 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 504 | 广东频道 | 广州新闻 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |

## 缺失频道

- CCTV-16 奥林匹克
- 凤凰卫视中文台
- 凤凰卫视资讯台
- 凤凰卫视香港台
- 无线新闻台
- 澳门澳视澳门
- 广东经济科教
- 广州新闻

## 播放列表与状态文件

- `playlist.m3u`：精选（每频道一条最优线路）
- `playlist_all.m3u`：含备用线路
- `report.json`：本页面对应的机器可读状态（含全部频道状态）

