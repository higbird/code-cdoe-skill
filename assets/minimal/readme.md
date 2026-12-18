# Python 示例：计算分组均值并画柱状图

这个例子用 4 条合成数据演示一个完整的分析阶段。运行一次即可得到一张结果表和一幅 SVG 图。数据仅用于演示，不支持科研推断。

## 运行

准备 Python 3.11 或更高版本。示例只使用标准库，已在 Python 3.11.9 下验证。无需安装第三方包，也无需访问 Skill 目录或配置运行工具。

把整个 `minimal` 文件夹复制到工作目录，进入副本后执行以下命令。

```sh
python code.txt
```

也可以在其他目录运行。将下面的路径换成副本中 `code.txt` 的实际位置。脚本会按自身所在位置查找数据和保存结果，路径包含空格时请保留引号。

```sh
python "/path/to/minimal/code.txt"
```

### VS Code 和 PyCharm

选择项目的 Python 解释器，在集成终端中执行上面的命令。PyCharm 也可以建立 Python 运行配置，将 **Script path** 指向 `code.txt`。即使编辑器把 TXT 显示为普通文本，也可以用 Python 直接运行整个文件。

### Jupyter

在 Notebook 中执行以下代码，将示例路径换成自己的脚本路径。它会使用当前内核的 Python 启动脚本，无需在单元格里设置工作目录或定义 `__file__`。

```python
from pathlib import Path
import subprocess
import sys

script = Path("/path/to/minimal/code.txt").expanduser().resolve(strict=True)
subprocess.run([sys.executable, str(script)], check=True)
```

## 输入与计算

`input/data.tsv` 是用制表符分隔的表格，至少要有一行数据。

| 列名 | 含义与要求 |
|---|---|
| `id` | 样本编号，不能为空或重复 |
| `group` | 分组名称，不能为空 |
| `value` | 数值，必须是有限的非负数 |

脚本先把每个 `value` 乘以 `--scale`，再按 `group` 计算样本数和算术平均值。结果按组名排序，表格和柱状图使用同一组计算结果。

## 查看结果

首次运行时，脚本会创建 `output/`。默认参数下，`output/summary.tsv` 应包含以下结果。

| group | n | mean |
|---|---:|---:|
| A | 2 | 3 |
| B | 2 | 7 |

打开 `output/means.svg`，确认两根柱子的数值标签分别为 3 和 7。再次运行会更新这两个同名文件，保留其他已有文件。示例不创建运行历史目录，也不修改输入表或本说明。

## 调整参数

| 参数 | 默认值 | 作用 |
|---|---|---|
| `--scale` | `1` | 数值倍率，要求有限且非负 |
| `--title` | `Synthetic group means` | 图标题 |
| `--color` | `#3568a8` | 柱子填充色 |

在副本目录中运行以下命令，可将倍率改为 2，并同时修改标题和配色。此时 A、B 两组均值应分别为 6 和 14，样本数不变。

```sh
python code.txt --scale 2 --title "Scaled synthetic group means" --color "#6a4c93"
```

## 如何沿用这个结构

`input/` 和 `output/` 只存放数据或分析图像。`code.txt` 负责计算、数据检查和绘图，可以写入图标题、坐标标签和数值标注。需要文字解读时，由 Agent 查看实际结果后写入 `readme.md`，脚本不生成报告或修改说明。独立的下游分析另建模块，把需要复用的结果作为下游输入。
