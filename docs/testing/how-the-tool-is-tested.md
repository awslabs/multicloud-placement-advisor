# How the Tool Is Tested

How the Multicloud Placement Advisor is tested: what each test suite proves, how the tests are built, how the live AI evals judge the AI, and what is not tested. To run the tests, see [Running the Tests](./running-the-tests.md). To read their output, see [Reading the Results](./reading-the-results.md).

---

## Words used in this guide

- **Test suite** — a set of automatic checks that run together. There are three: the Python suite, the frontend suite and the live AI evals.
- **Deterministic** — gives the same result every time. The Python and frontend suites are deterministic: they never call the AI.
- **Live AI eval** — a test that calls the real AI in your AWS account and grades what it does. The AI varies from run to run, so each test runs several times.
- **Scenario** and **oracle** — a complete, validated assessment and the statement of what a correct analysis must conclude from it. See [Writing a Scenario and Its Oracle](./writing-a-scenario-and-oracle.md).

---

## What is tested

Three suites test the application:

- **Python suite** (`pytest`, `tests/`): the scoring engine, provider analysis, the AI stages with Bedrock mocked, the backend services and API contracts, configuration integrity, knowledge files, the reference scenarios, the deploy, cleanup and run-local scripts, and the AI eval harness's own code.
- **Frontend suite** (`vitest`, `app/frontend/src/**/*.test.ts(x)`): the Review & Adjust edit model, browser-side Review scores, the API client, adapters, session and unsaved-changes handling, readiness bands, requirement links, provider rankings, the Workload Context provider lists, the Findings Summary tiles, the Migration Complexity Bands tile, the list of saved changes Configure Model removes on opening, Reset to Default Configuration and its warning, Configure Model's Save changes and Cancel with the unsaved-changes warning, the Assessment page (leaving an answer that is not validated, the answer locked while it is checked, a failed answer check, Get Findings enabled only when every question is answered with its count line (not answered, then not validated), continuing from the last question to the first, and upload mode counting only the flagged questions until each is resolved), Review & Adjust's Accept and Continue and the recompute it sends, Upload Review's checks, choice and failure screens, the Ask About This Report chat, report round trip (including the Findings Summary), the Generate PDF Report button, labels, and selected components and pages.
- **Live AI evals** (`tests/ai/`, `live_eval` marker, excluded by default): the questioning and analysis AI against real Bedrock. See [AI Eval Settings and Run Folders](./ai-eval-settings.md).

The Python suite's areas:

