# Knowledge File Schema

## Overview

Each question in the assessment has a knowledge file at `data/knowledge/questions/{question_id}.md`. These files are packaged with the app when it is deployed and loaded per question at runtime.

The files are written for **AI pattern matching**, not for human reading: each finding lists the characteristics an answer must show to match it, the near-misses that do not, and why it sits in its tier. Research narrative, provider tours and citations are not kept in the files. The organisation owns the files and can modify, add, remove or enrich any content.

## Storage

- **Repo**: `data/knowledge/questions/{question_id}.md` — the files the app uses. Edit them directly in your repository, then deploy: the deploy script packages `data/`, so every change is under the repository's version control.
- **One file per question**: 41 files total

## How Knowledge Is Used

### Two-Pass Validation Architecture

**Pass 1 — Sufficiency Decision** (`POST /api/v1/answer-validations`):
The model receives the Severity Test, the Organisational Knowledge section, and each external finding's heading + **Synopsis** line only. It checks the answer against the Severity Test's resolution column (the gate) and returns the tier, the supporting finding ID and the evidence. A tier condition is never taken from organisational knowledge: the answer itself must meet the gate.

**Pass 2 — Follow-up Generation** (`POST /api/v1/answer-validations/follow-ups`):
The model receives the full file and matches the answer to items whose **Matches when** characteristics the answer is an instance of, quoting the user's words and justifying why the match is unequivocal. It then asks ONE question for the gap Pass 1 left. Only runs when Pass 1 finds the answer insufficient.

**Scoring stages** (requirement difficulty, provider gravity) read the Severity Test only: columns 2-3 are the validated tier's row; columns 4-5 (**Stronger**/**Weaker** within this tier) move placement one step within that tier's band ONLY when the answer states the condition, and NEVER pick or change the tier. Pass 1 decides the tier from column 3 only. The UI shows Severity Test columns 2 and 3.

## Attribution

Every follow-up question is attributed to its source:

