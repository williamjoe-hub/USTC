# 第六版门厅与店面复查

这次按行人能看到的范围处理。外墙开口、门框、玻璃、内侧墙面和门后陈设分层制作。步行在外门处停止，楼内空间只展示从门外能看到的部分。

## 可比对的照片

- [校园全景](https://vr.shouxi360.com/index.php?m=content&c=index&a=show&catid=26&id=pNiHHxiHjPg)第 8 处的一教正面可见门前绿化、题字和门扇的相对宽度。结合[校报介绍](https://zgkdb.ustc.edu.cn/ndetail/3705)复查红砖、低层窗和空调。在模型中从路缘看整面，再走到台阶下检查门扇尺度、明窗和两侧树坛。
- [学院合影](https://sgy.ustc.edu.cn/_upload/article/images/59/56/ea22c85b4f64b9c73ae40da3ed98/6ea601c3-bf6a-4ee8-8bd0-8cb6cfa3e148.png)与[校报入口照](https://zgkdb.ustc.edu.cn/download/1122)中的少年班入口字样存在时期差异。沿用[204 楼复核记录](sgy-204.md)中的门头选择和左侧入口轴线。由天使路及踏步上方分别复核门后进深、框边、红色腰线和门前盆栽。玻璃内的门扇位置为估计。
- 同一全景第 13 处的 1958 咖啡馆能看到侧墙标识、露台、伞座与玻璃门。增建木平台收边、伞骨、桌椅及门后吧台，门口立牌用图案示意。菜单、陈设和家具数量不代表实际经营状况。
- 二教、物质科学教研楼群、图书馆参照[沿街立面记录](front6.md)。东区活动中心和东区食堂的资料以俯视为主，补的是可见进深和构件层次。东活楼梯、檐下吊顶、门后空间与大礼堂门厅的尺寸和做法未获实测确认。

## 如何复核

打开[步行漫游](https://williamjoe-hub.github.io/USTC/?place=1135310337&view=walk)，从路缘沿台阶走到门前，再向左右横移。视差可用来检查门后陈设是否有进深。普通楼层窗后的窗帘和书架是平面材质，不能用于判断房内布局。未更改场景灯光参数。

工程保留相机表和生成脚本。如有第五版备份，可把其中的 web/campus.js 单独复制到 work/previous6.js，使用 web/src/street-view.mjs 分别以参数 `prev6 --hd --prior` 和 `final6 --hd` 拍摄两版，再运行 scripts/gallery6.py。运行 web/src/record-street.mjs 需要本机已安装 FFmpeg。离线对照页和短片可直接打开。
