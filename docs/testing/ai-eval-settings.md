# AI Eval Settings and Run Folders

Every setting the live AI evals read, how a run is named, and what a run folder holds. How to run the evals is in [Running the Tests](./running-the-tests.md#running-the-live-ai-evals); how to read their reports is in [Reading the Results](./reading-the-results.md#reading-the-ai-eval-reports).

---

## Words used in this guide

- **Driver** — the command that runs a whole eval: `python -m tests.ai.analysis.tools.run_all` for the analysis eval, `python -m tests.ai.questioning.tools.run_full41` for the questioning eval. It runs one `pytest` process per scenario or question.
- **Direct pytest run** — running an eval with `pytest -m live_eval ...` yourself, without a driver.
- **Gate model** — the model under test: it does the analysis or asks the questions, as the app does.
- **Judge models** — the two or three models that check the gate model's reasoning.
- **Run id** — the name of a run's folder, such as `20261125-084215-full-n5-github-proofs`.
- **Scenario** — one analysis scenario (`tests/scenarios/complete/<name>/`) or one question's staircase (`tests/ai/questioning/scenarios/<question>/`).

---

## In short

1. Use a driver for any run whose results you keep. It freezes your credentials once, runs several scenarios at a time, and records what the run was in `run_meta.json`.
2. Use a direct pytest run only to debug one scenario.
3. Set the eval's behaviour with environment variables. The drivers set a default for each one you leave unset.
4. Find each run in `tests/ai/<eval>/reports/<run-id>/`, and follow it live in that folder's `progress/` files.

---

## Driver or direct pytest run

### What Happens

A driver run:

1. checks that `AWS_PROFILE` is set, and stops if it is not;
2. resolves that profile's credentials once and gives every scenario the same credentials, so no scenario signs in again during the run;
3. stops before it starts when the credentials expire sooner than `REQUIRED_SECONDS`;
4. runs the scenarios in parallel, `ANALYSIS_EVAL_CONCURRENCY` or `QUESTIONING_EVAL_CONCURRENCY` at a time, all writing into one run folder;
5. writes `run_meta.json` with the scope, tag, scenarios, git commit, N, concurrency, gate model and judge models (the analysis driver writes `(default)` when `ANALYSIS_JUDGE_MODELS` is unset);
6. writes the consolidated report at the end.

A direct pytest run uses your usual AWS credentials, runs its scenarios one after another, writes no `run_meta.json`, and writes its consolidated report when the pytest session ends. Each `pytest` command makes its own run folder.

### Run a single scenario directly

```bash
BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-6 python -m pytest -m live_eval tests/ai/analysis -k <scenario-name>
BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-6 python -m pytest -m live_eval tests/ai/questioning -k <question-id>
```

A direct pytest run has no default gate model: without `BEDROCK_MODEL_ID`, every run of the scenario fails.

---

## Settings

Set each one as an environment variable before the command. "Not used" means the setting has no effect on that kind of run. The drivers also set `ANALYSIS_EVAL_RUN_ID`, `QUESTIONING_EVAL_RUN_ID` and `EVAL_STOP_FILE` for their scenarios; leave these unset when you start a driver.

### Settings for both evals

| Setting | Driver default | Direct pytest default | What it does |
|---|---|---|---|
| `AWS_PROFILE` | none: the driver stops without it | your usual AWS credentials | The AWS profile whose credentials the run uses |
| `AWS_REGION` | `us-east-1` | `AWS_REGION`, else `AWS_DEFAULT_REGION`, else your profile's region | The region the Bedrock calls go to |
| `REQUIRED_SECONDS` | `10800` (three hours) | not used | How long the credentials must still be valid for the driver to start |
| `BEDROCK_MODEL_ID` | `us.anthropic.claude-sonnet-4-6` | none: every run fails without it | The gate model |

### Analysis eval settings

| Setting | Driver default | Direct pytest default | What it does |
|---|---|---|---|
| `ANALYSIS_EVAL_N` | `5` | `5` | Runs per scenario |
| `ANALYSIS_EVAL_CONCURRENCY` | `5` | not used | Scenarios run at the same time |
| `ANALYSIS_EVAL_TAG` | none | not used | Words added to the end of the run id, saying what the run is for |
| `ANALYSIS_JUDGE_MODELS` | `us.anthropic.claude-opus-4-8,us.openai.gpt-5.6-terra,us.anthropic.claude-sonnet-5-5` | the same | The judge models, as a comma-separated list |
| `ANALYSIS_JUDGE_ATTEMPTS` | `3` | `3` | Tries each judge gets to return a verdict that can be read, before it abstains |
| `ANALYSIS_JUDGE_PARALLEL` | `6` | `6` | Decisions judged at the same time within a scenario |
| `ANALYSIS_EVAL_MAX_RETRIES` | `4` | `4` | Times a failed analysis run is run again (see [Retries](#retries)) |
| `ANALYSIS_EVAL_INITIAL_BACKOFF_S` | `60` | `60` | Seconds to wait before the first retry after a throttling or connection failure |
| `ANALYSIS_EVAL_RUN_ID` | set by the driver | a new `adhoc` run id | The run folder every scenario writes into |

### Questioning eval settings

| Setting | Driver default | Direct pytest default | What it does |
|---|---|---|---|
| `QUESTIONING_EVAL_N` | `10` | `10` | Runs per staircase rung |
| `QUESTIONING_EVAL_CONCURRENCY` | `5` | not used | Questions run at the same time |
| `QUESTIONING_EVAL_TAG` | none | not used | Words added to the end of the run id, saying what the run is for |
| `QUESTIONING_JUDGE_MODELS` | `us.anthropic.claude-opus-4-8,us.openai.gpt-6.1-sol,us.anthropic.claude-sonnet-5-5` | `us.anthropic.claude-opus-4-8,us.openai.gpt-5.6-terra,us.anthropic.claude-sonnet-5-5` | The judge models, as a comma-separated list |
| `QUESTIONING_EVAL_MAX_RETRIES` | `4` | `4` | Times a failed gate call is made again (see [Retries](#retries)) |
| `QUESTIONING_EVAL_INITIAL_BACKOFF_S` | `60` | `60` | Seconds to wait before the first retry after a throttling or connection failure |
| `QUESTIONING_EVAL_RUN_ID` | set by the driver | a new `adhoc` run id | The run folder every question writes into |
| `QUESTIONING_EVAL_TITLE` | not used: the driver titles the report `Questioning Gate Eval — <run-id>` | `Questioning Gate Eval — <run-id>` | The title of the consolidated report |

### Rules for the judge models

Each scenario fails before it makes any call when the judge list breaks one of these rules:

- it lists two or three models;
- every model in it is different;
- none of them is the gate model.

[Decisions You'll Make](./running-the-tests.md#decisions-youll-make) explains how to choose the gate and judge models.

### Retries

A call that fails for a reason a retry can fix is tried again, up to the retry setting (four retries, so five tries in all):

- **Throttling or a connection failure:** it waits, then tries again. The first wait is the backoff setting; each wait doubles the one before, plus up to 10%: 1, 2, 4 and 8 minutes by default.
- **An AI answer that fails a check:** it tries again at once, because waiting does not change what the model writes.
- **Credentials, access or a model the account cannot use:** it does not try again (see below).

What happens when the retries run out, or on a credentials or access failure:

| Cause | Analysis eval | Questioning eval |
|---|---|---|
| Throttling or connection failures, or credentials or access | The sweep stops | The sweep stops |
| AI answers that keep failing a check | That run counts as failed and the scenario starts no further runs; the runs that finished are still judged | That question fails; the sweep moves on |

When the sweep stops, the reason starts **RUN FAILED — could not complete**. In a driver run, the scenario writes it to `STOP` in the run folder and the driver starts no more scenarios; scenarios already running finish. In a direct pytest run, the scenario fails.

---

## Run ids

### The form

Every run folder is named `<YYYYMMDD-HHMMSS>-<scope>-n<N>[-<tag>]`:

| Part | What it tells you | Where it comes from |
|---|---|---|
| Timestamp | When the run started, in local time, so folders sort in run order | The clock |
| Scope | Which kind of run it was (see below) | The command you ran |
| `n<N>` | Runs per scenario, or per rung | `ANALYSIS_EVAL_N` or `QUESTIONING_EVAL_N` |
| Tag | What the run was for, such as `smoke` | `ANALYSIS_EVAL_TAG` or `QUESTIONING_EVAL_TAG` |

A tag is lower-case words and digits joined by hyphens, at most 30 characters. A driver stops before it starts when the tag breaks this rule. A run id set in `ANALYSIS_EVAL_RUN_ID` or `QUESTIONING_EVAL_RUN_ID` must follow the same form, or the run stops.

### The scopes

| Scope | When you get it | What it is for |
|---|---|---|
| `full` | A driver with no scenario names | Every scenario: the run you compare one version with another |
| `subset` | A driver with scenario names, for example `run_all vendor-lockin-escape` | A smoke test after a change, or a closer look at the scenarios a change affects |
| `adhoc` | A direct pytest run | Debugging one scenario |

To check what a run was, read its folder name, then `run_meta.json` for a driver run. The header of the consolidated report lists the gate model, the judge models, N and the commit.

---

## What a run folder holds

Only the consolidated reports are tracked in git. Everything else in a run folder is ignored.

### Analysis eval

`tests/ai/analysis/reports/<run-id>/` holds:

| File or folder | What it holds |
|---|---|
| `consolidated_report.md` | The overview report |
| `requirements_consolidated_report.md`, `gravity_consolidated_report.md`, `factors_consolidated_report.md`, `factor_links_consolidated_report.md` | One report per stage |
| `results/` | Each scenario's results, as JSON |
| `transcripts/` | Each scenario's judged decisions, judge verdicts and run outcomes, one JSON line each |
| `progress/` | One live progress file per scenario |
| `logs/` | Each scenario's full pytest output (driver runs only) |
| `run_meta.json` | What the run was (driver runs only) |
| `STOP` | Why the driver stopped early, when it did |

### Questioning eval

`tests/ai/questioning/reports/<run-id>/` holds:

| File or folder | What it holds |
|---|---|
| `consolidated_report.md` | The consolidated report |
| `<question>.md` | One report per question, such as `DPQ_C004.md` |
| `transcripts/` | Each question's gate answers and judge verdicts, one JSON line each |
| `progress/` | One live progress file per question |
| `run_meta.json` | What the run was (driver runs only) |
| `STOP` | Why the driver stopped early, when it did |

The questioning driver writes each question's pytest output, and its run log `sweep.log`, to `keep-local/eval-logs/<run-id>/`. The run log ends with the path of the consolidated report, followed by the reason when the sweep stopped early.

---

## Watching a run

### What Happens

Each scenario writes timestamped lines to its own file in `progress/` as it runs. The driver prints the folder when it starts. Follow every scenario at once with:

```bash
tail -f tests/ai/analysis/reports/<run-id>/progress/*.progress.log
tail -f tests/ai/questioning/reports/<run-id>/progress/*.progress.log
```

Follow the files rather than the terminal: pytest holds back a scenario's output until it finishes.

### What You'll See

An analysis scenario:

```
10:00:19 vendor-lockin-escape | START
10:00:19 vendor-lockin-escape | config n=5 gate=us.anthropic.claude-sonnet-4-6
10:00:19 vendor-lockin-escape | gate_calls runs=5
10:11:32 vendor-lockin-escape | gate_done live=5 failed=0
10:11:32 vendor-lockin-escape | judging run=1/5 decision=aws/firm/Poor
10:34:54 vendor-lockin-escape | DONE aws/firm/Poor/high live=5/5 mech=PASS
```

A question:

```
19:11:49 DPQ_C004 | START
19:11:49 DPQ_C004 | config rungs=6 n=5 gate=us.anthropic.claude-sonnet-4-6
19:11:49 DPQ_C004 | rung at=1/6 phase=gate_calls
19:12:53 DPQ_C004 | rung at=1/6 phase=gate_done sufficient_rate=0% errors=0 eval_retries=transport=0 content=0
19:13:51 DPQ_C004 | rung at=1/6 phase=pass1_judged
```

---

## Exit codes

Both drivers end with one of these codes:

| Code | What it means |
|---|---|
| `0` | The run finished. A scenario can still have failed, so read the report |
| `1` | The run could not start (for example, no credentials or too little time left on them), or a scenario stopped it; the report covers the scenarios that finished |
| `2` | An unknown scenario or question name, or a tag that breaks the rule |

---

## Related documentation

- [Running the Tests](./running-the-tests.md) — running each suite, and choosing the models and how much to run
- [Reading the Results](./reading-the-results.md) — reading the AI eval reports
- [How the Tool Is Tested](./how-the-tool-is-tested.md) — what each eval checks and how the judges grade it
