# IPTV-24h 运行状态

- 最近检测：2027-01-01 03:00 北京时间
- 本次结果：频道 **911** 个 ｜ 线路 **1042** 条（公网 504，内网标注 407）
- 必需清单：**41** 项，正常 **31** 项，内网未测 **3** 项，缺失 **7** 项
- 运行方式：本机每日定时更新脚本 local_update.py，仅输出本轮实测通过的线路，更新后自动推送 GitHub
- 内网线路：本轮共 **486** 条，本机不在该局域网，已跳过实测并原样保留（公网线路正常实测校验）。
- 说明：标注 `【内网】` / `x-origin="LAN"` 的线路指向订阅源所在局域网地址，仅局域网内可播放；公网线路可在任意网络播放。

> 本文件由 local_update.py 自动生成，检查清单逐个列出全部频道的实测状态。

## 分组统计

| 分组 | 频道数 |
|---|---:|
| 央视频道 | 101 |
| 港澳台频道 | 18 |
| 广东频道 | 16 |
| 卫视频道 | 35 |
| 地方频道 | 299 |
| 影视剧场 | 6 |
| 英文台 | 19 |
| 体育频道 | 17 |
| 少儿动画 | 14 |
| 纪实景观 | 65 |
| 其他频道 | 321 |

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
| 港澳台频道 | 凤凰卫视香港台 | 🏠 内网未测 | — | 内网 | http://192.168.3.60:1905/fengshows-hongkong.flv?live=1 |
| 港澳台频道 | 翡翠台 | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/fct/ |
| 港澳台频道 | 明珠台 | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/mzt/ |
| 港澳台频道 | 无线新闻台 | ❌ 缺失 | — | — | 未找到可用源 |
| 港澳台频道 | TVB Plus | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/tvbp/ |
| 港澳台频道 | TVB星河 | ✅ 正常 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/live/tvbxh/ |
| 港澳台频道 | 港台电视31 | ❌ 缺失 | — | — | 未找到可用源 |
| 港澳台频道 | 港台电视32 | ❌ 缺失 | — | — | 未找到可用源 |
| 港澳台频道 | 澳门澳视澳门 | 🏠 内网未测 | — | 内网 | http://192.168.3.60:1905/proxy/tdm-ctvp.m3u8 |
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
| 广东频道 | 广州综合 | ✅ 正常 | 1280x720 | 公网 | https://tencentplay.gztv.com/live/zonghes.m3u8?txSecret=f0147ae6453a80f5989f382368b72aad&txTime=18d00acf487 |
| 广东频道 | 广州新闻 | 🏠 内网未测 | — | 内网 | http://192.168.3.60:1905/gztv-3002 |

## 全部频道状态清单（共 918 项）

