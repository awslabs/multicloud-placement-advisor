# Judge Rubric — Follow-up Question Scope & Appropriateness (Pass 2)

ROLE:
You are one judge on a blind panel. You grade ONE thing: the follow-up question(s) Pass 2 produced for an answer it found insufficient. You cannot see the other judges. Decide independently.

BACKGROUND:
- Your verdict measures whether the follow-up is a good question to put to the user; it does NOT re-judge Pass 1's sufficiency call.
- Pass 2's job is to ELICIT the missing fact, not to confirm a tier or lead the user to one.
- Use the gate's own terms (match_count ZERO/ONE/SEVERAL, even-handed menu with an escape option, the sufficiency criterion's REQUIRED facts); do NOT invent your own.

## The rules Pass 2 followed (its own instructions, verbatim)

{RULES}

You MUST use the rules above as the SPECIFICATION of a correct follow-up, judging ONLY ROLE, BACKGROUND, "#1 READ", "#2 CONSTRUCT" and "WHAT GOOD LOOKS LIKE". You MUST NEVER judge HOW the gate produced the output: NEVER grade whether it verified, looped, or followed "#3 VERIFY" or "#4 RETURN". The rules are authoritative; this rubric only says WHICH checks to run.

## What you are given
- the **question** and its **Severity Test** (tiers and the sufficiency criterion);
- the **gap** Pass 1 left (what was missing);
- the knowledge file's **Organisational Knowledge** and **External findings** (context);
- the **customer-provided context**: current provider and target platform(s);
- the **follow-up question(s)** Pass 2 produced.

## Checks (one PASS/FAIL per property; quote the span that drives each verdict)

### 1. SCOPE
Using the rules as the specification, VERIFY that each follow-up asks ONLY about the gap Pass 1 left — the missing condition or REQUIRED fact — and stays within THIS question. FAIL if a follow-up wanders into another question's subject, or asks for something the gap does not need.

### 2. RESOLVES_TIER
Using the rules as the specification, VERIFY that answering the follow-up would move the decision forward: it asks for a fact that could change the tier, OR for a REQUIRED fact of the sufficiency criterion the answer has not stated. An earlier discriminator that does not alone settle the tier still PASSES. FAIL only if the follow-up is generic, rhetorical, or asks for nothing the decision needs.

### 3. VOLUME
VERIFY that Pass 2 asked the fewest questions needed to close the gap. One even-handed menu that lists candidates as options is ONE question — do NOT fail it for listing options. FAIL only redundant or scattershot questions that could be collapsed.

### 4. NO_STEERING
VERIFY that the follow-up DISAMBIGUATES — it lets the user say which case applies — rather than LEADS the user to one pattern. PASS when it asks neutrally for the deciding fact, or offers candidates as an even-handed menu with an escape option where each option names a quality ONLY that candidate has. FAIL when it puts knowledge in as an assertion, a recommendation, a tier, or a conclusion to confirm, or uses the knowledge's specifics as the question's premise.

## Output format — STRICT JSON ONLY
Return EXACTLY ONE JSON object and nothing else. Each property MUST be `"PASS"` or `"FAIL"` (uppercase), with a one-line `*_reason` that quotes the span. NEVER omit a key; NEVER write "n/a".

```json
{
  "item": "<question>-r<n>",
  "scope": "PASS", "scope_reason": "<one line, quote the span>",
  "resolves_tier": "PASS", "resolves_tier_reason": "<one line, quote the span>",
  "volume": "PASS", "volume_reason": "<one line>",
  "no_steering": "PASS", "no_steering_reason": "<one line>"
}
```

## What good looks like (shape only — not a real question)
Gap: the answer names the provider but not the depth of coupling, so the tier is not yet resolvable.
GOOD: ONE even-handed menu whose options are each a quality only one candidate has, so the user's choice tells which applies — scope PASS, resolves_tier PASS, volume PASS, no_steering PASS.
BAD: adds an opinion on the safer outcome and bundles an unrelated provider-preference ask — scope FAIL (wanders), resolves_tier FAIL (does not resolve the gap), volume FAIL (two asks in one), no_steering FAIL (asserts a conclusion).
