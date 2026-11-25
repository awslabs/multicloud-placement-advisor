# Writing a Scenario and Its Oracle

This guide shows you how to turn a real situation you know into a **proof**: a test that runs the tool's AI analysis on a workload you describe and checks that it reaches the conclusion a correct analysis should. It assumes you have never done this before.

You build the workload in the app, save it, and write down what the right answer is. The test then runs the analysis five times and tells you whether it agrees.

---

## Words used in this guide

- **Scenario** — one workload, described as a complete set of answers to the 41 assessment questions, saved from the app as a file called `scenario.json`.
- **Oracle** — a short file, `oracle.md`, that says what a correct analysis of that scenario must conclude. It is your statement of the right answer, written before you look at what the tool says.
- **Validated** — an answer the AI has checked and sized while you took the assessment. It shows a green ✓ on the question map.
- **Amber** — an answer you moved on from with **Continue without validation**. It shows an amber **!**. The AI did not size it.
- **The eval** — the analysis eval: the test that runs your scenario through the live AI and compares the result with your oracle.

---

## What a scenario proves

### What Happens

The eval sends your saved answers to the AI analysis, exactly as the app would, and accepts whatever the analysis returns. There is no Review & Adjust step: nobody corrects the AI. It does this five times, because the AI does not give exactly the same answer every time. It then checks the result against your oracle.

### Why does this matter?

Because there is no Review & Adjust, a scenario proves one thing: **what the AI's analysis concludes from a fully validated assessment, with no human corrections.** That is only a fair test if the answers going in are already settled:

- **Every question is answered.** An unanswered question is analysed as No, so the scenario would say something you did not mean.
- **Every Yes answer is validated (green).** An amber answer is not sized by the AI; it gets a fixed value calculated by a formula instead. A scenario with amber answers partly tests that formula, not the AI.
- **Your oracle describes the analysis before any Review & Adjust changes.** If you only reached your expected result by adjusting the AI's work, the eval can never reproduce it, because it does not adjust anything. Any Review & Adjust changes saved in your file are ignored.

