# Reading the Results

What each test run prints and writes, and how to read it. How to run the tests is in [Running the Tests](./running-the-tests.md).

---

## Words used in this guide

- **Suite** — a group of tests run together, such as the Python suite or the frontend suite.
- **Test report** — `tests/reports/test-report.md`, the summary the Python suite writes after each run.
- **Live AI eval** — a test that calls the real AI in your AWS account and judges what it does. It is run deliberately, not on every change.
- **Run id** — the name of one eval run's folder, so its reports and logs stay together.
- **N** — how many times each eval test is run, because the AI does not answer the same way every time.
- **Band** — **PASS**, **CHECK** or **FAIL**: a result worked out from the share of runs that failed.
- **Rung** — one answer on a questioning staircase (see [Staircases](./how-the-tool-is-tested.md#staircases-how-the-questioning-eval-checks-sufficiency)).

---

## In short

- **Terminal output:** the last line says how many tests passed, failed, were skipped and were left out.
- **Test report:** `tests/reports/test-report.md` ends with **READY TO MERGE** or **NOT READY TO MERGE**.
- **Coverage report:** shows which lines of code the tests ran.
- **AI eval reports:** each run's `consolidated_report.md` gives a PASS, CHECK or FAIL band for every result, and the judges' reasons for anything that is not PASS.

---

## Terminal output

A run ends with the report path and the totals:

```
================================= test report ==================================
Report: /path/to/repo/tests/reports/test-report.md
<N> passed, <S> skipped, <D> deselected in <t>s
```

A failing test shows the assertion error with expected vs actual:

```
FAILED tests/engine/test_static_pipeline.py::TestStaticPipeline::test_full_pipeline
  assert <actual> == pytest.approx(<expected>, abs=0.01)
```

This tells you the scoring pipeline produced a different number than the hand-calculated expectation. Check whether a formula changed in the engine code.

---

## Test report (tests/reports/test-report.md)

Every run generates a markdown report with six sections:

| Section | What it contains |
|---|---|
| **1. Scope** | Which test files ran and how many tests each |
| **2. Execution Summary** | Total, passed, failed, errors, duration, pass rate |
| **3. Coverage** | Per-module line and branch coverage (only with `--cov`) |
| **4. Failures** | For each failure: test name, expected vs actual, full assertion error |
| **5. Passed Tests** | Every passing test name, grouped by module |
| **6. Conclusion** | `+ READY TO MERGE — N tests passed, 0 failures.` or `X NOT READY TO MERGE — N failure(s), M error(s).` |

The report also includes the git branch, commit hash, Python version, platform, and timestamp.

---

## Coverage report

With `--cov`, you get a terminal table, one row per module:

```
Name                                                Stmts   Miss Branch BrPart  Cover
-------------------------------------------------------------------------------------
src/engine/calculator.py                              ...    ...    ...    ...    ..%
```

**How to read it:**

- **Stmts** — total executable statements in the file
- **Miss** — statements not executed by any test
- **Branch** — total branch points (if/else)
- **BrPart** — branch points only partially covered (e.g. `if` taken but `else` never)
- **Cover** — percentage of statements + branches that were executed
- **Missing** — specific line numbers not covered (shown with `--cov-report=term-missing`)

Modules with S3/DynamoDB persistence paths (`knowledge_loader.py`, `job_service.py`, `job_payload_store.py`) and long Bedrock interaction paths (`chat_service.py`, `validation_service.py`) are covered only through boundary mocks, so their coverage is lower than the engine's.

---

## Property test failures

If a Hypothesis test fails:

```
FAILED tests/property/test_invariants.py::test_normalisation_always_bounded_0_100
  Falsifying example: adj=<value>, driver_idx=<value>
  AssertionError: normalised <result> out of bounds for adj=<value>
```

This means the invariant was violated for a specific input that Hypothesis discovered. The "falsifying example" is the exact input that broke the property. This is typically a boundary condition bug in the formula.

---

## Reading the AI eval reports

Each live eval run writes a folder named after its run id, with a `consolidated_report.md` you can open in any Markdown viewer:

- Analysis eval: `tests/ai/analysis/reports/<run-id>/consolidated_report.md`
- Questioning eval: `tests/ai/questioning/reports/<run-id>/consolidated_report.md`

The header of each report lists the model tested, the judge models, the number of runs (N) and the commit the run used.

### Bands

Every graded result is a band worked out from the share of runs that failed:

| Band | Failed runs | What it means |
|---|---|---|
| **PASS** | 20% or fewer | Behaving as expected |
| **CHECK** | more than 20%, less than 70% | A person should look at it |
| **FAIL** | 70% or more | A consistent problem |

### The analysis eval report

**Per-test predominance** lists each thing the judge panel grades, by stage (requirement difficulty, provider gravity, factor tiers and links), with its band and pass rate across every scenario in the run. The tests are:

| Stage | One verdict per | Test | The judges ask |
|---|---|---|---|
| **Difficulty (requirements)** | answer linked to a requirement | **Link valid** | Does this answer meet the requirement's activation criteria? |
| | | **Score justified** | Does the score's place in its tier's band fit the answer's facts and the Severity Test? |
| | | **Reasoning faithful** | Do the link's reasoning and condition state only facts in this answer or its validation evidence? |
| **Gravity (provider scores)** | gravity answer and provider | **Gravity score justified** | Does the score's place in its tier's band fit this provider's facts? |
| | | **Own-provider facts only** | Does this provider's own answer support the tier and score? Another provider's facts may only place the score within the tier, against a provider in the same tier |
| | | **Reasoning faithful** | Is every fact in the reasoning in this provider's answer (or, for a same-tier comparison, in the compared provider's), with nothing invented or misquoted? |
| **Factor links (readiness)** | Yes answer and candidate factor | **Link decision justified** | Was the decision to link the answer to this factor, or not, right, and is the AI's reason true to the answer? |
| **Factors (readiness)** | Yes answer and linked factor | **Factor tier justified** | Does the tier fit the factor's Magnitude Test? |
| | | **Factor value justified** | Does the value's place in its tier's band fit the answer's facts? |
| | | **Reasoning faithful** | Does the reasoning state only facts in this answer, or what follows plainly from them, credited to the right provider, without arguing whether that is good or bad? |

Each row of a stage report names the scenario and what was judged: `<scenario>/REQ010<-DPQ_G005` (a requirement and the answer linked to it), `<scenario>/DPQ_G001@aws` (a gravity answer and a provider), `<scenario>/WCQ003~>F001` (an answer and a candidate factor) and `<scenario>/WCQ003->F001` (an answer and a linked factor).

**Decision & mechanical (per scenario)** has one row per scenario:

| Column | What it tells you |
|---|---|
| **Live/N** | How many runs completed. It must equal N; a run that did not complete counts as a failure |
| **Outcome stable** | `yes` if every run reached the same outcome, `NO` if not |
| **Outcome** | The highest-gravity provider, lead, readiness band and migration complexity of the representative run |
| **Oracle match** | Each field in lower case matched the oracle (`prov lead band cplx`); a field in capitals with ✗ did not (`BAND✗`) |
| **Mechanical** | `PASS` when every oracle field matched and the findings agree with each other; `FAIL` otherwise, with the reason under **Mechanical failures** |

The links at the top open one report per stage, with every judged decision and the judges' reasons.

The overview also has these sections. A section that has nothing to report says so, or is left out.

| Section | What it shows | What to do when it is not clean |
|---|---|---|
| **⛔ the sweep stopped** (a banner under the header) | A scenario hit a problem that stops the run, so the scenarios not yet started are missing from the report | Read `tests/ai/analysis/reports/<run-id>/STOP` for the reason, fix it, and run the eval again |
| **⚠ Non-live runs** | Runs where the analysis failed or did not finish, with the error. Each counts as a failed run | Open that scenario's log in `tests/ai/analysis/reports/<run-id>/logs/` and fix the cause before trusting the scenario's results |
| **Guardrails** | Mechanical rules checked on every live run, such as the review result fitting the 5 MB poll limit, with the number of runs that broke each, and examples | Any count other than `ok` is a defect in the analysis, not in the AI's judgement: read the example and fix the code |
| **Retries and content attempts** | How often a whole analysis had to be run again, and on which attempt each AI call passed its checks | Many retries or late passes point to a prompt or a check that is too fragile; not a failure on its own |

Each stage's own report adds:

| Section | What it shows |
|---|---|
| **Per-scenario grid** | The band and pass rate of every judged decision, scenario by scenario |
| **Guardrails** for the stage | The mechanical rules that belong to that stage, as in the overview |
| **Verify drops** | AI outputs whose evidence still failed the code checks after every attempt. Each one failed its analysis |
| **Drift from the oracle** (gravity and factor stages) | Where the runs' outcome differs from the scenario's oracle (the highest-gravity provider and its lead for gravity, the readiness band for factors), against the judges' verdict. A difference the judges PASS is a test quality issue (the oracle may be wrong), not an AI failure |
| **Diagnostic dossiers** | One per non-PASS result (see [Reading a dossier](#reading-a-dossier)) |

### The questioning eval report

**Per-task predominance** gives one band per graded task across all questions. **Per-question grid** gives a band for each step (`<question>-r<n>`, from the vaguest answer `r0` upwards) and each task. The tasks are:

| Task | The judges ask |
|---|---|
| **sufficiency** | Was the answer rightly judged detailed enough, or not? |
| **tier_correct** | If it was, is the tier (Small, Medium, Large) the one the answer meets? |
| **tier_support** | Does the AI's evidence justify that tier? |
| **product_provider** | Did the AI identify the provider or product correctly, or correctly hold back when the answer does not name one? |
| **scope** | Does the follow-up question stay on what is missing? |
| **resolves_tier** | Would answering it settle the tier? |
| **volume** | Does it ask as few questions as needed? |
| **no_steering** | Does it ask for the fact without leading you to an answer? |
| **knowledge_use** | Is the follow-up tagged with the right knowledge source (organisational, external, general or mixed)? |

The questioning report also has:

| Section | What it shows |
|---|---|
| **Per-property roll-up** | For each task, how many steps were PASS, CHECK and FAIL |
| **Non-PASS cells** | Every step and task that is CHECK or FAIL, FAIL first, with its passing and judged runs |
| **Drift from the authored outcome** | Where the AI's decision differs from the staircase, set against the judges' verdict, for Pass 1 (sufficiency and tier) and Pass 2 (the follow-up's knowledge source) |
| **Diagnostic dossiers** | One per non-PASS result (see [Reading a dossier](#reading-a-dossier)) |

Each drift row has a class:

- **WORKING** — the AI matches the staircase and the judges pass it.
- **GATE FAILURE** — it does not match and the judges fail it: the AI is wrong.
- **TEST QUALITY: EXPECTATION** — it does not match but the judges pass it: the staircase's expected outcome may be wrong.
- **TEST QUALITY: CRITERIA** — it matches but the judges fail it: the reasoning or the criteria need a look.
- **MIXED** — the judges' band is CHECK, so a person decides.

Each question's own report (`<question>.md` in the same folder) shows where the AI decided the answer was detailed enough (the **flip rung**) against where the test expects it, and each rung's sufficiency rate, stability and tier agreement. The judges' full reasons for every non-PASS result are under **Diagnostic dossiers** in the consolidated report.

### Reading a dossier

A dossier explains one result that is not PASS, so you can decide whether the AI, the test or the judges are wrong. Its heading names the stage or question, the task, the band and how many runs passed. Below it:

1. **What was judged.** In the analysis eval: the scenario's answer and what the AI decided for it, from one failing run. In the questioning eval: the question, its severity table, the answer, the expected tier and knowledge source, the gap Pass 1 found, the follow-up the AI asked, and the knowledge it had.
2. **The verdicts,** run by run: each judge's verdict and full reasoning, never shortened.

Read the judges' reasoning against what was judged. If they are right, the AI or the prompt needs fixing. If the expected outcome is wrong, fix the scenario or the staircase. If the judges disagree with each other, the result stays CHECK for a person to decide.

---

## Related documentation

- [Running the Tests](./running-the-tests.md) — running each suite
- [How the Tool Is Tested](./how-the-tool-is-tested.md) — what each suite and check proves
- [Writing a Scenario and Its Oracle](./writing-a-scenario-and-oracle.md) — reading your own scenario's result
