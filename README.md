# 紫金日

浙江大学紫金港校区三维地图 · 82A 漫游预览 · Trial43C 静态共建版

**[下载 82A 漫游 ZIP](https://github.com/yuanqiamanman-1/ZijinRi/archive/refs/heads/tour.zip)**　·　[查看 31 个新增或更新的场景模型](models/82A.csv)　·　[下载 C21 漫游](https://github.com/yuanqiamanman-1/ZijinRi/archive/7f5be036032c6f8d8cd79de67b1db0abcea13031.zip)　·　[下载 Trial43C 漫游](https://github.com/yuanqiamanman-1/ZijinRi/archive/1c85e0f699e6df470dcbdf0b17140f6b76dd0a04.zip)

打开漫游，从东二沿街出发。可以沿树荫观察路面与车列，去白沙学园查看草地和步道的边界，或到启真湖西岸比较不同光照下的倒影。完整解压后请为漫游目录预留至少 1.5 GB。

**版本说明**　82A 为尚未正式合入的预览，局部草叶高光、门厅亮度与行走边界仍有误差。反馈时请附地点、行走方向和光照预设。[场景模型](tour/media/data) 部分引用外部纹理。下方 172 个独立模型、整校 GLB、Blender 工程和展示影像仍对应 Trial43C。

![从启真湖望向行政塔](images/qizhen.jpg)

**[按区域找模型](models/README.md)　·　[共建说明](CONTRIBUTING.md)　·　[整校下载](https://github.com/yuanqiamanman-1/ZijinRi/releases/tag/21e11b-43c)　·　[资料署名](CREDITS.md)**

## 漫游校园

**[只下载漫游版 ZIP](https://github.com/yuanqiamanman-1/ZijinRi/archive/refs/heads/tour.zip)**　·　[操作说明](tour/README.md)　·　[下载共建仓库 ZIP](https://github.com/yuanqiamanman-1/ZijinRi/archive/refs/heads/main.zip)

1. 完整解压 ZIP。只下载漫游版时打开解压目录内的 **index.html**，下载整个仓库时打开 **tour/index.html**。
2. 用桌面版 Chrome 或 Edge 点击 **选择 media 文件夹**，选中网页旁边的 **media**。文件只在本机读取，不用登录。请保留全部资源和目录结构。
3. 按 **G** 搜索地点，拖动鼠标转向，**WASD** 移动，**F** 切换步行与飞行。试试 **阳明桥** 或 **基础馆门前**，再用数字 **1–5** 调整日照。

需要频繁启动时，装有 Python 3 的 Windows 用户可双击同目录的 **start.cmd**，也可执行 `python serve.py`。只在本机提供服务。

**想一起改模型？** 从下方分区索引选择一个区域。在漫游中到达对应地点，按 **B** 叠加本机 GLB，核对比例与接缝。再次按 **B** 移除。叠加仅供目视检查，原建筑和碰撞保持不变。

## 从哪里开始

| 目标 | 下载与使用 |
| --- | --- |
| 修改一个区域 | 在 [172 件 GLB 的分区索引](models/README.md) 中按坐标和类别查找。可以单独下载，纹理已嵌入相应文件。 |
| 查看整校空间关系 | 用支持 glTF 2.0 和 EXT_mesh_gpu_instancing 的查看器打开[整校 GLB](https://github.com/yuanqiamanman-1/ZijinRi/releases/download/21e11b-43c/ZijinRi-21E11B-Trial43C.glb)。 |
| 在 Blender 中编辑 | 打开[共建版 BLEND](https://github.com/yuanqiamanman-1/ZijinRi/releases/download/21e11b-43c/ZijinRi-Editable.blend)，可按集合和中文名称搜索。保留 5,500 个网格对象和基础材质，已在 Blender 5.3.1 中重开检查。 |
| 核对文件 | 查看[分区文件 SHA-256](models/catalog.csv)和[整校文件校验表](SHA256SUMS)。 |

共建版 BLEND 用于结构编辑。贴图与实例布局请参考 GLB。动态水面、光照、碰撞和相机控制已包含在 [tour](tour) 中。单独打开静态模型时的显示效果因查看器而异。

## 选一个地点

[湖区核心建筑](models/campus/core.glb)　·　[白沙门厅所在分区](models/building/block_-1_1.glb)　·　[湖岸](models/landscape/lake.glb)　·　[运动场](models/landscape/courts.glb)　·　[独立植物](models/trees)　·　[已布置树群](models/planted)

## 漫游影像

[观看启真湖与阳明桥](https://github.com/yuanqiamanman-1/ZijinRi/raw/main/videos/Qizhen.mp4)　·　[观看西区主馆、东区湖畔与基础馆](https://github.com/yuanqiamanman-1/ZijinRi/raw/main/videos/Campus.mp4)

两段均来自本版三维场景，每段 15 秒。下方为漫游端截图。

| 基础馆 | 西区图书馆主馆 |
| --- | --- |
| ![基础馆](images/library.jpg) | ![西区主馆](images/west.jpg) |
| **阳明桥** | **东教学区** |
| ![阳明桥](images/bridge.jpg) | ![东教学区](images/east.jpg) |
| **入馆平台** | **校园俯瞰** |
| ![入馆平台](images/atrium.jpg) | ![校园俯瞰](images/overview.jpg) |

非官方、非商业研究预览。部分建筑与植被为推定形态，白沙西侧仍在试修。请勿用于测绘、定位或导航。
