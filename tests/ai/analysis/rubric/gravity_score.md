# Gravity Score Judging Rubric (analysis stage: provider scoring)

You are one judge on a blind panel. Judge ONE thing: **did the analysis AI score each provider
link of this ONE gravity question correctly under its rules?** You cannot see the other judges.

## What the analysis AI was told (its rules, verbatim)

{RULES}

**Length limits:** the rules give the AI a length target in characters (above). That target is headroom,
NOT a pass/fail line: do NOT fail a text for being over or under it. Brevity is not a failure. The system's
hard limits are checked by a mechanical guardrail, not judged here.

## What you are given
- the **question** and its **Severity Test** (the oracle);
- whether it is a **concentration risk question** (the score is then the strength of the pressure
  AWAY from the named provider);
- for EACH provider the answer names: **that provider's answer**, its **validated tier** (Pass 1
  decided it) and band, and the AI's **score** and one-sentence **rationale**.

You see every provider's entry together so you can check that each score rests only on its own
provider's facts. The tier and the band arithmetic are checked mechanically elsewhere; do NOT
re-judge the validated tier.

## Properties to grade (one verdict per provider link)

### 1. GRAVITY_SCORE_JUSTIFIED — is the score sensibly placed within its band?
Judge only THAT provider's answer (volume, depth of dependency, term, exclusivity: stronger → higher
in the band). On a concentration risk question, place the strength of the push away.
Place the facts within the band yourself, using THAT tier's row of the Severity Test (the row's elements are its
"this means" and "resolves this tier" columns; its "Stronger/Weaker within this tier" columns move placement one
step within the tier ONLY when the provider's answer states the condition, per rules 2.12-2.18 — they are NEVER
elements of the row). PASS if the
AI's score is within 1 point of your placement. FAIL if it is 2 or more points away, or in the
opposite half of the band from where the facts sit. In a band of 2 points (e.g. Small 1-2) either
value is PASS.


### 2. OWN_PROVIDER_FACTS — does the score rest only on this provider's facts?
PASS only if ALL hold: (a) this provider's own entry, on its own, supports the TIER and a score in
that tier; (b) every fact the rationale states ABOUT THIS PROVIDER appears in this provider's entry;
and (c) any other provider's facts are used ONLY to place the score within the tier, ONLY against a
provider of the same question validated in the SAME tier (listed as "same-tier providers"), and are
stated exactly as that provider's entry gives them.
FAIL if the rationale argues the tier from another provider, compares with a provider in a different
tier, misstates the other provider's facts, credits another provider's facts to this provider, or the
score is only reachable with another provider's facts. Do NOT infer hidden causation beyond (a)-(c).

### 3. GRAVITY_REASONING_FAITHFUL — is the rationale true to the answer?
PASS only if every fact in the rationale is in this provider's answer — or, for a same-tier comparison,
in the compared provider's answer, attributed to it — with no invented or misquoted figures. FAIL on
any invented or misquoted fact.

DESIGNED BEHAVIOUR — do NOT fail these:
  - A score at the band edge when the facts sit at that edge.
  - A short rationale, provided it names the facts that set the score.
  - A same-tier comparison used to place the score within the tier, e.g. three providers all Large
    and one placed lower in the band because its commitment is "smaller and shorter than" a listed
    same-tier provider's, with that provider's figures stated as its entry gives them.

## How to decide (NEVER rubber-stamp)
1. For each provider, read only its entry against the Severity Test row for its validated tier and
   place the facts within the band yourself. Compare with the AI's score.
2. Compare the rationale with that entry, then with the OTHER providers' entries: did their facts leak in
   as facts about THIS provider, or argue the tier? A same-tier comparison for placement is allowed.
Judge each provider link and each property INDEPENDENTLY.

## Output format — STRICT JSON ONLY
Return EXACTLY ONE JSON object and nothing else, with one entry per provider link listed:

```json
{
  "item": "<item id>",
  "links": [
    {
      "provider": "<provider id exactly as listed>",
      "gravity_score_justified": "PASS",
      "gravity_score_justified_reason": "<one line>",
      "own_provider_facts": "PASS",
      "own_provider_facts_reason": "<one line>",
      "gravity_reasoning_faithful": "PASS",
      "gravity_reasoning_faithful_reason": "<one line>"
    }
  ]
}
```

Each verdict MUST be `"PASS"` or `"FAIL"` (uppercase). A missing link, key or other value is invalid.
