import argparse
import os

from src.workflow import ResearchWorkflow


def main():
    parser = argparse.ArgumentParser(description="Run MOT AI Research Agent workflow.")
    parser.add_argument(
        "--mode",
        choices=["mock", "llm"],
        default=os.getenv("MOT_AGENT_MODE", "mock"),
        help="Run mode: mock (local logic) or llm (OpenAI API).",
    )
    parser.add_argument(
        "--model",
        default=os.getenv("MOT_AGENT_MODEL", "gpt-4.1-mini"),
        help="Model name used in llm mode.",
    )
    args = parser.parse_args()

    workflow = ResearchWorkflow(
        paper_notes_path="examples/sample_paper_notes.md",
        metrics_path="examples/sample_experiment_metrics.json",
        mode=args.mode,
        model=args.model,
    )
    report = workflow.run()
    print(report)


if __name__ == "__main__":
    main()
