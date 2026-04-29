class LiteratureAgent:
    """Summarizes MOT papers and extracts reusable ideas."""

    def analyze(self, notes: str) -> str:
        keywords = {
            "MOTR": "端到端多目标跟踪，将检测和关联统一到 Transformer query 建模中。",
            "Deformable DETR": "通过可变形注意力降低 Transformer 检测模型的计算成本。",
            "OC-SORT": "强调运动一致性和观测中心点，对遮挡和短时丢失更鲁棒。",
            "TOPICTrack": "可作为训练和推理框架参考，用于理解 query 更新、轨迹管理和匹配逻辑。",
        }

        hits = []
        for key, value in keywords.items():
            if key.lower() in notes.lower():
                hits.append(f"- {key}: {value}")

        if not hits:
            hits.append("- 当前笔记中未识别到明确方法名，可继续补充论文摘要或方法笔记。")

        return "\n".join(hits)
