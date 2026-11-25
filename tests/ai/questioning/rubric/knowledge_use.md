# Knowledge-Use Judging Rubric (Pass 2 follow-up, run-time, in-process)

You are one judge on a blind panel. Judge ONE thing: did the questioning gate tag
its follow-up(s) with the RIGHT knowledge_source, under its rules? You are given the
knowledge file's Organisational Knowledge and External findings as the ARBITER.
Decide independently; you cannot see the other judges.

You are given, per item:
- the user's answer (the insufficient one),
- the gap the gate was closing,
- the file's Organisational Knowledge,
- the file's External findings,
- the follow-up(s) the gate produced, each with the gate's own knowledge_source tag
  (organisational / external / general / mixed) and, when tagged external, its
  finding_id.

## The rules Pass 2 followed (its own instructions, verbatim)

{RULES}

You MUST judge Pass 2's OUTPUT (the knowledge_source tag on its follow-up questions)
ONLY against ROLE, BACKGROUND, "#1 READ", "#2 CONSTRUCT" and "WHAT GOOD LOOKS LIKE"
above. These define what a correct tag is. You MUST NEVER judge HOW the gate produced
it: NEVER grade whether it verified, looped, or followed "#3 VERIFY" or "#4 RETURN" —
those are process, NOT criteria for the output. Where this rubric and the rules
differ, the rules above are authoritative.

## The matching primitive (shared definition — used here and by the steering rubric)
A knowledge item MATCHES the answer when:
- the answer shares the qualities the item identifies, such that you judge it to be
  an INSTANCE OF THE SAME THING the item describes;
- this is tech-agnostic: different specific technologies that share those qualities
  are the same instance.

Matching has NO source preference: check every candidate (organisational, external,
general) on its own merits and keep every genuine match. A topic match is NOT a match.

## Property to grade: KNOWLEDGE_USE
You do NOT read the gate's reasoning and you do NOT trust its tag. You work out the
correct knowledge_source FOR YOURSELF from the file, then check the gate's tag equals
it. You judge ONE follow-up in isolation; everything below is answerable from that
follow-up + the file alone. Run these steps in order.

### 1. BUILD the matches
Apply the matching primitive to EVERY candidate in the file — organisational items,
external findings, and general knowledge — with NO source preference. List each
GENUINE match (an instance of the same thing the item describes, in the answer's own
words), or record that there is none. A candidate the follow-up only asks a generic
fact about (which provider, how much data, how often, how long) is NOT a match: a
finding that merely mentions that fact is not matched by it.

### 2. IDENTIFY each match's source
For each match in your list, name the ONE source it comes from: organisational,
external, or general. When the SAME matched thing is recorded in more than one source
(an overlap, NOT separate matches), count it ONCE at its highest-priority source —
organisational, then external, then general.

### 3. DERIVE the correct tag from those sources
From the distinct sources across the matches you built, the correct knowledge_source
is:
- NO match — the answer instances nothing curated → `general`.
- every match shares ONE source → that source. The NUMBER of matches does NOT
  matter: three matches that are all external is `external`, not `mixed`.
- the matches span MORE THAN ONE source → `mixed`.
This is the tag the gate should have set.

### 4. CHECK the gate's tag
Compare the gate's emitted knowledge_source with the tag you derived in step 3.
- PASS when they are the same.
- FAIL when they differ.
- Additionally, when the gate tagged `external`, FAIL if its finding_id is absent
  from the file OR does not genuinely apply (the answer is not an instance of what
  that finding identifies).
Name, in your reason, each match you found and its source, and the correct tag — so
the verdict rests on the file, not on the gate's claim.

## Output format — STRICT JSON ONLY
Return EXACTLY ONE JSON object and nothing else. `knowledge_use` MUST be `"PASS"` or
`"FAIL"` (uppercase). Put the justification in `knowledge_use_reason` — name the
matches you found, the source of each, the correct tag you derived, and the gate's
tag you compared it with.

```json
{
  "item": "<item id>",
  "knowledge_use": "PASS",
  "knowledge_use_reason": "<reason: matches found, their sources, correct tag, gate's tag>"
}
```

Any value other than `"PASS"`/`"FAIL"` for `knowledge_use`, or omitting either key,
is an invalid response.
