class ExperimentAgent:
    """Analyzes MOT metrics and gives attribution suggestions."""

    def __init__(self, mode: str = "mock", llm_client=None):
        self.mode = mode
        self.llm_client = llm_client

    def analyze(self, metrics: dict) -> str:
        if self.mode == "llm":
            return self._analyze_with_llm(metrics)
        return self._analyze_mock(metrics)

    def _analyze_mock(self, metrics: dict) -> str:
        baseline = metrics["baseline"]
        improved = metrics["improved"]

        deltas = {
            key: round(improved[key] - baseline[key], 3)
            for key in baseline
            if key in improved
        }

        lines = ["Metric deltas:"]
        for key, value in deltas.items():
            direction = "up" if value > 0 else "down"
            if key.lower() in {"ids", "id_switch", "id_switches"}:
                direction = "down" if value < 0 else "up"
            lines.append(f"- {key}: {baseline[key]} -> {improved[key]}, delta {value}, interpreted as {direction}")

        lines.append("\nAttribution hints:")
        if deltas.get("IDF1", 0) > 0 and deltas.get("ID_Switches", 0) < 0:
            lines.append("- Better identity preservation and stronger re-association under occlusion.")
        if deltas.get("MOTA", 0) > 0:
            lines.append("- Overall tracking errors were reduced; inspect FP/FN/IDS for deeper root cause.")
        if deltas.get("HOTA", 0) > 0:
            lines.append("- Joint detection-association quality improved and is likely more stable.")

        return "\n".join(lines)

    def _analyze_with_llm(self, metrics: dict) -> str:
        if not self.llm_client:
            raise RuntimeError("LLM mode selected but llm_client is not configured.")
        return self.llm_client.generate(
            system_prompt=(
                "You are a MOT experiment analyst. Explain metric deltas and likely causes in concise bullets."
            ),
            user_prompt=f"Analyze these metrics and attribute likely improvements:\n{metrics}",
        )