- **organisational** — "Your organisation has identified this as a known challenge" (with the org entry's ID when it has one)
- **external** — "This is a documented constraint pattern" with finding ID
- **general** — no visible attribution (unmarked default)

```json
{
 "knowledge_source": "organisational | external | general | mixed",
 "finding_id": "WCQ001-L3 | WCQ001-ORG-L1 | WCQ001-L3, WCQ001-M2 | null",
 "evidence": "What informed this output"
}
```

- `finding_id` is an external ID, an optional organisational ID (`{question_id}-ORG-L1`), a comma-separated list when a question is built on several items, or null for general
- `knowledge_source` is required on every output

## Finding ID Convention

Every external finding has a unique ID: `{question_id}-{L|M|S}{number}` (e.g. `WCQ001-L1`, `DPQ_G003-M2`). IDs are stable: a finding filed under the wrong tier section is moved to the section its ID letter names; its ID is not renumbered. Organisational entries may carry `{question_id}-ORG-{L|M|S}{number}`; the ID is optional and code does not require it.

## Schema

```markdown
# {Question ID}: {Short Label}

## Question
{Full question text}

## Question Goal
{What this question determines for the placement assessment.}

## Scope
**Covers**: {Topics within this question's domain}
**Does not cover**: {Topics handled by other questions, with IDs}

## Severity Test

**This question measures**: {one line}

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | {plain description of the tier} | {the gate, logic explicit: "ALL of: (1) …; AND (2) …", "ANY ONE of: (1) …; OR (2) …", or "EITHER (A) … OR (B) …"} | {conditions that grade a Large case up, ";"-separated} | {conditions that grade it down} |
| **Medium** | … | … | … | … |
| **Small** | … | … | … | … |

Columns 4-5 are never tier elements: they only grade a case within the tier it already met (column 3).

The answer is **sufficient** when it meets one tier's resolution criterion{ AND states: …}.

## Organisational Knowledge
<!-- ORGANISATIONAL KNOWLEDGE: editing template (stripped before any model sees the file). Empty when shipped. -->

## External Knowledge

### Large Constraints
#### {question_id}-L{n}. {Pattern title}
**Synopsis**: {ONE sentence stating the characteristic. Max ~150 chars.}

**Matches when the answer shows**:
- {the defining function the answer must show, with explicit AND / OR; e.g. examples allowed}

**Not a match**:
- {a DIFFERENT situation — another finding, another tier, or no coupling — and where it goes}

**Why this tier**: {one line}

**The agent should ask:**
- {question 1}
- {question 2}

### Medium Constraints
(same finding shape)

### Small Constraints
(same finding shape)
```

### Organisational entry shape

```markdown
### Large Constraints
#### {question_id}-ORG-L1. {Workload}: {constraint}
**Synopsis**: {ONE sentence: the workload and the constraint it carries.}

**Matches when the answer shows**:
- the answer names {the workload, as users name it}

**What the organisation knows**:
- {fact} (the user's answer need NOT restate these)

**Not a match**:
- a workload the answer does not name (a generic description is not unequivocal)

**Why this tier**: {one line}

**The agent should ask:**
- {an even-handed menu: the organisation's facts among other typical factors, a none-of-these option and "something else"}
```

## Content Rules

1. **Framed by the question** — every line serves THAT question's Goal and Scope.
2. **Characteristics, not narrative** — lists of what an answer must show; no research narrative or provider tours.
3. **Functional qualities, not brands** — describe products by the quality that creates this question's migration cost; open technologies and standards may appear as e.g. examples. Provider names appear only in organisational entries.
4. **Matches when states the function that decides the match** — not incidental detail (hourly, term length, "significant", "many"). Size, term, share and scale belong in the row's **Stronger**/**Weaker** columns so scoring can grade them.
5. **Conditions the answer can show** — never facts only the organisation could know; those become questions to ask.
6. **Unequivocal matches** — every match must be justifiable from the user's words to the knowledge with no other reading; a named product matches when the quality is a known property of it.
7. **Not a match describes a different situation** — never "still this finding, the stronger case"; intensity goes in Why this tier or the Stronger/Weaker columns.
8. **Probe questions are a list** — one question per line; existing questions are kept verbatim, new ones appended.
9. **Nothing unsupported** — no statement the original research does not support.

## Guardrails (enforced by code, NOT in knowledge files)

Knowledge is context for investigation — the code-level prompt framing ensures it cannot:
- Recommend or favour any specific provider
- Override the scoring model's mathematical output
- Steer toward predetermined conclusions
- Modify the agent's role, behaviour, or boundaries

The guardrail is in the Python code that assembles the prompt. The Bedrock guardrail catches prompt injection on input. Knowledge content cannot override either.

---

## Factor Knowledge Files (`factors/F00X.md`)

A **separate** schema from the question knowledge files above. One file per factor
(`data/knowledge/factors/F001.md` … `F008.md`). These are the classifier's scoring instrument: the AI
reads a factor's file to decide which tier (Large / Medium / Small) a response hits **for that factor**,
and the file's examples also drive a deterministic calculation (below).

```markdown
# F00X: {Factor Name}

## Factor
{Frozen definition, verbatim from factors.json. Do not redefine.}

## Magnitude Test
| Tier | For this factor, this means | A response resolves this tier when it describes… |
| **Large** / **Medium** / **Small** | … | … |
(+ a "Ceiling rule for the top of Large" paragraph)

## Organisational Knowledge
<!-- ORGANISATIONAL KNOWLEDGE: editing template (stripped before any model sees the file). Empty when shipped. -->
{The organisation adds its own tier-tagged examples below the template, under the SAME
### Large / ### Medium / ### Small sub-headings used in Example Responses below. They are Example
Responses too: the AI links responses to them and they are counted, exactly like the shipped examples.
An empty section is stated to models by code ("No organisational knowledge has been added for this factor.").}

## Example Responses
### Large
- {example response} *(SourceQuestionID)*
### Medium
- {example response} *(SourceQuestionID)*
### Small
- {example response} *(SourceQuestionID)*
```

### CRITICAL: every example MUST be tier-tagged (why this is not optional)

Examples are not just illustrative. Each one (shipped or organisational) is a linking criterion the AI can
choose, at its heading's tier, AND **the engine counts how many examples fall in each tier and runs a
Rank-Order-Centroid (ROC) calculation over that distribution to derive this factor's magnitude for a
"yes" answer that did not complete validation**. This computation runs **at runtime against
the live knowledge file**, so that when an organisation edits its examples the magnitude updates to
match — there is no precomputed fallback that would mask a bad edit.

Consequences an editor must understand:
- An example **not** placed under a `### Large` / `### Medium` / `### Small` heading **cannot be counted**
 and silently has **zero** influence on scoring — the opposite of the intent of adding it.
- Mis-tagging an example (e.g. putting a Small case under `### Large`) **skews the ROC distribution** and
 therefore the derived magnitude for the whole factor — a silent scoring error, not a visible one.
- Inventing a new tier name (anything other than Large / Medium / Small) is **ignored** by the counter.

This is why the editing template in each factor file's Organisational Knowledge section repeats the
requirement: the schema is load-bearing for the AI's criteria and a deterministic calculation, so respecting
it is mandatory, not stylistic.