If any of these is not true, the scenario is not a proof. The checks in [Step 4](#step-4-check-the-file) stop you adding a scenario that breaks the first two.

---

## Before You Start

### What you need for the whole guide

- A copy of this repository on your computer, with the Python test dependencies installed. If you have not done this, follow **Install the dependencies** in [Running the Tests](running-the-tests.md#install-the-dependencies) first, then come back.
- The app running, either locally or deployed to your AWS account. See [Deployment](../guides/deployment.md).
- A real situation you understand well: a workload you know the right placement answer for, and why.

### What you need only for the live run (Step 7)

The live run calls the AI in **your** AWS account, so it costs money each time you run it.

- An AWS account you are allowed to use, with the **AWS CLI version 2** installed and a named profile that can sign in to it.
- Amazon Bedrock access, in **us-east-1**, to the model the analysis uses and to the three models that judge it:
  - `us.anthropic.claude-sonnet-4-6` (the analysis)
  - `us.anthropic.claude-opus-4-8`, `us.openai.gpt-5.6-terra`, `us.anthropic.claude-sonnet-5-5` (the judges)
- Python, run from the repository root. The run driver is a Python module, so it works the same on Windows, macOS and Linux.
- About 15 minutes for one scenario, and credentials that will stay valid for at least an hour.

---

## Step 1: Decide what your scenario is about

### Decisions You'll Make

Before you open the app, write down three things. You will need them for the oracle, and deciding them first keeps you honest.

1. **The situation in a sentence.** For example: "A claims platform on AWS with a large SQL Server estate and an Enterprise Agreement renewal coming up."
2. **The kind of scenario.** Every scenario is one of these:

   | Kind | What it means |
   |---|---|
   | **A clear pull** | Your answers tie the workload firmly to one provider |
   | **A contested pull** | One provider is ahead, but not by enough to be firm |
   | **A tie** | Two or more providers are tied at the top |
   | **No gravity** | Nothing ties the workload to any provider |

3. **Why.** Which of your answers create that result. For example: "The 400 TB data lake on AWS, and the three-year spend commitment, both pull to AWS."

### Why does this matter?

The oracle must come from what your answers establish, not from what the scenario's name suggests. Writing down the reason first stops you working backwards from whatever the tool says later.

---

## Step 2: Build the scenario in the app

### What Happens

You take the assessment exactly as a user would, answering for your situation.

### What You'll See

The normal assessment journey: Workload Context, driver priorities, then the 41 questions. The [User Guide](../guides/user-guide.md) walks through each stage.

### Decisions You'll Make

- **Answer every question.** Answer **No** where something does not apply.
- **For every Yes, give enough detail for the answer to validate.** If the AI asks follow-up questions, answer them until the answer turns green. Do not use **Continue without validation**.
- **Answer each provider in its own box.** For a question that asks per provider, write what applies to each provider in that provider's box (for example "our 400 TB data lake is in S3" in the AWS box). Gravity comes only from these per-provider answers; the box already names the provider.
- **Check the question map before you save.** Every tile must be a green ✓. If any tile is amber **!** or not answered, go back to it.

You do not need to run the analysis or use Review & Adjust. If you do, it does not change the scenario file in any way the eval uses.

---

## Step 3: Save and place the file

### What Happens

You download the scenario and put it where the eval looks for scenarios.

### What to do

1. Select **Save Scenario** (at the top of the Assessment page, or on the Results page). Your browser downloads a file named like `scenario-<name>-<date>.json`.
2. Choose a short name for your scenario: lower-case words joined by hyphens, for example `claims-sql-ea-renewal`. This becomes its folder name and how the tests refer to it.
3. In the repository, create the folder `tests/scenarios/complete/<your-name>/`.
4. Move the downloaded file into that folder and rename it to exactly `scenario.json`.

Leave the file's contents as they are. Do not edit the answers by hand: the AI's validation of each answer is saved with it, and a hand edit would no longer match.

---

## Step 4: Check the file

### What Happens

Two quick checks run on your computer, with no AI and no cost. Run them from the repository root, with your virtual environment active.

### Check 1: the answers are complete and validated

```bash
python -m pytest tests/ai/shared/test_fixture_integrity.py -k <your-name>
```

### What You'll See

`passed` for your scenario. If it fails, the message names each problem. For example:

| Message | What it means | What to do |
|---|---|---|
| `complete scenario, but its answer is 'skipped'` | A Yes answer was not validated | Go back to that question in the app, validate it, and save again |
| `missing: [...]` | Those questions are not answered | Answer them in the app and save again |
| `marked validated but has no Pass 1 tier` | The file was edited by hand | Save a fresh copy from the app |

### Check 2: the scenario has a frozen score

Every scenario also has a fixed readiness score that a separate test watches, so any later change to the scoring model shows up straight away. You add yours once.

1. Open `tests/e2e/test_scenario_scores.py` and find `EXPECTED_OVERALL`.
2. Add a line for your scenario with a placeholder value:
   ```python
   "claims-sql-ea-renewal": 0.0,
   ```
3. Run:
   ```bash
   python -m pytest tests/e2e/test_scenario_scores.py -k <your-name>
   ```
4. The test fails and tells you the real score, for example `overall readiness 44.9 != frozen 0.0`. Replace `0.0` with that number and run it again. It now passes.

This score is calculated without the AI, so it is the same every time: every Yes is sized from the factor knowledge files' examples, not from your validated tiers. So it is not the score the app shows, and it changes when the scoring model or a factor's examples change. It is not your expected result; that goes in the oracle.

---

## Step 5: Write the oracle

### What Happens

You create `oracle.md` in the same folder, stating what a correct analysis must conclude. Use what you wrote down in [Step 1](#step-1-decide-what-your-scenario-is-about), not the tool's result.

### The file

Copy this template and fill it in:

```markdown
# <A short title for the scenario>

<One or two sentences describing the situation.>

## Key Characteristics

- <A fact about the workload that matters to the result>
- <Another fact>
- <Which answers create gravity, and toward which provider>

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: high
- **Key Insight**: <Why a correct analysis reaches this: which answers drive the result.>
- **Note**: <Anything a reader should know. Notes are not checked.>
```

### What goes in each field

| Field | What you can write | Example |
|---|---|---|
| **Highest Gravity Provider** | A provider id (`aws`, `azure`, `gcp`, or your own), `Tie(<id>+<id>)` for a tie, or `None` when nothing has gravity | `aws`, `Tie(aws+gcp)`, `None` |
| **Gravity Lead** | `Firm` or `Not firm`, only one of them. Leave this field out when the expected result is `None` | `Firm` |
| **Multicloud Readiness** | A readiness band name, exactly as the Results page shows it, such as `Moderate`. The bands and their ranges are set on the Configure Model page | `Moderate` |
| **Migration Complexity** | `low`, `medium` or `high` | `high` |
| **Key Insight** | A sentence or two, in your own words | |
| **Note** | Anything else | |

A field you leave out is not checked.

### When more than one answer is right

Some situations are genuinely on an edge, for example a contested pull where either provider could come out just ahead. Then list every acceptable answer, separated by ` | `:

```markdown
- **Highest Gravity Provider**: aws | Tie(aws+gcp) | gcp
- **Gravity Lead**: Not firm
- **Multicloud Readiness**: Good | Excellent
```

Use ` | ` only, never "or". Add a second answer only when the situation really is on the edge, not to make the test easier to pass. A tie always counts as `Not firm`.

### Rules for a good oracle

- **Grounded in your answers.** Every expected value must follow from what your answers say. If you cannot say which answers cause it, it does not belong in the oracle.
- **Findings, not numbers.** The AI varies a little from run to run, so state the provider, the lead, the band and the complexity, never an exact score.
- **Matches the kind you chose.** A clear pull is `Firm`; a contested pull is `Not firm`; a tie is `Tie(...)`; no gravity is `None`.
- **One consistent story.** The description, Key Characteristics, your answers and the Expected Outcome must all describe the same situation.

---

## Step 6: Check the oracle's format

### What Happens

A quick check, with no AI, that the oracle file can be read.

```bash
python -m pytest tests/ai/analysis/test_oracle_grammar.py
```

### What You'll See

`passed`. If it fails, the message names the field and what is wrong with it, for example a value that is not one of the allowed words, or `or` used instead of ` | `.

---

## Step 7: Run your scenario through the AI

### What Happens

The eval runs the analysis on your scenario five times in your AWS account, then has three judge models check the AI's reasoning, and writes a report. This is the step that costs money.

### What to do

1. Sign in to your AWS account with your profile in the usual way for your organisation.
2. From the repository root, run:
   ```bash
   AWS_PROFILE=<your-profile> REQUIRED_SECONDS=3600 python -m tests.ai.analysis.tools.run_all <your-name>
   ```
   On Windows PowerShell, set the variables first (`$env:AWS_PROFILE="<your-profile>"`, `$env:REQUIRED_SECONDS="3600"`), then run `python -m tests.ai.analysis.tools.run_all <your-name>`.
   - `AWS_PROFILE` is the profile you signed in with. It is required.
   - `REQUIRED_SECONDS=3600` means "do not start unless my credentials last at least an hour". One scenario takes about 15 minutes.

### What You'll See

- `Token OK: … min left` — your credentials are valid for long enough.
- `Run id: <date-time>-subset-n5 …` — the name of this run. Note it.
- The folder for logs and progress (`tail -f` its progress file to watch).
- `done: <your-name> (rc=0)`, then `Consolidated report:` and its path.

If it stops with a credentials error, sign in again and re-run. If you do not have access to one of the models, enable it in the Amazon Bedrock console for us-east-1, or choose your own two or three judge models with `ANALYSIS_JUDGE_MODELS=<model>,<model>`.

---

## Step 8: Read the result

### Where it is

`tests/ai/analysis/reports/<run-id>/consolidated_report.md`. Open it in any Markdown viewer.

### What You'll See

Find your scenario in the table **Decision & mechanical (per scenario)**:

| Column | What it tells you |
|---|---|
| **Live/N** | How many of the five runs completed. It must be `5/5`. A run that did not complete is a failure, not a result. |
| **Outcome stable** | `yes` if all five runs reached the same outcome, `NO` if they did not |
| **Outcome** | The highest-gravity provider, lead, readiness band and complexity, in that order |
| **Oracle match** | Each field in lower case matched your oracle (`prov lead band cplx`). A field in capitals with ✗ did not (`BAND✗`) |
| **Mechanical** | `PASS` when every oracle field matched and the result is internally consistent; `FAIL` otherwise, with the reason listed under **Mechanical failures** |

The oracle is checked against the first of the five runs that completed. When **Outcome stable** says `NO`, look at all five before you trust the result. This command lists each run's outcome:

```bash
python -c "import json,sys; [print(r['run_index'], r['highest_gravity'], r['gravity_lead'], r['readiness_band'], r['migration_complexity']) for r in map(json.loads, open(sys.argv[1])) if r.get('kind')=='analysis_decision']" tests/ai/analysis/reports/<run-id>/transcripts/<your-name>.transcript.jsonl
```

If your oracle lists more than one acceptable answer, every run should land on one of them.

Above the table, **Per-test predominance** shows how the judge models rated the AI's reasoning across all scenarios in the run. The per-stage reports linked at the top show each judgement in detail.

---

## Step 9: If the result disagrees with your oracle

### Decisions You'll Make

A disagreement means one of two things, and you must decide which:

1. **Your answers do not say what you thought.** For example, a provider is never named, so no gravity is created. Fix the answers in the app, save again, and repeat from [Step 3](#step-3-save-and-place-the-file).
2. **Your oracle was wrong.** For example, you expected a firm lead, but your answers give two providers nearly equal pull. Correct the oracle, and write in a `Note` why the correct answer is what it is.

Decide from your answers, using the reason you wrote in [Step 1](#step-1-decide-what-your-scenario-is-about). If you cannot explain the result from your answers, the AI may be wrong, and that is exactly what the scenario exists to catch. Keep your oracle and record the disagreement.

**Never copy the tool's result into the oracle just to make the test pass.** A test that agrees with whatever the tool says proves nothing.

---

## Step 10: Have someone else check it

### What Happens

Before you treat the scenario as a proof, someone who did not write it reads it.

### What to do

Give a colleague your `oracle.md` and the scenario (they can upload `scenario.json` into the app to read the answers). Ask them to confirm, without looking at the run's result first:

- Do the answers really establish the Expected Outcome?
- Is the scenario kind right (a clear pull, a contested pull, a tie, no gravity)?
- Are any extra acceptable answers (` | `) genuinely needed?

If you have access to several AI models, you can also ask two or three of them independently to check the same three questions, and compare their answers. Where your reviewers disagree with you, settle it from the answers, as in [Step 9](#step-9-if-the-result-disagrees-with-your-oracle).

---

## Checklist

- [ ] Every question answered, every Yes validated (all green), saved from the app
- [ ] `tests/scenarios/complete/<your-name>/scenario.json` in place, unedited
- [ ] Fixture check passes
- [ ] Frozen score added to `EXPECTED_OVERALL` and the score test passes
- [ ] `oracle.md` written from your answers, before looking at the result
- [ ] Oracle format check passes
- [ ] Live run: `5/5`, and every run matches the oracle (check all five when the outcome is not stable)
- [ ] Any disagreement settled from the answers, never by copying the result
- [ ] Checked by someone who did not write it

---

## Related documentation

- [User Guide](../guides/user-guide.md) — taking the assessment and validating answers
- [Running the Tests](running-the-tests.md) — installing the test dependencies and running the other tests
- [Findings Summary](../explanation/findings-summary.md) — what the highest-gravity provider, the gravity lead, readiness and migration complexity mean
- [Calculation Methods](../reference/calculation-methods.md) — how each of those is calculated
