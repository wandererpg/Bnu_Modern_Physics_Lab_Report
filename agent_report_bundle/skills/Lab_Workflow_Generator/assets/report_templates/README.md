# 实验报告模板

[模板注册表](registry.json)提供编号、名称、别名和源文件。六种样式按课程要求改编，参数如下。

| 编号 | 栏式 | 字号 | 行距 |
| --- | --- | --- | --- |
| 01 清华课程 | 双栏 | 11 pt | 1.5 |
| 02 Physical Review | 双栏，栏间细线 | 10 pt | 1.3 |
| 03 Nature | 引言单栏，原理起双栏，英文摘要恢复单栏 | 11 pt | 1.5 |
| 04 Applied Physics Letters | 单栏，段间留白 | 11 pt | 1.5 |
| 05 Journal of Physics | 单栏，题头与摘要独立成页 | 12 pt | 1.5 |
| 06 He-Ne | 单栏，题目页眉 | 11 pt | 1.5 |

选择与迁移见[报告规范](../../references/report.md#六种-latex-模板与选择流程)。执行 `scripts/select_report_template.py --list-templates` 可对比版式。部署后编辑 `lab_report.tex`，`template_selection.json` 保存版式及初始源文件哈希。

六种模板共用 XeLaTeX、`ctexart`、Fandol 和 Latin Modern。保留模板的章节编号设置。03 在 `multicols` 内用 `figure[H]`、`table[H]`，通栏图表放在环境外。`minimal` 仅用于[编译诊断](../minimal_latex/README.md)。

旧版分片和文档类保留供旧稿使用。[模板来源](SOURCES.md) · [旧版 06 设计记录](DESIGN_06.md)
