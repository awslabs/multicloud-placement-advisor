# Running the Tests

How to install what the tests need and run each test suite on Windows, macOS or Linux, assuming you have not done it before. What the suites prove is in [How the Tool Is Tested](./how-the-tool-is-tested.md); how to read what they print is in [Reading the Results](./reading-the-results.md).

---

## Words used in this guide

- **Repository root** — the top-level folder of your copy of this repository. Run every command from there.
- **Virtual environment** — a private Python installation for this project (`.venv`), so the test packages do not change your system Python.
- **Suite** — a group of tests run together: the Python suite (`pytest`) and the frontend suite (`vitest`).
- **Live AI eval** — a test that calls the real AI in your AWS account. It is left out of the default run, which shows it as *deselected*, and costs money when you run it.
- **Gate model** — the model under test in a live AI eval: it does the analysis or asks the questions, as the app does.
- **Judge models** — the two or three models that check the gate model's reasoning in a live AI eval.
- **Dependency audit** — a check of the production packages against published vulnerability lists (`npm audit`, `pip-audit`).

---

## In short

1. Install the dependencies once: a virtual environment with `app/backend/requirements-dev.txt`, and `npm ci` in `app/frontend`.
2. Run the Python suite with `python -m pytest`, and the frontend suite with `npx tsc --noEmit -p tsconfig.json && npx vitest run` in `app/frontend`.
3. Run the live AI evals only when you need them; they call Bedrock and cost money. Choose the models and how much to run first: see [Decisions You'll Make](#decisions-youll-make).
4. Before you merge or deploy, run every suite and the dependency audits: see [Before you release](#before-you-release).

---

## Before You Start

You need:

- A copy of this repository on your computer. Run every command from its top-level folder (the repository root).
- **Python 3.13 or newer** and **Node.js 22.12 or newer with npm**.
- For the live AI evals only: an AWS account with Amazon Bedrock access. See [Running the live AI evals](#running-the-live-ai-evals).

### Install the dependencies

Python test dependencies are in `app/backend/requirements-dev.txt`, which also includes the runtime requirements (`-r requirements.txt`, the lock file; see [Managing Dependencies](../guides/managing-dependencies.md)) and `uvicorn` for running locally: `pytest`, `httpx`, `hypothesis`, `pytest-cov`, `pypdf`, and `pyyaml` (the AI eval harness). Install them in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows (PowerShell): .venv\Scripts\Activate.ps1
python -m pip install -r app/backend/requirements-dev.txt
```

Frontend test dependencies come from `app/frontend/package.json`:

```bash
cd app/frontend && npm ci
```

### Set up your shell

The default Python suite needs no AWS credentials and makes no AWS calls, but it does need an AWS region. On a machine with no `~/.aws/config` region, set one, or 5 backend tests fail:

```bash
export AWS_DEFAULT_REGION=us-east-1      # Windows (PowerShell): $env:AWS_DEFAULT_REGION = "us-east-1"
```

Run the tests in a shell that does not have deployment variables exported. The backend suite reads the real environment: an exported `CONFIG_BUCKET` makes the backend read its configuration from S3 when the app loads, and an exported `JOBS_TABLE` or `AUTH_ENABLED=true` changes route behaviour and fails tests. A `.env` file in the directory you run the tests from (the repository root) has the same effect, because the backend settings read it.

| Test type | Runs offline? | Needs AWS? |
|---|---|---|
| Python suite (default `pytest`) | Yes | No credentials; a region must be resolvable |
| Frontend suite (`vitest`, `tsc`) | Yes | No |
| Dependency audits (`npm audit`, `pip-audit`) | Needs network | No |
| Live AI evals (`-m live_eval`) | No | Yes: Bedrock, with `AWS_PROFILE` and `BEDROCK_MODEL_ID`; costs money |
| Manual testing with `scripts/run_local.py` | No | Yes: Bedrock with your credentials, for analysis, validation and chat |
| Manual testing of a deployed stack | No | Yes: the full stack |

Testing with `scripts/run_local.py` exercises the local paths: no login, synchronous analysis, the configuration read from `data/` (Configure Model saves return 503) and no guardrail. Login, the async job flow (deadline, heartbeat, polling), Configure Model saves and the removal of saved changes that no longer apply, the guardrail, CORS from CloudFront and API Gateway limits can be checked only on a deployed stack. See [Running locally vs a deployed stack](../reference/architecture.md#running-locally-vs-a-deployed-stack).

---

## How to run

The commands below use `python`, the interpreter of the activated virtual environment, so they work the same on Windows, macOS and Linux. Run them from the repository root.

### Quick run (all tests, no coverage)

```bash
python -m pytest
```

This runs the Python suite (in under 10 seconds; the live AI evals show as deselected, and the audit PDF render tests show as skipped when the PDF renderer isn't installed) and generates `tests/reports/test-report.md`. Every test that runs passes.

### Frontend suite

```bash
cd app/frontend && npx tsc --noEmit -p tsconfig.json && npx vitest run
```

This type-checks the frontend and runs its tests once. `npm test` runs vitest in watch mode; `npm test -- --run` runs once. `npm run build` (`tsc && vite build`) checks the production build.

### Lint and format

The Python code is linted and formatted with [Ruff](https://docs.astral.sh/ruff/), run through [pre-commit](https://pre-commit.com/). The settings are under `[tool.ruff]` in `pyproject.toml`, and `.pre-commit-config.yaml` pins the Ruff version.

```bash
python -m pip install pre-commit
pre-commit install            # run the checks on every git commit from now on
pre-commit run --all-files    # run them on the whole repository now
```

The hooks fix what they can (lint fixes and formatting) and fail the commit, so review the changes and commit again. The whole repository passes both checks.

### With coverage

```bash
python -m pytest --cov --cov-report=term-missing --cov-report=html
```

This adds a coverage table to the terminal output and to the test report, and writes a browsable HTML report to `coverage/index.html`. Without `--cov-report=html`, no HTML report is written.

### Run a subset

```bash
# Only engine calculation tests
python -m pytest tests/engine/

# Only knowledge file validation
python -m pytest tests/data/test_knowledge.py

# Only property-based tests
python -m pytest -m property

# Only end-to-end scenarios
python -m pytest tests/e2e/

# Only the deploy, cleanup and run-local script tests
python -m pytest tests/lifecycle/

# A single test by name
python -m pytest -k "test_difficulty_penalty_formula"
```

---

## Running the live AI evals

### What Happens

The live evals call the AI in **your** AWS account, so every run costs money. They are run deliberately, not on every change, and the default `python -m pytest` never runs them.

### What you need

- The **AWS CLI version 2**, and a named profile that can sign in to your account. Sign in before you start.
- Amazon Bedrock access, in **us-east-1**, to the gate model and the judge models. By default the gate model is `us.anthropic.claude-sonnet-4-6`. The analysis eval's judges are `us.anthropic.claude-opus-4-8`, `us.openai.gpt-5.6-terra` and `us.anthropic.claude-sonnet-5-5`; the questioning eval's are `us.anthropic.claude-opus-4-8`, `us.openai.gpt-6.1-sol` and `us.anthropic.claude-sonnet-5-5`. [Decisions You'll Make](#decisions-youll-make) explains how to choose your own.
- Python, run from the repository root. The eval drivers are Python modules, so they work the same on Windows, macOS and Linux.

### Decisions You'll Make

Every live eval run spends Bedrock tokens in your account. Three choices set how many: the gate model, the judge models, and how much you run. Make them before you start a run.

#### Choosing the gate model

The **gate model** is the model under test. It does the analysis, or asks the questions, exactly as the app does. Set it with `BEDROCK_MODEL_ID`.

- Test the model your deployment uses, so the report describes the app your users see.
- To try another model, run the eval with that model as the gate, then compare its report with a run of your current model on the same scenarios.

#### Choosing the judge models

The **judge models** check the gate model's reasoning. Each judge grades every decision the gate model makes, on its own, and a property passes when most of the judges agree. Set them with `ANALYSIS_JUDGE_MODELS` or `QUESTIONING_JUDGE_MODELS`, as a comma-separated list.

- **Use two or three different models.** Three judges reach a majority when two of them disagree. With two judges, a disagreement is reported as disputed.
- **A judge is never the gate model.** A model does not grade its own work. The driver stops before the run starts if a judge is the same model as the gate.
- **Mix providers.** Judges from different model families are less likely to share the same blind spots.
- **Pick models that answer in a fixed format.** A judge whose reply cannot be read is asked again, up to three attempts in all, and then abstains, so the panel has one judge fewer for that decision.
- **Pick models that respond quickly.** Most of the calls in a run are judge calls, so one slow judge slows the whole run.

#### What sets the cost

Most of the tokens in a run go to the judges. For every decision the gate model makes, each judge reads the rules, the evidence and the decision, and writes a verdict.

- **Each judge adds its own full set of calls.** A third judge grades everything the other two grade.
- **The judges' price per token matters more than the gate's.** A larger, more capable model costs more per token, and as a judge it reads far more than the gate writes.
- **Models count tokens differently.** The same prompt is a different number of tokens on different models, so a lower price per token does not always mean a cheaper run. Compare models on a short run, not on the price list alone.
- **Scenarios and runs multiply.** The cost and the time grow with the number of scenarios (or questions) times `ANALYSIS_EVAL_N` (or `QUESTIONING_EVAL_N`). Doubling either one roughly doubles both.
- **Run one eval at a time.** Two runs at once share your account's Bedrock quotas, so their calls are throttled and retried and both runs take longer.

#### Choosing how much to run

A run with `ANALYSIS_EVAL_N=1` shows what the AI does once. It cannot show how often the AI gets it right; that needs the default of five runs per scenario.

| What you want to know | What to run |
|---|---|
| Whether a new gate or judge model works with the eval | One of your most complex scenarios, with `ANALYSIS_EVAL_N=1` |
| Whether your change to one scenario passes | That scenario, at the default N |
| Whether another gate model changes any result | Every scenario with `ANALYSIS_EVAL_N=1`, then the default N on any scenario whose result differs |
| How reliable the AI is across every scenario | Every scenario, at the default N |

For example, to try another gate model with your own judges on one scenario, once:

```bash
AWS_PROFILE=<your-profile> REQUIRED_SECONDS=3600 ANALYSIS_EVAL_N=1 \
  BEDROCK_MODEL_ID=<gate-model> ANALYSIS_JUDGE_MODELS=<judge-1>,<judge-2>,<judge-3> \
  python -m tests.ai.analysis.tools.run_all <scenario-name>
```

### Run the analysis eval

```bash
AWS_PROFILE=<your-profile> python -m tests.ai.analysis.tools.run_all                     # every reference scenario
AWS_PROFILE=<your-profile> REQUIRED_SECONDS=3600 python -m tests.ai.analysis.tools.run_all <scenario-name>   # one scenario
```

These examples set the environment variables inline, which works in Bash and zsh. In Windows PowerShell, set them first (for example `$env:AWS_PROFILE="<your-profile>"` and `$env:REQUIRED_SECONDS="3600"`), then run the same `python -m ...` command.

Each scenario runs five times (`ANALYSIS_EVAL_N` changes this). One scenario takes about 15 minutes; every scenario takes a few hours.

### Run the questioning eval

```bash
AWS_PROFILE=<your-profile> QUESTIONING_EVAL_N=5 python -m tests.ai.questioning.tools.run_full41            # every question
AWS_PROFILE=<your-profile> QUESTIONING_EVAL_N=5 python -m tests.ai.questioning.tools.run_full41 DPQ_C001   # one question
```

Without `QUESTIONING_EVAL_N`, each step runs 10 times.

### What You'll See

- `Token OK: … min` — your credentials last long enough. The drivers will not start unless they last at least three hours (`REQUIRED_SECONDS`, in seconds, changes this).
- The analysis eval prints the run id, the folder for its logs and progress, and at the end the path of the consolidated report.
- The questioning eval prints the path of its progress files (`tail -f` them to watch, or open them in any editor). Its run log, which ends with the report path, is `keep-local/eval-logs/<run-id>/sweep.log`. [Reading the Results](./reading-the-results.md#reading-the-ai-eval-reports) explains it.

To add your own scenario, see [Writing a Scenario and Its Oracle](./writing-a-scenario-and-oracle.md). Every setting the drivers read, and what a run folder holds, is in [AI Eval Settings and Run Folders](./ai-eval-settings.md).

---

## What runs on a pull request

The **Tests** workflow runs the commands on this page for you, on GitHub, for every pull request and every push to `main`:

| Job | Where | What it runs |
|---|---|---|
| Python tests | Linux and Windows, Python 3.13 | `python -m pytest`, with `AWS_DEFAULT_REGION` set |
| Frontend tests | Linux and Windows, Node.js 22 | `npm ci`, `npx tsc --noEmit -p tsconfig.json`, `npx vitest run`, then `npm run build`, the build a deploy runs |
| Dependency checks | Linux | The lock check and the two audits from [Before you release](#before-you-release) |

The jobs run apart, so a failure on Windows does not hide the Linux result. The PDF render tests run on Linux, where the job installs Pango, and skip on Windows. The dependency checks also run every Monday. [Supported Platforms and Versions](../reference/supported-platforms.md) lists what is and is not tested.

---

## Before you release

Before you merge a change or deploy it, run every suite and check the production dependencies for known vulnerabilities. These commands work the same on Windows, macOS and Linux (on Windows, use `cd app\frontend` and `cd ..\..`).

1. **The Python suite**, including the template checks in `tests/infrastructure/`, and the lint and format checks:

   ```bash
   python -m pytest tests
   pre-commit run --all-files
   ```

2. **The frontend**, from a clean install: its tests, type check and production build.

   ```bash
   cd app/frontend
   npm ci
   npm test -- --run
   npm run build
   cd ../..
   ```

3. **The dependency checks.** The first confirms the Python lock file is what `requirements.in` resolves to. The audits list any production dependency with a known vulnerability and end with an error when they find one at the level given.

   ```bash
   python3 scripts/lock_requirements.py --check
   cd app/frontend
   npm audit --omit=dev --audit-level=moderate
   cd ../..
   python -m pip install pip-audit
   pip-audit --no-deps --disable-pip -r app/backend/requirements.txt
   ```

   If an audit reports a vulnerability, upgrade the package it names (`python3 scripts/lock_requirements.py --upgrade-package <name>` for a Python package), run the steps again, and record any you accept with the reason in the pull request.

All three need network access for the installs and audits, and none calls AWS.

---

## Related documentation

- [How the Tool Is Tested](./how-the-tool-is-tested.md) — what each suite proves
- [AI Eval Settings and Run Folders](./ai-eval-settings.md) — every live AI eval setting and what a run folder holds
- [Reading the Results](./reading-the-results.md) — reading the output and reports