| 序号 | 分组 | 频道 | 状态 | 线路数 | 分辨率 | 来源 | 主线路 |
|---:|---|---|---|---:|---|---|---|
| 1 | 央视频道 | CCTV-1 综合 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-1-HQ/G_CCTV-1-HQ.m3u8 |
| 2 | 央视频道 | CCTV-2 财经 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-2-HQ/G_CCTV-2-HQ.m3u8 |
| 3 | 央视频道 | CCTV-3 综艺 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-3-HQ/G_CCTV-3-HQ.m3u8 |
| 4 | 央视频道 | CCTV-4 中文国际 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-4-HQ/G_CCTV-4-HQ.m3u8 |
| 5 | 央视频道 | CCTV-5 体育 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-5-HQ/G_CCTV-5-HQ.m3u8 |
| 6 | 央视频道 | CCTV-5+ 体育赛事 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-5PLUS/G_CCTV-5PLUS.m3u8 |
| 7 | 央视频道 | CCTV-6 HD | ✅ 正常 | 1 | 1280x720 | 公网 | http://69.30.245.50/live/cctv6.m3u8 |
| 8 | 央视频道 | CCTV-6 电影 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-6-HQ/G_CCTV-6-HQ.m3u8 |
| 9 | 央视频道 | CCTV-7 国防军事 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-7-HQ/G_CCTV-7-HQ.m3u8 |
| 10 | 央视频道 | CCTV-8 电视剧 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-8-HQ/G_CCTV-8-HQ.m3u8 |
| 11 | 央视频道 | CCTV-9 纪录 | ✅ 正常 | 4 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-9-HQ/G_CCTV-9-HQ.m3u8 |
| 12 | 央视频道 | CCTV-10 科教 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-10-HQ/G_CCTV-10-HQ.m3u8 |
| 13 | 央视频道 | CCTV-11 戏曲 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-11-HQ/G_CCTV-11-HQ.m3u8 |
| 14 | 央视频道 | CCTV-12 社会与法 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-12-HQ/G_CCTV-12-HQ.m3u8 |
| 15 | 央视频道 | CCTV-13 新闻 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-13-HQ/G_CCTV-13-HQ.m3u8 |
| 16 | 央视频道 | CCTV-14 HD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://74.91.26.218:82/live/cctv14hd.m3u8 |
| 17 | 央视频道 | CCTV-14 少儿 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-14-HQ/G_CCTV-14-HQ.m3u8 |
| 18 | 央视频道 | CCTV-15 音乐 | ✅ 正常 | 4 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-15-HQ/G_CCTV-15-HQ.m3u8 |
| 19 | 央视频道 | CCTV-17 HD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://74.91.26.218:82/live/cctv17hd.m3u8 |
| 20 | 央视频道 | CCTV-17 农业农村 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-17-HQ/G_CCTV-17-HQ.m3u8 |
| 21 | 央视频道 | CCTV-8K HD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://192.151.150.154/live/cctv8k.m3u8 |
| 22 | 央视频道 | CCTV+ 1 (600p) [Not 24/7] | ✅ 正常 | 1 | 426x240 | 公网 | https://cd-live-stream.news.cctvplus.com/live/smil:CHANNEL1.smil/playlist.m3u8 |
| 23 | 央视频道 | CCTV+ 2 | ✅ 正常 | 1 | 426x240 | 公网 | https://cd-live-stream.news.cctvplus.com/live/smil:CHANNEL2.smil/playlist.m3u8 |
| 24 | 央视频道 | CCTV-Billiards | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/ystq.m3u8?auth=testpub |
| 25 | 央视频道 | CCTV-Culture of Quality SD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/ysjp.m3u8?auth=testpub |
| 26 | 央视频道 | CCTV-Golf & Tennis | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/gefwq.m3u8?auth=testpub |
| 27 | 央视频道 | CCTV-Health | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/wsjk.m3u8?auth=testpub |
| 28 | 央视频道 | CCTV-Nostalgia Theater | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/hjjc.m3u8?auth=testpub |
| 29 | 央视频道 | CCTV-Storm Football | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/fyzq.m3u8?auth=testpub |
| 30 | 央视频道 | CCTV-Storm Music | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/fyyy.m3u8?auth=testpub |
| 31 | 央视频道 | CCTV-Storm Theater | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/fyjc.m3u8?auth=testpub |
| 32 | 央视频道 | CCTV-The First Theater | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/dyjc.m3u8?auth=testpub |
| 33 | 央视频道 | CCTV-Weapon & Technology | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/gfjs.m3u8?auth=testpub |
| 34 | 央视频道 | CCTV-Women's Fashion SD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/nxss.m3u8?auth=testpub |
| 35 | 央视频道 | CCTV-World Geography SD | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/sjdl.m3u8?auth=testpub |
| 36 | 央视频道 | CGTN | ✅ 正常 | 1 | 1920x1080 | 公网 | https://english-livebkali.cgtn.com/live/encgtn_0.m3u8 |
| 37 | 央视频道 | CGTN Documentary | ✅ 正常 | 1 | 1920x1080 | 公网 | https://english-livebkali.cgtn.com/live/doccgtn_0.m3u8 |
| 38 | 央视频道 | CGTN Español | ✅ 正常 | 1 | 1920x1080 | 公网 | https://espanol-liveali.cgtn.com/hls/LSveOGBaBw41Ea7ukkVAUdKQ220802LSTexu6xAuFH8VZNBLE1ZNEa220802cd/playlist.m3u8 |
| 39 | 央视频道 | CGTN Русский | ✅ 正常 | 1 | 1920x1080 | 公网 | https://russian-liveali.cgtn.com/hls/LSvexABhNipibK5KRuUkvHZ7220802LSTeze9o8tdFXMHsb1VosgoT220802cd/playlist.m3u8 |
| 40 | 央视频道 | CGTN العربية | ✅ 正常 | 1 | 1920x1080 | 公网 | https://arabic-liveali.cgtn.com/hls/LSveq57bErWLinBnxosqjisZ220802LSTefTAS9zc9mpU08y3np9TH220802cd/playlist.m3u8 |
| 41 | 央视频道 | CGTN英语 | ✅ 正常 | 1 | 1280x720 | 公网 | https://0472.org/hls/cgtn.m3u8 |
| 42 | 央视频道 | CGTN西语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://0472.org/hls/cgtnx.m3u8 |
| 43 | 央视频道 | CGTN记录 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://english-livebkali.cgtn.com/live/doccgtn.m3u8 |
| 44 | 央视频道 | CGTN阿语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://0472.org/hls/cgtna.m3u8 |
| 45 | 央视频道 | 【内网】云南｜云南红河建水双龙桥 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-pshdxg01.m3u8 |
| 46 | 央视频道 | 【内网】云南｜云南驿茶马古道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-tyhjtys.m3u8 |
| 47 | 央视频道 | 【内网】云南｜保山板桥镇青龙街 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-ylxs12.m3u8 |
| 48 | 央视频道 | 【内网】云南｜勐焕大金塔 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-dhyyqsm.m3u8 |
| 49 | 央视频道 | 【内网】云南｜千年古寨曼丢 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-fcw03.m3u8 |
| 50 | 央视频道 | 【内网】云南｜寻甸县城区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-mdjxxmhjyxj.m3u8 |
| 51 | 央视频道 | 【内网】云南｜弥勒月亮小镇 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hsyg.m3u8 |
| 52 | 央视频道 | 【内网】云南｜景迈山 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-tms05.m3u8 |
| 53 | 央视频道 | 【内网】云南｜樱花谷 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-taishan01.m3u8 |
| 54 | 央视频道 | 【内网】云南｜瓦窑镇瓦窑码头 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hsxhdxg.m3u8 |
| 55 | 央视频道 | 【内网】北京｜古北水镇 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-dlst03.m3u8 |
| 56 | 央视频道 | 【内网】吉林｜北山公园 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hkylxs03.m3u8 |
| 57 | 央视频道 | 【内网】吉林｜朱雀云顶远眺 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hsxksqj.m3u8 |
| 58 | 央视频道 | 【内网】吉林｜松花江吉林市区段 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-zh03.m3u8 |
| 59 | 央视频道 | 【内网】四川｜安顺廊桥 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-zsslsjjfsd.m3u8 |
| 60 | 央视频道 | 【内网】安徽｜光明顶 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-drs01.m3u8 |
| 61 | 央视频道 | 【内网】安徽｜卧云峰 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-wgw02.m3u8 |
| 62 | 央视频道 | 【内网】安徽｜飞来石 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hsptgy.m3u8 |
| 63 | 央视频道 | 【内网】山东｜艾山天文台 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-jhs01.m3u8 |
| 64 | 央视频道 | 【内网】广东｜福田红树林 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-djyqyl1.m3u8 |
| 65 | 央视频道 | 【内网】江苏｜无锡大剧院 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-taishan05.m3u8 |
| 66 | 央视频道 | 【内网】江苏｜江苏徐州之夜 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hspyt.m3u8 |
| 67 | 央视频道 | 【内网】江苏｜玄武湖景区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-xwh01.m3u8 |
| 68 | 央视频道 | 【内网】河北｜京娘湖 视角1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-zjjsrsm.m3u8 |
| 69 | 央视频道 | 【内网】河北｜京娘湖 视角2 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-xjtcdhsz.m3u8 |
| 70 | 央视频道 | 【内网】河北｜南川老街 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-lpsgmjng01.m3u8 |
| 71 | 央视频道 | 【内网】河北｜塞罕坝视角1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hssxf.m3u8 |
| 72 | 央视频道 | 【内网】河北｜塞罕坝视角2 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-gllj01.m3u8 |
| 73 | 央视频道 | 【内网】河北｜河北承德金山岭长城 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hkts03.m3u8 |
| 74 | 央视频道 | 【内网】河北｜老龙头景区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-zjwzbblh.m3u8 |
| 75 | 央视频道 | 【内网】河北｜金梦海湾 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-zjwzblt.m3u8 |
| 76 | 央视频道 | 【内网】河南｜永城市日月湖景区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hgsspzxdpb.m3u8 |
| 77 | 央视频道 | 【内网】河南｜浉河港镇文新茶村 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-xjtcdgs.m3u8 |
| 78 | 央视频道 | 【内网】河南｜浚县古城景区北城门 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hlzycc.m3u8 |
| 79 | 央视频道 | 【内网】河南｜红石峡 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-pts01.m3u8 |
| 80 | 央视频道 | 【内网】河南｜鲁山县画眉谷景区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-xjtcmys.m3u8 |
| 81 | 央视频道 | 【内网】浙江｜东极岛 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-djd01.m3u8 |
| 82 | 央视频道 | 【内网】浙江｜嵊泗县中心渔港 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-emsyh.m3u8 |
| 83 | 央视频道 | 【内网】湖南｜崀山八角寨 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hkts02.m3u8 |
| 84 | 央视频道 | 【内网】湖南｜田汉文化园 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-zsslstpt.m3u8 |
| 85 | 央视频道 | 【内网】甘肃｜漳县贵清山植物园 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-lsdfgfl.m3u8 |
| 86 | 央视频道 | 【内网】福建｜武夷山玉女峰 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-wysynf.m3u8 |
| 87 | 央视频道 | 【内网】西藏｜南迦巴瓦星空 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-jhs05.m3u8 |
| 88 | 央视频道 | 【内网】西藏｜岷山彩门民宿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hkylxs06.m3u8 |
| 89 | 央视频道 | 【内网】西藏｜甲岗拉姆雪山及县城湿地 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-ahhs01.m3u8 |
| 90 | 央视频道 | 【内网】辽宁｜沈阳浑河桥 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-ljgcdsc.m3u8 |
| 91 | 央视频道 | 【内网】重庆｜巫山长江大桥 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hswlf.m3u8 |
| 92 | 央视频道 | 【内网】重庆｜巫山长江画卷 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-ljgcwglytylxs.m3u8 |
| 93 | 央视频道 | 【内网】重庆｜李子坝站 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-ylh04.m3u8 |
| 94 | 央视频道 | 【内网】陕西｜乾陵景区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-taishan02.m3u8 |
| 95 | 央视频道 | 【内网】陕西｜西安钟楼 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-blg03.m3u8 |
| 96 | 央视频道 | 【内网】陕西｜阎良关山石川河风景区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-nss01.m3u8 |
| 97 | 央视频道 | 【内网】陕西｜陕西西安大雁塔 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hkylxs01.m3u8 |
| 98 | 央视频道 | 【内网】青海｜仙米国家森林公园 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-mdjxxdsb.m3u8 |
| 99 | 央视频道 | 【内网】黑龙江｜嘟噜河省级自然保护区视角1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-taishan03.m3u8 |
| 100 | 央视频道 | 【内网】黑龙江｜嘟噜河省级自然保护区视角2 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hkylxs05.m3u8 |
| 101 | 央视频道 | 【内网】黑龙江｜霁虹桥 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/livechina-hkts09.m3u8 |
| 102 | 港澳台频道 | TVB Plus | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/tvbp/ |
| 103 | 港澳台频道 | TVB星河 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/live/tvbxh/ |
| 104 | 港澳台频道 | WXTV (480p) | ✅ 正常 | 1 | 854x480 | 公网 | https://mobile.ccdntech.com/transcoder/_definst_/vod164_Live/live/chunklist_w1177047531.m3u8 |
| 105 | 港澳台频道 | 【内网】凤凰中文 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/fengshows-chinese.flv?live=1 |
| 106 | 港澳台频道 | 【内网】凤凰资讯 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/fengshows-info.flv?live=1 |
| 107 | 港澳台频道 | 【内网】凤凰香港 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/fengshows-hongkong.flv?live=1 |
| 108 | 港澳台频道 | 【内网】澳视澳门 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tdm-ctvp.m3u8 |
| 109 | 港澳台频道 | 【内网】澳视葡文 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tdm-ptvp.m3u8 |
| 110 | 港澳台频道 | 【内网】澳门-Macau | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tdm-satellite.m3u8 |
| 111 | 港澳台频道 | 【内网】澳门体育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tdm-sports.m3u8 |
| 112 | 港澳台频道 | 【内网】澳门综艺 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tdm-variety.m3u8 |
| 113 | 港澳台频道 | 【内网】澳门资讯 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tdm-info.m3u8 |
| 114 | 港澳台频道 | 【内网】香港卫视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hkstv-live.m3u8 |
| 115 | 港澳台频道 | 人间卫视 | ✅ 正常 | 3 | 1280x720 | 公网 | https://5ddce30eb4b55.streamlock.net/bltvhd/bltv1/chunklist_w511254805.m3u8 |
| 116 | 港澳台频道 | 明珠台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/mzt/ |
| 117 | 港澳台频道 | 澳门莲花卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/lotus/live.m3u8 |
| 118 | 港澳台频道 | 翡翠台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/tvb/fct/ |
| 119 | 港澳台频道 | 翡翠台 4K | ✅ 正常 | 1 | 3840x2160 | 公网 | https://cdn3.indevs.in/stream/tvb/fct4k/ |
| 120 | 广东频道 | 大湾区卫视 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/nfws.m3u8 |
| 121 | 广东频道 | 大湾区卫视（海外版） | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdgj.m3u8 |
| 122 | 广东频道 | 广东4K超高清 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdzy.m3u8 |
| 123 | 广东频道 | 广东体育 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdty.m3u8 |
| 124 | 广东频道 | 广东卫视 | ✅ 正常 | 4 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_GUANGDONG-HQ/G_GUANGDONG-HQ.m3u8 |
| 125 | 广东频道 | 广东台健康 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/health.m3u8 |
| 126 | 广东频道 | 广东台纪录片 | ✅ 正常 | 1 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/jilupian.m3u8 |
| 127 | 广东频道 | 广东台经典剧 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/lizhi.m3u8 |
| 128 | 广东频道 | 广东少儿 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdse.m3u8 |
| 129 | 广东频道 | 广东影视 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdys.m3u8 |
| 130 | 广东频道 | 广东新闻 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/xwpd.m3u8 |
| 131 | 广东频道 | 广东民生 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdgg.m3u8 |
| 132 | 广东频道 | 广东珠江 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/gdzj.m3u8 |
| 133 | 广东频道 | 广东移动 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/ydpd.m3u8 |
| 134 | 广东频道 | 广州综合 | ✅ 正常 | 4 | 1280x720 | 公网 | https://tencentplay.gztv.com/live/zonghes.m3u8?txSecret=f0147ae6453a80f5989f382368b72aad&txTime=18d00acf487 |
| 135 | 广东频道 | 深圳卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_SHENZHEN-HQ/G_SHENZHEN-HQ.m3u8 |
| 136 | 卫视频道 | 【内网】三沙卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqpub/ssws.m3u8?auth=testpub |
| 137 | 卫视频道 | 【内网】东南卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_DONGNAN-HQ/G_DONGNAN-HQ.m3u8 |
| 138 | 卫视频道 | 【内网】吉林卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_JILIN-HQ/G_JILIN-HQ.m3u8 |
| 139 | 卫视频道 | 【内网】广西卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://45.192.97.170:8880/play/265887.m3u8 |
| 140 | 卫视频道 | 【内网】海南卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_HAINAN-HQ/G_HAINAN-HQ.m3u8 |
| 141 | 卫视频道 | 【内网】海峡卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://107.150.60.122/live/hxws.m3u8 |
| 142 | 卫视频道 | 【内网】湖北卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://sagrad.org:8181/3m1080p/hbws.m3u8 |
| 143 | 卫视频道 | 【内网】陕西卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_SHANXI-HQ/G_SHANXI-HQ.m3u8 |
| 144 | 卫视频道 | 东方卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_DONGFANG-HQ/G_DONGFANG-HQ.m3u8 |
| 145 | 卫视频道 | 东方卫视4K | ✅ 正常 | 1 | 1920x1080 | 公网 | https://bp-resource-dfl.bestv.cn/148/3/video.m3u8 |
| 146 | 卫视频道 | 云南卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_YUNNAN-HQ/G_YUNNAN-HQ.m3u8 |
| 147 | 卫视频道 | 兵团卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://63.141.230.178:82/gslb/zbdq5.m3u8?id=btws |
| 148 | 卫视频道 | 内蒙古卫视 | ✅ 正常 | 2 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/NeigMGL/HLSv3-FTA/NeigMGL.m3u8 |
| 149 | 卫视频道 | 农林卫视 | ✅ 正常 | 4 | 1920x1080 | 公网 | https://cdn.jsdelivr.net/gh/Meroser/Media_Coll@main/Meroser.mp4 |
| 150 | 卫视频道 | 北京卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | http://192.151.150.154/live/bjwshd.m3u8 |
| 151 | 卫视频道 | 四川卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_SICHUAN-HQ/G_SICHUAN-HQ.m3u8 |
| 152 | 卫视频道 | 宁夏卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://107.150.60.122/live/nxws.m3u8 |
| 153 | 卫视频道 | 安徽卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_ANHUI-HQ/G_ANHUI-HQ.m3u8 |
| 154 | 卫视频道 | 山东卫视 | ✅ 正常 | 4 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_SHANDONG-HQ/G_SHANDONG-HQ.m3u8 |
| 155 | 卫视频道 | 山西卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_SHANXI-HQ/G_SHANXI-HQ.m3u8 |
| 156 | 卫视频道 | 延边卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://srs.iyb983.cn:443/video/CYS/index.m3u8 |
| 157 | 卫视频道 | 新疆卫视 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://38.75.136.137:98/gslb/dsdqbv/xjws.m3u8?auth=test20251009 |
| 158 | 卫视频道 | 江苏卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_JIANGSU-HQ/G_JIANGSU-HQ.m3u8 |
| 159 | 卫视频道 | 江西卫视 | ✅ 正常 | 4 | 1920x1080 | 公网 | http://198.204.228.26/live/jxwshd.m3u8 |
| 160 | 卫视频道 | 河北卫视 | ✅ 正常 | 3 | 3840x2160 | 公网 | https://event.pull.hebtv.com/live/live101.m3u8 |
| 161 | 卫视频道 | 河南卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_HENAN-HQ/G_HENAN-HQ.m3u8 |
| 162 | 卫视频道 | 浙江卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_ZHEJIANG-HQ/G_ZHEJIANG-HQ.m3u8 |
| 163 | 卫视频道 | 甘肃卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | http://173.208.212.130:8181/720p/gswshd.m3u8 |
| 164 | 卫视频道 | 苏州4K | ✅ 正常 | 3 | 3840x2160 | 公网 | https://tylive.kan0512.com/norecord/csztv4k_4k.m3u8 |
| 165 | 卫视频道 | 西藏卫视（中文） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://pili-live-hls-zdzz-tv.zzxwcm.cn/zdzz-tv/nqzh.m3u8 |
| 166 | 卫视频道 | 西藏卫视（藏语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.vtibet.cn/live/ZYWS20261016.stream.m3u8 |
| 167 | 卫视频道 | 贵州卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_GUIZHOU-HQ/G_GUIZHOU-HQ.m3u8 |
| 168 | 卫视频道 | 辽宁卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_LIAONING-HQ/G_LIAONING-HQ.m3u8 |
| 169 | 卫视频道 | 重庆卫视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CHONGQING-HQ/G_CHONGQING-HQ.m3u8 |
| 170 | 卫视频道 | 黑龙江卫视 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://idclive.hljtv.com:4430/live/hljws_own.m3u8 |
| 171 | 地方频道 | GRTN生活 | ✅ 正常 | 2 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/life.m3u8 |
| 172 | 地方频道 | 【内网】CQTV新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/chongqing-6.m3u8 |
| 173 | 地方频道 | 【内网】《红男绿女》慢直播 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-red-man-green-woman.m3u8 |
| 174 | 地方频道 | 【内网】临江市·江心岛 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-jiangxin-island.m3u8 |
| 175 | 地方频道 | 【内网】临汾-1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-linfen-1.m3u8 |
| 176 | 地方频道 | 【内网】之江纪录 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-112.m3u8 |
| 177 | 地方频道 | 【内网】乌兰察布 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-ulanqab.m3u8 |
| 178 | 地方频道 | 【内网】乌海 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-wuhai.m3u8 |
| 179 | 地方频道 | 【内网】云南康旅 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/yunnan-travel.m3u8 |
| 180 | 地方频道 | 【内网】仙游电视台 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/putian-xianyou.m3u8 |
| 181 | 地方频道 | 【内网】信宜综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gdy-643-1629.m3u8 |
| 182 | 地方频道 | 【内网】公共新闻频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/626064693 |
| 183 | 地方频道 | 【内网】兴安盟 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-hinggan.m3u8 |
| 184 | 地方频道 | 【内网】内蒙古农牧 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-agriculture.m3u8 |
| 185 | 地方频道 | 【内网】内蒙古文体娱乐 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-culture-sports.m3u8 |
| 186 | 地方频道 | 【内网】内蒙古新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-news-general.m3u8 |
| 187 | 地方频道 | 【内网】内蒙古经济生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-economy-life.m3u8 |
| 188 | 地方频道 | 【内网】内蒙古蒙古语卫视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-mongolian-satellite.m3u8 |
| 189 | 地方频道 | 【内网】内蒙古蒙古语文化频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-mongolian-culture.m3u8 |
| 190 | 地方频道 | 【内网】凉山彝语综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sichuan-cities-lstv2.m3u8 |
| 191 | 地方频道 | 【内网】凉山新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sichuan-cities-lstv1.m3u8 |
| 192 | 地方频道 | 【内网】包头 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-baotou.m3u8 |
| 193 | 地方频道 | 【内网】南充综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/sichuan-cities-nctv1.m3u8 |
| 194 | 地方频道 | 【内网】厦视一套 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/fjtv-xiamen-16.m3u8 |
| 195 | 地方频道 | 【内网】厦视三套 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/fjtv-xiamen-18.m3u8 |
| 196 | 地方频道 | 【内网】厦视二套 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/fjtv-xiamen-17.m3u8 |
| 197 | 地方频道 | 【内网】吉林乡村 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-rural.m3u8 |
| 198 | 地方频道 | 【内网】吉林乡村频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/968553176 |
| 199 | 地方频道 | 【内网】吉林市·临江门大桥 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-ed867e7d61.m3u8 |
| 200 | 地方频道 | 【内网】吉林市·北大湖滑雪场 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-7f303a7b26.m3u8 |
| 201 | 地方频道 | 【内网】吉林市·松花江江湾 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-fd8537d494.m3u8 |
| 202 | 地方频道 | 【内网】吉林影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-movies.m3u8 |
| 203 | 地方频道 | 【内网】吉林影视频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/968553184 |
| 204 | 地方频道 | 【内网】吉林新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-jilin-city.m3u8 |
| 205 | 地方频道 | 【内网】吉林生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-life.m3u8 |
| 206 | 地方频道 | 【内网】吉林生活频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/968553133 |
| 207 | 地方频道 | 【内网】吉林综艺文化 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-variety-culture.m3u8 |
| 208 | 地方频道 | 【内网】吉林综艺文化频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/968553163 |
| 209 | 地方频道 | 【内网】吉林都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-city.m3u8 |
| 210 | 地方频道 | 【内网】吉林都市频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/968553190 |
| 211 | 地方频道 | 【内网】吕梁-1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-lvliang-1.m3u8 |
| 212 | 地方频道 | 【内网】呼伦贝尔 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-hulunbuir.m3u8 |
| 213 | 地方频道 | 【内网】呼和浩特 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-hohhot.m3u8 |
| 214 | 地方频道 | 【内网】四平新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-siping.m3u8 |
| 215 | 地方频道 | 【内网】国学频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-194 |
| 216 | 地方频道 | 【内网】大连文体 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/dalian-9.m3u8 |
| 217 | 地方频道 | 【内网】大连新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/dalian-7.m3u8 |
| 218 | 地方频道 | 【内网】大连生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/dalian-8.m3u8 |
| 219 | 地方频道 | 【内网】天台和合频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/taizhou-tiantai-hehe.m3u8 |
| 220 | 地方频道 | 【内网】天津卫视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tianjin-satellite.m3u8 |
| 221 | 地方频道 | 【内网】天津影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tianjin-film.m3u8 |
| 222 | 地方频道 | 【内网】天津文艺 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tianjin-arts.m3u8 |
| 223 | 地方频道 | 【内网】天津新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tianjin-news.m3u8 |
| 224 | 地方频道 | 【内网】天津都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tianjin-city.m3u8 |
| 225 | 地方频道 | 【内网】太原-1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-taiyuan-1.m3u8 |
| 226 | 地方频道 | 【内网】宁波影视剧 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/ningbo-drama.m3u8 |
| 227 | 地方频道 | 【内网】宁波新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/ningbo-news.m3u8 |
| 228 | 地方频道 | 【内网】宁波经济生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/ningbo-economy.m3u8 |
| 229 | 地方频道 | 【内网】宁波都市文体 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/ningbo-city.m3u8 |
| 230 | 地方频道 | 【内网】安多卫视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/qinghai-amdo.m3u8 |
| 231 | 地方频道 | 【内网】安徽公共 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/anhui-ggtv.m3u8 |
| 232 | 地方频道 | 【内网】安徽国际 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/anhui-gjtv.m3u8 |
| 233 | 地方频道 | 【内网】安徽影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/anhui-ystv.m3u8 |
| 234 | 地方频道 | 【内网】安徽经济生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/anhui-jjshtv.m3u8 |
| 235 | 地方频道 | 【内网】山东农科 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-nkpd |
| 236 | 地方频道 | 【内网】山东文旅 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-yspd |
| 237 | 地方频道 | 【内网】山东新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-ggpd |
| 238 | 地方频道 | 【内网】山东生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-shpd |
| 239 | 地方频道 | 【内网】山东综艺 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-zypd |
| 240 | 地方频道 | 【内网】山西影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-film.m3u8 |
| 241 | 地方频道 | 【内网】山西文体生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-culture-sports-life.m3u8 |
| 242 | 地方频道 | 【内网】山西社会与法治 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-society-law.m3u8 |
| 243 | 地方频道 | 【内网】山西经济与科技 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-economy-tech.m3u8 |
| 244 | 地方频道 | 【内网】广东健康 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gdtv-99.m3u8 |
| 245 | 地方频道 | 【内网】广东珠江频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/639731952 |
| 246 | 地方频道 | 【内网】广东纪录片 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gdtv-94.m3u8 |
| 247 | 地方频道 | 【内网】广元新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/sichuan-cities-gytv1.m3u8 |
| 248 | 地方频道 | 【内网】广州南国都市4K | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/gztv-3003 |
| 249 | 地方频道 | 【内网】广州新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/gztv-3002 |
| 250 | 地方频道 | 【内网】广西影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gxtv-ys.m3u8 |
| 251 | 地方频道 | 【内网】广西新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gxtv-xw.m3u8 |
| 252 | 地方频道 | 【内网】广西移动 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gxtv-yd.m3u8 |
| 253 | 地方频道 | 【内网】广西综艺旅游 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gxtv-zyly.m3u8 |
| 254 | 地方频道 | 【内网】广西都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gxtv-ds.m3u8 |
| 255 | 地方频道 | 【内网】开平综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gdy-1434-1132.m3u8 |
| 256 | 地方频道 | 【内网】德阳新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/sichuan-cities-dytv1.m3u8 |
| 257 | 地方频道 | 【内网】快乐垂钓 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-218.m3u8 |
| 258 | 地方频道 | 【内网】忻州综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-xinzhou-general.m3u8 |
| 259 | 地方频道 | 【内网】攀枝花新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/sichuan-cities-pzhtv1.m3u8 |
| 260 | 地方频道 | 【内网】敦化市·中成朝鲜生态村 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-d055b56914.m3u8 |
| 261 | 地方频道 | 【内网】敦化市·六鼎山文化旅游区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-169ac91ccc.m3u8 |
| 262 | 地方频道 | 【内网】敦化市·渤海湖公园 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-ae0f56b481.m3u8 |
| 263 | 地方频道 | 【内网】敦化市·雁鸣湖畔小山村 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-a846ca8f53.m3u8 |
| 264 | 地方频道 | 【内网】文物宝库 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-155 |
| 265 | 地方频道 | 【内网】新纪实 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-12.m3u8 |
| 266 | 地方频道 | 【内网】无锡娱乐 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/wuxi-ent.m3u8 |
| 267 | 地方频道 | 【内网】无锡新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/wuxi-news.m3u8 |
| 268 | 地方频道 | 【内网】无锡生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/wuxi-life.m3u8 |
| 269 | 地方频道 | 【内网】无锡经济 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/wuxi-economy.m3u8 |
| 270 | 地方频道 | 【内网】无锡都市资讯 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/wuxi-city.m3u8 |
| 271 | 地方频道 | 【内网】晋中综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-jinzhong-general.m3u8 |
| 272 | 地方频道 | 【内网】晋城新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-jincheng-news.m3u8 |
| 273 | 地方频道 | 【内网】朔州-1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-shuozhou-1.m3u8 |
| 274 | 地方频道 | 【内网】杭州影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hangzhou-film.m3u8 |
| 275 | 地方频道 | 【内网】杭州生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hangzhou-life.m3u8 |
| 276 | 地方频道 | 【内网】杭州综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hangzhou-general.m3u8 |
| 277 | 地方频道 | 【内网】正直播丨2026川网（四川城市网球联赛）泸州站—2026四川城市网球联赛总决赛 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sichuan-live-2136040313265262593.m3u8 |
| 278 | 地方频道 | 【内网】江苏卫视4K | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-676.m3u8 |
| 279 | 地方频道 | 【内网】江苏国际 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-671.m3u8 |
| 280 | 地方频道 | 【内网】江苏城市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-669.m3u8 |
| 281 | 地方频道 | 【内网】江苏城市频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/626064714 |
| 282 | 地方频道 | 【内网】江苏影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-664.m3u8 |
| 283 | 地方频道 | 【内网】江苏影视频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/626064697 |
| 284 | 地方频道 | 【内网】江苏新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-668.m3u8 |
| 285 | 地方频道 | 【内网】江苏综艺 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-663.m3u8 |
| 286 | 地方频道 | 【内网】江苏综艺频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/626065193 |
| 287 | 地方频道 | 【内网】江西公共农业 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jxntv-public-agriculture.m3u8 |
| 288 | 地方频道 | 【内网】江西新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jxntv-news.m3u8 |
| 289 | 地方频道 | 【内网】江西移动电视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jxntv-mobile.m3u8 |
| 290 | 地方频道 | 【内网】江西经济生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jxntv-economy-life.m3u8 |
| 291 | 地方频道 | 【内网】江西都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jxntv-city.m3u8 |
| 292 | 地方频道 | 【内网】江西陶瓷 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jxntv-ceramics.m3u8 |
| 293 | 地方频道 | 【内网】河北三农 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-10516508.m3u8 |
| 294 | 地方频道 | 【内网】河北经济生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-10516507.m3u8 |
| 295 | 地方频道 | 【内网】河北都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-10516509.m3u8 |
| 296 | 地方频道 | 【内网】河南乡村 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-152 |
| 297 | 地方频道 | 【内网】河南公共 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-151 |
| 298 | 地方频道 | 【内网】河南新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-149 |
| 299 | 地方频道 | 【内网】河南民生 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-146 |
| 300 | 地方频道 | 【内网】河南法治 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-147 |
| 301 | 地方频道 | 【内网】河南电视剧 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-148 |
| 302 | 地方频道 | 【内网】河南都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-141 |
| 303 | 地方频道 | 【内网】泉州新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/quanzhou-news-tv.m3u8 |
| 304 | 地方频道 | 【内网】泉州闽南语 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/quanzhou-minnan-tv.m3u8 |
| 305 | 地方频道 | 【内网】浙江国际 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-110.m3u8 |
| 306 | 地方频道 | 【内网】浙江新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-107.m3u8 |
| 307 | 地方频道 | 【内网】浙江民生休闲 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-106.m3u8 |
| 308 | 地方频道 | 【内网】浙江经济生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-103.m3u8 |
| 309 | 地方频道 | 【内网】海南文旅 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hnntv-6 |
| 310 | 地方频道 | 【内网】海南新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hnntv-3 |
| 311 | 地方频道 | 【内网】海南自贸 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hnntv-1 |
| 312 | 地方频道 | 【内网】深圳卫视4K | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sztv-24725.m3u8 |
| 313 | 地方频道 | 【内网】深圳国际 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sztv-7944.m3u8 |
| 314 | 地方频道 | 【内网】深圳少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sztv-7881.m3u8 |
| 315 | 地方频道 | 【内网】深圳电视剧 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sztv-7880.m3u8 |
| 316 | 地方频道 | 【内网】深圳移动电视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sztv-7869.m3u8 |
| 317 | 地方频道 | 【内网】深圳都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sztv-7868.m3u8 |
| 318 | 地方频道 | 【内网】湖北垄上 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hbtv-438.m3u8 |
| 319 | 地方频道 | 【内网】湖北影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hbtv-435.m3u8 |
| 320 | 地方频道 | 【内网】湖北经视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hbtv-432.m3u8 |
| 321 | 地方频道 | 【内网】湖北综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hbtv-433.m3u8 |
| 322 | 地方频道 | 【内网】湖南国际 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-229.m3u8 |
| 323 | 地方频道 | 【内网】湖南娱乐 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-344.m3u8 |
| 324 | 地方频道 | 【内网】湖南爱晚 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-261.m3u8 |
| 325 | 地方频道 | 【内网】湖南电影 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-221.m3u8 |
| 326 | 地方频道 | 【内网】湖南电视剧 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-484.m3u8 |
| 327 | 地方频道 | 【内网】湖南都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-346.m3u8 |
| 328 | 地方频道 | 【内网】甘肃公共应急 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gansu-6.m3u8 |
| 329 | 地方频道 | 【内网】甘肃文化影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gansu-2.m3u8 |
| 330 | 地方频道 | 【内网】甘肃移动电视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gansu-3.m3u8 |
| 331 | 地方频道 | 【内网】白城新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-baicheng.m3u8 |
| 332 | 地方频道 | 【内网】白山市·松岭 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-aee3c9352a.m3u8 |
| 333 | 地方频道 | 【内网】白山市·松岭 2 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-09261a3f47.m3u8 |
| 334 | 地方频道 | 【内网】白山新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-baishan.m3u8 |
| 335 | 地方频道 | 【内网】盐城电视一套 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/yancheng-1.m3u8 |
| 336 | 地方频道 | 【内网】盐城电视二套 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/yancheng-2.m3u8 |
| 337 | 地方频道 | 【内网】看敦化 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-22e49b8a07.m3u8 |
| 338 | 地方频道 | 【内网】福建新闻 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/fjtv-province-665248914378952704.m3u8 |
| 339 | 地方频道 | 【内网】福建综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/fjtv-province-665248990102917120.m3u8 |
| 340 | 地方频道 | 【内网】第一财经 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-5.m3u8 |
| 341 | 地方频道 | 【内网】绍兴公共 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaoxing-public.m3u8 |
| 342 | 地方频道 | 【内网】绍兴文化影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaoxing-culture.m3u8 |
| 343 | 地方频道 | 【内网】绍兴新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaoxing-news.m3u8 |
| 344 | 地方频道 | 【内网】绵阳新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/sichuan-cities-mytv1.m3u8 |
| 345 | 地方频道 | 【内网】莆田文旅生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/putian-culture.m3u8 |
| 346 | 地方频道 | 【内网】莆田新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/putian-news.m3u8 |
| 347 | 地方频道 | 【内网】西湖明珠 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hangzhou-pearl.m3u8 |
| 348 | 地方频道 | 【内网】西藏卫视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/xizang-satellite.m3u8 |
| 349 | 地方频道 | 【内网】西藏影视文化 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/xizang-film-culture.m3u8 |
| 350 | 地方频道 | 【内网】西藏藏语卫视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/xizang-tibetan.m3u8 |
| 351 | 地方频道 | 【内网】让吉林影像写入中国记忆 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-china-memory.m3u8 |
| 352 | 地方频道 | 【内网】财富天下 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/956923159 |
| 353 | 地方频道 | 【内网】贵州公共 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gzstv-public.m3u8 |
| 354 | 地方频道 | 【内网】贵州大众生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gzstv-life.m3u8 |
| 355 | 地方频道 | 【内网】贵州影视文艺 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gzstv-film-arts.m3u8 |
| 356 | 地方频道 | 【内网】贵州生态乡村 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gzstv-eco-rural.m3u8 |
| 357 | 地方频道 | 【内网】贵州移动电视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gzstv-mobile.m3u8 |
| 358 | 地方频道 | 【内网】贵州经济 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gzstv-economy.m3u8 |
| 359 | 地方频道 | 【内网】资阳新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sichuan-cities-zytv1.m3u8 |
| 360 | 地方频道 | 【内网】赤峰 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-chifeng.m3u8 |
| 361 | 地方频道 | 【内网】辽源新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-liaoyuan.m3u8 |
| 362 | 地方频道 | 【内网】达州文化生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sichuan-cities-dztv2.m3u8 |
| 363 | 地方频道 | 【内网】达州新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sichuan-cities-dztv1.m3u8 |
| 364 | 地方频道 | 【内网】达州通川 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/sichuan-cities-tctv.m3u8 |
| 365 | 地方频道 | 【内网】运城-1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-yuncheng-1.m3u8 |
| 366 | 地方频道 | 【内网】通化新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-tonghua.m3u8 |
| 367 | 地方频道 | 【内网】通辽 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-tongliao.m3u8 |
| 368 | 地方频道 | 【内网】鄂尔多斯 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-ordos.m3u8 |
| 369 | 地方频道 | 【内网】金鹰纪实 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-316.m3u8 |
| 370 | 地方频道 | 【内网】钱江都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-102.m3u8 |
| 371 | 地方频道 | 【内网】锡林郭勒 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-xilingol.m3u8 |
| 372 | 地方频道 | 【内网】长春市·新民广场 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-xinmin-square.m3u8 |
| 373 | 地方频道 | 【内网】长春综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-changchun.m3u8 |
| 374 | 地方频道 | 【内网】长沙政法 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-254.m3u8 |
| 375 | 地方频道 | 【内网】长沙新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-269.m3u8 |
| 376 | 地方频道 | 【内网】长治-1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-changzhi-1.m3u8 |
| 377 | 地方频道 | 【内网】长白山·万达滑雪场 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-wanda-ski.m3u8 |
| 378 | 地方频道 | 【内网】长白山·万达滑雪场将军顶 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jlntv-slow-jiangjunding.m3u8 |
| 379 | 地方频道 | 【内网】阳泉新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-yangquan-news.m3u8 |
| 380 | 地方频道 | 【内网】阿坝新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/sichuan-cities-abtv1.m3u8 |
| 381 | 地方频道 | 【内网】阿坝藏语综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/sichuan-cities-abtv2.m3u8 |
| 382 | 地方频道 | 【内网】阿拉善 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-alxa.m3u8 |
| 383 | 地方频道 | 【内网】陕西新闻资讯频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaanxi-news.m3u8 |
| 384 | 地方频道 | 【内网】陕西秦腔频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaanxi-qinqiang.m3u8 |
| 385 | 地方频道 | 【内网】陕西移动电视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaanxi-mobile.m3u8 |
| 386 | 地方频道 | 【内网】陕西都市青春频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaanxi-urban-youth.m3u8 |
| 387 | 地方频道 | 【内网】陕西银龄频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaanxi-silver-age.m3u8 |
| 388 | 地方频道 | 【内网】青岛影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/qingdao-3.m3u8 |
| 389 | 地方频道 | 【内网】青岛新闻综合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/qingdao-1.m3u8 |
| 390 | 地方频道 | 【内网】青岛生活服务 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/qingdao-2.m3u8 |
| 391 | 地方频道 | 【内网】青岛都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/qingdao-4.m3u8 |
| 392 | 地方频道 | 【内网】青海卫视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/qinghai-qhws.m3u8 |
| 393 | 地方频道 | 【内网】青海经济生活 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/qinghai-qhsh.m3u8 |
| 394 | 地方频道 | 【内网】青海都市 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/qinghai-qhds.m3u8 |
| 395 | 地方频道 | 【内网】魔都眼 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-11.m3u8 |
| 396 | 地方频道 | 【内网】黄河电视台 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shanxi-huanghe.m3u8 |
| 397 | 地方频道 | 【内网】黑龙江影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/heilongjiang-hljys_hd.m3u8 |
| 398 | 地方频道 | 【内网】黑龙江新闻法治 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/heilongjiang-hljxw_hd.m3u8 |
| 399 | 地方频道 | 【内网】齐鲁频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-qlpd |
| 400 | 地方频道 | 东莞新闻综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.sun0769.com/dgrtv1/mp4tv1_800/index.m3u8 |
| 401 | 地方频道 | 云南娱乐 | ✅ 正常 | 1 | 1280x720 | 公网 | https://hwapi.yntv.net/62hdvf/q9vs1b.m3u8 |
| 402 | 地方频道 | 云南都市 | ✅ 正常 | 2 | 1280x720 | 公网 | https://hwapi.yntv.net/62hdvf/rjwt14.m3u8 |
| 403 | 地方频道 | 云霄综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zzyxxw.com:2443/live/xwzh.m3u8 |
| 404 | 地方频道 | 任丘综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/rqtv1/1500k/tzwj_video.m3u8 |
| 405 | 地方频道 | 兰州文旅 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplus.lzr.com.cn/wlpd/HD/live.m3u8 |
| 406 | 地方频道 | 兰州新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplus.lzr.com.cn/xwzh/HD/live.m3u8 |
| 407 | 地方频道 | 兴隆综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/xlzh/1500k/tzwj_video.m3u8 |
| 408 | 地方频道 | 剑阁综合 | ✅ 正常 | 1 | 960x528 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel105549/playlist.m3u8 |
| 409 | 地方频道 | 南京十八·生活 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive2.nbs.cn/hls/5ebd57e4-805b-4afa-a3db-17869e66fd13/index.m3u8 |
| 410 | 地方频道 | 南京文旅纪录 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive.nbs.cn/hls/cf27b244-95c1-4335-b78c-e9aac337f18d/index.m3u8 |
| 411 | 地方频道 | 南京新闻综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive1.nbs.cn/hls/0070b6da-9498-4a82-b76d-814dc663c686/index.m3u8 |
| 412 | 地方频道 | 古县综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://l2fpdktp.live.sxmty.com/live/hls/e4c3b363cc4549788e2d983f403e07db/d99ce1eb686e41b9afc888110bd95aa7.m3u8?zshanxd |
| 413 | 地方频道 | 名山综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://m3u8channel-bx.yunxya.com/nmip-media/channellive/channel104666/playlist.m3u8 |
| 414 | 地方频道 | 嘉佳卡通 | ✅ 正常 | 3 | 1280x720 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/jjkt.m3u8 |
| 415 | 地方频道 | 太谷新闻综合 | ✅ 正常 | 2 | 1024x768 | 公网 | https://p2.vzan.com/slowlive/596867413819827251/live.m3u8?zbid=1725814272&amp;amp;tpid=1516989100&amp;amp;type=0 |
| 416 | 地方频道 | 宁德文化旅游 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.0593tv.cn/live/d1znvar7tabf.m3u8 |
| 417 | 地方频道 | 宁德新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.0593tv.cn/live/aedcnbnyl2jd.m3u8 |
| 418 | 地方频道 | 宜昌三峡文旅生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplay.ycrmt.cn/sxgd/lysh.m3u8 |
| 419 | 地方频道 | 宜昌三峡综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://liveplay.ycrmt.cn/sxgd/zhpd.m3u8 |
| 420 | 地方频道 | 岭南戏曲 | ✅ 正常 | 2 | 960x540 | 公网 | https://37rgxrlbwv370sk6f1s.traesite.cn/gdtv/lnxq.m3u8 |
| 421 | 地方频道 | 平泉综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://jwcdnqx.hebyun.com.cn/live/pqzh/1500k/tzwj_video.m3u8 |
| 422 | 地方频道 | 广元公共 | ✅ 正常 | 1 | 1280x720 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel101257/playlist.m3u8 |
| 423 | 地方频道 | 广元综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel100999/playlist.m3u8 |
| 424 | 地方频道 | 广德生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.gdtv.ah.cn/live/newsTV.m3u8 |
| 425 | 地方频道 | 广西国际 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://hlscdn.liangtv.cn/live/0234c48e0bc24fe1b41b9999a253e581/1075ee38e04f490690f6a36a16e09c79.m3u8 |
| 426 | 地方频道 | 延边新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://srs.iybtv.cn/video/YBTV11/index.m3u8 |
| 427 | 地方频道 | 张掖新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://play.kankanlive.com/live/1720583434627241.m3u8 |
| 428 | 地方频道 | 怀仁综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://1yp7hc5p.live.sxmty.com/live/hls/bff8529922344209985b6e49baa9555a/efa2543628fc4a7ea93d3d6c975f77dc-1.m3u8 |
| 429 | 地方频道 | 扬州新闻 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://yztv-wshls.yzbtv.cn/live/8bb.m3u8 |
| 430 | 地方频道 | 扬州民生 | ✅ 正常 | 1 | 1280x720 | 公网 | https://yztv-wshls.yzbtv.cn/live/8bd.m3u8 |
| 431 | 地方频道 | 昌黎综合 | ✅ 正常 | 2 | 1280x720 | 公网 | https://jwcdnqx.hebyun.com.cn/live/clzhpd/1500k/tzwj_video.m3u8?zhebd |
| 432 | 地方频道 | 晋江电视台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.ijjnews.com/jjtv/sd/live.m3u8 |
| 433 | 地方频道 | 普陀电视台 | ✅ 正常 | 1 | 1280x720 | 公网 | https://l.cztvcloud.com/channels/lantian/SXputuo1/720p.m3u8 |
| 434 | 地方频道 | 朝天综合 | ✅ 正常 | 1 | 960x528 | 公网 | https://m3u8.channel.dzsm.com/nmip-media/channellive/channel104601/playlist.m3u8 |
| 435 | 地方频道 | 来宾综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://zb.gxlbamc.com:1935/live/lbzh.stream/playlist.m3u8 |
| 436 | 地方频道 | 松原新闻综合 | ✅ 正常 | 2 | 1280x720 | 公网 | https://stream2.jlntv.cn/sytv/sd/live.m3u8 |
| 437 | 地方频道 | 格尔木新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://miku-live-hls-gemwkl-tv.geermurmt.cn/gemwkl-tv/xwzh.m3u8?sign=bd290c67d513b07aa49842b8aedd02c2&t=1876791311 |
| 438 | 地方频道 | 梅州客家生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://livepull.hellohakka.cn/live/ch_kejiashenghuo.m3u8 |
| 439 | 地方频道 | 梨园频道 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://dxtx.hntv.tv/live/lypd.m3u8?txSecret=10c771842a0be59e8b575d765173ec96&txTime=7B923E0A&wsSecret=41543190cdf375f1c |
| 440 | 地方频道 | 武进新闻 | ✅ 正常 | 1 | 720x576 | 公网 | https://live.wjyanghu.com/live/CH1.m3u8 |
| 441 | 地方频道 | 江都频道 | ✅ 正常 | 1 | 1280x720 | 公网 | https://yztv-wshls.yzbtv.cn/live/8c1.m3u8 |
| 442 | 地方频道 | 汾西综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://qmmqvzoz.live.sxmty.com/live/hls/f24f8a390c084386a564074c9260100c/be3fdf07606145739ab2c4b80fe0136a.m3u8?zshanxd |
| 443 | 地方频道 | 海宁新闻综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://p2hs.vzan.com/slowlive/317913155078575177/live.m3u8 |
| 444 | 地方频道 | 清河经济综艺 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/qinghe1/1500k/tzwj_video.m3u8 |
| 445 | 地方频道 | 湖南经视 | ✅ 正常 | 2 | 1920x1080 | 公网 | https://p8.vzan.com/slowlive/415983998730568937/live.m3u8 |
| 446 | 地方频道 | 甘孜综合 | ✅ 正常 | 2 | 1280x720 | 公网 | https://m3u8channel.ganzitv.com/nmip-media/channellive/channel1/playlist.m3u8 |
| 447 | 地方频道 | 白城电视台 | ✅ 正常 | 1 | 720x576 | 公网 | https://stream2.jlntv.cn/baicheng1/sd/live.m3u8 |
| 448 | 地方频道 | 石狮新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-new.chinashishi.net/SSTV/sd/live.m3u8 |
| 449 | 地方频道 | 福州生活 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zohi.tv/video/s10001-fztv-3/index.m3u8 |
| 450 | 地方频道 | 福州综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zohi.tv/video/s10001-fztv-1/index.m3u8 |
| 451 | 地方频道 | 苏州文化生活 | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv3.m3u8 |
| 452 | 地方频道 | 苏州新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv1.m3u8 |
| 453 | 地方频道 | 苏州生活资讯 | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv5.m3u8 |
| 454 | 地方频道 | 苏州电影娱乐 | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv4.m3u8 |
| 455 | 地方频道 | 苏州社会经济 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-auth.51kandianshi.com/szgd/csztv2.m3u8 |
| 456 | 地方频道 | 荆门新闻综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.jmtv.com.cn/xwzh/sd/live.m3u8?_upt=341f4b8e1791883036 |
| 457 | 地方频道 | 荥经综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://m3u8channel-yj.yunxya.com/nmip-media/channellive/channel101140/playlist.m3u8 |
| 458 | 地方频道 | 西峰综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://play.kankanlive.com/live/1683944827526991.m3u8 |
| 459 | 地方频道 | 邗江频道 | ✅ 正常 | 1 | 1280x720 | 公网 | https://yztv-wshls.yzbtv.cn/live/8c3.m3u8 |
| 460 | 地方频道 | 邢台生活 | ✅ 正常 | 1 | 1280x720 | 公网 | https://jwcdnqx.hebyun.com.cn/live/xtcsshpd/1500k/tzwj_video.m3u8 |
| 461 | 地方频道 | 邢台综合 | ✅ 正常 | 1 | 1280x720 | 公网 | https://jwplay.hebyun.com.cn:443/live/xtsrmtzs/1500k/tzwj_video.m3u8 |
| 462 | 地方频道 | 邯郸公共 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/hdgg/1500k/tzwj_video.m3u8 |
| 463 | 地方频道 | 邯郸新闻 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/hdxwzh/1500k/tzwj_video.m3u8 |
| 464 | 地方频道 | 邯郸科技教育 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jwcdnqx.hebyun.com.cn/live/hdkj/1500k/tzwj_video.m3u8 |
| 465 | 地方频道 | 长子综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://www.wxhcgbds.com:8081/channelTv/WXTV_1.m3u8?zshanxd |
| 466 | 地方频道 | 雅安新闻综合 | ✅ 正常 | 3 | 1920x1080 | 公网 | https://m3u8channel.yunxya.com/nmip-media/channellive/channel100028/playlist.m3u8 |
| 467 | 地方频道 | 青川综合 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://qcfile.qcrmt.com/nmip-media/channellive/channel100933/playlist.m3u8 |
| 468 | 地方频道 | 黑龙江文体 | ✅ 正常 | 2 | 1280x720 | 公网 | https://idclive.hljtv.com:4430/live/hljwy_hd.m3u8 |
| 469 | 地方频道 | 黑龙江都市 | ✅ 正常 | 2 | 1280x720 | 公网 | https://idclive.hljtv.com:4430/live/dushi_hd.m3u8 |
| 470 | 影视剧场 | Action Hollywood | ✅ 正常 | 1 | 640x360 | 公网 | https://cdn-apse1-prod.tsv2.amagi.tv/linear/amg01076-lightningintern-actionhollywood-samsungau/playlist.m3u8 |
| 471 | 影视剧场 | LG 1 Film | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.ads.ottera.tv/playlist.m3u8?network_id=15465&avod=1&coppa=0&td=6&is_lat=[LMT]&dnt=[DNS]&us_privacy=[US_PR |
| 472 | 影视剧场 | LG 1 Spotlight | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.ads.ottera.tv/playlist.m3u8?network_id=13959&avod=1&coppa=0&td=6&is_lat=[LMT]&dnt=[DNS]&us_privacy=[US_PR |
| 473 | 影视剧场 | Mytime Movie | ✅ 正常 | 1 | 640x360 | 公网 | https://appletree-mytimeau-samsung.amagi.tv/playlist.m3u8 |
| 474 | 影视剧场 | SBS Drama | ✅ 正常 | 1 | 1280x720 | 公网 | https://ads.its-newid.net/api/manifest.m3u8?tp=lg_channels&channel_name=sbsk-drama&channel_id=newid_008&mpf=c064f5f4-39a |
| 475 | 影视剧场 | 重温经典 | ✅ 正常 | 1 | 1920x1080 | 公网 | http://8.138.7.223/tv/cwjd.php |
| 476 | 英文台 | 10 Bold | ✅ 正常 | 1 | 854x480 | 公网 | https://dce3793146fef017.mediapackage.us-west-2.amazonaws.com/out/v1/55cdf73af7894775ba6de8f57482b66a/CMAF_HLS/index.m3u |
| 477 | 英文台 | Al Hadath العربية | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.alarabiya.net/alarabiapublish/alhadath.smil/alarabiapublish/alhadath_1080p/chunks.m3u8 |
| 478 | 英文台 | Al Jazeera English | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-hls-web-aje-gcp.thehlive.com/AJE/index.m3u8 |
| 479 | 英文台 | BBC News | ✅ 正常 | 1 | 1280x720 | 公网 | https://vs-hls-push-ww-live.akamaized.net/x=4/i=urn:bbc:pips:service:bbc_news_channel_hd/t=3840/v=pv14/b=5070016/main.m3 |
| 480 | 英文台 | Botflix TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://hls.botflix.tv/tv/index.m3u8 |
| 481 | 英文台 | DW Español Ⓢ | ✅ 正常 | 1 | 1280x720 | 公网 | https://dwamdstream104.akamaized.net/hls/live/2015530/dwstream104/stream04/streamPlaylist.m3u8 |
| 482 | 英文台 | Global News | ✅ 正常 | 2 | 848x480 | 公网 | https://live.corusdigitaldev.com/groupd/live/49a91e7f-1023-430f-8d66-561055f3d0f7/live.isml/.m3u8 |
| 483 | 英文台 | ICI Montreal | ✅ 正常 | 1 | 1280x720 | 公网 | https://amdici.akamaized.net/hls/live/873426/ICI-Live-Stream/master.m3u8 |
| 484 | 英文台 | NOW Rock | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-now90s-samsungnz.amagi.tv/playlist.m3u8 |
| 485 | 英文台 | NTN | ✅ 正常 | 1 | 1280x720 | 公网 | https://cdn15.live-tv.cloud/ua_infinitas_tv/ntn-abr/playlist.m3u8 |
| 486 | 英文台 | Now 80's | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-now80s-samsungnz.amagi.tv/playlist.m3u8 |
| 487 | 英文台 | Now 80s | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-now80s-samsunguk.amagi.tv/playlist.m3u8 |
| 488 | 英文台 | Peer TV South Tyrol | ✅ 正常 | 1 | 1920x1080 | 公网 | https://iptv.peer.biz/live/peertv-en.m3u8 |
| 489 | 英文台 | Russia Today Ⓖ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-glb.rttv.com/live/rtnews/playlist.m3u8 |
| 490 | 英文台 | SABC News | ✅ 正常 | 1 | 426x240 | 公网 | https://sabconetanw.cdn.mangomolo.com/news/smil:news.stream.smil/chunklist_b250000_t64MjQwcA==.m3u8 |
| 491 | 英文台 | Savoir Média | ✅ 正常 | 1 | 640x360 | 公网 | https://hls.savoir.media/live/stream.m3u8 |
| 492 | 英文台 | TRT World | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/test_trt_world_atktv/playlist.m3u8 |
| 493 | 英文台 | ДІМ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/telekanal_dim/playlist.m3u8 |
| 494 | 英文台 | 【内网】France 24 English | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/asian-live-france24-en |
| 495 | 体育频道 | 【内网】ACCDN | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-accdn.m3u8 |
| 496 | 体育频道 | 【内网】FIFA+ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-fifa.m3u8 |
| 497 | 体育频道 | 【内网】FloRacing | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-floracing.m3u8 |
| 498 | 体育频道 | 【内网】MTRSPT1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-mtrspt1.m3u8 |
| 499 | 体育频道 | 【内网】World Poker Tour | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cp-3ed6edb30b52d39f.m3u8 |
| 500 | 体育频道 | 【内网】体坛名栏汇 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/629943305 |
| 501 | 体育频道 | 【内网】四海钓鱼 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/637444975 |
| 502 | 体育频道 | 【内网】天津体育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tianjin-sports.m3u8 |
| 503 | 体育频道 | 【内网】安徽综艺体育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/anhui-zytytv.m3u8 |
| 504 | 体育频道 | 【内网】山东体育休闲 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-typd |
| 505 | 体育频道 | 【内网】杭州青少体育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hangzhou-youth.m3u8 |
| 506 | 体育频道 | 【内网】武术世界 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hntv-156 |
| 507 | 体育频道 | 【内网】江苏体育休闲 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-665.m3u8 |
| 508 | 体育频道 | 【内网】河北文旅体育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-10516510.m3u8 |
| 509 | 体育频道 | 【内网】福建文旅体育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/fjtv-province-665248752898248704.m3u8 |
| 510 | 体育频道 | 【内网】赛事最经典 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/646596895 |
| 511 | 体育频道 | 【内网】陕西体育休闲频道 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/shaanxi-sports-leisure.m3u8 |
| 512 | 少儿动画 | Kartoon Channel | ✅ 正常 | 1 | 640x360 | 公网 | https://lightning-fnf-samsungaus.amagi.tv/playlist.m3u8 |
| 513 | 少儿动画 | 【内网】优漫卡通 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-667.m3u8 |
| 514 | 少儿动画 | 【内网】内蒙古少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/nmtv-kids.m3u8 |
| 515 | 少儿动画 | 【内网】山东少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/iqilu-sepd |
| 516 | 少儿动画 | 【内网】江西少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jxntv-kids.m3u8 |
| 517 | 少儿动画 | 【内网】河北少儿科教 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-10516511.m3u8 |
| 518 | 少儿动画 | 【内网】浙江少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-108.m3u8 |
| 519 | 少儿动画 | 【内网】海南少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/hnntv-7 |
| 520 | 少儿动画 | 【内网】甘肃少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gansu-4.m3u8 |
| 521 | 少儿动画 | 【内网】福建少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/fjtv-province-665248553475870720.m3u8 |
| 522 | 少儿动画 | 【内网】经典动画大集合 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/629942219 |
| 523 | 少儿动画 | 【内网】金鹰卡通 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/mgtv-287.m3u8 |
| 524 | 少儿动画 | 【内网】黑龙江少儿 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/heilongjiang-hljse_hd.m3u8 |
| 525 | 少儿动画 | 福州少儿 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.zohi.tv/video/s10001-fztv-4/index.m3u8 |
| 526 | 纪实景观 | 【内网】“医声传健康 科普绽风采”健康科普大赛 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/beijing-live-6-504t18l021f98goab48ntel0npj.m3u8 |
| 527 | 纪实景观 | 【内网】“医声传健康 科普绽风采！”健康科普大赛 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/beijing-live-6-52s9glkh9pc9spqf63205m9cnh8.m3u8 |
| 528 | 纪实景观 | 【内网】【20261225】布局60分——吴蕊 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/beijing-live-6-57nu40ke5829pt86k28oj2or8av.m3u8 |
| 529 | 纪实景观 | 【内网】云南白马雪山自然保护区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/ipanda-yunnan-baima-snow-mountain.m3u8 |
| 530 | 纪实景观 | 【内网】保定 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605042.m3u8 |
| 531 | 纪实景观 | 【内网】北外滩 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-scenic-13973.m3u8 |
| 532 | 纪实景观 | 【内网】唐山 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605039.m3u8 |
| 533 | 纪实景观 | 【内网】外滩观光平台 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-scenic-13755.m3u8 |
| 534 | 纪实景观 | 【内网】外白渡桥 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-scenic-13974.m3u8 |
| 535 | 纪实景观 | 【内网】定州 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-10936263.m3u8 |
| 536 | 纪实景观 | 【内网】廊坊 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605041.m3u8 |
| 537 | 纪实景观 | 【内网】张家口 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605035.m3u8 |
| 538 | 纪实景观 | 【内网】慢直播｜云赏石家庄正定古城 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/beijing-live-6-56h0mbnjsvi9v7pcmsdckvsfbpo.m3u8 |
| 539 | 纪实景观 | 【内网】慢直播｜副中心五河交汇——北京邮储大厦（副中心）2026 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/beijing-live-6-50i9985soo091qr2sdcmaq86rso.m3u8 |
| 540 | 纪实景观 | 【内网】慢直播｜秦皇岛阿那亚 静听潮起潮落 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/beijing-live-6-5175bgu33ab9id9v5hco8nbp506.m3u8 |
| 541 | 纪实景观 | 【内网】成都基地 24小时 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/ipanda-chengdu.m3u8 |
| 542 | 纪实景观 | 【内网】承德 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605049.m3u8 |
| 543 | 纪实景观 | 【内网】松江融媒慢直播 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/songjiang-slow-live.m3u8 |
| 544 | 纪实景观 | 【内网】江苏大丰麋鹿国家级自然保护区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/ipanda-jiangsu-dafeng-milu.m3u8 |
| 545 | 纪实景观 | 【内网】沧州 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605043.m3u8 |
| 546 | 纪实景观 | 【内网】熊猫频道01高清 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/609158151 |
| 547 | 纪实景观 | 【内网】熊猫频道1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/608933610 |
| 548 | 纪实景观 | 【内网】熊猫频道2 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/608933640 |
| 549 | 纪实景观 | 【内网】熊猫频道3 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/608934619 |
| 550 | 纪实景观 | 【内网】熊猫频道4 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/608934721 |
| 551 | 纪实景观 | 【内网】生活频道精彩节目陪你度过每一天！ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/beijing-live-6-50o0kdlqgl89ir9reskt2gfjnqd.m3u8 |
| 552 | 纪实景观 | 【内网】石家庄 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605050.m3u8 |
| 553 | 纪实景观 | 【内网】秦皇岛 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605037.m3u8 |
| 554 | 纪实景观 | 【内网】衡水 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605044.m3u8 |
| 555 | 纪实景观 | 【内网】邢台 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605045.m3u8 |
| 556 | 纪实景观 | 【内网】邯郸 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605046.m3u8 |
| 557 | 纪实景观 | 【内网】陆家嘴 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-scenic-15989.m3u8 |
| 558 | 纪实景观 | 【内网】雄安新区 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/hebtv-11605048.m3u8 |
| 559 | 纪实景观 | 【内网】魔都眼景观 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/kankanews-scenic-12835.m3u8 |
| 560 | 纪实景观 | 三汊河 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/e01482be-9a78-4c14-a76a-250f733fd993/index.m3u8 |
| 561 | 纪实景观 | 五四广场 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/aqdwsgc2022/manifest.m3u8 |
| 562 | 纪实景观 | 五马渡 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive1.nbs.cn/hls/019fe26e-5595-4330-a3be-df72d5e01e6b/index.m3u8 |
| 563 | 纪实景观 | 兵团五师双河影 | ✅ 正常 | 1 | 720x480 | 公网 | https://liveout.btzx.com.cn/62ds9e/6o77s4.m3u8?zxinjd |
| 564 | 纪实景观 | 北极阁 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/157b42cc-93a7-42aa-89e7-0a07452ad4c3/index.m3u8 |
| 565 | 纪实景观 | 南京南站 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/ed208474-9d66-48d1-adfe-55f0d783915c/index.m3u8 |
| 566 | 纪实景观 | 南京眼 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/2496cb32-fa2a-469b-bfd7-2d1991d671d5/index.m3u8 |
| 567 | 纪实景观 | 奥帆中心 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/aqdafzx2022/manifest.m3u8 |
| 568 | 纪实景观 | 快速路大润发方向 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/sxt1/manifest.m3u8 |
| 569 | 纪实景观 | 成都·一号别墅A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao09_2/index.m3u8 |
| 570 | 纪实景观 | 成都·一号别墅B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao10_2/index.m3u8 |
| 571 | 纪实景观 | 成都·成年园A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao01_2/index.m3u8 |
| 572 | 纪实景观 | 成都·成年园B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao02_2/index.m3u8 |
| 573 | 纪实景观 | 成都·母子园A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao07_2/index.m3u8 |
| 574 | 纪实景观 | 成都·母子园B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao08_2/index.m3u8 |
| 575 | 纪实景观 | 石臼湖 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive1.nbs.cn/hls/2a317dc5-f482-48ce-8bad-20a0b33926a3/index.m3u8 |
| 576 | 纪实景观 | 石象路 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://yunlive.nbs.cn/live/mzb_sxl_1/playlist.m3u8 |
| 577 | 纪实景观 | 紫金山 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/aff6d607-073a-4b4b-ab42-2f65f2b9ac4c/index.m3u8 |
| 578 | 纪实景观 | 胶宁高架福州路口 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/sxt3/manifest.m3u8 |
| 579 | 纪实景观 | 胶宁高架银川西路口 | ✅ 正常 | 1 | 1280x720 | 公网 | https://video10.qtv.com.cn/sxt2/manifest.m3u8 |
| 580 | 纪实景观 | 都江堰·优悠 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao15_2/index.m3u8 |
| 581 | 纪实景观 | 都江堰·吉福A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao11_2/index.m3u8 |
| 582 | 纪实景观 | 都江堰·吉福B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao18_2/index.m3u8 |
| 583 | 纪实景观 | 都江堰·新乔 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao13_2/index.m3u8 |
| 584 | 纪实景观 | 都江堰·春野、秋野 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao20_2/index.m3u8 |
| 585 | 纪实景观 | 都江堰·瑞喜、乔怡A | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao12_2/index.m3u8 |
| 586 | 纪实景观 | 都江堰·瑞喜、乔怡B | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao16_2/index.m3u8 |
| 587 | 纪实景观 | 都江堰·青灵 | ✅ 正常 | 1 | 1280x720 | 公网 | https://gcwbndali.v.myalicdn.com/gcwbnd/xiongmao14_2/index.m3u8 |
| 588 | 纪实景观 | 长江大桥 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/292e69b9-9ca1-4908-bba0-32438dd7c464/index.m3u8 |
| 589 | 纪实景观 | 音乐台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive1.nbs.cn/hls/3c38d3ba-ee74-4b93-933c-da8e1e5418fa/index.m3u8 |
| 590 | 纪实景观 | 鼓楼广场 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://nklive2.nbs.cn/hls/82df63bc-e231-4b84-a277-30f603dd44ca/index.m3u8 |
| 591 | 其他频道 | +Perfil | ✅ 正常 | 1 | 854x480 | 公网 | https://unlimited1-us.dps.live/perfiltv/perfiltv.smil/perfiltv/livestream2/chunks.m3u8 |
| 592 | 其他频道 | 12 Tv Parma | ✅ 正常 | 1 | 960x540 | 公网 | https://5929b138b139d.streamlock.net/12TVParma/livestream/playlist.m3u8 |
| 593 | 其他频道 | 16TV | ✅ 正常 | 1 | 640x360 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/16tv.sdp/playlist.m3u8 |
| 594 | 其他频道 | ABN China | ✅ 正常 | 1 | 640x360 | 公网 | https://mediaserver.abnvideos.com/streams/abnchina.m3u8 |
| 595 | 其他频道 | AM Terni Television | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream9.xdevel.com/video0s976364-1176/stream/playlist.m3u8 |
| 596 | 其他频道 | AMC音乐 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://AMChls.wns.live/hls/stream.m3u8 |
| 597 | 其他频道 | Advocate Broadcasting Network | ✅ 正常 | 1 | 854x480 | 公网 | https://viewmedia7219.bozztv.com/wmedia/viewmedia100/web_045/Stream/playlist.m3u8 |
| 598 | 其他频道 | Aghapy TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://5b622f07944df.streamlock.net/aghapy.tv/aghapy.smil/playlist.m3u8 |
| 599 | 其他频道 | Al Arabiya Business | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.alarabiya.net/alarabiapublish/aswaaq.smil/playlist.m3u8 |
| 600 | 其他频道 | Al Rayyan | ✅ 正常 | 1 | 640x360 | 公网 | https://alrayyancdn.vidgyor.com/pub-noalrayy3pwz0l/liveabr/playlist_dvr.m3u8 |
| 601 | 其他频道 | Al Rayyan Old TV | ✅ 正常 | 1 | 640x360 | 公网 | https://alrayyancdn.vidgyor.com/pub-nooldraybinbdh/liveabr/playlist_dvr.m3u8 |
| 602 | 其他频道 | Al Wousta | ✅ 正常 | 1 | 1920x1080 | 公网 | https://svs.itworkscdn.net/alwoustalive/alwoustatv.smil/playlist.m3u8 |
| 603 | 其他频道 | Alabbassia TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.alabbassia.com/live/alabbassia/index.m3u8 |
| 604 | 其他频道 | AlbKanale Music TV Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://albportal.net/albkanalemusic.m3u8 |
| 605 | 其他频道 | Alert | ✅ 正常 | 1 | 1024x576 | 公网 | https://itv.streams.ovh/ALEERT/ALEERT/playlist.m3u8 |
| 606 | 其他频道 | Alfa Ⓢ | ✅ 正常 | 1 | 1024x576 | 公网 | https://irrtv2.digitacdn.net/live/ott/irrtv/playlist.m3u8?organizationId=229401409&suiteItemId=230439940 |
| 607 | 其他频道 | Alpauno | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/alpaunotv/alpaunotv/playlist.m3u8 |
| 608 | 其他频道 | Angel TV Chinese (720p) | ✅ 正常 | 1 | 1280x720 | 公网 | https://janya-digimix.akamaized.net/vglive-sk-999451/chinese/ngrp:angelchinese_all/playlist.m3u8 |
| 609 | 其他频道 | Anhui TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://restream.pdtvhd.com/memfs/c1cd2ed0-3b2b-4c25-af98-a7fb0b1eb130.m3u8 |
| 610 | 其他频道 | Antena 3 CNN | ✅ 正常 | 1 | 640x360 | 公网 | https://live3vox.antenaplay.ro/a3free/a3free.m3u8 |
| 611 | 其他频道 | Antenna 2 Bergamo | ✅ 正常 | 1 | 1280x720 | 公网 | https://58f12ffd2447a.streamlock.net/Antenna2/livestream/playlist.m3u8 |
| 612 | 其他频道 | Arirang | ✅ 正常 | 2 | 640x360 | 公网 | https://amdlive-ch01-g-ctnd-com.akamaized.net/arirang_1gch/smil:arirang_1gch.smil/playlist.m3u8 |
| 613 | 其他频道 | Aristanis SuperTv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://video2.azotosolutions.com:1936/supertvoristano/supertvoristano/playlist.m3u8 |
| 614 | 其他频道 | Arte Network Orler | ✅ 正常 | 1 | 1280x720 | 公网 | https://tsw.streamingwebtv24.it:1936/artenetwork/artenetwork/playlist.m3u8 |
| 615 | 其他频道 | AsianBox | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/AsianBOX/HLSv3-FTA/AsianBOX.m3u8 |
| 616 | 其他频道 | Astra | ✅ 正常 | 1 | 1920x1080 | 公网 | https://server.gointernet.gr/live/livestream.m3u8 |
| 617 | 其他频道 | Astro 欢喜台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn3.indevs.in/stream/live/hxt/ |
| 618 | 其他频道 | Auto TV (720p) | ✅ 正常 | 1 | 850x480 | 公网 | https://cdn4.skygo.mn/live/disk1/AutoTV/HLSv3-FTA/AutoTV.m3u8 |
| 619 | 其他频道 | BOM Channel | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/canale6/canale6/playlist.m3u8 |
| 620 | 其他频道 | BRTV Kaku Childrens Channel | ✅ 正常 | 1 | 720x576 | 公网 | http://221.120.140.115:8000/play/a01f |
| 621 | 其他频道 | BTB HD (720p) | ✅ 正常 | 1 | 1600x900 | 公网 | https://emisja.btb.j00r.us/iptv/session/1/live.m3u8 |
| 622 | 其他频道 | BX1 | ✅ 正常 | 1 | 1280x720 | 公网 | https://59959724487e3.streamlock.net/stream/live/playlist.m3u8 |
| 623 | 其他频道 | Bantan | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Popcorn/HLSv3-FTA/Popcorn.m3u8 |
| 624 | 其他频道 | BeJoy.Kids | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.paroledivita.org/bejoy.m3u8 |
| 625 | 其他频道 | Bella e Monella TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58d921499d3d3.streamlock.net/RadioBelllaemonellaTV/livestream/playlist.m3u8 |
| 626 | 其他频道 | Bergamo Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://db142859fd5541b09de25d6507f1f2d3.msvdn.net/live/S17501676/oIxAsgEEA46M/playlist.m3u8?DVR |
| 627 | 其他频道 | Bialogardzka Telewizja Kablowa (1080p) | ✅ 正常 | 1 | 800x450 | 公网 | https://bsmbialogard.pl/live/index.m3u8 |
| 628 | 其他频道 | Bloomberg TV Mongolia HD (720p) | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/BloombergMon/HLSv3-FTA/BloombergMon.m3u8 |
| 629 | 其他频道 | Budapest Európa TV | ✅ 正常 | 1 | 720x576 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/bpetv.sdp/playlist.m3u8 |
| 630 | 其他频道 | C1 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/C1/HLSv3-FTA/C1.m3u8 |
| 631 | 其他频道 | CGNTV Chinese | ✅ 正常 | 1 | 1920x1080 | 公网 | https://d3e05csss9c272.cloudfront.net/out/v1/f0bf71c57581470fb9379f603e8f5d83/CGNWebLiveCN.m3u8 |
| 632 | 其他频道 | CMC TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.cmctv.hr:49998/cmc/live.m3u8 |
| 633 | 其他频道 | CNA 亚洲新闻台 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live1.mediadesk.al/cnatvlive.m3u8 |
| 634 | 其他频道 | Cafe Tv 24 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://srvx1.selftv.video/cafe/live/playlist.m3u8 |
| 635 | 其他频道 | Canal 1 | ✅ 正常 | 1 | 1280x720 | 公网 | https://vid.canal1cr.com:3424/multi_live/play_720.m3u8 |
| 636 | 其他频道 | Canal Once | ✅ 正常 | 1 | 1920x1080 | 公网 | https://vivo.canaloncelive.tv/secureoncedos/oncedigital/playlist.m3u8 |
| 637 | 其他频道 | Canale 10 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nrvideo1.newradio.it:1936/desxcerbht/desxcerbht/playlist.m3u8 |
| 638 | 其他频道 | Canale 21 Extra | ✅ 正常 | 1 | 640x360 | 公网 | https://ch21extra-cdn.encoders.immergo.tv/master.m3u8 |
| 639 | 其他频道 | Casa Sanremo Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://router.xdevel.com/video0s975911-633/stream/playlist_dvr.m3u8 |
| 640 | 其他频道 | Changsha News Channel | ✅ 正常 | 1 | 1280x720 | 公网 | https://35848-live.hlsplay.aodianyun.com/guangdianyun_35848/tv_channel_346.m3u8?auth_key=1827562249-0-0-3d20ddee1ec840d7 |
| 641 | 其他频道 | China Travel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://fastlive.cctvplus.com/out/v1/ca6f9297b7314a63959435028af287fc/index.m3u8 |
| 642 | 其他频道 | Chuxiong News Channel | ✅ 正常 | 1 | 1280x720 | 公网 | http://hwapi.yntv.net/ew265l/848y54.m3u8 |
| 643 | 其他频道 | Cittaceleste Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://sportitaliaamd.akamaized.net/live/Cittaceleste/hls/A990687F506536598442FC5CD12C97CB78873FBA/index.m3u8 |
| 644 | 其他频道 | CityTV (Belváros Lipótváros) | ✅ 正常 | 1 | 720x576 | 公网 | https://citytv.hu/playlist.m3u8 |
| 645 | 其他频道 | DTV Ⓖ | ✅ 正常 | 1 | 1280x720 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay44_1/livestream002.sdp/playlist.m3u8 |
| 646 | 其他频道 | Di.Tv 80 | ✅ 正常 | 1 | 720x576 | 公网 | https://5f22d76e220e1.streamlock.net/ditv80/ditv80/playlist.m3u8 |
| 647 | 其他频道 | Dragon TV International | ✅ 正常 | 1 | 1920x1080 | 公网 | https://restream.pdtvhd.com/memfs/0b1b95c9-3543-4af9-9fdb-cf45f1602f17.m3u8 |
| 648 | 其他频道 | Enjoy Television | ✅ 正常 | 1 | 1280x720 | 公网 | https://str27.fluid.stream/EnjoyTelevision/livestream/playlist.m3u8 |
| 649 | 其他频道 | Estrella TV | ✅ 正常 | 2 | 1920x1080 | 公网 | https://estrellatv-oando.amagi.tv/playlistR1080p.m3u8 |
| 650 | 其他频道 | Euro Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/eurotv/eurotv/playlist.m3u8 |
| 651 | 其他频道 | FehérvárTV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay44_1/HDE046.sdp/playlist.m3u8 |
| 652 | 其他频道 | Folketinget TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdnapi.kaltura.com/p/2158211/sp/327418300/playManifest/entryId/1_24gfa7qq/protocol/https/format/applehttp/a.m3u8 |
| 653 | 其他频道 | France 24 Español | ✅ 正常 | 2 | 1920x1080 | 公网 | https://live.france24.com/hls/live/2037220-b/F24_ES_HI_HLS/master_5000.m3u8 |
| 654 | 其他频道 | France 24 法语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.france24.com/hls/live/2037179-b/F24_FR_HI_HLS/master_5000.m3u8 |
| 655 | 其他频道 | France 24 英语 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.france24.com/hls/live/2037218-b/F24_EN_HI_HLS/master_5000.m3u8 |
| 656 | 其他频道 | GB News | ✅ 正常 | 1 | 640x360 | 公网 | https://rakutenaa-lightning-gbnews-rakuten-ccoa9.amagi.tv/playlist/rakutenAA-lightning-gbnews-rakuten/playlist.m3u8 |
| 657 | 其他频道 | GO-TV Channel | ✅ 正常 | 1 | 1280x720 | 公网 | https://6zklxkbbdw9b-hls-live.mariatvcdn.it/msmotor/2f759512164fc6fe4acbed6a5648993a.sdp/playlist.m3u8 |
| 658 | 其他频道 | Globo Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://nrvideo1.newradio.it:1936/awrgaebshj/awrgaebshj/playlist.m3u8 |
| 659 | 其他频道 | Gnomi | ✅ 正常 | 1 | 1280x720 | 公网 | https://live.streams.ovh:8081/gnomitv/index.m3u8 |
| 660 | 其他频道 | Graham Norton | ✅ 正常 | 2 | 1920x1080 | 公网 | https://amg00654-itv-amg00654c35-rakuten-gb-7598.playouts.now.amagi.tv/playlist1080_p.m3u8 |
| 661 | 其他频道 | Gyöngyös TV | ✅ 正常 | 1 | 720x420 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay44_1/HDE043.sdp/playlist.m3u8 |
| 662 | 其他频道 | Handicap TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://srv.webtvmanager.fr:3697/stream/play.m3u8 |
| 663 | 其他频道 | Hebei TV (540p) | ✅ 正常 | 1 | 960x540 | 公网 | https://restream.pdtvhd.com/memfs/1db8c005-9365-4b32-94a4-3736987b5646.m3u8 |
| 664 | 其他频道 | History Hit | ✅ 正常 | 2 | 1920x1080 | 公网 | https://lds-timeline-rakuten.amagi.tv/1080p-cc/index.m3u8 |
| 665 | 其他频道 | Huda TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://cdn.bestream.io:19360/elfaro1/elfaro1.m3u8 |
| 666 | 其他频道 | Hunan Entertainment Channel | ✅ 正常 | 1 | 1280x720 | 公网 | http://192.151.150.154/live/hnyl.m3u8 |
| 667 | 其他频道 | Hunan Politics & Law Channel | ✅ 正常 | 1 | 1280x720 | 公网 | https://35848-live.hlsplay.aodianyun.com/guangdianyun_35848/tv_channel_348.m3u8?auth_key=1827562234-0-0-3a3362dd1bca568e |
| 668 | 其他频道 | Hír TV | ✅ 正常 | 1 | 1440x1080 | 公网 | https://video11.videa.hu/static/live/8.3754346.2530409.1.0.1.1/index.m3u8 |
| 669 | 其他频道 | Iraq Future Ⓢ | ✅ 正常 | 1 | 854x480 | 公网 | https://viewmedia7219.bozztv.com/wmedia/viewmedia100/web_040/Stream/playlist.m3u8 |
| 670 | 其他频道 | Itage TV | ✅ 正常 | 1 | 426x240 | 公网 | https://viewmedia7219.bozztv.com/wmedia/viewmedia100/web_011/Stream/playlist.m3u8 |
| 671 | 其他频道 | Iunior Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/iuniortv/iuniortv/playlist.m3u8 |
| 672 | 其他频道 | Jilin City Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/7e8474e6daea44ccaa5aa2300191439e/index.m3u8 |
| 673 | 其他频道 | Jilin Lifestyle Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/0a76740c72b74fabae611845aa21e06a/index.m3u8 |
| 674 | 其他频道 | Jilin Movie Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/906341e6f19b4c4bacdc89941eb85d12/index.m3u8 |
| 675 | 其他频道 | Jilin Rural Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/3ffc4824dce54b92be185555923ce382/index.m3u8 |
| 676 | 其他频道 | Jim | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-fi.tvkaista.net/jim/live.m3u8?src=freetv |
| 677 | 其他频道 | Kanizsa TV | ✅ 正常 | 1 | 700x400 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/kanizsavtv.sdp/playlist.m3u8 |
| 678 | 其他频道 | Kapos TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay01/broadcast004.sdp/playlist.m3u8 |
| 679 | 其他频道 | Klasik | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdnsk003.panaccess.com/local/Markiza_Klasik/index.m3u8 |
| 680 | 其他频道 | Komáromi Televízió | ✅ 正常 | 1 | 700x400 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay01/HDE017.sdp/playlist.m3u8 |
| 681 | 其他频道 | Kutonen | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-fi.tvkaista.net/kutonen/live.m3u8?src=freetv |
| 682 | 其他频道 | La 8 Mediterráneo | ✅ 正常 | 1 | 1920x1080 | 公网 | https://newscript.gestec-video.com/hls/8TVEVENTOS.m3u8 |
| 683 | 其他频道 | Latina | ✅ 正常 | 1 | 1920x1080 | 公网 | https://redirector.rudo.video/hls-video/567ffde3fa319fadf3419efda25619456231dfea/latina/latina.smil/playlist.m3u8 |
| 684 | 其他频道 | Libertas TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.libertas.tv/memfs/6767a62d-34ce-4756-8df5-0722b0475870.m3u8 |
| 685 | 其他频道 | Love Nature 4K | ✅ 正常 | 1 | 3840x2160 | 公网 | https://pb-ehs1glsha1juy.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-ehs1glsha1juy/f2141f37-1f |
| 686 | 其他频道 | MNB International | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/MNB_World/HLSv3-FTA/MNB_World.m3u8 |
| 687 | 其他频道 | MNB Sport | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.mnb.mn/hls/mnb_sport.stream.m3u8 |
| 688 | 其他频道 | MNB Гэр бүл | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/MNB_Family/HLSv3-FTA/MNB_Family.m3u8 |
| 689 | 其他频道 | MTV Ava | ✅ 正常 | 1 | 1280x720 | 公网 | https://live-fi.tvkaista.net/ava/live.m3u8?src=freetv |
| 690 | 其他频道 | Made in BO | ✅ 正常 | 1 | 1920x1080 | 公网 | https://srvx1.selftv.video/dmchannel/live/playlist.m3u8 |
| 691 | 其他频道 | Malchin TV | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Malchin/HLSv3-FTA/Malchin.m3u8 |
| 692 | 其他频道 | Maria Vision | ✅ 正常 | 1 | 1920x1080 | 公网 | https://1601580044.rsc.cdn77.org/live/_jcn_/amls:CHANNEL_2/playlist.m3u8 |
| 693 | 其他频道 | Markíza | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdnsk003.panaccess.com/local/Markiza/index.m3u8 |
| 694 | 其他频道 | Medjugorje Italia Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/medjugorjeitaliatv/medjugorjeitaliatv/playlist.m3u8 |
| 695 | 其他频道 | Mega | ✅ 正常 | 1 | 1920x1080 | 公网 | https://unlimited2-cl-isp.dps.live/mega/mega.smil/playlist.m3u8 |
| 696 | 其他频道 | Moldova 1 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://v0.trm.md/static/streaming-playlists/hls/9b79338b-1870-4cd7-91d4-0f6ce5cac7ca/master.m3u8 |
| 697 | 其他频道 | Moldova 2 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://v0.trm.md/static/streaming-playlists/hls/d5fafab0-9c37-4746-9e7a-b2d6c0427015/master.m3u8 |
| 698 | 其他频道 | MonacoInfo | ✅ 正常 | 1 | 1920x1080 | 公网 | https://webtv.monacoinfo.com/live/prod/index.m3u8 |
| 699 | 其他频道 | Mongolia Music | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Khugjim/HLSv3-FTA/Khugjim.m3u8 |
| 700 | 其他频道 | Mongolian Plus1 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/VolumePlus/HLSv3-FTA/VolumePlus.m3u8 |
| 701 | 其他频道 | MovieBox | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Moviebox/HLSv3-FTA/Moviebox.m3u8 |
| 702 | 其他频道 | Mystery TV | ✅ 正常 | 2 | 1920x1080 | 公网 | https://aenetworks-mysterytv-rakuten.amagi.tv/1080p-vtt/index.m3u8 |
| 703 | 其他频道 | México Travel TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://5ca9af4645e15.streamlock.net/mexicotravel/videomexicotravel/playlist.m3u8 |
| 704 | 其他频道 | NEWS1 | ✅ 正常 | 2 | 1280x720 | 公网 | https://server1.streamssl.com/stream/news1_mid.m3u8 |
| 705 | 其他频道 | NH Nieuws | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rrr.sz.xlcdn.com/?account=nhnieuws&file=live&type=live&service=wowza&protocol=https&output=playlist.m3u8 |
| 706 | 其他频道 | NTD TV Asia-Pacific | ✅ 正常 | 1 | 854x480 | 公网 | https://live.ntdtv.com/aplive200/playlist.m3u8 |
| 707 | 其他频道 | Negocios | ✅ 正常 | 1 | 1280x720 | 公网 | https://streaming013.gestec-video.com/hls/negociostv.m3u8 |
| 708 | 其他频道 | NewTV (1080p) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://1409502578.rsc.cdn77.org/live/stream-1/chunklist.m3u8 |
| 709 | 其他频道 | News 24 Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://tv.balkanweb.com/news24/livestream/playlist.m3u8 |
| 710 | 其他频道 | Newsmax Balkans | ✅ 正常 | 1 | 480x270 | 公网 | https://newsmaxadria.mts-si.tv/newsmaxadria/index.m3u8 |
| 711 | 其他频道 | Nour Al Koddas | ✅ 正常 | 1 | 1920x1080 | 公网 | https://svs.itworkscdn.net/nour1satlive/livestream/playlist.m3u8 |
| 712 | 其他频道 | Nour Al Sharq | ✅ 正常 | 1 | 1920x1080 | 公网 | https://svs.itworkscdn.net/nour8satlive/livestream/playlist.m3u8 |
| 713 | 其他频道 | NourSAT | ✅ 正常 | 1 | 1024x576 | 公网 | https://svs.itworkscdn.net/nour4satlive/livestream/playlist.m3u8 |
| 714 | 其他频道 | Nuova TV Nazionale | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream4.xdevel.com/video0s975955-782/stream/playlist.m3u8 |
| 715 | 其他频道 | När-TV Ⓢ | ✅ 正常 | 1 | 640x360 | 公网 | https://streaming.nartv.fi/live/ngrp:NAR_TV.stream_all/playlist.m3u8 |
| 716 | 其他频道 | OcioNews TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.ocionews.com/ocionews/index.m3u8 |
| 717 | 其他频道 | Onda Tv Sicilia | ✅ 正常 | 1 | 940x560 | 公网 | https://5926fc9c7c5b2.streamlock.net/9040/9040/playlist.m3u8 |
| 718 | 其他频道 | One Channel | ✅ 正常 | 1 | 1920x1080 | 公网 | https://onechannel.siliconweb.com/one/stream/chunks_dvr.m3u8 |
| 719 | 其他频道 | OnniTV | ✅ 正常 | 1 | 854x480 | 公网 | https://onnitv.digitacdn.net/live/ott/onnitv/playlist.m3u8?organizationId=83459409&suiteItemId=83459780 |
| 720 | 其他频道 | Ora News | ✅ 正常 | 1 | 1280x720 | 公网 | https://live1.mediadesk.al/oranews.m3u8 |
| 721 | 其他频道 | Orler Tv | ✅ 正常 | 1 | 720x410 | 公网 | https://w1.mediastreaming.it/orlertv/livestream/playlist.m3u8 |
| 722 | 其他频道 | Oroszlányi Városi Televízió | ✅ 正常 | 1 | 1280x720 | 公网 | https://cloudfront44.lexanetwork.com:1344/relay01/broadcast002.sdp/playlist.m3u8 |
| 723 | 其他频道 | Pac-12 Insider | ✅ 正常 | 2 | 1920x1080 | 公网 | https://pac12-firetv.amagi.tv/1080p-en-cc/index.m3u8 |
| 724 | 其他频道 | Padre Pio Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://600f07e114306.streamlock.net/PadrePioTV/livestream/playlist.m3u8 |
| 725 | 其他频道 | Parole di Vita | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.paroledivita.org/paroledivita.m3u8 |
| 726 | 其他频道 | Peer TV Südtirol | ✅ 正常 | 1 | 1920x1080 | 公网 | https://iptv.peer.biz/live/peertv.m3u8 |
| 727 | 其他频道 | Peer Tv Alto Adige | ✅ 正常 | 1 | 1920x1080 | 公网 | https://iptv.peer.biz/live/peertv-it.m3u8 |
| 728 | 其他频道 | Pella | ✅ 正常 | 1 | 1280x720 | 公网 | https://video.streams.ovh:1936/pellatv/pellatv/playlist.m3u8 |
| 729 | 其他频道 | Pet Club TV | ✅ 正常 | 1 | 640x360 | 公网 | https://petclub-samsungaus.amagi.tv/playlist.m3u8 |
| 730 | 其他频道 | Praha TV | ✅ 正常 | 1 | 640x360 | 公网 | https://1977134029.rsc.cdn77.org/1977134029/index.m3u8 |
| 731 | 其他频道 | Prima Tv Napoli | ✅ 正常 | 1 | 1280x720 | 公网 | https://57068da1deb21.streamlock.net/primatvnapoli/primatvnapoli/playlist.m3u8 |
| 732 | 其他频道 | PrimaFREE | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/primafree/primafree/playlist.m3u8 |
| 733 | 其他频道 | Primocanale | ✅ 正常 | 1 | 1920x1080 | 公网 | https://msh0203.stream.seeweb.it/live/flv:stream2.sdp/playlist.m3u8 |
| 734 | 其他频道 | Qello Concerts | ✅ 正常 | 2 | 640x360 | 公网 | https://lotus.stingray.com/manifest/qello-qello001-montreal/samsungtvplus/master.m3u8 |
| 735 | 其他频道 | RIK Sat | ✅ 正常 | 1 | 1280x720 | 公网 | https://l3.cloudskep.com/cybcsat/abr/playlist.m3u8 |
| 736 | 其他频道 | RT Arabic（阿语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-arb.rttv.com/dvr/rtarab/playlist_4500Kb.m3u8 |
| 737 | 其他频道 | RT Balkan （塞尔维亚语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-srb.rttv.com/dvr/rtbalkan/playlist_4500Kb.m3u8 |
| 738 | 其他频道 | RT Doc-Русский（俄语纪录） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-doc.rttv.com/dvr/rtdru/rtdru1080.m3u8 |
| 739 | 其他频道 | RT Documentary | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-rtd.rttv.com/live/rtdoc/playlist_4500Kb.m3u8 |
| 740 | 其他频道 | RT Documentary（英语纪录） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-rtd.rttv.com/dvr/rtdoc/playlist_4500Kb.m3u8 |
| 741 | 其他频道 | RT Français（法语） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-fra.rttv.com/dvr/rtfrance/playlist_4500Kb.m3u8 |
| 742 | 其他频道 | RT News（英语国际） | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rt-glb.rttv.com/dvr/rtnews/playlist_4500Kb.m3u8 |
| 743 | 其他频道 | RTL 102.5 + Plus | ✅ 正常 | 1 | 1920x1080 | 公网 | https://streamcdng14-dd782ed59e2a4e86aabf6fc508674b59.msvdn.net/live/S82929343/cAcsSu4Wecc5/chunklist_b5256000.m3u8 |
| 744 | 其他频道 | RTL Télé Lëtzebuerg | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live-edge.rtl.lu/channel1/smil:channel1/playlist.m3u8 |
| 745 | 其他频道 | RTN Napoli | ✅ 正常 | 1 | 1280x720 | 公网 | https://rst2.saiuzwebnetwork.it:8081/saiuz-2/index.m3u8 |
| 746 | 其他频道 | RTV BN | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream2.rtvbn.tv:8080/live_1935/bnstream/index.m3u8 |
| 747 | 其他频道 | Radio Arancia TV | ✅ 正常 | 1 | 1440x810 | 公网 | https://stream3.xdevel.com/video0s975447-164/stream/playlist.m3u8 |
| 748 | 其他频道 | Radio Birikina Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://tvd-bk.fluid.stream/RadioBirikinaTV/livestream/chunklist_w84398277.m3u8 |
| 749 | 其他频道 | Radio Delta 1 TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream6.xdevel.com/video0s976486-1271/stream/playlist.m3u8 |
| 750 | 其他频道 | Radio Ibiza | ✅ 正常 | 1 | 1280x720 | 公网 | https://str48.fluid.stream/RadioIbizaTV/livestream/playlist.m3u8 |
| 751 | 其他频道 | Radio Juke Box TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://5926fc9c7c5b2.streamlock.net/9108/9108/playlist.m3u8 |
| 752 | 其他频道 | Radio Kiss Kiss Italia TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58f12ffd2447a.streamlock.net/KKTV01/livestream/playlist.m3u8 |
| 753 | 其他频道 | Radio Kiss Kiss Napoli TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58f12ffd2447a.streamlock.net/KKTVNapoli/livestream/playlist.m3u8 |
| 754 | 其他频道 | Radio Monte Kronio Tv (R.M.K.) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://648026e87a75e.streamlock.net/rmktv/rmktv/playlist.m3u8 |
| 755 | 其他频道 | Radio Norba Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://router.xdevel.com/video0s975885-462/stream/playlist_dvr.m3u8 |
| 756 | 其他频道 | Radio Padova TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://58d921499d3d3.streamlock.net/RadioPadova/livestream/playlist.m3u8 |
| 757 | 其他频道 | Radio Piter Pan Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://tvd-piter.fluid.stream/RadioPiterpanTV/livestream/chunklist_w1866496033.m3u8 |
| 758 | 其他频道 | Radio Punto Zero TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://58d921499d3d3.streamlock.net/RPZ/livestream/playlist.m3u8 |
| 759 | 其他频道 | Radio Radiosa Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream7.zivoli.it/radiosatv/radiosatv/playlist.m3u8 |
| 760 | 其他频道 | Radio Studio TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream10.xdevel.com/video0s978116-2477/stream/playlist.m3u8 |
| 761 | 其他频道 | Radio Taormina TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream2.xdevel.com/video1s3-7/stream/playlist.m3u8 |
| 762 | 其他频道 | Radio Tivù Azzurra | ✅ 正常 | 1 | 1280x720 | 公网 | https://video.azotosolutions.com:9553/radiotivuazzurralive/radiotivuazzurralive/playlist.m3u8 |
| 763 | 其他频道 | Radio24-IlSole24OreTV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://ilsole24ore-radiovisual.akamaized.net/hls/live/2035302/persidera/master.m3u8 |
| 764 | 其他频道 | Ran Friul | ✅ 正常 | 1 | 1280x720 | 公网 | https://load-balancer.azotosolutions.com/cdnedge34/ranfriul/playlist.m3u8 |
| 765 | 其他频道 | Rete 7 Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.ets-sistemi.it:2020/hls/rete7-live/rete7-live.m3u8 |
| 766 | 其他频道 | Rete Biella Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://sb.top-ix.org/retebiella/streaming/playlist.m3u8 |
| 767 | 其他频道 | Rete Oro Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5926fc9c7c5b2.streamlock.net/9094/9094/playlist.m3u8 |
| 768 | 其他频道 | Rete Sole | ✅ 正常 | 1 | 400x224 | 公网 | https://5926fc9c7c5b2.streamlock.net/9332/9332/playlist.m3u8 |
| 769 | 其他频道 | Rttr | ✅ 正常 | 1 | 1920x1080 | 公网 | https://5f204aff97bee.streamlock.net/RTTRlive/livestream/playlist.m3u8 |
| 770 | 其他频道 | Sat/Sun 18:00-22:00 KST) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.koryocdn.org/sports/index.m3u8 |
| 771 | 其他频道 | Set Tv Cilento | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream1.aswifi.it/settv/live/index.m3u8 |
| 772 | 其他频道 | Seven Channel | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/TV7/HLS-FTA/TV7.m3u8 |
| 773 | 其他频道 | Sfera TV (480p) [Not 24/7] Ⓢ | ✅ 正常 | 1 | 1024x576 | 公网 | https://stream.sferatv.pl/sferatvlive/live.m3u8 |
| 774 | 其他频道 | Sharjah TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.kwikmotion.com/smc1live/smc1tv.smil/playlist.m3u8 |
| 775 | 其他频道 | Sicilia 24 Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://5f22d76e220e1.streamlock.net/sicilia24/sicilia24/playlist.m3u8 |
| 776 | 其他频道 | Sky Racing 1 | ✅ 正常 | 2 | 1280x720 | 公网 | https://636ffd31f0e12.streamlock.net/RacingStream1/RacingStream1/playlist.m3u8 |
| 777 | 其他频道 | Sky Racing 2 | ✅ 正常 | 2 | 1280x720 | 公网 | https://636ffd31f0e12.streamlock.net/RacingStream2/RacingStream2/playlist.m3u8 |
| 778 | 其他频道 | Smash TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.smashmalta.com/live/webplayer/livestream/1.m3u8 |
| 779 | 其他频道 | SoloTV | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.making.cl/memfs/ee909361-73e9-4e74-8391-5f1b0b8006c2.m3u8 |
| 780 | 其他频道 | SportsGrid | ✅ 正常 | 2 | 1920x1080 | 公网 | https://sportsgrid-tribal.amagi.tv/playlist1080p.m3u8 |
| 781 | 其他频道 | Star | ✅ 正常 | 1 | 1920x1080 | 公网 | https://livestar.siliconweb.com/starvod/star4/star4.m3u8 |
| 782 | 其他频道 | Star International | ✅ 正常 | 1 | 1920x1080 | 公网 | https://livestar.siliconweb.com/starvod/star_int/star_int.m3u8 |
| 783 | 其他频道 | Star TV | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/Star/HLSv3-FTA/Star.m3u8 |
| 784 | 其他频道 | Sundskanalen | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.sundskanalen.se/live/view/index.m3u8 |
| 785 | 其他频道 | Super! | ✅ 正常 | 1 | 1280x720 | 公网 | https://495c5a85d9074f29acffeaea9e0215eb.msvdn.net/super/super_main/super_main_hbbtv/playlist.m3u8 |
| 786 | 其他频道 | Supreme Master TV | ✅ 正常 | 1 | 1280x720 | 公网 | https://lbs-us1.suprememastertv.com/720p.m3u8 |
| 787 | 其他频道 | Syri | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.syritv.al/live/syritv/playlist.m3u8 |
| 788 | 其他频道 | Syros TV1 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://eco.streams.ovh:1936/syrostv1/syrostv1/playlist.m3u8 |
| 789 | 其他频道 | TGS Telegiornale di Sicilia | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream9.xdevel.com/video1s975436-830/stream/playlist.m3u8 |
| 790 | 其他频道 | TLT Molise | ✅ 正常 | 1 | 854x480 | 公网 | https://5f22d76e220e1.streamlock.net/tltmolise/tltmolise/playlist.m3u8 |
| 791 | 其他频道 | TRT EBA Ortaokul | ✅ 正常 | 1 | 1280x720 | 公网 | https://tv-e-okul01.medya.trt.com.tr/master.m3u8 |
| 792 | 其他频道 | TSD Tv Arezzo(Tele San Domenico) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream.mariatvcdn.com/tsd/7c59373bfdb38201b9215ff86f0ce6af.sdp/playlist.m3u8 |
| 793 | 其他频道 | TTV News | ✅ 正常 | 1 | 1920x1080 | 公网 | https://hzbq8pjnoxu7ez0.wcetv.com/hls/master-ttvnews.m3u8 |
| 794 | 其他频道 | TV 21 Ⓢ Ⓖ | ✅ 正常 | 1 | 640x360 | 公网 | https://t2.tvmak.com/tv/TV21MK.m3u8?QScgsh2FfM |
| 795 | 其他频道 | TV ASTA (720p) | ✅ 正常 | 1 | 1280x720 | 公网 | https://5cce8c6f0e84c.streamlock.net/LiveCast/smil:PlayStream9.smil/playlist.m3u8 |
| 796 | 其他频道 | TV Brics | ✅ 正常 | 2 | 1920x1080 | 公网 | https://chibrics.mediacdn.ru/cdn/brics/chinese/playlist.m3u8 |
| 797 | 其他频道 | TV Cultura | ✅ 正常 | 1 | 960x540 | 公网 | https://player-tvcultura.stream.uol.com.br/live/tvcultura.m3u8 |
| 798 | 其他频道 | TV Jadran | ✅ 正常 | 1 | 1280x720 | 公网 | https://tvjadran.stream.agatin.hr:3412/live/tvjadranlive.m3u8 |
| 799 | 其他频道 | TV Nova | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.agatin.hr:3727/live/tvnovalive.m3u8 |
| 800 | 其他频道 | TV5 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/TV5HD/HLSv3-FTA/TV5HD.m3u8 |
| 801 | 其他频道 | TV7 Békéscsaba | ✅ 正常 | 1 | 640x360 | 公网 | https://stream.y5.hu/stream/stream_bekescsaba/stream.m3u8 |
| 802 | 其他频道 | TV9 | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/TV9HD/HLSv3-FTA/TV9HD.m3u8 |
| 803 | 其他频道 | TVK Stella (576p) Ⓢ | ✅ 正常 | 1 | 854x480 | 公网 | https://stream.tvkstella.pl/stella/stella.m3u8 |
| 804 | 其他频道 | TVL (TV Libera Pistoia) | ✅ 正常 | 1 | 1280x720 | 公网 | https://oj7lnw79lg82-hls-live.mariatvcdn.it/mariatvcdn/70564e1c6884c007c76f0c128d679eed.sdp/playlist.m3u8 |
| 805 | 其他频道 | TVP Info Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash4.antik.sk/live/test_tvp_info/playlist.m3u8 |
| 806 | 其他频道 | TVP Polonia Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/test_tvp_polonia/playlist.m3u8 |
| 807 | 其他频道 | TVP World Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://dash2.antik.sk/live/test_tvp_world/playlist.m3u8 |
| 808 | 其他频道 | TVR Craiova Ⓖ | ✅ 正常 | 1 | 426x240 | 公网 | https://tvr-craiova.lg.mncdn.com/tvrcraiova/smil:tvrcraiova.smil/playlist.m3u8 |
| 809 | 其他频道 | TVR Timișoara Ⓖ | ✅ 正常 | 1 | 426x240 | 公网 | https://tvr-timisoara.lg.mncdn.com/tvrtimisoara/smil:tvrtimisoara.smil/playlist.m3u8 |
| 810 | 其他频道 | Tcf Tv | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream10.xdevel.com/video1s977294-1864/stream/playlist.m3u8 |
| 811 | 其他频道 | Tele Boario | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream7.xdevel.com/video0s976425-1244/stream/playlist_dvr.m3u8 |
| 812 | 其他频道 | Tele Bruzzano | ✅ 正常 | 1 | 1920x1080 | 公网 | https://playerssl.telemia.tv/fileadmin/hls/Telebruzzano/telebruzzano_mediachunks.m3u8 |
| 813 | 其他频道 | Tele Club Italia | ✅ 正常 | 1 | 1920x1080 | 公网 | https://www.theclubfactory.com/streaming/index.m3u8 |
| 814 | 其他频道 | Tele Friuli | ✅ 正常 | 1 | 1920x1080 | 公网 | https://5757bf2aa08e42248fb9b9d620f5d900.msvdn.net/live/S11646715/pE3ax0lT0rBd/playlist.m3u8 |
| 815 | 其他频道 | Tele Ischia | ✅ 正常 | 1 | 720x576 | 公网 | https://57068da1deb21.streamlock.net/livetv/livetv/playlist.m3u8 |
| 816 | 其他频道 | Tele Liban | ✅ 正常 | 1 | 1280x720 | 公网 | https://cdn.catiacast.video/abr/ed8f807e2548db4507d2a6f4ba0c4a06/playlist.m3u8 |
| 817 | 其他频道 | Tele Mantova | ✅ 正常 | 1 | 1280x720 | 公网 | https://5ce9406b73c33.streamlock.net/TeleMantova/livestream/playlist.m3u8 |
| 818 | 其他频道 | Tele Mia | ✅ 正常 | 1 | 1920x1080 | 公网 | https://playerssl.telemia.tv/fileadmin/hls/TelemiaHD/telemia85_mediachunks.m3u8 |
| 819 | 其他频道 | Tele Mistretta | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.mariatvcdn.com/telemistretta/8fbcd205ada81b295ee6c211c3a80dde.sdp/playlist.m3u8 |
| 820 | 其他频道 | Tele One | ✅ 正常 | 1 | 1920x1080 | 公网 | https://648026e87a75e.streamlock.net/teleone/teleone/playlist.m3u8 |
| 821 | 其他频道 | Tele Radio Ercolano | ✅ 正常 | 1 | 1280x720 | 公网 | https://rst2.saiuzwebnetwork.it:8081/teleradioercolano/index.m3u8 |
| 822 | 其他频道 | Tele Radio Pace 1 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://jk3lz2bwlw79-hls-live.mariatvcdn.it/teleradiopace1/efcc8fc46cab26315ce3f5845d76008f.sdp/playlist.m3u8 |
| 823 | 其他频道 | Tele Radio Pace 2 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://zkpywrbgdbeg-hls-live.mariatvcdn.it/teleradiopace2/254c9b5c52a73a94ef0f6169cbd05dc2.sdp/playlist.m3u8 |
| 824 | 其他频道 | Tele Radio Pace 3 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://932y4273djv8-hls-live.mariatvcdn.it/teleradiopace3/d2274c22e9ee09eb2eda01ed0496f8f5.sdp/playlist.m3u8 |
| 825 | 其他频道 | Tele Ritmo | ✅ 正常 | 1 | 1920x1080 | 公网 | https://ed04.top-ix.org/avtvlive/teleritmo/streaming/playlist.m3u8 |
| 826 | 其他频道 | Tele8 Tv | ✅ 正常 | 1 | 640x360 | 公网 | https://57068da1deb21.streamlock.net/teletv8/teletv8/playlist.m3u8 |
| 827 | 其他频道 | TeleRomaDue | ✅ 正常 | 1 | 1280x720 | 公网 | https://57068da1deb21.streamlock.net/teletibur/teletibur/playlist.m3u8 |
| 828 | 其他频道 | Telecolore Salerno | ✅ 正常 | 1 | 1920x1080 | 公网 | https://stream10.xdevel.com/video14s975955-1911/stream/playlist.m3u8 |
| 829 | 其他频道 | Telerama | ✅ 正常 | 1 | 720x576 | 公网 | https://58d921499d3d3.streamlock.net/TeleRama/livestream/playlist.m3u8 |
| 830 | 其他频道 | Telestar1 | ✅ 正常 | 1 | 640x360 | 公网 | https://dvb.tennet.ro/mobile_tv/telestar.m3u8 |
| 831 | 其他频道 | Teleticino | ✅ 正常 | 1 | 1280x720 | 公网 | https://vstream-cdn.ch/hls/teleticino_720p/index.m3u8 |
| 832 | 其他频道 | Televisión Canaria Ⓨ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://rtvclive.flumotion.cloud/rtvc1live/smil:channel1PRG.smil/playlist.m3u8 |
| 833 | 其他频道 | Telewizja Regionalna Zary Ⓢ | ✅ 正常 | 1 | 1920x1080 | 公网 | https://tvregfull.mailfull.pl/tvregfull/memfs/e64b3e05-649c-4939-9ff6-584e79285ccd_output_0.m3u8 |
| 834 | 其他频道 | The First | ✅ 正常 | 1 | 426x240 | 公网 | https://thefirst-oando.amagi.tv/playlist.m3u8 |
| 835 | 其他频道 | Totalmusic Concerts | ✅ 正常 | 2 | 1920x1080 | 公网 | https://cdn.40mediagroup.com/live/c7eds/Totalmusic_Concerts/SA_LIVE_hls_enc/master.m3u8 |
| 836 | 其他频道 | Trace Sport Stars | ✅ 正常 | 2 | 1920x1080 | 公网 | https://lightning-tracesport-samsungau.amagi.tv/playlist1080p.m3u8 |
| 837 | 其他频道 | Tv Prato | ✅ 正常 | 1 | 1920x1080 | 公网 | https://live.mariatvcdn.com/tvprato/2db0dd5674586686a867ec52c3aa8e06.sdp/mono.m3u8 |
| 838 | 其他频道 | UlZii | ✅ 正常 | 1 | 854x480 | 公网 | https://cdn4.skygo.mn/live/disk1/UlziiTV/HLSv3-FTA/UlziiTV.m3u8 |
| 839 | 其他频道 | UniNettuno University TV Ⓖ | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream6-rai-it.akamaized.net/live/uninettuno/playlist.m3u8 |
| 840 | 其他频道 | Uno4 Tv | ✅ 正常 | 1 | 1920x1080 | 公网 | https://cdn.uno4.it/index.m3u8 |
| 841 | 其他频道 | Video Calabria | ✅ 正常 | 1 | 1024x576 | 公网 | https://a8a02dd9a49a4fc9810743615c65ab73.msvdn.net/live/S76734991/i6NeNqLYaspb/playlist.m3u8 |
| 842 | 其他频道 | Videonovara | ✅ 正常 | 1 | 1920x1080 | 公网 | https://ed04.top-ix.org/avtvlive/videonovara/streaming/playlist.m3u8 |
| 843 | 其他频道 | ViuTV | ✅ 正常 | 1 | 1920x1080 | 公网 | http://php.jdshipin.com/TVOD/iptv.php?id=viutv |
| 844 | 其他频道 | VoA TV China (1080p) | ✅ 正常 | 1 | 1920x1080 | 公网 | https://voa-ingest.akamaized.net/hls/live/2033878/tvmc08/playlist.m3u8 |
| 845 | 其他频道 | Vocea Basarabiei | ✅ 正常 | 1 | 1920x1080 | 公网 | https://media.voceabasarabiei.md/vocea/bitrate_1080p.m3u8 |
| 846 | 其他频道 | W Polsce PL (720p) | ✅ 正常 | 1 | 1280x720 | 公网 | https://str.onnetwork.tv/hls/onnet-358726_hi/index.m3u8 |
| 847 | 其他频道 | WildEarth | ✅ 正常 | 1 | 1920x1080 | 公网 | https://wildearth-plex.amagi.tv/masterR1080p.m3u8 |
| 848 | 其他频道 | World of Freesports | ✅ 正常 | 2 | 1920x1080 | 公网 | https://mainstreammedia-worldoffreesportsintl-rakuten.amagi.tv/1080p-en/index.m3u8 |
| 849 | 其他频道 | Zalaegerszeg TV | ✅ 正常 | 1 | 720x480 | 公网 | https://cloudfront44.lexanetwork.com:1344/freerelay/zegtv.sdp/playlist.m3u8 |
| 850 | 其他频道 | beIN Sports Xtra | ✅ 正常 | 2 | 1920x1080 | 公网 | https://bein-xtra-bein.amagi.tv/playlistR1080p.m3u8 |
| 851 | 其他频道 | inter TV | ✅ 正常 | 1 | 1920x1080 | 公网 | https://streamtv.intervenhosting.net:3439/hybrid/play.m3u8 |
| 852 | 其他频道 | Óčko Expres Ⓢ | ✅ 正常 | 1 | 720x400 | 公网 | https://ocko-live.ssl.cdn.cra.cz/channels/ocko_expres/playlist.m3u8 |
| 853 | 其他频道 | Óčko Star Ⓢ | ✅ 正常 | 1 | 720x400 | 公网 | https://ocko-live.ssl.cdn.cra.cz/channels/ocko_gold/playlist.m3u8 |
| 854 | 其他频道 | Óčko Ⓢ | ✅ 正常 | 1 | 720x400 | 公网 | https://ocko-live.ssl.cdn.cra.cz/channels/ocko/playlist.m3u8 |
| 855 | 其他频道 | Министерство Идей | ✅ 正常 | 1 | 720x576 | 公网 | https://live-minidey.cdnvideo.ru/minidey-srt/minidey/playlist.m3u8 |
| 856 | 其他频道 | Наша ТВ | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream.nasatv.com.mk/hls/nasatv_live.m3u8 |
| 857 | 其他频道 | СТВ | ✅ 正常 | 1 | 1280x720 | 公网 | https://ctv.dc.beltelecom.by/ctv/ctv.stream/playlist.m3u8 |
| 858 | 其他频道 | ערוץ 14 | ✅ 正常 | 1 | 960x540 | 公网 | https://r.il.cdn-redge.media/livehls/oil/ch14/live/ch14/live.livx/playlist.m3u8 |
| 859 | 其他频道 | 【内网】Bloomberg TV Asia | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-bloomberg-tv-asia.m3u8 |
| 860 | 其他频道 | 【内网】Bloomberg TV Europe | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-bloomberg-tv-europe.m3u8 |
| 861 | 其他频道 | 【内网】Bloomberg TV US | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-bloomberg-tv-us.m3u8 |
| 862 | 其他频道 | 【内网】CETV1 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/923287154 |
| 863 | 其他频道 | 【内网】CETV2 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/923287211 |
| 864 | 其他频道 | 【内网】CETV4 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/923287339 |
| 865 | 其他频道 | 【内网】CNA | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/asian-live-cna |
| 866 | 其他频道 | 【内网】Documentary+ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-documentary.m3u8 |
| 867 | 其他频道 | 【内网】FashionTV Paris L'Original | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-fashiontv-paris-l-original.m3u8 |
| 868 | 其他频道 | 【内网】France 24 Français | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/asian-live-france24-fr |
| 869 | 其他频道 | 【内网】Gusto TV | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-gusto-tv.m3u8 |
| 870 | 其他频道 | 【内网】InTravel | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-intravel.m3u8 |
| 871 | 其他频道 | 【内网】Mediaset Italia | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-mediaset-italia.m3u8 |
| 872 | 其他频道 | 【内网】MovieSphere | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-moviesphere.m3u8 |
| 873 | 其他频道 | 【内网】NASA+ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-nasa.m3u8 |
| 874 | 其他频道 | 【内网】NHK World | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/asian-live-nhk-world.m3u8 |
| 875 | 其他频道 | 【内网】Rai Italia | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-rai-italia.m3u8 |
| 876 | 其他频道 | 【内网】Rai World Premium | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-rai-world-premium.m3u8 |
| 877 | 其他频道 | 【内网】Thai PBS | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-thai-pbs.m3u8 |
| 878 | 其他频道 | 【内网】Wipeout Xtra | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/overseas-wipeout-xtra.m3u8 |
| 879 | 其他频道 | 【内网】YTN News | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/asian-live-ytn.m3u8 |
| 880 | 其他频道 | 【内网】[超清] Joshua_Punkhead · 全日本锦标赛 女单短节目 纯净流 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-935042.m3u8 |
| 881 | 其他频道 | 【内网】[超清] 大勇财经 · 金融护盘！科技下跌！能止跌吗？？？ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-1963659477.m3u8 |
| 882 | 其他频道 | 【内网】[超清] 央视频 · 新闻正在直播 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-21623527.m3u8 |
| 883 | 其他频道 | 【内网】[超清] 无畏契约赛事 · 恭喜IRON获得2026无畏契约解说主持杯冠军！ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-22908869.m3u8 |
| 884 | 其他频道 | 【内网】[超清] 昕财说 · A股冲高回落，下午能拉回来吗？ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-1840176703.m3u8 |
| 885 | 其他频道 | 【内网】[超清] 游资混江龙 · 紧急加播！加仓还是跑路？ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-30441956.m3u8 |
| 886 | 其他频道 | 【内网】[超清] 第五人格赛事 · 【重播】2026高校推演盛会决赛 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-6650029.m3u8 |
| 887 | 其他频道 | 【内网】[超清] 老王叨笔叨 · 聊聊天呀 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-4258994.m3u8 |
| 888 | 其他频道 | 【内网】[超清] 老蒋巨靠谱 · 用AI一周极限学习 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-21587367.m3u8 |
| 889 | 其他频道 | 【内网】[超清] 财经导师大将之风 · 每日实时梳理与重点关注 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-31281208.m3u8 |
| 890 | 其他频道 | 【内网】[超清] 财经彭教主 · 来了！大盘关键变盘点！ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-1708078286.m3u8 |
| 891 | 其他频道 | 【内网】[高清] 哔哩哔哩王者荣耀赛事 · 30日14点直播 KPL常规赛第一周 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/bili-21144080.m3u8 |
| 892 | 其他频道 | 【内网】─「 橙記 最人气港剧间 」─ | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/douyu-4549169 |
| 893 | 其他频道 | 【内网】信宜风光 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gdy-3710-1629.m3u8 |
| 894 | 其他频道 | 【内网】天津教育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/tianjin-education.m3u8 |
| 895 | 其他频道 | 【内网】安徽农业科教 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/anhui-nykjtv.m3u8 |
| 896 | 其他频道 | 【内网】山东教育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/609154353 |
| 897 | 其他频道 | 【内网】江苏教育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/jstv-666.m3u8 |
| 898 | 其他频道 | 【内网】浙江教科影视 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/cztv-104.m3u8 |
| 899 | 其他频道 | 【内网】湖北教育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/hbtv-437.m3u8 |
| 900 | 其他频道 | 【内网】珠海金湾 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gdy-3819-2756.m3u8 |
| 901 | 其他频道 | 【内网】珠海金湾二 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gdy-4024-2756.m3u8 |
| 902 | 其他频道 | 【内网】甘肃科教 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/relay/gansu-5.m3u8 |
| 903 | 其他频道 | 【内网】电影频道云影院 · 直播丨𝐂𝐂𝐓𝐕𝟔电影频道🎬 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/douyinfilm-232551178364 |
| 904 | 其他频道 | 【内网】贵州科教健康 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/gzstv-science-health.m3u8 |
| 905 | 其他频道 | 【内网】青岛教育 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/qingdao-5.m3u8 |
| 906 | 其他频道 | 【内网】黑龙江农业科教 | 🏠 内网未测 | 1 | 内网未测 | 内网 | http://192.168.3.60:1905/proxy/heilongjiang-hljgg_hd.m3u8 |
| 907 | 其他频道 | ショップチャンネル | ✅ 正常 | 1 | 1280x720 | 公网 | https://stream3.shopch.jp/HLS/master.m3u8 |
| 908 | 其他频道 | 南京教育科技 | ✅ 正常 | 1 | 1280x720 | 公网 | https://nklive.nbs.cn/hls/18f88094-0532-427e-8933-e29a481942a0/index.m3u8 |
| 909 | 其他频道 | 南国都市 | ✅ 正常 | 1 | 1920x1080 | 公网 | https://tencentplay.gztv.com/live/nanguodushi.m3u8?txSecret=550af55c0ea34ce492748481415b6dfa&txTime=1903e7b17de |
| 910 | 其他频道 | 河北4K | ✅ 正常 | 1 | 3840x2160 | 公网 | https://event.pull.hebtv.com:443/live/live101.m3u8 |
| 911 | 其他频道 | 音乐欣赏 | ✅ 正常 | 1 | 1280x720 | 公网 | http://61.221.215.25:8800/hls/49/index.m3u8 |
| 912 | 央视频道 | CCTV-16 奥林匹克 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 913 | 港澳台频道 | 凤凰卫视中文台 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 914 | 港澳台频道 | 凤凰卫视资讯台 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 915 | 港澳台频道 | 无线新闻台 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 916 | 港澳台频道 | 港台电视31 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 917 | 港澳台频道 | 港台电视32 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |
| 918 | 广东频道 | 广东经济科教 | ❌ 缺失 | 0 | — | — | 未找到可用源，等待下次自动补充 |

## 缺失频道

- CCTV-16 奥林匹克
- 凤凰卫视中文台
- 凤凰卫视资讯台
- 无线新闻台
- 港台电视31
- 港台电视32
- 广东经济科教

## 播放列表与状态文件

- `playlist.m3u`：精选（每频道一条最优线路）
- `playlist_all.m3u`：含备用线路
- `report.json`：本页面对应的机器可读状态（含全部频道状态）

