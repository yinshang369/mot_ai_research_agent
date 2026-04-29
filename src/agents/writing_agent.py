class WritingAgent:
    """Turns analysis results into paper-style or interview-style wording."""

    def __init__(self, mode: str = "mock", llm_client=None):
        self.mode = mode
        self.llm_client = llm_client

    def generate(self, literature_summary: str, code_summary: str, experiment_summary: str) -> str:
        if self.mode == "llm":
            return self._generate_with_llm(literature_summary, code_summary, experiment_summary)
        return self._generate_mock(literature_summary, code_summary, experiment_summary)

    def _generate_mock(self, literature_summary: str, code_summary: str, experiment_summary: str) -> str:
        return f"""Project contribution summary:

This project builds a structured MOT research workflow from literature understanding,
code-flow interpretation, experiment attribution, and final writing.

Literature summary:
{literature_summary}

Code-flow summary:
{code_summary}

Experiment attribution:
{experiment_summary}
"""

    def _generate_with_llm(self, literature_summary: str, code_summary: str, experiment_summary: str) -> str:
        if not self.llm_client:
            raise RuntimeError("LLM mode selected but llm_client is not configured.")
        return self.llm_client.generate(
            system_prompt=(
                "You are a technical writer for CV research. Produce clear, concise project narrative for paper/interview."
            ),
            user_prompt=(
                "Combine the following sections into a coherent contribution summary:\n\n"
                f"[Literature]\n{literature_summary}\n\n"
                f"[Code]\n{code_summary}\n\n"
                f"[Experiment]\n{experiment_summary}"
            ),
        )
