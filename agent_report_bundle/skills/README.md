# 包内工具

从[命令示例](../README.md#命令示例)开始。脚本位于 `Lab_Workflow_Generator/scripts/`。

| 脚本 | 用途 |
| --- | --- |
| `run_lab_workflow.py` | 查看材料、建稿、绘图、制表、检查与编译。 |
| `select_report_template.py` | 列出或安装[模板](Lab_Workflow_Generator/assets/report_templates/README.md)，保护手改源稿。 |
| `make_data_tables.py` | 把 CSV 转为 LaTeX 表格。 |
| `check_report_tex.py` | 检查章节、引用、题注与表格。 |
| `check_pdf_geometry.py` | 查裁切、重叠和清晰度。 |
| `check_float_distance.py`、`check_inline_distance.py` | 查图表与首次引用的页距、同栏间距。 |

PDF 检查需要 PyMuPDF。引擎、字体或编号问题见[分项诊断](Lab_Workflow_Generator/assets/minimal_latex/README.md)。本包不含安装器、批量初始化和 OCR 脚本。
