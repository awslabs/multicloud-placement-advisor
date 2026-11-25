# Live AI Evals

This folder holds the live AI evals: tests that call the real AI in your AWS account through Amazon Bedrock. They cost money, vary from run to run, and never run in the default `pytest` run (they carry the `live_eval` marker).

The documentation is in `docs/testing/`:

- [How the Tool Is Tested](../../docs/testing/how-the-tool-is-tested.md#how-the-live-ai-evals-judge-the-ai) — what each eval checks and how the judges grade it
- [Running the Tests](../../docs/testing/running-the-tests.md#running-the-live-ai-evals) — what you need, how to run each eval, and choosing the models and how much to run
- [AI Eval Settings and Run Folders](../../docs/testing/ai-eval-settings.md) — every setting, run ids, what a run folder holds, progress logs and exit codes
- [Reading the Results](../../docs/testing/reading-the-results.md#reading-the-ai-eval-reports) — the bands and the reports
- [Writing a Scenario and Its Oracle](../../docs/testing/writing-a-scenario-and-oracle.md) — adding an analysis scenario
