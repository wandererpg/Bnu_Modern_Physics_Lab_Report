---
name: lab-workflow-generator
description: 按讲义整理近代物理实验目录，制作预习或实验报告，处理图表、检查和编译 LaTeX，或迁移旧稿。适用于 /build_lab 和工作区报告任务。
---

# 实验报告工作流

先确定目标实验和交付物。优先用目标工作区的同名规范，缺失时读下列副本。Git 操作只按目标仓库的授权执行。

- 整理讲义、处理缺项和交付见[运行规范](references/运行规范.md)。
- 只写预习时按[预习要求](references/preview.md)创建 `preview_report/preview_report.tex`，跳过实验报告模板。
- 新建或修改实验报告按[报告规范](references/report.md)。仅在新稿未选定时列出六种模板询问。已有稿件保留内容和样式，换版前备份。

## 运行脚本

以下路径相对本技能目录，`<根目录>` 指实验目录的上一级。

```text
python scripts/run_lab_workflow.py --workspace "<根目录>" --experiment "<实验标题>" --stage <阶段>
```

- `status` 查看材料。扫描件按需运行 `scripts/ocr_lecture.py`。
- `scaffold` 只用于建立实验报告骨架，追加 `--template <已选编号>`。模板参数和混排规则见[模板说明](assets/report_templates/README.md)。
- `plots` 运行已有绘图脚本，`tables` 从 CSV 生成表格。按需执行，核对输入来源和单位。
- 写完或修改正文后依次运行 `check`、`compile`，核对日志和本轮 PDF。引擎、字体或编号异常时查[诊断说明](assets/minimal_latex/README.md)。
