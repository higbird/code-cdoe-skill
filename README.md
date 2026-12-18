# code-cdoe-skill · 科研数据分析与复现

让 Claude Code、Codex 或 Hermes Agent 帮你整理、运行和检查 Bash、R、Python 分析。每个可以单独运行和验收的分析阶段放在一个文件夹里，包含输入、脚本、结果和说明。拿到文件夹的人可以知道用了什么数据、怎样运行、哪些结果已经验证。

适用于新建分析、修改脚本、重跑结果、修复图件，以及根据服务器上的脚本和日志恢复分析步骤。只想解释代码、阅读论文或讨论方法时，无需创建目录。

## 快速上手

### 1. 安装 Skill

[下载 ZIP](https://github.com/higbird/code-cdoe-skill/archive/refs/heads/main.zip) 并解压，将解压后的 `code-cdoe-skill-main` 改名为 `code-cdoe-skill`，整个文件夹放到所用客户端的技能目录。安装后应能直接找到 `code-cdoe-skill/SKILL.md`，不要多套一层同名文件夹。

| 客户端 | 默认个人安装位置 | 在对话中调用 |
|---|---|---|
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/code-cdoe-skill/` | `$code-cdoe-skill` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/code-cdoe-skill/` | `/code-cdoe-skill` |
| [Hermes Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/) | `~/.hermes/skills/code-cdoe-skill/` | `/code-cdoe-skill` |

`~` 表示用户主目录。只在当前项目使用时，Codex 和 Claude Code 分别使用项目下的 `.agents/skills/` 和 `.claude/skills/`。自定义了 Hermes 主目录或配置档案时，以当前启用的技能目录为准。

安装后新开会话，检查技能列表和实际加载路径。客户端能否自动选择 Skill 取决于配置和模型。也可以直接输入上表的调用命令，再接任务描述。安装 Skill 本身无需厂商 SDK。运行分析时，需要在实际执行环境中准备相应的解释器、软件和依赖包。

### 2. 试跑一个例子

把 [assets/minimal](assets/minimal/) 整个复制到工作目录，在副本中打开终端，使用 Python 3.11 或更高版本执行下面的命令。示例只依赖标准库，包含 4 条合成数据。

```sh
python code.txt
```

成功后，`output/summary.tsv` 中 A、B 两组各有 2 个样本，均值分别为 **3 和 7**。`output/means.svg` 会显示对应的柱状图。详见[示例说明](assets/minimal/readme.md)。

### 3. 说清楚要整理还是要运行

下面的提示词可以直接接在调用命令后面。使用时把文件名、目录和方法换成自己的。

**只整理已有材料**

> 按文件名前缀分组，每个前缀一个文件夹，里面只保留四件套。把每组用到的辅助代码合并到 code.txt。保留原始数据及必要证据，列出缺失的输入和参数。本次只整理并检查入口，不运行分析。

**实际分析、绘图并检查结果**

> 用 Python 读取 A.tsv，按 group 计算 value 的均值并画柱状图。检查环境后实际运行，核对每组样本数、均值和图中标签。把表格和图写入 output，检查结果后在 readme.md 中简述观察到的差异。

**修复 R 图件并验证迁移**

> 修复所有面板的分组标签，保留已确认的统计方法和参数。把模块单独复制到临时目录，从空的 output 开始运行，核对图件、源数据和退出码。保留原有结果，说明哪些运行方式经过了实际验证。

## 一个分析阶段的四件套

```text
03_GWAS/
├── input/
├── output/
├── code.txt
└── readme.md
```

| 名称 | 放什么 |
|---|---|
| `input/` | 本阶段实际读取的数据、分析图像，或必要且有效的数据链接 |
| `code.txt` | 可以直接执行的脚本，包含分析、绘图、参数、路径处理和必要检查 |
| `output/` | 脚本生成的结果数据和图件，默认平铺存放 |
| `readme.md` | 数据来源、方法与参数、软件版本、运行命令、结果、验证范围和需要的解读 |

同一项分析及其配图可以放在一起，例如 GWAS 结果表和曼哈顿图。后续若以 GWAS 结果为输入独立运行 COJO，则另建一个阶段。四件套适用于新建或明确要求整理的分析阶段。仅修改代码或重跑已有项目时，优先沿用原入口和目录。

数据表即使是 TXT 也可以是结果。独立图注、文字报告和分析解读放在说明文档中。脚本负责计算和绘图，Agent 检查实际结果后再撰写解读。图中的标题、坐标轴和图例仍属于图件。

## 如何在另一台电脑运行

复制完整的分析文件夹，保留内部相对路径。先看该模块的 `readme.md`，确认脚本语言和依赖。`code.txt` 是统一的入口文件名，每次只用对应语言运行。

| 环境 | 运行方式 |
|---|---|
| RStudio | 在 Console 执行 `source(file.choose(), encoding = "UTF-8")`，选择该模块的 R 版 `code.txt` |
| R 命令行 | 在模块目录执行 `Rscript code.txt` |
| Python、VS Code、PyCharm | 选择项目解释器，在模块目录的终端执行 `python code.txt` |
| Jupyter | 用当前内核的 `sys.executable` 启动已保存的脚本，见[示例](assets/minimal/readme.md) |
| Bash | 在具备 Bash 的环境中进入模块目录，执行 `bash code.txt` |

### 环境和依赖

- **R** 会核对实际的 R 版本、启动配置、`.libPaths()`、包版本与加载错误。固定 Rscript 路径也可能加载不同的包库。详见 [R 环境检查与恢复](references/environment.md)。
- **Python** 会核对实际解释器、venv 或 Conda 环境、模块导入路径和版本。预检可区分找不到模块、导入失败和版本不符。详见 [Python 专项指南](references/python.md)。
- **混合流程** 需要分别检查所用语言和外部工具。优先复用兼容环境。安装依赖需要批准时，先说明包名、来源、目标环境和操作，恢复后重新检查，再继续已授权的任务。

在 Skill 仓库根目录执行以下命令，可以查看当前 Python 环境，并实际导入两个标准库模块。将模块名换成项目需要的包即可。该工具不安装软件。

```sh
python scripts/python_environment.py csv pathlib
```

### 输入文件太大怎么办

只做绘图时，可以随模块带上足以重绘的完整结果表，保留必要的标识、精度和数据来源。需要从原始数据复现时，不能擅自换成抽样数据或汇总表。

多组分析共用大型矩阵或基因型时，可以用只读链接或可配置的数据路径，记录版本、校验信息和重新连接方法。**依赖共享数据的文件夹，单独复制后仍需接入数据。** 如果要求离线独立运行，应把必要数据和配套文件放进 `input/`，再用隔离副本验证。详见[大文件处理规则](references/environment.md#large-inputs)。

## 怎样判断任务完成

分别确认目录整理、入口适配、实际执行和结果验证。只做了语法检查、提交了队列任务，或看见旧图件，都不能证明本次分析成功。运行后要检查退出码、当次生成的文件、表格内容及图件。失败时保留上一次有效结果和必要的诊断证据。

从服务器带回的材料可根据脚本、日志或命令记录恢复有依据的步骤。原始日志保留在来源位置或明确授权的归档位置。缺失的参数应标明，不能从结果倒推。详见[历史分析恢复指南](references/server-snapshot.md)。

Skill 帮助检查执行和结果的一致性。统计方法是否适合、实验设计是否合理、结论是否得到支持，仍需结合研究问题和证据判断。

## 仓库内容

| 位置 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) | Agent 的核心工作规则 |
| [references/agents.md](references/agents.md) · [agents/openai.yaml](agents/openai.yaml) | 客户端集成说明与可选的 Codex 界面信息 |
| [scripts/python_environment.py](scripts/python_environment.py) · [scripts/r_environment.R](scripts/r_environment.R) | Python 和 R 环境预检工具 |
| [assets/minimal/](assets/minimal/) · [tests/](tests/) | 可单独运行的合成数据示例与自动化测试 |
| [scripts/analysis_workflow.py](scripts/analysis_workflow.py) · [工具说明](references/tools.md) | 维护已接入旧版运行工具的项目 |

旧版运行工具需要 Python 3.11+，可检查文件、规划依赖、记录运行状态和恢复部分失败的替换操作。它只用于获准维护的已有工作流，无法隔离脚本任意写入、保证所有文件同时替换或推断未声明的依赖。新模块直接运行 `code.txt`，无需额外的 JSON 配置或状态目录。

## 许可协议

本项目使用 [MIT 许可证](LICENSE)。
