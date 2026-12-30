# 模型分区索引

## 82A 漫游预览

相对 C21，本次新增 23 个场景 GLB，另有 8 个更新。按 [82A 文件清单](82A.csv) 的 path 从仓库根目录取用，校验值对应公开版文件。external_textures 大于零时请保留 [data](../tour/media/data) 内的相对路径和纹理。整校编辑工程仍为 Trial43C。

## C21 历史预览

[C21 对应文件快照](https://github.com/yuanqiamanman-1/ZijinRi/tree/b81cd11046b543b57ffe14cf27f98b5c75f2220e/tour/media/data) 的校验值仅对应旧版。

相比 Trial43C，C21 新增 46 个场景 GLB，另有 26 个更新。详见 [C21 文件清单](C21.csv)。按 path 从仓库根目录查找文件，external_textures 表示外部纹理引用数。若该值大于零，请一并保留 [data 目录](../tour/media/data) 及其相对路径。浏览器内的共建叠加只接收纹理已内嵌的 GLB。

## Trial43C 独立模型

共 172 件独立 GLB。选择模型名称，进入文件页后点击 Download raw file 即可下载。每件模型内嵌所需纹理。只需局部修改时，可以单独下载一个文件。

范围为校园局部坐标，单位为米。东向与北向分别对应 Blender 的 X 和 Y。边界按可见网格顶点或实例落点向外取整，分区之间会有重叠。单株资产使用自己的局部原点。

[共建说明](../CONTRIBUTING.md) · [文件清单及校验值](catalog.csv) · [资料署名](../CREDITS.md)

## 核心建筑、公共设施与停车（6）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [湖区核心建筑](campus/core.glb) | -186 至 -50 | 67 至 210 | 186 | 23.98 |
| [公共建筑](campus/commons.glb) | -438 至 170 | 52 至 452 | 184 | 33.21 |
| [地标建筑](campus/landmarks.glb) | -1840 至 -727 | -819 至 99 | 219 | 72.93 |
| [出入口](campus/entrances.glb) | 129 至 237 | -359 至 273 | 75 | 9.39 |
| [校园补充建筑](campus/change.glb) | -1882 至 -1083 | -332 至 240 | 84 | 15.36 |
| [西区停车](campus/fleet_west.glb) | -963 至 -808 | -30 至 81 | 22 | 3.28 |

## 校园建筑分区（18）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [block_-2_0](building/block_-2_0.glb) | -1131 至 -559 | -15 至 561 | 185 | 22.97 |
| [block_-1_-1](building/block_-1_-1.glb) | -522 至 61 | -604 至 26 | 242 | 32.49 |
| [block_-2_-1](building/block_-2_-1.glb) | -1103 至 -558 | -596 至 0 | 202 | 25.55 |
| [block_0_-2](building/block_0_-2.glb) | -56 至 227 | -771 至 -403 | 103 | 15.76 |
| [block_0_-1](building/block_0_-1.glb) | -43 至 299 | -572 至 29 | 167 | 16.24 |
| [block_-1_-2](building/block_-1_-2.glb) | -639 至 5 | -826 至 -521 | 247 | 21.40 |
| [白沙门厅所在分区](building/block_-1_1.glb) | -638 至 -31 | 508 至 938 | 424 | 56.93 |
| [block_-2_-2](building/block_-2_-2.glb) | -1220 至 -528 | -826 至 -492 | 220 | 28.78 |
| [block_-3_-2](building/block_-3_-2.glb) | -1644 至 -1028 | -933 至 -473 | 149 | 14.08 |
| [block_-1_0](building/block_-1_0.glb) | -440 至 -24 | 0 至 620 | 26 | 2.46 |
| [block_0_1](building/block_0_1.glb) | -23 至 162 | 521 至 647 | 33 | 4.20 |
| [block_0_0](building/block_0_0.glb) | -6 至 151 | 422 至 560 | 41 | 3.27 |
| [block_-4_-1](building/block_-4_-1.glb) | -1860 至 -1579 | -467 至 -245 | 36 | 14.37 |
| [block_-2_1](building/block_-2_1.glb) | -1065 至 -535 | 498 至 895 | 196 | 24.74 |
| [block_-3_-1](building/block_-3_-1.glb) | -1620 至 -1213 | -586 至 39 | 159 | 20.32 |
| [block_-3_0](building/block_-3_0.glb) | -1662 至 -1044 | -28 至 600 | 296 | 51.13 |
| [block_-4_0](building/block_-4_0.glb) | -1791 至 -1600 | 187 至 405 | 85 | 9.49 |
| [block_-3_1](building/block_-3_1.glb) | -1255 至 -1086 | 498 至 673 | 72 | 5.74 |

## 地形、湖岸和场地（7）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [南侧景观](landscape/southscape.glb) | -826 至 -722 | -950 至 -743 | 23 | 5.76 |
| [体育场地](landscape/courts.glb) | -1347 至 -1092 | 162 至 400 | 93 | 20.45 |
| [校园地面](landscape/ground.glb) | -2205 至 324 | -978 至 976 | 242 | 80.63 |
| [湖岸](landscape/lake.glb) | -1963 至 322 | -951 至 973 | 38 | 30.02 |
| [地形](landscape/terrain.glb) | -31000 至 31000 | -30600 至 31000 | 2 | 9.90 |
| [水生植被](landscape/lake_summer.glb) | -517 至 -118 | -586 至 222 | 190 | 2.44 |
| [水面](landscape/water.glb) | -1963 至 322 | -951 至 973 | 1 | 0.16 |

## 道路及沿线设施（6）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [street_-1_0](street/street_-1_0.glb) | -1189 至 1 | 1 至 886 | 97 | 14.99 |
| [street_0_0](street/street_0_0.glb) | -100 至 269 | -1 至 763 | 68 | 5.54 |
| [street_-1_-1](street/street_-1_-1.glb) | -1255 至 -2 | -890 至 0 | 63 | 5.72 |
| [street_0_-1](street/street_0_-1.glb) | 0 至 296 | -832 至 0 | 46 | 2.93 |
| [street_-2_-1](street/street_-2_-1.glb) | -1941 至 -1082 | -816 至 0 | 30 | 0.84 |
| [street_-2_0](street/street_-2_0.glb) | -2010 至 -1082 | 6 至 614 | 50 | 3.95 |

## 按校园原位摆放的树群（14）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [樟树 B](planted/Camphor_B.glb) | -2847 至 1037 | -1662 至 1682 | 2 | 0.34 |
| [樟树 C](planted/Camphor_C.glb) | -2867 至 1039 | -1697 至 1672 | 2 | 0.34 |
| [悬铃木 A](planted/Platanus_A.glb) | -2897 至 1024 | -1691 至 1658 | 2 | 0.25 |
| [榉树 A](planted/Zelkova_A.glb) | -2878 至 979 | -1678 至 1692 | 2 | 0.25 |
| [樟树 A](planted/Camphor_A.glb) | -2895 至 1044 | -1675 至 1658 | 2 | 0.33 |
| [绿篱 B](planted/Hedge_B.glb) | -1991 至 237 | -894 至 1268 | 2 | 0.29 |
| [杜鹃 A](planted/Azalea_A.glb) | -1975 至 235 | -895 至 1219 | 2 | 0.30 |
| [绿篱 A](planted/Hedge_A.glb) | -1977 至 236 | -893 至 1264 | 2 | 0.26 |
| [柳树 A](planted/Salix_A.glb) | -2863 至 909 | -1683 至 1618 | 2 | 0.19 |
| [柳树 B](planted/Salix_B.glb) | -2844 至 829 | -1636 至 1591 | 2 | 0.19 |
| [水杉 B](planted/Metasequoia_B.glb) | -2657 至 1040 | -1674 至 1627 | 2 | 0.26 |
| [水杉 A](planted/Metasequoia_A.glb) | -2880 至 1042 | -1653 至 1596 | 2 | 0.26 |
| [朴树 A](planted/Celtis_A.glb) | -187 至 -118 | 271 至 781 | 2 | 0.21 |
| [朴树 B](planted/Celtis_B.glb) | -188 至 -107 | 215 至 748 | 2 | 0.22 |

## 单株植物资产（56）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [杜鹃 A · bough](trees/Azalea_A_bough.glb) | 局部 | 局部 | 2 | 0.48 |
| [杜鹃 A · low](trees/Azalea_A_low.glb) | 局部 | 局部 | 2 | 0.16 |
| [杜鹃 A · mid](trees/Azalea_A_mid.glb) | 局部 | 局部 | 2 | 0.71 |
| [杜鹃 A · ultra](trees/Azalea_A_ultra.glb) | 局部 | 局部 | 2 | 2.42 |
| [樟树 A · bough](trees/Camphor_A_bough.glb) | 局部 | 局部 | 2 | 0.89 |
| [樟树 A · low](trees/Camphor_A_low.glb) | 局部 | 局部 | 2 | 0.17 |
| [樟树 A · mid](trees/Camphor_A_mid.glb) | 局部 | 局部 | 2 | 1.04 |
| [樟树 A · ultra](trees/Camphor_A_ultra.glb) | 局部 | 局部 | 2 | 5.23 |
| [樟树 B · bough](trees/Camphor_B_bough.glb) | 局部 | 局部 | 2 | 0.89 |
| [樟树 B · low](trees/Camphor_B_low.glb) | 局部 | 局部 | 2 | 0.17 |
| [樟树 B · mid](trees/Camphor_B_mid.glb) | 局部 | 局部 | 2 | 1.04 |
| [樟树 B · ultra](trees/Camphor_B_ultra.glb) | 局部 | 局部 | 2 | 5.23 |
| [樟树 C · bough](trees/Camphor_C_bough.glb) | 局部 | 局部 | 2 | 0.89 |
| [樟树 C · low](trees/Camphor_C_low.glb) | 局部 | 局部 | 2 | 0.17 |
| [樟树 C · mid](trees/Camphor_C_mid.glb) | 局部 | 局部 | 2 | 1.04 |
| [樟树 C · ultra](trees/Camphor_C_ultra.glb) | 局部 | 局部 | 2 | 5.23 |
| [朴树 A · bough](trees/Celtis_A_bough.glb) | 局部 | 局部 | 2 | 0.79 |
| [朴树 A · low](trees/Celtis_A_low.glb) | 局部 | 局部 | 2 | 0.21 |
| [朴树 A · mid](trees/Celtis_A_mid.glb) | 局部 | 局部 | 2 | 0.90 |
| [朴树 A · ultra](trees/Celtis_A_ultra.glb) | 局部 | 局部 | 2 | 5.56 |
| [朴树 B · bough](trees/Celtis_B_bough.glb) | 局部 | 局部 | 2 | 0.79 |
| [朴树 B · low](trees/Celtis_B_low.glb) | 局部 | 局部 | 2 | 0.21 |
| [朴树 B · mid](trees/Celtis_B_mid.glb) | 局部 | 局部 | 2 | 0.90 |
| [朴树 B · ultra](trees/Celtis_B_ultra.glb) | 局部 | 局部 | 2 | 5.56 |
| [绿篱 A · bough](trees/Hedge_A_bough.glb) | 局部 | 局部 | 2 | 0.48 |
| [绿篱 A · low](trees/Hedge_A_low.glb) | 局部 | 局部 | 2 | 0.16 |
| [绿篱 A · mid](trees/Hedge_A_mid.glb) | 局部 | 局部 | 2 | 0.71 |
| [绿篱 A · ultra](trees/Hedge_A_ultra.glb) | 局部 | 局部 | 2 | 2.42 |
| [绿篱 B · bough](trees/Hedge_B_bough.glb) | 局部 | 局部 | 2 | 0.48 |
| [绿篱 B · low](trees/Hedge_B_low.glb) | 局部 | 局部 | 2 | 0.16 |
| [绿篱 B · mid](trees/Hedge_B_mid.glb) | 局部 | 局部 | 2 | 0.71 |
| [绿篱 B · ultra](trees/Hedge_B_ultra.glb) | 局部 | 局部 | 2 | 2.42 |
| [水杉 A · bough](trees/Metasequoia_A_bough.glb) | 局部 | 局部 | 2 | 0.89 |
| [水杉 A · low](trees/Metasequoia_A_low.glb) | 局部 | 局部 | 2 | 0.23 |
| [水杉 A · mid](trees/Metasequoia_A_mid.glb) | 局部 | 局部 | 2 | 1.06 |
| [水杉 A · ultra](trees/Metasequoia_A_ultra.glb) | 局部 | 局部 | 2 | 5.45 |
| [水杉 B · bough](trees/Metasequoia_B_bough.glb) | 局部 | 局部 | 2 | 0.89 |
| [水杉 B · low](trees/Metasequoia_B_low.glb) | 局部 | 局部 | 2 | 0.23 |
| [水杉 B · mid](trees/Metasequoia_B_mid.glb) | 局部 | 局部 | 2 | 1.06 |
| [水杉 B · ultra](trees/Metasequoia_B_ultra.glb) | 局部 | 局部 | 2 | 5.45 |
| [悬铃木 A · bough](trees/Platanus_A_bough.glb) | 局部 | 局部 | 2 | 0.89 |
| [悬铃木 A · low](trees/Platanus_A_low.glb) | 局部 | 局部 | 2 | 0.17 |
| [悬铃木 A · mid](trees/Platanus_A_mid.glb) | 局部 | 局部 | 2 | 1.04 |
| [悬铃木 A · ultra](trees/Platanus_A_ultra.glb) | 局部 | 局部 | 2 | 4.73 |
| [柳树 A · bough](trees/Salix_A_bough.glb) | 局部 | 局部 | 2 | 1.16 |
| [柳树 A · low](trees/Salix_A_low.glb) | 局部 | 局部 | 2 | 0.17 |
| [柳树 A · mid](trees/Salix_A_mid.glb) | 局部 | 局部 | 2 | 1.07 |
| [柳树 A · ultra](trees/Salix_A_ultra.glb) | 局部 | 局部 | 2 | 4.95 |
| [柳树 B · bough](trees/Salix_B_bough.glb) | 局部 | 局部 | 2 | 1.16 |
| [柳树 B · low](trees/Salix_B_low.glb) | 局部 | 局部 | 2 | 0.17 |
| [柳树 B · mid](trees/Salix_B_mid.glb) | 局部 | 局部 | 2 | 1.07 |
| [柳树 B · ultra](trees/Salix_B_ultra.glb) | 局部 | 局部 | 2 | 4.95 |
| [榉树 A · bough](trees/Zelkova_A_bough.glb) | 局部 | 局部 | 2 | 0.89 |
| [榉树 A · low](trees/Zelkova_A_low.glb) | 局部 | 局部 | 2 | 0.17 |
| [榉树 A · mid](trees/Zelkova_A_mid.glb) | 局部 | 局部 | 2 | 1.04 |
| [榉树 A · ultra](trees/Zelkova_A_ultra.glb) | 局部 | 局部 | 2 | 5.23 |

## 静态人物（8）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [Visitor-028_062_2](people/life_clean_guest_028_062_2.glb) | -95 至 -94 | 152 至 153 | 1 | 0.97 |
| [Visitor-102_034_2](people/life_clean_guest_102_034_2.glb) | -94 至 -92 | 152 至 154 | 1 | 0.96 |
| [Visitor-027_029_2](people/life_guest_027_029_2.glb) | -285 至 -283 | -29 至 -28 | 1 | 1.02 |
| [Visitor-042_008_2](people/life_clean_guest_042_008_2.glb) | 205 至 207 | 253 至 254 | 1 | 0.72 |
| [Visitor-023_046_2](people/life_clean_guest_023_046_2.glb) | -810 至 -809 | 42 至 43 | 1 | 0.76 |
| [Visitor-040_027_2](people/life_clean_guest_040_027_2.glb) | -778 至 -777 | -823 至 -821 | 1 | 0.95 |
| [Visitor-112_023_2](people/life_clean_guest_112_023_2.glb) | -1489 至 -1487 | 377 至 379 | 1 | 0.79 |
| [Reader](people/life_reader.glb) | -88 至 -86 | 150 至 152 | 24 | 5.95 |

## 周边城区（57）

| 模型 | 东向 / 米 | 北向 / 米 | 网格 | MB |
| --- | ---: | ---: | ---: | ---: |
| [city_-1_0](context/city_-1_0.glb) | -2311 至 738 | -1017 至 1570 | 84 | 8.55 |
| [city_-2_0](context/city_-2_0.glb) | -3285 至 -1242 | -29 至 1996 | 42 | 5.78 |
| [city_-1_-1](context/city_-1_-1.glb) | -3650 至 1804 | -1525 至 981 | 30 | 4.59 |
| [city_0_-1](context/city_0_-1.glb) | -31 至 1841 | -1762 至 718 | 36 | 6.99 |
| [city_0_0](context/city_0_0.glb) | -122 至 1747 | -284 至 1636 | 80 | 10.51 |
| [city_-2_-1](context/city_-2_-1.glb) | -3217 至 -1431 | -1947 至 440 | 30 | 5.44 |
| [city_0_1](context/city_0_1.glb) | -254 至 1745 | 1181 至 3410 | 42 | 4.51 |
| [city_-1_1](context/city_-1_1.glb) | -1728 至 643 | 1135 至 3401 | 42 | 6.00 |
| [city_1_-1](context/city_1_-1.glb) | 1204 至 3415 | -1700 至 264 | 29 | 4.70 |
| [city_0_-2](context/city_0_-2.glb) | -40 至 1685 | -3418 至 -1153 | 26 | 5.00 |
| [city_-1_-2](context/city_-1_-2.glb) | -1709 至 79 | -3136 至 -831 | 27 | 4.24 |
| [city_-2_-2](context/city_-2_-2.glb) | -3394 至 -1425 | -3188 至 -1395 | 28 | 4.11 |
| [city_-2_1](context/city_-2_1.glb) | -3322 至 -1176 | 1158 至 3407 | 28 | 4.06 |
| [city_1_0](context/city_1_0.glb) | 1394 至 3445 | -267 至 1709 | 28 | 4.67 |
| [city_-3_-1](context/city_-3_-1.glb) | -5111 至 -2733 | -1727 至 201 | 26 | 3.54 |
| [city_1_-2](context/city_1_-2.glb) | 1444 至 3455 | -3409 至 -1455 | 23 | 0.78 |
| [city_-3_-2](context/city_-3_-2.glb) | -5096 至 -2901 | -3384 至 -1464 | 25 | 2.93 |
| [city_-3_0](context/city_-3_0.glb) | -3896 至 -2746 | -518 至 1424 | 11 | 2.82 |
| [city_1_3](context/city_1_3.glb) | 1700 至 2824 | 5168 至 6486 | 14 | 0.38 |
| [city_1_2](context/city_1_2.glb) | 1646 至 3416 | 3389 至 5104 | 14 | 0.79 |
| [city_2_1](context/city_2_1.glb) | 3391 至 5041 | 1691 至 3367 | 14 | 0.65 |
| [city_-5_-1](context/city_-5_-1.glb) | -7655 至 -6758 | -1716 至 -493 | 13 | 0.37 |
| [city_-4_-2](context/city_-4_-2.glb) | -6841 至 -5083 | -3294 至 -1690 | 14 | 0.56 |
| [city_-4_-1](context/city_-4_-1.glb) | -6815 至 -5092 | -1760 至 -359 | 14 | 0.48 |
| [city_1_-3](context/city_1_-3.glb) | 1616 至 3458 | -5011 至 -3396 | 14 | 0.71 |
| [city_-5_-2](context/city_-5_-2.glb) | -7435 至 -6761 | -3176 至 -1685 | 12 | 0.39 |
| [city_2_0](context/city_2_0.glb) | 3451 至 5163 | -15 至 1710 | 14 | 0.57 |
| [city_2_-1](context/city_2_-1.glb) | 3377 至 5111 | -1663 至 13 | 14 | 0.57 |
| [city_-4_1](context/city_-4_1.glb) | -6335 至 -4964 | 1643 至 3556 | 6 | 0.29 |
| [city_2_2](context/city_2_2.glb) | 3370 至 4067 | 3407 至 5110 | 13 | 0.39 |
| [city_1_1](context/city_1_1.glb) | 1343 至 3412 | 1384 至 3424 | 14 | 0.76 |
| [city_-1_2](context/city_-1_2.glb) | -1737 至 36 | 3364 至 5093 | 14 | 0.57 |
| [city_-2_2](context/city_-2_2.glb) | -2919 至 -1675 | 3385 至 5129 | 14 | 0.58 |
| [city_-2_3](context/city_-2_3.glb) | -3328 至 -1691 | 5079 至 6602 | 14 | 0.48 |
| [city_2_-2](context/city_2_-2.glb) | 3372 至 5068 | -3410 至 -1704 | 14 | 0.52 |
| [city_-1_-3](context/city_-1_-3.glb) | -1527 至 22 | -5113 至 -3790 | 14 | 0.40 |
| [city_2_-3](context/city_2_-3.glb) | 3371 至 5111 | -5101 至 -3374 | 14 | 0.65 |
| [city_3_0](context/city_3_0.glb) | 4973 至 5950 | 7 至 1729 | 14 | 0.41 |
| [city_0_2](context/city_0_2.glb) | -31 至 1701 | 3383 至 5120 | 14 | 0.47 |
| [city_3_1](context/city_3_1.glb) | 5082 至 6018 | 1712 至 2669 | 13 | 0.35 |
| [city_0_-3](context/city_0_-3.glb) | -22 至 1710 | -4986 至 -3377 | 14 | 0.60 |
| [city_-1_3](context/city_-1_3.glb) | -1472 至 -11 | 5070 至 6292 | 14 | 0.37 |
| [city_3_-3](context/city_3_-3.glb) | 5109 至 5215 | -3993 至 -3845 | 5 | 0.28 |
| [city_3_-2](context/city_3_-2.glb) | 5105 至 5905 | -2853 至 -1979 | 9 | 0.30 |
| [city_2_3](context/city_2_3.glb) | 3698 至 3755 | 5114 至 5150 | 3 | 0.27 |
| [city_1_-4](context/city_1_-4.glb) | 2263 至 3121 | -6445 至 -5142 | 11 | 0.34 |
| [city_3_-1](context/city_3_-1.glb) | 5100 至 5775 | -1408 至 -4 | 11 | 0.33 |
| [city_-4_0](context/city_-4_0.glb) | -6293 至 -5281 | 275 至 1613 | 5 | 0.29 |
| [city_2_-4](context/city_2_-4.glb) | 3694 至 4036 | -5439 至 -5105 | 5 | 0.28 |
| [city_-3_-4](context/city_-3_-4.glb) | -3603 至 -3418 | -5495 至 -5223 | 4 | 0.28 |
| [city_-3_1](context/city_-3_1.glb) | -5096 至 -3612 | 1712 至 3063 | 7 | 0.29 |
| [city_-1_-4](context/city_-1_-4.glb) | -1778 至 -185 | -5744 至 -4963 | 10 | 0.30 |
| [city_-5_-3](context/city_-5_-3.glb) | -6167 至 -6041 | -3497 至 -3359 | 1 | 0.27 |
| [city_-2_-3](context/city_-2_-3.glb) | -3114 至 -1718 | -5054 至 -3619 | 8 | 0.29 |
| [city_0_3](context/city_0_3.glb) | 49 至 1741 | 5025 至 6444 | 10 | 0.33 |
| [city_-2_-4](context/city_-2_-4.glb) | -2581 至 -2067 | -6281 至 -5279 | 2 | 0.27 |
| [city_-3_2](context/city_-3_2.glb) | -3455 至 -3388 | 3683 至 3733 | 1 | 0.27 |
