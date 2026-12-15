# 近代物理实验报告

提供实验讲义和任务即可开始。写实验报告时，再附测量记录、单位、仪器参数及教师要求。缺少关键数据时先出草稿。

> 根据讲义写一份 2—3 页的预习报告，逐题回答思考题。

> 用 03 Nature 风格写实验报告，附数据处理脚本并编译 PDF。

> 沿用旧稿的模板，只更新拟合结果和受影响的图表、摘要与结论。

## 从哪里开始

| 任务 | 入口 |
| --- | --- |
| 整理讲义与交付 | [运行规范](运行规范.md) |
| 写预习报告 | [预习要求](preview.md) |
| 新建或修改实验报告 | [六种模板及选择规则](report.md#六种-latex-模板与选择流程) · [内容要求](report.md#报告整体结构) · [写作风格](report.md#写作风格) |
| 查脚本、安装或排错 | [工具说明](skills/README.md) |
| 维护规范和通用包 | [项目规则](agents.md) |

每个实验单独存放。讲义为 `<实验标题>/<实验标题>.pdf`。预习稿在 `preview_report/`，实验报告在 `lab_report/`。原始记录和完整数据保存在本地，处理脚本、图、表分别放在 `lab_report/` 下的 `scripts/`、`figures/`、`tables/`。

## 命令示例

在工作区根目录运行，需要 Python、XeLaTeX 和用于 PDF 检查的 PyMuPDF。新实验报告没有指定模板时先列出六种供选择。以下以已选 03 为例。

```powershell
$run = "skills/Lab_Workflow_Generator/scripts/run_lab_workflow.py"
python $run --list-templates
python $run --workspace . --experiment "实验标题" --stage scaffold --template 03
```

按讲义和真实记录填写正文。预习或已有报告跳过上面的模板步骤，直接对实验目录下已有的源文件运行检查和编译。

```powershell
$run = "skills/Lab_Workflow_Generator/scripts/run_lab_workflow.py"
python $run --workspace . --experiment "实验标题" --stage check
python $run --workspace . --experiment "实验标题" --stage compile
```

脚本不会撰写正文。交付前核对本轮 PDF。源码仓库可导出 `agent_report_bundle/`，使用独立包时从包内 `START_HERE.md` 开始。
