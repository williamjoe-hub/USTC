# 中国科学技术大学 · 东校区三维漫游

## [▶ 进入校园，在线步行](https://williamjoe-hub.github.io/USTC/)

[![从老北门进入校园](web/splash/old_gate.webp)](https://williamjoe-hub.github.io/USTC/)

点击图片或上方链接即可从老北门开始。首次打开会下载约 66 MB 的模型，载入时可以选择其他起点。推荐在支持 WebGL 2 的新版浏览器中打开。

[樱花大道](https://williamjoe-hub.github.io/USTC/?place=cherry&view=walk) · [第一教学楼](https://williamjoe-hub.github.io/USTC/?place=265575551&view=walk) · [少年班学院](https://williamjoe-hub.github.io/USTC/?place=1135310337&view=walk) · [东区活动中心](https://williamjoe-hub.github.io/USTC/?place=267624861&view=walk) · [1958 咖啡馆](https://williamjoe-hub.github.io/USTC/?place=268207470&view=walk) · [自动巡游](https://williamjoe-hub.github.io/USTC/?view=tour) · [全校俯视](https://williamjoe-hub.github.io/USTC/?view=plan)

| 操作 | 电脑 | 触屏 |
| --- | --- | --- |
| 行走 | W、A、S、D 或方向键 | 左手推摇杆 |
| 环顾 | 移动鼠标，按中键或 F 切换光标 | 右手拖动画面 |
| 调整步速 | 1、2、3 或按住 Shift | 选择慢走、常速或快走 |
| 查找建筑 | 释放光标后按 / 搜索 | 点搜索框 |

按 **H** 隐藏界面，再按一次恢复。按 **Esc** 或点“总览”返回校园地图。台阶可步行上下，西门和黄山路北门在靠近时打开。

## [下载第六版](https://github.com/williamjoe-hub/USTC/releases/tag/v6.0.0)

| 文件 | 使用方式 |
| --- | --- |
| [离线漫游](https://github.com/williamjoe-hub/USTC/releases/download/v6.0.0/USTC-East-v6-web.zip) | 解压后在浏览器打开 `USTCCampus/web/index.html`，保留同目录资源 |
| [Blender 总工程](https://github.com/williamjoe-hub/USTC/releases/download/v6.0.0/USTC-East_v006.blend) | 使用 Blender 5.2.1 打开，贴图已打包 |
| [通用 GLB](https://github.com/williamjoe-hub/USTC/releases/download/v6.0.0/USTC-East.glb) | 导入其他三维软件，网页交互逻辑见 `web/src` |
| [建模工程包](https://github.com/williamjoe-hub/USTC/releases/download/v6.0.0/USTC-East-v6-project.zip) | 总工程、31 个独立工程、材质、GLB、离线版、源码和建模资料 |

## 建模和复核

本项目是非官方三维模型，仅供虚拟参观和学习。楼宇位置、入口尺寸、室内陈设及施工区域均有推定。门后可见的部分是近景布置，多数楼宇只开放室外漫游。

[位置核查](references/survey5.md) · [沿街立面](references/front6.md) · [门厅](references/entrances6.md) · [道路和车辆](references/street6.md) · [绿化](references/green6.md) · [逐栋记录](output/实景核查.csv)

[![步行查看樱花大道](web/splash/cherry.webp)](https://williamjoe-hub.github.io/USTC/?place=cherry&view=walk)

## 从源码构建

仓库保存模型生成程序、几何数据和网页源码。[构建流程](.github/workflows/campus.yml)用 Python 3.13、Blender 5.2.1 和 Node.js 24 从源码生成模型、离线版与 Pages 网站。网页分段资源与 GLB 会逐字节比对。下载包另用独立 Blender 进程回读验证。

本机已有建模工程包时，可以在项目根目录运行以下命令更新网页。

```sh
npm --prefix web ci
node web/src/package.mjs
node web/src/pages.mjs --data campus.js
python scripts/check_site.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

访问 <http://127.0.0.1:8000/>。仅需离线漫游时，下载离线包即可。

## 资料与署名

地图数据包含 [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) 的道路、轮廓与水系，依 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。水上报告厅字形源自[德川裕的照片](https://commons.wikimedia.org/wiki/File:中国科学与技术大学水上报告厅_USTC_H2O_Auditorium.jpg)，经透视校正、补笔和立体化处理，依 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 使用。校名、标识、题字及其他第三方素材的权利归各自权利人所有。

- [中科大东区校园图](https://indico.pnp.ustc.edu.cn/event/3091/attachments/6396/12868/%E7%A7%91%E5%A4%A7%E4%B8%9C%E5%8C%BA%E6%A0%A1%E5%9B%AD%E5%9C%B0%E5%9B%BE.pdf)及[校方校园导航](https://weixine.ustc.edu.cn/ustcqy/mobile/newMappro/)用于校区范围、分区和楼名复核。
- [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。轮廓、道路、水系及部分名称来自该数据库。随附的 [ways.json](references/ways.json) 为局部米制坐标数据，保留了要素编号、标签和顶点。参考原点为东经 117.26380°、北纬 31.83900°，向东每度约 94,650 米，向北每度约 110,880 米。Blender 中 X 向东、Y 向北、Z 向上，1 单位为 1 米。导出 GLB 后是 X 向东、Y 向上、负 Z 向北。
- [中国科大校园风光](https://sz.ustc.edu.cn/wdxz_show/61.html)、[东区图书馆简介](https://lib.ustc.edu.cn/本馆概况/东区图书馆简介/)、[一鉴亭](https://zgkdb.ustc.edu.cn/ndetail/9977)、[老北门](https://news.ustc.edu.cn/info/1056/64552.htm)、[郭沫若像](https://ef.ustc.edu.cn/info/1061/2167.htm)用于校门、图书馆、水上报告厅、郭沫若广场和湖区细节。
- [地球和空间科学学院](https://ess.ustc.edu.cn/)、[研究中心项目资料](https://www.ustcif.org.cn/default.php/content/4453/)、[中国科大新闻网](https://news.ustc.edu.cn/info/1055/88962.htm)用于校正南侧主楼、穹顶和低层裙房。
- 其他实景参考链接列在 scripts 下各模块开头。模型不嵌入外部照片。浏览器端使用 [Three.js](web/THREE-LICENSE.txt)。
