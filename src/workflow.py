from pathlib import Path
import json

from src.agents.literature_agent import LiteratureAgent
from src.agents.code_agent import CodeAgent
from src.agents.experiment_agent import ExperimentAgent
from src.agents.writing_agent import WritingAgent
from src.llm_client import LLMClient


class ResearchWorkflow:
    """Multi-agent workflow for MOT research analysis."""

    def __init__(
        self,
        paper_notes_path: str,
        metrics_path: str,
        mode: str = "mock",
        model: str = "gpt-4.1-mini",
    ):
        self.paper_notes_path = Path(paper_notes_path)
        self.metrics_path = Path(metrics_path)
        self.mode = mode

        llm_client = LLMClient(model=model) if mode == "llm" else None

        self.literature_agent = LiteratureAgent(mode=mode, llm_client=llm_client)
        self.code_agent = CodeAgent(mode=mode, llm_client=llm_client)
        self.experiment_agent = ExperimentAgent(mode=mode, llm_client=llm_client)
        self.writing_agent = WritingAgent(mode=mode, llm_client=llm_client)

    def run(self) -> str:
        paper_notes = self.paper_notes_path.read_text(encoding="utf-8")
        metrics = json.loads(self.metrics_path.read_text(encoding="utf-8"))

        literature_summary = self.literature_agent.analyze(paper_notes)
        code_summary = self.code_agent.explain_framework("TOPICTrack / MOTR-style pipeline")
        experiment_summary = self.experiment_agent.analyze(metrics)
        writing_summary = self.writing_agent.generate(
            literature_summary=literature_summary,
            code_summary=code_summary,
            experiment_summary=experiment_summary,
        )

        return "\n\n".join(
            [
                f"# MOT AI Research Agent Report ({self.mode} mode)",
                "## 1. Literature Analysis\n" + literature_summary,
                "## 2. Code Flow Understanding\n" + code_summary,
                "## 3. Experiment Attribution\n" + experiment_summary,
                "## 4. Paper / Interview Expression\n" + writing_summary,
            ]
        )
