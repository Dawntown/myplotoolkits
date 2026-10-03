# 示例数据生成器

每个 notebook 对应一个 `generate_<name>.py`。文件型生成器提供
`generate(output_dir=None)`，返回生成目录；内存型生成器提供 `generate()`，返回示例变量字典。
notebook 使用 `runpy.run_path(...)["generate"]()` 调用，不依赖启动目录中的已有数据。

`_datasets.py` 保存可读的小型固定表及随机数据的生成算法，所有文件型脚本共用它。
`generate_all.py --output-dir DIR` 可从空目录重建全部文件型输入，包括大网络坐标缓存。
普通图型只依赖 NumPy/Pandas；大网络布局额外需要 igraph。

生成文件可以删除后重建。不要将真实用户数据放入 gallery 的生成目录。
