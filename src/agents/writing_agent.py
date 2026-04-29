class WritingAgent:
    """Turns analysis results into paper-style or interview-style wording."""

    def generate(self, literature_summary: str, code_summary: str, experiment_summary: str) -> str:
        return f"""基于文献分析、代码流程梳理和实验指标归因，可以将项目贡献表达为：

本项目面向多目标跟踪中的身份保持和轨迹连续性问题，围绕 query 建模、两阶段匹配和运动信息融合进行改进。通过对 MOTR、OC-SORT 等方法的分析，我重点关注端到端 query 表示与传统运动关联策略之间的互补性，并结合开源框架梳理训练和推理流程，定位模型预测、轨迹更新和匹配模块中的关键逻辑。

从实验结果看，改进方案不仅关注最终分数提升，也重点分析了 IDF1、HOTA 和 ID Switch 等指标变化。若 IDF1 提升且 ID Switch 明显下降，可以说明该方法对身份保持和遮挡后重关联具有更直接的帮助。

这一流程能够帮助科研项目从“只做实验”转向“实验—归因—表达”的闭环，提高论文迭代和面试表达的效率。

下面是工作流引用到的中间结论：

【文献分析】
{literature_summary}

【实验归因】
{experiment_summary}
"""
