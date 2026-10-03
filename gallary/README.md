# 图表 gallery

使用 `pl` 环境打开 notebook，选择该环境的 Python kernel，再从头运行全部单元。
所有新增示例均有 Matplotlib / Seaborn 和 Plotly 实现，并附适用关系与读图备注。
图表沿用 plotoolkits 的 `notebook` 风格与 `tol_muted` 色板。
原有 notebook 保留；参考图中重复出现的图型合并到同一小节。

| Notebook | 图型 |
|---|---|
| [类别比较](reference_comparison.ipynb) | 条形、柱形、不等宽柱、配对柱/条、堆积柱/条、横纵棒棒糖、热力图、词云、三维柱 |
| [变量关系](reference_relationships.ipynb) | 散点、气泡、三维气泡、连接散点、曲线、等高线、曲面、山峦瀑布、平行坐标、散点矩阵、相关圆点矩阵、三元图、树状图、星型轮廓 |
| [分布](reference_distributions.ipynb) | 直方图、KDE、蜂群、条带、堆叠点、带误差的柱/点/线、箱线、小提琴、vase、bean、pirate、金字塔、二维直方图/密度、三维密度/直方图、条码、分组密度脊线 |
| [时间序列](reference_time_series.ipynb) | 折线、面积、堆积面积、扇形区间、置信带、日历、sparkline、甘特、河流图、排名变化 |
| [局部整体](reference_part_whole.ipynb) | 饼、圆环、半圆环、扇形饼、华夫饼、旭日、矩形树、南丁格尔、百分比堆积柱/条/面积 |
| [网络与集合](reference_networks.ipynb) | 力导向网络、径向层级树、弧线、Hive、Venn、circle packing、Voronoi、图标图、Chernoff 风格面孔 |
| [地理空间](reference_geography.ipynb) | 区域底图、分级设色、气泡、图标、点位、柱形、流向、饼图、向量、连接、点密度及空间等值图 |
| [已有图型双后端对照](reference_existing_pairs.ipynb) | 子弹、仪表、哑铃、坡度、范围、瀑布、Marimekko、径向柱/环形进度、多系列柱、桑基及雷达/弦图 |
| [大规模网络](large_network.ipynb) | 20,000 节点、109,753 条无向边：igraph 全拓扑布局、Bokeh 全图与邻接高亮、Datashader 边密度及动态重渲染；另保留分组聚合与局部子图 |
| [细胞 velocity](cell_velocity.ipynb) | 细胞箭头、网格 quiver、平滑流线及有效区域处理 |

## 数据与依赖

示例数据由 [scripts/](scripts/) 中的脚本生成，不再保存到版本库。每个 notebook 的第一个代码单元调用对应的
`generate_<notebook名称>.py`，不需要预先准备 `data/`。

- 文件型输入生成到 `gallary/data/`；布局缓存也能重建。该目录已被 Git 忽略。
- 简短固定表由脚本直接返回 Python 变量，无需生成 CSV。
- 随机数据使用固定种子；两个后端仍复用同一份输入。空间散点由固定种子的生成器重建。
- 所有 notebook 已清除旧输出，避免保存重复的数据和交互图载荷。

在仓库根目录也可手动生成全部文件型输入：

```bash
micromamba run -n pl python gallary/scripts/generate_all.py
micromamba run -n pl python gallary/scripts/generate_large_network.py
# 使用独立输出目录，便于验证或临时实验
micromamba run -n pl python gallary/scripts/generate_all.py --output-dir /tmp/gallery-data
```

原来的 `scripts/generate_gallery_data.py` 保留为兼容入口，现会调用上述完整生成器。

除常用 NumPy、Pandas、SciPy、Matplotlib、Seaborn、Plotly 外，新示例使用
NetworkX、wordcloud、squarify、matplotlib-venn、circlify、igraph、Bokeh、Datashader；已记录在根目录 `requirements.txt`。
弦图继续使用 pycirclize。无需下载地图底图或网络数据。

## 读图约定

- 地图是虚构的平面区域，用于展示视觉编码，不是行政区划，也未进行地图投影。
- 网络布局坐标没有物理意义；大图的分组标签是模拟时指定的，聚合布局不能证明发现了社群。
- vase、bean、pirate、Chernoff 等图型存在不同变体，notebook 明确说明实际组合的图层和映射。
- 误差条与预测带为模拟区间；不应当作从真实观测估计的置信区间。
- 三维图、雷达图和面积图用来说明表达方式；需要精确比较时优先使用共同基线的点图或条形图。
- notebook 默认不保留大体积输出；运行单元后显示静态图和交互图。
