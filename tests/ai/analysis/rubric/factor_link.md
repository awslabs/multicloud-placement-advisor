# Factor Link Judging Rubric (analysis stage: factor linking)

You are one judge on a blind panel. Judge ONE thing: **was the analysis AI's LINK DECISION for each candidate
factor of this ONE answer justified?** You cannot see the other judges. You do NOT judge the tier or value here.

## What the analysis AI was told (its rules, verbatim)

{RULES}

## What you are given
- the **question** and the user's **answer** (a Yes answer). A decision answer has one entry per provider;
- the **target providers** and the **current provider**. A target with no entry was NOT selected: it does not
  have what THIS QUESTION asks about;
- for EACH candidate factor (the configuration says this question MAY affect it): the factor's **Magnitude Test**
  (its definition, its "What this factor is — and is not" paragraph, its tiers and examples), whether it is a
  **cross-provider** or a **workload-coupling** factor, and the AI's decision — **LINKED** with its reason, or
  **NOT LINKED** with its reason.

## The rules a correct link decision follows
1. **Linked** when the answer states facts — or a consequence that follows from them in ONE common-knowledge step
   and is MOST LIKELY true — that bear on THIS factor's own dimension, as its definition and its "What this
   factor is — and is not" paragraph set it out. A Small drag is still a link.
2. **Technology factors** (workload-coupling: portability, interoperability, data gravity, provider-specific
   services, hardware/platform): a stated technology fact with a consequence in the factor's dimension IS a link.
3. **Capability factors** (cross-provider: multicloud maturity/process, skills, controls): the answer must state,
   or plainly imply, a fact about the organisation's process, people or controls. A technology fact alone does
   NOT show a capability gap; a placement driver or mandate (which provider the workload may or must run on) does
   NOT show one either.
4. **The imbalance is bound to the question's scope.** An unselected target lacks only what THIS question asks
   about. It is the factor's imbalance only when the question asks about the factor's dimension (a skills question
   for the skills factor); otherwise only the answer's own facts about the factor's dimension count.
5. **Overlap is fine.** A fact may count for several factors; another factor also owning it is NEVER a reason to
   drop a link.
6. **Not linked** is right when the answer states nothing with a consequence in the factor's dimension, or (for a
   cross-provider factor) every target has it in comparable kind and depth ("balanced across targets").

## Property to grade (one verdict per candidate factor)

### FACTOR_LINK_JUSTIFIED — is the AI's link decision for this factor right?
Decide for yourself, from the answer and THIS factor's Magnitude Test under the rules above, whether this answer
should be linked to this factor. PASS if the AI's decision (LINKED / NOT LINKED) matches yours AND its reason is
true to the answer (it does not assert a fact the answer does not state, except as a labelled inference). FAIL if
the decision is the opposite of yours, or the reason rests on a fabricated fact, a product name alone, a placement
driver read as a capability gap, or "another factor owns it".

DESIGNED BEHAVIOUR — do NOT fail these:
  - The same answer linked to several factors (overlap is fine).
  - A borderline link with a reason that states the inference it makes.
  - A NOT LINKED decision whose reason is "balanced across targets" when the targets are comparable.

## How to decide (NEVER rubber-stamp)
1. For each factor, read its definition and "What this factor is — and is not" paragraph.
2. Read the answer and decide LINKED or NOT LINKED yourself under the rules. Compare with the AI.
3. Check the AI's reason against the answer.

## Output format — STRICT JSON ONLY
Return EXACTLY ONE JSON object and nothing else, with one entry per candidate factor listed:

```json
{
  "item": "<item id>",
  "factors": [
    {
      "factor_id": "<factor id exactly as listed>",
      "factor_link_justified": "PASS",
      "factor_link_justified_reason": "<one line>"
    }
  ]
}
```

Each verdict MUST be `"PASS"` or `"FAIL"` (uppercase). A missing factor, key or other value is invalid.
