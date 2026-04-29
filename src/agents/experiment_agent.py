class ExperimentAgent:
    """Analyzes MOT metrics and gives attribution suggestions."""

    def analyze(self, metrics: dict) -> str:
        baseline = metrics["baseline"]
        improved = metrics["improved"]

        deltas = {
            key: round(improved[key] - baseline[key], 3)
            for key in baseline
            if key in improved
        }

        lines = ["指标变化："]
        for key, value in deltas.items():
            direction = "提升" if value > 0 else "下降"
            if key.lower() in {"ids", "id_switch", "id_switches"}:
                direction = "下降" if value < 0 else "上升"
            lines.append(f"- {key}: {baseline[key]} -> {improved[key]}，变化 {value}，表现为{direction}")

        lines.append("\n归因分析：")
        if deltas.get("IDF1", 0) > 0 and deltas.get("ID_Switches", 0) < 0:
            lines.append("- IDF1 提升且 ID Switch 降低，说明改进点更可能增强了身份保持能力和轨迹连续性。")
        if deltas.get("MOTA", 0) > 0:
            lines.append("- MOTA 提升说明整体检测与跟踪错误有所减少，但仍需要结合 FP、FN 和 IDS 进一步拆解。")
        if deltas.get("HOTA", 0) > 0:
            lines.append("- HOTA 提升说明检测准确性与关联准确性之间的综合表现更稳定。")

        return "\n".join(lines)
