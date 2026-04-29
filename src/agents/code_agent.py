class CodeAgent:
    """Explains a typical MOT training and inference pipeline."""

    def __init__(self, mode: str = "mock", llm_client=None):
        self.mode = mode
        self.llm_client = llm_client

    def explain_framework(self, framework_name: str) -> str:
        if self.mode == "llm":
            return self._explain_with_llm(framework_name)
        return self._explain_mock(framework_name)

    def _explain_mock(self, framework_name: str) -> str:
        return f"""Framework: {framework_name}

Training flow:
1. Load video frames and labels; build current-target and history context.
2. Extract visual features with backbone.
3. Use Transformer/Query modules for target representation.
4. Match predictions with GT.
5. Optimize with classification, box, and association losses.

Inference flow:
1. Predict targets for each frame.
2. Reuse query or track state from history.
3. Associate with confidence, IoU, and motion consistency.
4. Update track lifecycle: born, active, occluded, removed.
5. Output per-frame tracking results."""

    def _explain_with_llm(self, framework_name: str) -> str:
        if not self.llm_client:
            raise RuntimeError("LLM mode selected but llm_client is not configured.")
        return self.llm_client.generate(
            system_prompt="You explain MOT code pipelines in a concise, engineering style.",
            user_prompt=(
                f"Explain the core training and inference flow of {framework_name}. "
                "Focus on query updates, association, and track state management."
            ),
        )
