from src.workflow import ResearchWorkflow


def main():
    workflow = ResearchWorkflow(
        paper_notes_path="examples/sample_paper_notes.md",
        metrics_path="examples/sample_experiment_metrics.json",
    )
    report = workflow.run()
    print(report)


if __name__ == "__main__":
    main()
