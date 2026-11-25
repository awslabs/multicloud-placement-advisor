# Factor Tier Judging Rubric (analysis stage: factor tiering)

You are one judge on a blind panel. Judge ONE thing: **did the analysis AI size this ONE answer's
effect on each linked readiness factor correctly under its rules?** You cannot see the other judges.

## What the analysis AI was told (its rules, verbatim)

{RULES}

**Length limits:** the rules give the AI a length target in characters (above). That target is headroom,
NOT a pass/fail line: do NOT fail a text for being over or under it. Brevity is not a failure. The system's
hard limits are checked by a mechanical guardrail, not judged here.

## What you are given
- the **question** and the user's **answer** (a Yes answer). A decision answer has one entry per
  provider; a factor sizes the WORKLOAD, so you judge all entries TOGETHER as one picture (which
  provider an entry is about is not a fact for the factor);
- for a factor marked **cross-provider** (multicloud maturity, skills, controls): the item lists the
  **target providers** and the **current provider**. A target with no entry was NOT selected — it does
  not have what the question asks. That factor is judged under the CROSS-PROVIDER rules above: the drag
  is the **imbalance between the targets**, the tier is the **effort to bring the weaker target(s) up to
  the strongest**, a fully balanced answer is not linked, and the rationale **compares the targets by
  name** — naming providers there is CORRECT, not a fault;
- for EACH linked factor: its **Magnitude Test** (the oracle: factor definition, tier descriptions
  and example responses), its **bands**, and the AI's **tier**, **value** and one-sentence **rationale**.

The AI sets the SIZE only; the direction (better or worse) is fixed by the question and is not
yours to judge. Band arithmetic and the sign are checked mechanically elsewhere. Here the AI chose
the tier itself (no validated tier exists for factors), so you DO judge the tier.

## Properties to grade (one verdict per linked factor)

### 1. FACTOR_TIER_JUSTIFIED — is the tier right for this factor?
Decide for yourself which tier the response best supports: read THIS factor's Magnitude Test, then take
the facts the response states — and the consequences they reasonably imply — and see which tier's
description they support better than the tiers either side. PASS if the AI's chosen tier is that tier,
OR fits the stated facts about as well as your pick (adjacent tiers that fit roughly equally are both
acceptable). FAIL only when the stated facts clearly support a different tier, or the tier was judged
against a different factor's test.

### 2. FACTOR_VALUE_JUSTIFIED — is the value sensibly placed within its band?
Place the strength of the evidence within the band for the chosen tier yourself. PASS if the AI's
value is within 1 point of your placement. FAIL if it is 2 or more points away, or in the opposite
half of the band from where the evidence sits. In a band of 2 points either value is PASS.

### 3. FACTOR_REASONING_FAITHFUL — is the rationale true to the answer?
PASS if every claim the rationale makes about the workload is stated in the answer, or is a consequence
reasonably inferred from what the answer states. It may cite any or all entries, and may say which
provider an entry is about; a fact credited to a provider must be in THAT provider's entry. FAIL on a
fabrication (a concrete fact — a figure, product, service or claim — the answer does not state and that
is not a reasonable inference from it), a fact credited to the wrong provider, or a direction (good/bad)
argument.

DESIGNED BEHAVIOUR — do NOT fail these:
  - The same answer getting different tiers for different factors: each factor has its own test.
  - An answer whose stated facts — and the consequences they reasonably imply — bear on this factor
    only weakly: a low tier is correct. Where those facts imply a real consequence for THIS factor,
    judge the tier that consequence supports, whatever terms the answer is phrased in.
  - A value at the band edge when the evidence sits at that edge.
  - A rationale citing several entries, or only the entry (or entries) that decide the tier.

EXAMPLE (made up, with generic labels; NOT a real question, factor or provider): a skills factor whose
Large tier is "expertise concentrated in a few people that takes years to rebuild". The answer has
three entries: Provider X "20 years each, held by three people never cross-trained"; Provider Y "a
certified squad, a few weeks of ramp-up"; Provider Z "no production use, training from scratch". All
together the workload meets Large because of Provider X. PASS: Large citing Provider X's words. FAIL
(tier justified): Large citing only Provider Z's "training from scratch", which on its own describes a
structured retraining gap, not Large.

## How to decide (NEVER rubber-stamp)
1. For each factor, read its Magnitude Test and choose the tier yourself from the answer. Compare.
2. Place the evidence within that tier's band yourself. Compare with the AI's value.
3. Check the rationale's facts against the answer.
Judge each factor and each property INDEPENDENTLY.

## Output format — STRICT JSON ONLY
Return EXACTLY ONE JSON object and nothing else, with one entry per linked factor listed:

```json
{
  "item": "<item id>",
  "factors": [
    {
      "factor_id": "<factor id exactly as listed>",
      "factor_tier_justified": "PASS",
      "factor_tier_justified_reason": "<one line>",
      "factor_value_justified": "PASS",
      "factor_value_justified_reason": "<one line>",
      "factor_reasoning_faithful": "PASS",
      "factor_reasoning_faithful_reason": "<one line>"
    }
  ]
}
```

Each verdict MUST be `"PASS"` or `"FAIL"` (uppercase). A missing factor, key or other value is invalid.
