class LiteratureAgent:
    """Summarizes MOT papers and extracts reusable ideas."""

    def __init__(self, mode: str = "mock", llm_client=None):
        self.mode = mode
        self.llm_client = llm_client

    def analyze(self, notes: str) -> str:
        if self.mode == "llm":
            return self._analyze_with_llm(notes)
        return self._analyze_mock(notes)

    def _analyze_mock(self, notes: str) -> str:
        keywords = {
            "MOTR": "End-to-end MOT using transformer queries for joint detection and association.",
            "Deformable DETR": "Efficient attention design that reduces detection cost in transformer pipelines.",
            "OC-SORT": "Motion-consistency focused tracking, robust to short occlusion and missed detections.",
            "TOPICTrack": "Useful reference pipeline for query update, track lifecycle, and association logic.",
        }

        hits = []
        for key, value in keywords.items():
            if key.lower() in notes.lower():
                hits.append(f"- {key}: {value}")

        if not hits:
            hits.append("- No known MOT method keyword was found in notes. Add paper summaries for better analysis.")
        return "\n".join(hits)

    def _analyze_with_llm(self, notes: str) -> str:
        if not self.llm_client:
            raise RuntimeError("LLM mode selected but llm_client is not configured.")
        return self.llm_client.generate(
            system_prompt=(
                "You are a MOT research assistant. Summarize methods, assumptions, and reusable ideas "
                "in concise bullet points."
            ),
            user_prompt=f"Analyze the following paper notes:\n\n{notes}",
        )
