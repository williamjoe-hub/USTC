# 中国科学技术大学东校区 · 离线三维地图

请用支持 WebGL 2 和 DecompressionStream 的新版 Edge、Chrome、Firefox 或 Safari 打开 `index.html`。查看地图无需本地服务器、网络服务、浏览器插件或 Node.js。若迁移到其他电脑，请一起保留 `index.html`、`map.css`、`atlas.js`、`campus.js` 和 `THREE-LICENSE.txt`。

## 第六版步行入口

[老北门](老北门步行.html) · [樱花大道](樱花大道步行.html) · [第一教学楼](第一教学楼步行.html) · [天使路](天使路步行.html) · [1958 咖啡馆](1958咖啡馆步行.html) · [食堂北车架](自行车架步行.html) · [东区食堂](东区食堂步行.html) · [东活西廊](东活西廊步行.html) · [图书馆](图书馆台阶步行.html)

步行中按 H 隐藏或显示界面，中键切换鼠标并恢复界面。看[同机位模型对照](../output/步行对照.html)或[步行短片](../output/第一人称步行.mp4)可直接比较近景。

[少年班学院](少年班学院步行.html) · [周光召楼用地示意](周光召楼工地步行.html) · [校医院综合楼](校医院综合楼步行.html) · [楼位比对图](../output/楼位比对.html) · [资料时间和定位限制](../references/survey5.md)

乔木共用网格，远处绘制简化树冠。自行车、路灯与街具小件按距离显示。树木开关也会切换树干碰撞。施工场地有围挡，小地图上以棕色显示。当前的楼名、楼号与旧称均可检索。

## 浏览

- 默认从东南侧观看全校。左键拖动旋转，右键拖动平移，滚轮缩放。触屏双指可平移与缩放。右侧指北针可调回朝北方向。
- 点击建筑或浮动地名定位。按 `/` 搜索，输入汉字、地点编号或“一教”等简称，可用方向键和回车选择。点击搜索框右侧的列表按钮还能按用途筛选。
- 在“巡游”中可暂停、前进、后退。拖动场景会暂停巡游，播放后继续。按 `Esc` 可返回总览。
- 可先选择一个地点，再点击“步行”。直接移动鼠标转向，按一下滚轮中键切换到自由光标，再按一次恢复鼠标转向。也可按 F 切换。未获浏览器锁定鼠标权限时，仍可在画布范围内移动鼠标环顾。
- W / S 前进和后退，A / D 横移，Q / E 或 ← / → 转向。按 1、2、3 分别选择慢走、常速、快走，默认常速。按住 Shift 加速。触屏用左侧摇杆移动，右手拖动转向。小地图北向朝上，箭头指示行进方向。按模型中的踏步、平台、扶手、墙面和水域限制移动。走近西门或黄山路北门，道闸自动开启，离开后关闭。东活的四段折梯位于西廊北侧，转到相邻楼梯继续上行。网页未模拟室内、全部植被碰撞和无障碍通行条件。
- 右侧可显隐地名和树木、切换白天与傍晚。比例尺表示视图中心处与屏幕横轴平行的近似距离。光照、比例和步行体验仅作展示。

可在地址末尾添加 `?view=plan`、`?view=tour`、`?view=walk` 或 `?place=284161541` 直接查看俯视图、巡游、步行或东区图书馆。搜索“少院”或“204”也可到达少年班学院。用 `?place=1135310337&view=walk` 可直接从学院门口步行。搜索“东活”，或用 `?place=267624861` 定位东区活动中心。打开[逐栋核查图册](../output/实景核查.html)可查看模型缩略图与参考资料。地点编号见 `../output/places.json`。

[少年班步行](少年班学院步行.html) · [西门步行](西门步行.html) · [黄山路北门步行](黄山路北门步行.html) · [图书馆台阶](图书馆台阶步行.html) · [东活折梯](东活折梯步行.html)

## 更新模型

在当前目录执行下列命令，使用 Node.js 内置模块将 `../output/USTC-East.glb`、`../output/places.json`、`../output/retired.json` 、`../output/planting.json`、`../output/street-collision.json`、`../references/works5.json` 与 `../references/ways.json` 的步行底图数据打包到离线数据文件 `campus.js`。

```sh
node src/package.mjs --data
```

如需调整界面或镜头，修改 `src/` 下的源文件，在此目录用 Node.js 安装锁定依赖后构建。若需运行界面测试，还要在开发机上提供 Playwright 对应的 Chromium。

```sh
npm ci
npm run build
npm test
node src/walls-test.mjs
node src/gate-test.mjs
node src/stairs-smoke.mjs
node src/bridges-test.mjs
node src/schools-test.mjs
node src/walk-smoke.mjs
node src/audit-test.mjs
```

Windows 下可用 node src/perf5.mjs 抽测三处 1080p 步行回调。给浏览器验收命令加 --gpu 可走 Direct3D 11。

录制校门预览可在本目录运行 `node src/preview-motion.mjs`，需要 FFmpeg、Chromium 和上述构建依赖。

`npm run bundle` 仅更新程序，`npm run data` 仅更新模型数据。浏览器验收截图存入 `.test/`。引擎使用 Three.js，许可证见 `THREE-LICENSE.txt`。地图数据来自 [© OpenStreetMap contributors, ODbL](https://www.openstreetmap.org/copyright)。
