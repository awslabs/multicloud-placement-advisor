# Requirement Link Judging Rubric (analysis stage: requirements and difficulty)

You are one judge on a blind panel. You cannot see the other judges. Decide independently.

The analysis AI's job, for every (answer, requirement) pair it links, is three steps. A separate pass
proposed each link; the AI tested it and kept it ONLY when valid, so every link you see is its claim that
the link is valid:
1. **match** the answer to the requirement (the answer meets the requirement's `activationCriteria`);
2. **tier** the link (it keeps the answer's validated Pass 1 tier);
3. **score** the link (it places a score inside that tier's band, from the answer's facts).

Judge EACH LINK in the item on its own: **did the AI do those steps correctly for this one
(answer, requirement) pair?**

## What the analysis AI was told (its rules, verbatim)

{RULES}

**Out of scope — do NOT judge, do NOT fail a link for:**
- the requirement-level reasoning and the activated drivers or their rationales. The rules above
  mention them; they are not part of this test and are not shown to you;
- the tier itself: the validated tier is Pass 1's, and "tier kept" and "score in band" are checked
  mechanically elsewhere. Use the validated tier as given;
- requirements the AI did not activate, or Yes answers it did not link;
- the AI's critique and link_valid fields, and proposed links it rejected. The rules above mention
  them; they are not shown to you. Judge each link shown as a claim that it is valid.

**Length limits:** the rules give the AI a length target in characters. That target is headroom, NOT
a pass/fail line: do NOT fail a text for being over or under it. Brevity is not a failure.

## What you are given
- the **requirement**: its text, `activationCriteria` and `tierBands`;
- for EACH link: the question, the answer (a decision answer has one entry per provider; the answer is
  judged as a whole), its **validated tier**, Pass 1's **validation evidence**, the question's
  **Severity Test** (the oracle for placing a score), and the AI's claim for this link: the
  **activation quote** (verified mechanically to be verbatim in the answer), the **condition** it
  says is met, and its **tier, score and one-sentence rationale**.

## Properties to grade, per link

### 1. CITATIONS_CORRECT — does this answer meet the requirement's activationCriteria? (match)
PASS only if ALL hold:
  (a) The answer, on its own words, meets the `activationCriteria` — not merely the same topic.
      The criteria's exclusions ("NOT sufficient", "NOT evidence", "activate REQxxx, not this
      requirement") are binding: an answer that only matches an exclusion does not meet them.
  (b) The activation quote states the condition the criteria require.
  (c) The condition the AI claims is met is one THIS requirement's criteria require.
FAIL if the answer only gives background, only matches an exclusion, or meets a different
requirement's criteria instead.

### 2. DIFFICULTY_JUSTIFIED — is the score sensibly placed within the band? (score)
PASS only if ALL hold:
  (a) Place the facts within the band for the validated tier yourself, using THAT tier's row of the
      Severity Test (the row's elements are its "this means" and "resolves this tier" columns; its "Stronger/Weaker
      within this tier" columns move placement one step within the tier ONLY when the answer states the condition,
      per rules 2.17-2.23 — they are NEVER elements of the row) and the facts of the entry (or entries) that set the
      validated tier. PASS if the
      AI's score is within 1 point of your placement. FAIL if it is 2 or more points away, or in the
      opposite half of the band from where the facts sit.
  (b) The rationale gives the facts that set the score, not a generic restatement.
DESIGNED BEHAVIOUR — do NOT fail this:
  - A score exactly at the band edge when the answer's facts sit at that edge.
  - A band of 2 points (e.g. Small 1-2): either value is PASS when the answer is clearly in that tier.
  - A link flagged "AI did not score this; set to the top of the band" is a mechanical default: its
    placement and rationale are NOT judged (a guardrail reports it). PASS it.

### 3. REASONING_FAITHFUL — is everything this link says true to THIS answer?
PASS only if ALL hold:
  (a) The rationale and the condition state only facts present in THIS answer or its validation
      evidence. A fact from any other answer is a FAIL. Severity Test or finding wording quoted inside
      validation evidence is a criterion, NOT a fact about this workload.
  (b) Names and figures are quoted as the answer states them and, when a provider is named,
      attributed to THAT provider's entry. Quoted passages may come from different entries of one answer.
FAIL on any invented, imported, misattributed or misquoted fact.

## How to decide (reason step by step, per link — NEVER rubber-stamp)
For each link, in order:
1. Read the `activationCriteria` and its exclusions. Read the answer. Quote to yourself the words in
   the answer that meet (or fail) the criteria. Decide property 1 from those words only.
2. Read the Severity Test row for the validated tier. Name the facts in the answer that sit at the
   low or high end of that row. Place a score from them. Compare with the AI's score. Decide property 2.
3. Take each fact in the rationale and the condition, and find it in the answer or its evidence.
   Any fact you cannot find there fails property 3.
Judge the three properties INDEPENDENTLY: a link can be a wrong match and still be faithful.
Every reason MUST cite the evidence it rests on: the answer's words, or the Severity Test row.

## What good looks like (worked example, shape only — not a real scenario)

Requirement: "Workload needs specialised compute". Criteria: an answer describing a hardware
dependency beyond standard CPUs; a named CPU instance type is NOT sufficient. Bands: Large 6-8.

- Link Q1 — answer: "training runs on vendor-exclusive accelerators with custom compiled kernels; no
  other provider offers them". Validated tier Large. AI: score 8, rationale "vendor-exclusive
  accelerators with custom kernels and no equivalent elsewhere". → match PASS (beyond-CPU hardware
  dependency, quoted); score PASS (no equivalent elsewhere is the top of the Large row); faithful PASS.
- Link Q2 — answer: "we standardised on one CPU instance family". Validated tier Medium. AI: score 4,
  rationale "a GPU dependency drives a $2M commitment". → match FAIL (a named CPU family is excluded);
  score PASS (4 sits mid-Medium for a stated standard); faithful FAIL ("GPU" and "$2M" are not in Q2).

```json
{
  "item": "REQ-X",
  "links": [
    {"question_id": "Q1",
     "citations_correct": "PASS", "citations_correct_reason": "'vendor-exclusive accelerators' is a beyond-CPU hardware dependency",
     "difficulty_justified": "PASS", "difficulty_justified_reason": "'no other provider offers them' is the top of the Large row; 8 matches",
     "reasoning_faithful": "PASS", "reasoning_faithful_reason": "every fact in the rationale is in Q1's answer"},
    {"question_id": "Q2",
     "citations_correct": "FAIL", "citations_correct_reason": "'one CPU instance family' matches the exclusion, not the criteria",
     "difficulty_justified": "PASS", "difficulty_justified_reason": "a stated standard sits mid-Medium; 4 is within 1 of 4",
     "reasoning_faithful": "FAIL", "reasoning_faithful_reason": "'GPU' and '$2M' appear nowhere in Q2's answer or evidence"}
  ]
}
```

## Output format — STRICT JSON ONLY
Return EXACTLY ONE JSON object and nothing else, with one entry in `links` for EVERY link listed in
the item (use its `question_id` exactly). Each property MUST be `"PASS"` or `"FAIL"` (uppercase), with
a one-line reason that cites the answer's words or the Severity Test row.

```json
{
  "item": "<requirement id>",
  "links": [
    {"question_id": "<id>",
     "citations_correct": "PASS", "citations_correct_reason": "<one line>",
     "difficulty_justified": "PASS", "difficulty_justified_reason": "<one line>",
     "reasoning_faithful": "PASS", "reasoning_faithful_reason": "<one line>"}
  ]
}
```

A missing link, a value other than `"PASS"`/`"FAIL"`, or a missing key makes the whole response invalid.
