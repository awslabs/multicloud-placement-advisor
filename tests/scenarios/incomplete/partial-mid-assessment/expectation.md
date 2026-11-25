# Partial Mid-Assessment

A deliberately **incomplete** assessment for exercising the save-and-return upload
flow. It is a saved scenario from a customer who stopped partway through the
questions.

## Key Characteristics

- **17 of 41** questions answered; 24 still `not_answered`.
- **Earliest unanswered question: `DPQ_G005`** (this is where "Assessment" should land).
- Per-section completion:
  - **Workload Context (WCQ)** — 10/10 answered (4 validated, 6 skipped). Complete.
  - **Data Gravity (DPQ_G)** — 4/6 answered (G001, G002 validated; G003, G004 skipped); G005, G006 not answered. Partial.
  - **Differentiation (DPQ_D)** — 3/12 answered (D002 validated; D001, D003 skipped); D004–D012 not answered. Partial.
  - **Commercial (DPQ_C)** — 0/8 answered. Entirely unanswered.
  - **Organisational (DPQ_O)** — 0/5 answered. Entirely unanswered.
- `question_completion` covers all 41 ids; every `question_responses` entry has a
  non-`not_answered` status (no orphan statuses). The file carries no scores and no
  config — it is a pure, uploadable scenario.
- `validated` is true to the file: every validated text answer (DPQ_G001) carries the
  Pass 1 output (`severity_tier`, finding, evidence, `provider_tiers`); the other
  validated entries are "No" answers, which need none. Text answers that do not pass
  Pass 1 are `skipped`, so on upload they take the unvalidated (ROC) path (WCQ001/003/005/008,
  DPQ_G003 and DPQ_D001 are insufficient, several because they answer a different question).
- Every gravity answer carries `provider_answers` (the UI collects them per provider).

## Expected Outcome (on upload as a Scenario)

- The **completeness check** runs locally (no analysis) and reports **17 of 41
  answered**, with Workload Context shown complete and Commercial / Organisational
  shown as not started.
- The scenario is judged **incomplete**, so the two-choice screen appears:
  - **Assessment** → returns to the question flow positioned at **`DPQ_G005`** (the
    earliest unanswered question); no analysis is run.
  - **Review & Adjust** → treats every `not_answered` question as a **"No"**, runs
    the analysis on that complete-by-default set, and proceeds to Review & Adjust.
    Those 24 questions remain marked `not_answered`, so re-downloading and
    re-uploading this scenario must present the incomplete screen **again**.
- No analysis is performed until the customer explicitly chooses **Review & Adjust**.

## Expected Outcome (if a Report built from the Review & Adjust path is uploaded)

- A report produced after taking the **Review & Adjust** choice still carries the 24
  `not_answered` statuses, so uploading that report must show the **mandatory
  "incomplete assessment" click-through** before the results are shown.

## Not covered here

This scenario is intentionally excluded from the golden overall-score test
(`tests/e2e/test_scenario_scores.py`) and the AI analysis characterisation eval —
an incomplete assessment has no stable frozen score or analysis oracle. Both of
those discover only `tests/scenarios/complete/`.