| Test area | What it verifies | Test files |
|---|---|---|
| **Engine calculations** | Factor scoring from question answers, synergy bonuses, driver score normalisation, difficulty penalty, overall weighted alignment | `tests/engine/test_calculator.py` |
| **Static formula verification** | The core calculations tested with made-up inputs against hand-calculated results, independent of the configuration | `tests/engine/test_static_pipeline.py` |
| **Provider analysis** | Gravity extraction, provider fit ranking, the highest-gravity provider (a clear leader, the current provider on top, a tie reported as a tie, no gravity), migration complexity formula and bands, the leaving-cost working, and the leaving cost for a current provider that is not a target (custom or built-in name) | `tests/engine/test_provider_analyzer.py`, `tests/engine/test_current_provider_gravity.py` |
| **Lead robustness** | Rank acceptability: the same input gives the same result; a lead that cannot flip within the tier bands is firm and a close one is not; an exact tie names both leaders; user and ROC scores stay fixed; leave-one-out finds the answer the lead depends on; gravity spread against an equal share; the firm-lead threshold read from the configuration; tie readings (move together, within the margin, lean) | `tests/engine/test_lead_robustness.py` |
| **AI validation** | Requirement response parsing, informing_questions regex cleaning, knowledge summary building, prompt construction | `tests/engine/test_requirement_validation.py` |
| **Converse transport** | The shared Bedrock Converse transport: capability probe, tool and text modes, schema validation and repair | `tests/engine/test_converse_transport.py` |
| **Knowledge files** | Every question knowledge file under `data/knowledge/questions/`: required sections, the five-column Severity Test with three filled rows, the labels every finding carries, finding ID form and uniqueness, and no probing words in a synopsis. Every factor file: the four sections in order, the definition matching `data/factors.json`, every capital AND inside a criterion, and organisational examples used like Example Responses. In both, the editing template is removed before any model sees a file | `tests/data/test_knowledge.py`, `tests/backend/test_factor_knowledge_schema.py`, `tests/backend/test_factor_secondary.py`, `tests/backend/test_factor_org_knowledge.py`, `tests/backend/test_knowledge_org_template.py` |
| **Configuration integrity** | Cross-reference integrity across all JSON config files: factor/driver/synergy references resolve, requirements have activation criteria | `tests/data/test_config.py` |
| **End-to-end scenarios** | Full calculation pipeline with relationship and invariant assertions: all-No scenario (best case: no gravity, so no highest-gravity provider) and complex mixed scenario with frozen AI assessments (AWS has the most gravity and a firm lead) | `tests/e2e/test_scenarios.py` |
| **Mathematical invariants** | Property-based tests that verify formulas hold for any valid input: scores bounded 0-100, gravity non-negative, difficulty always reduces scores, priority weights consistent | `tests/property/test_invariants.py` |
| **Analysis service** | Review-stage pipeline: input preparation, the AI stages, review response assembly, AI failure fails the analysis with its cause | `tests/backend/test_analysis_service.py` |
| **AI analysis stages** | Factor tiering and provider scoring stages; factor criteria with primary and secondary facts and labelled quotes; requirement linking and critique; stage prompt shapes; verbatim-quote evidence check; in-band score placement | `tests/backend/test_analysis_stages.py`, `tests/backend/test_factor_secondary.py`, `tests/backend/test_factor_prompts.py`, `tests/engine/test_requirement_critique.py`, `tests/engine/test_stage_prompts.py`, `tests/engine/test_evidence_check.py`, `tests/engine/test_placement.py` |
| **Accept and recompute** | Accepting a review-stage result with no edits; AI-free recompute from the reviewed numbers | `tests/backend/test_accept_service.py`, `tests/backend/test_recompute_service.py` |
| **Answers and readiness** | The answer reader/renderer; the ROC magnitude for an unvalidated Yes; readiness bands from the model configuration passed in | `tests/engine/test_answers.py`, `tests/engine/test_factor_no_magnitude.py`, `tests/engine/test_readiness.py` |
| **Reference scenarios** | Golden readiness scores for every `tests/scenarios/complete/*/scenario.json` against the live config | `tests/e2e/test_scenario_scores.py` |
| **Provider gate** | Per-provider Pass 1 / Pass 2 judging. | `tests/backend/test_provider_gate.py` |
| **Job budget** | Analysis time budget, job deadline and heartbeat | `tests/backend/test_job_deadline.py` |
| **Severity tiers and knowledge paths** | The per-question severity-tier grid endpoint; knowledge-file path routing | `tests/backend/test_question_severity_tiers.py`, `tests/backend/test_knowledge_loader_paths.py` |
| **Validation service** | Prompt construction (question text and severity context), the follow-up length cap, Bedrock error handling, log redaction of model output, and the Pass 1 request carrying the guardrail from the environment (none without an id) | `tests/backend/test_validation_service.py`, `tests/backend/test_pass1_request.py` |
| **Chat service** | Sanitisation term extraction, sentence grounding, decision claim filtering, the gravity finding shown when nothing is left, declining a request to pick a provider without calling the model, the 1 MB chat context cap, the Review & Adjust changes and worked calculations in the prompt, Bedrock error handling | `tests/backend/test_chat_service.py` |
| **Job service** | DynamoDB job record: create, poll, record the outcome and result size, the 5 MB deliverable-result bound | `tests/backend/test_job_service.py` |
| **Job payloads** | The S3 request and result objects: dispatch stores the request and invokes with only the job id, a failed invoke deletes the request, the worker reads and deletes the request and stores the result before marking the job done, a 2 MB result is served by the poll, a late worker deletes its result, the poll refuses an expired job (404) and deletes its result, a missing object or a storage outage is a clear error, keys come only from the job id | `tests/backend/test_job_payloads.py` |
| **Run record** | When the analysis ran, the Bedrock model id and the app version: made with the analysis, carried unchanged through Review & Adjust and Accept, validated on recompute | `tests/backend/test_run_record.py` |
| **Audit PDF** | The PDF's numbers against the accepted result, recomputed independently (points lost, gravity totals, deciding answers); the findings for a tie, a firm lead and no gravity; custom provider names; Review & Adjust changes; the scoring configuration; escaping of untrusted text; contents page ranges. With the PDF renderer installed: PDF/A-3b, the attached `report.json` byte for byte, the contents' page numbers, and the renderer refusing any resource but `data:` URIs. The route: the download headers, 401 without a principal when auth is on, 400 for an invalid or unaccepted report, 413 too large, 503 with no renderer | `tests/backend/test_audit_report.py`, `tests/backend/test_audit_report_route.py` |
| **Jobs and auth** | Job ownership, auth-enabled submission and polling, and the local synchronous path (no `JOBS_TABLE`) over HTTP | `tests/backend/test_jobs_and_auth.py` |
| **Response envelope** | Middleware wrapping, error format, meta fields (requestId, timestamp), non-API routes excluded | `tests/backend/test_envelope.py` |
| **Settings** | Pydantic BaseSettings defaults, type coercion, optional fields | `tests/backend/test_settings.py` |
| **Request validation** | API request limits: answer types and lengths, the number of answers, duplicate or unknown question ids, and the total size of the text sent to the AI | `tests/backend/test_request_validation.py` |
| **Configuration validation and storage** | Strict configuration documents (the provider list's `isCurrent` and `isTarget` flags included), cross-references between them, a No that cannot decrease a factor, refusing an invalid save before it is stored; the deployed files read from `base/` and the saved changes from `config-overrides.json`, a save storing only the values that differ, a deployment keeping the saved changes, a saved change that no longer applies left out and removed by the prune route, a reset removing every saved change, and changes that are valid only together kept together | `tests/backend/test_config_validation.py`, `tests/backend/test_config_overrides.py` |
| **Target providers** | Two to six targets, provider ids built from the name, repeated ids refused, typed-name duplicate checks; only selected targets are ranked; the provider names you type are for display only | `tests/backend/test_target_platforms.py`, `tests/backend/test_provider_labels.py`, `app/frontend/src/utils/providerMatching.test.ts`, `app/frontend/src/pages/WorkloadContext.providers.test.tsx` |
| **AI failure records** | A failed AI stage fails the analysis without logging or showing its error text; where each result came from is recorded | `tests/backend/test_ai_metadata.py` |
| **Numbered statements** | Splitting an answer into numbered statements, and the evidence and selection checks built on them | `tests/engine/test_statements.py` |
| **Unlinked factor answers** | An answer the AI did not link adds nothing to the factor and keeps its reason, you can link it yourself, and it is carried unchanged through Accept | `tests/engine/test_factor_not_linked.py`, `tests/backend/test_factor_not_linked_roundtrip.py` |
| **Prompt rule numbering** | Every AI prompt's rules are numbered without gaps or letter suffixes, and every reference to a rule points to one that exists | `tests/backend/test_prompt_rule_numbering.py` |
| **Deploy, cleanup, layer-build, run-local and lock scripts** | `scripts/deploy.py`, `scripts/cleanup.py`, `scripts/build_layer.py`, `scripts/run_local.py` and `scripts/lock_requirements.py` with a fake command runner: the layer build retrying a failed step with growing waits (an invalid buildspec excepted) and writing its role policy only when it changes, argument rules, no AWS mutation before identity/confirmation/preflight, the exact AWS/pip/npm commands, Cognito user handling, cleanup's exact-target guards and batched emptying, that deploy uploads every `data/*.json` file to the config bucket under `base/` right after the stack deploys, and that run-local binds loopback only, clears the AWS resource variables and stops both servers; and that the lock script resolves with the Lambda's platforms (the preferred one first) and Python version, keeps pinned versions unless told to upgrade, and reports a stale lock without changing it | `tests/lifecycle/test_deploy.py`, `tests/lifecycle/test_build_layer.py`, `tests/lifecycle/test_cleanup.py`, `tests/lifecycle/test_run_local.py`, `tests/lifecycle/test_lock_requirements.py` |
| **Dependency files** | The committed lock pins every package exactly and covers every package in `requirements.in`, the test requirements pin every package exactly, and `licences.md` lists exactly the locked Lambda packages and every pinned test package | `tests/lifecycle/test_lock_requirements.py`, `tests/data/test_licences_match_lock.py` |
| **Pull request description check** | The check that a pull request's description fills in the pull request template: a summary, at least one type of change, every part of "Every pull request", and every field of each ticked type's section, read from the real template; a Dependabot pull request passes without the check | `tests/github/test_check_pr_description.py` |
| **Line endings** | The `.gitattributes` rule that stores and checks out text files with LF on every system, and that no tracked text file is stored with CRLF or mixed endings | `tests/data/test_line_endings.py` |
| **AI eval harness (offline)** | The eval harness's own code: fixture integrity, judges, consensus, run ids, retries, reports, the oracle value grammar and the findings checks (see [Findings checks in the analysis eval](#findings-checks-in-the-analysis-eval)). No Bedrock calls | `tests/ai/shared/`, `tests/ai/questioning/`, `tests/ai/analysis/` (tests without the `live_eval` marker) |

### What is not tested

- **Frontend end to end** — no browser tests against a local run or a deployed stack; the frontend suite runs component and utility tests in jsdom.
- **A running app** — there are no smoke tests against `scripts/run_local.py` or a deployed API. Verify those by running them.
- **Infrastructure** — no deployed-stack tests. `tests/infrastructure/test_template.py` checks the CloudFormation template's security and region settings as text: sign-in on by default, `dev` as the only environment, the four supported regions and their inference profiles, global inference only on acknowledgement, a Content Security Policy built from the stack's region, the Cognito tier, and the API's access to the config bucket (it reads `base/*.json` and `config-overrides.json` and writes only `config-overrides.json`).
- **Live Bedrock calls (default run)** — the deterministic suite mocks the Bedrock client. Separately, the live AI evals under `tests/ai/` *do* call Bedrock; they carry the `live_eval` marker and are **excluded from the default `pytest` run** (they appear as "deselected"). They cost money, vary run to run, and never gate a commit.
- **Deployment against AWS** — a real deploy or cleanup is not automated (the lifecycle tests use a fake command runner); it is verified by running it.
- **The audit PDF without its renderer** — the PDF render tests run only where the renderer's native libraries (Pango) are installed; elsewhere they are skipped and show as skipped.
- **macOS** — the suites are written to run on a Mac, but no automatic check runs them there. A pull request runs them on Linux and Windows ([What runs on a pull request](./running-the-tests.md#what-runs-on-a-pull-request)).
- **The workflow files** — `.github/workflows/tests.yml` runs on GitHub only, so the Python tests do not exercise it. The commands it runs are the ones this guide describes.

---

## How the tests work

### Principles

- **Formulas are checked against hand-calculated values.** `tests/engine/test_static_pipeline.py` feeds the core calculations (factor scores, driver ranges, the full factor-to-overall chain, synergies, difficulty) made-up inputs and compares the results with values worked out by hand. It uses no configuration files, so a change to a formula fails it.
- **Configuration is tested as shipped.** Tests load the real `data/*.json` files. Integrity tests check that every reference resolves, so renaming a factor ID breaks them.
- **Some tests take their expected values from the configuration** (for example, ranges computed from the questions), so they pass when the configuration changes and fail when a formula changes.
- **Reference scenarios are frozen.** `tests/e2e/test_scenario_scores.py` compares each reference scenario's readiness score with a frozen value, so a configuration change, or adding, removing or moving a factor example, that moves a score fails it until the value is reviewed.
- **Scenario tests also check relationships.** `tests/e2e/test_scenarios.py` checks, for example, that all-No answers score above 60 and give no highest-gravity provider, and that AWS has the most gravity and a firm lead in the complex scenario.
- **Mocks only at the edges.** Bedrock, S3, DynamoDB and the lifecycle scripts' command runner are mocked. The calculator, provider analyser, config loader and knowledge parser run for real.
- **Property-based tests** use [Hypothesis](https://hypothesis.readthedocs.io/) to generate many random valid inputs and check that properties always hold, such as scores staying within 0 to 100.

### Test structure

```
tests/
├── conftest.py                 # Session-scoped config fixtures + report generation
├── backend/                    # Backend services + API contracts (FastAPI test client, Bedrock mocked)
├── engine/                     # Scoring engine, AI stage logic, prompt shapes, Converse transport, static formula verification
├── data/                       # Config integrity + knowledge file schema compliance
├── e2e/                        # End-to-end scoring scenarios + reference-scenario golden scores
├── property/                   # Hypothesis property-based mathematical invariant tests
├── lifecycle/                  # deploy.py, cleanup.py and run_local.py with a fake command runner
├── github/                     # The pull request description check (.github/scripts/)
├── scenarios/                  # Reference scenarios: complete/<name>/{scenario.json, oracle.md},
│                               #   incomplete/<name>/{scenario.json, expectation.md}
├── ai/                         # AI eval harness: offline unit tests (run by default) and live_eval
│                               #   Bedrock evals (questioning/, analysis/, shared/; chat/ holds no evals)
└── reports/                    # Generated test reports (gitignored)

app/frontend/src/**/*.test.ts(x) # Frontend suite (vitest + jsdom)
```

The reference scenarios have several consumers: `tests/e2e/test_scenario_scores.py` (golden scores) and the analysis live eval (`tests/ai/analysis/`, which reads each `oracle.md`) use `complete/`; the frontend `incompleteScenarioFixture.test.ts` uses `incomplete/`; and `tests/ai/shared/test_fixture_integrity.py` checks the shape of both.

---

## How the live AI evals judge the AI

### What Happens

There are two live evals:

- **The questioning eval** tests the AI that checks your answers during the assessment. For each question it sends a series of answers, from vague to fully detailed, and checks where the AI decides an answer is detailed enough, which tier it gives it, and what follow-up question it asks when an answer is not.
- **The analysis eval** tests the AI analysis that turns a complete assessment into your results. It runs each reference scenario and compares the findings with the scenario's oracle.

Each test runs several times (ten by default for the questioning eval, five for the analysis eval), because the AI does not give exactly the same answer every time.

### Who does the judging?

Two kinds of check grade every run:

- **Mechanical checks** — code compares the result with what is expected: the oracle's findings, and rules the result must always follow (for example, that the gravity shares add up to 100).
- **A judge panel** — two or three different AI models, none of them the model being tested, read each decision and its reasoning without knowing who wrote it, and each votes whether it is right. The majority vote counts.

A result is reported as **PASS** when 20% or fewer of the runs fail, **FAIL** when 70% or more fail, and **CHECK** in between, which means a person should look at it.

---

## Staircases: how the questioning eval checks sufficiency

### What a staircase is

When you validate an answer, the AI decides two things: whether the answer has enough detail (is **sufficient**), and if it has, which tier it reaches. A wrong "sufficient" skips a question you needed; a wrong "not sufficient" asks you something you have already said. The questioning eval tests both with a **staircase** for each question.

A staircase is a ladder of answers to one question, each more specific than the one before, from vague to fully detailed. Each answer is a **rung**, and each rung states what the AI should do with it:

- **Sufficient or not.** The lower rungs leave out something the question's Severity Test needs, so the AI should ask a follow-up. From one rung upwards, every answer has what it needs. That rung is the **flip point**.
- **The tier,** for a sufficient rung: the tier its answer reaches under the Severity Test.
- **The knowledge source,** for a rung that is not sufficient: which kind of knowledge the follow-up question should draw on (organisational, external or general).
- **The gap:** what the rung is still missing, which the follow-up question should ask for.

For example, the WCQ001 staircase starts with a vague answer, then one that names the workload and its provider but nothing about what ties its compute to that provider. Both should get a follow-up. The next three rungs reach Small, then Medium, then Large.

### Where the staircases are

Each question has a folder, such as `tests/ai/questioning/scenarios/WCQ001/`, holding:

- `staircase.yaml` — the rungs and what is expected of each;
- `knowledge.md` — the eval's own copy of the question's knowledge file. It is the oracle: its Severity Test decides what each rung should get. It also has made-up organisational knowledge, so the eval can check that the follow-up questions use the right source.

The eval loads its own copies in place of the files in `data/knowledge/`, so the shipped files are never changed by a run. It also means a change you make to a file in `data/knowledge/` is tested only once you make the same change to that question's copy and, where the tier lines moved, to its staircase.

A staircase must be well formed before it counts. An offline test checks that sufficiency never goes back from yes to no up the ladder, that every sufficient rung names a tier, and that every other rung names an expected source.

### How the eval tests sufficiency

The eval sends every rung's answer to the real answer check, the same code the app uses, several times. For each rung it records whether the AI found the answer sufficient, the tier it gave, and, when it was not sufficient, the follow-up questions it asked.

Mechanical checks then compare what the AI did with the staircase:

- **Sufficiency rate** — on how many runs the AI made the expected decision. A rung where the decision changes from run to run is marked as not stable.
- **Flip point** — whether the AI starts accepting answers at the expected rung, and never goes back to asking for more detail on a higher rung.
- **Tier agreement** — on the sufficient runs, whether the AI gave the expected tier.
- **Follow-up integrity** — whether every finding a follow-up cites exists, organisational knowledge is cited only where there is some, and the follow-up used the best source available.

The judge panel then grades each run for whether the decision, the tier and the evidence for it are right, and, for a follow-up, whether it asks for the missing detail without leading you to an answer.

[Reading the Results](./reading-the-results.md) explains the questioning eval report.

---

## Findings checks in the analysis eval

Each complete reference scenario's `oracle.md` states the expected findings in its Expected Outcome block. The analysis eval checks every field the oracle states against a representative run, the first of the N runs that completed (`tests/ai/analysis/mechanical.py`, applied in `tests/ai/analysis/test_analysis_characterise.py`). The other runs show in the report's **Outcome stable** column: `NO` means the runs did not all reach the same outcome.

| Oracle field | Accepted positions | Example |
|---|---|---|
| **Highest Gravity Provider** | a provider id, `Tie(<id>+<id>)` or `None` | `aws \| Tie(aws+gcp)` |
| **Gravity Lead** | `Firm` or `Not firm` (one position only) | `Not firm` |
| **Multicloud Readiness** | one or more readiness band names | `Moderate \| Good` |
| **Migration Complexity** | one or more of `low`, `medium`, `high` | `medium` |

A field can list several acceptable positions, separated only by ` | `. A run passes a field when its result matches **any** of them, so a scenario that sits near an edge can still be checked. A field the oracle does not state is not checked. A position that does not follow this grammar (for example "Moderate or Good") raises an error rather than being guessed at.

The eval also checks that the findings in each result agree with each other, with no oracle needed:
- the highest-gravity provider is the top of the provider rankings, and a tie names exactly the providers tied on top;
- the lead is firm exactly when its rank acceptability reaches the firm-lead threshold;
- the overall score is between 0 and 100;
- the gravity shares add up to 100 when there is gravity;
- every question a requirement cites was answered, and each requirement's activated drivers are among its affected drivers.

The grammar and these checks have offline tests (`tests/ai/analysis/test_oracle_grammar.py`) that run in the default `pytest` run.

---

## Related documentation

- [Running the Tests](./running-the-tests.md) — installing the dependencies and running every suite
- [Reading the Results](./reading-the-results.md) — the terminal output, the test report, coverage and the AI eval reports
- [Writing a Scenario and Its Oracle](./writing-a-scenario-and-oracle.md) — adding your own proof
