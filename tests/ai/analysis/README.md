# Analysis Eval

The live eval of the AI analysis. It runs each reference scenario through the same analysis code the app uses, accepts the result unchanged, then checks it mechanically and with a panel of judge models.

The documentation is in `docs/testing/`:

- [How the Tool Is Tested](../../../docs/testing/how-the-tool-is-tested.md#findings-checks-in-the-analysis-eval) — the oracle checks and how the judges grade the analysis
- [Running the Tests](../../../docs/testing/running-the-tests.md#run-the-analysis-eval) — running the analysis eval
- [AI Eval Settings and Run Folders](../../../docs/testing/ai-eval-settings.md) — every setting, run ids and what a run folder holds
- [Reading the Results](../../../docs/testing/reading-the-results.md#the-analysis-eval-report) — the analysis reports and what each test asks
- [Writing a Scenario and Its Oracle](../../../docs/testing/writing-a-scenario-and-oracle.md) — adding a scenario
