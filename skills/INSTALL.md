# 安装与自检

在 `skills/` 目录运行。直接从仓库使用脚本时，可跳过复制技能的步骤。

## 依赖

准备 Python 3.11 或更新版本，以及含 XeLaTeX、ctex、Fandol、Latin Modern 的 TeX 发行版。下列命令使用同一 Python 环境，部分系统需将 `python` 换为 `python3`。

```text
python -m pip install -r requirements.txt
xelatex --version
kpsewhich FandolSong-Regular.otf
kpsewhich lmroman10-regular.otf
```

扫描件识别按需安装 `rapidocr-onnxruntime`，读取 Excel 可用 `openpyxl`。使用外部文献库时检查 BibTeX 和所需样式。绘图另需能显示中文的字体。

## 安装两个技能

| 系统 | 运行命令 | 自定义目标 | 备份后更新 |
| --- | --- | --- | --- |
| Windows PowerShell | `.\install.ps1` | `-SkillsDir "D:\my\skills"` | `-Force` |
| macOS 或 Linux | `bash ./install.sh` | `--skills-dir "/path/to/skills"` | `--force` |

默认复制到 `~/.codex/skills/`，跳过已有同名目录。要更新时在命令后追加对应参数，旧目录保留为 `*.bak-时间戳`。安装后新开会话。

## 验证

运行 `python verify_install.py`。自定义安装位置时追加 `--skills-dir "目标目录"`。检查 Python 依赖、编译工具、字体和两个技能的文件是否齐全。

需要验证实际排版时运行[引擎与字体诊断](Lab_Workflow_Generator/assets/minimal_latex/README.md)。具体报告按[验收说明](docs/03-校验与验收.md)检查。
