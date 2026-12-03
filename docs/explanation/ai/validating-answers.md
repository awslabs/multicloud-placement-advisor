# Validating Your Answers

How the AI checks each answer while you take the assessment: what it reads, what it decides, how its decision is checked, and what you see. This happens every time you click **Validate & Continue**.

Part of [How the AI Is Used](./how-the-ai-is-used.md).

---

## Words used in this guide

- **Severity test** — the question's description of what a Small, Medium and Large case looks like, and what an answer must state to show each.
- **Knowledge file** — the reference material for one question: its severity test, its findings, and any organisational knowledge.
- **Finding** — a known pattern in the knowledge file, such as a particular kind of lock-in, with an ID like `WCQ005-M4`.
- **Organisational knowledge** — findings your organisation adds about its own workloads. Every question has a section for it, empty as shipped.
- **Entry** — one provider's details in a decision answer, or the whole answer for a workload question.

---

## In short

The check runs in two passes:

1. **Pass 1 decides.** For each entry, the AI decides whether it states enough to place it in one tier, and which tier. It must quote your words and name the part of the severity test they meet.
2. **Pass 2 asks.** If an entry does not have enough detail, the AI writes follow-up questions asking for exactly what is missing.

The tier Pass 1 gives is kept for the requirements and gravity your answer creates; the analysis sets the score inside it. Factors are judged separately: the analysis gives each factor its own tier (see [Sizing factors](./sizing-factors.md)).

---

## What the AI reads

- the question;
- your current and target providers;
- your answer: each provider's details separately, for a decision question;
- for Pass 1: the question's severity test, your organisation's knowledge, and the title and one-line synopsis of each finding;
- for Pass 2: the whole knowledge file, and the gap Pass 1 found.

It is not given your workload name or description, or your driver priorities.

An answer under 10 characters is not sent to the AI. You are asked to provide more detail.

---

## Pass 1: does the answer have enough detail?

### What the AI decides

For each entry:

- whether it states enough to place it in **one** tier;
- whether it states every fact the severity test lists as **required**, even one that does not change the tier;
- if it does, the **tier** (Small, Medium or Large), the **finding** it matches, and the **evidence**;
- if it does not, the **gap**: what is missing.

A decision answer passes only when **every** provider you named has enough detail. One vague provider entry holds the whole answer back.

### How organisational knowledge is used

Organisational knowledge can help the AI recognise your workload, but it never stands in for your answer. It can fill in a fact only when that does not change the tier, and the condition that decides the tier must come from your own words.

### The checks on its decision

For each entry the AI calls sufficient, the tool checks in code:

- the **quote** is your own words: at least three consecutive words copied from that entry;
- it **names the criterion** the quote meets;
- the tier is the one that criterion belongs to.

If a check fails, the AI is asked again with the failures listed, up to 2 attempts in all; if its response could not be used at all (cut off, or a required field missing), the retry says why. An entry whose claim still fails the checks is treated as not having enough detail.

---

## Pass 2: the follow-up questions

### What Happens

When an answer does not have enough detail, the AI writes follow-up questions, each up to 500 characters. They cover every provider entry that is missing detail, and ask for the specific fact the severity test needs to settle the tier.

The AI bases each question on the knowledge file: on your organisation's own findings, on the question's findings, or on general knowledge. It asks for the fact without leading you to an answer. A question tagged with a finding that is not in the knowledge file is shown as general knowledge.

### What You'll See

"Please add these details to your answer, in your own words:", the follow-up questions, and a reminder that the answer is checked on its own. Each question has a badge for its source: **ORG-KB**, **EXT-KB**, **MIXED-KB** or **AI-DERIVED**.

- **Validate & Continue** checks your edited answer. Add the details as a full sentence first.
- **Continue without validation** keeps the answer as it is, unvalidated. It is sized later by a fixed calculation, as below.

---

## When you change an answer

An answer you change, or type for the first time, is not validated until you check it or continue without validation. While the question you are on has such an answer, you cannot go back, jump to another question with the progress bar, or save your scenario. If you try, you see **Your answer is not validated**, with the two ways forward:

- **Validate & Continue** — check the answer now.
- **Continue without validation** — keep the answer unvalidated, as above. Its earlier check result, if it had one, is dropped, so the answer is sized by the fixed calculation, not by a tier from the text it replaces.

While the check runs, the answer is locked, so the tier it gives always belongs to the text you see. The answer unlocks when the check asks for more detail or fails.

While an answer is not validated, its cell on the progress bar is grey, as for a question not answered. Select one, then go back, jump or save again.

---

## When the check itself fails

If the AI's output cannot be used after its attempts, or the call fails, you see **This answer could not be checked**, with:

- **Retry check** — run the check again;
- **Continue without validation** — keep the answer unvalidated. It shows amber on the progress bar, is sized later by a fixed calculation (the Rank-Order Centroid method) instead of the AI, and is marked ⚠ in Review & Adjust.

---

## When you upload a scenario

The answers in an uploaded scenario are checked the same way on the **Scenario Validation** page. There you can **Retry failed checks**, **Continue without validation**, or **Provide Clarifications** for answers that need more detail. See the [User Guide](../../guides/user-guide.md#path-b-upload-a-scenario).

---

## How you review it

- **During the questions:** the progress bar shows every answer as checked, or answered with no details to check (green, ✓), continued without validation (amber, !), or not answered (grey).
- **Before the analysis:** **Get Findings** is enabled only when no question is grey. Once it is, the line under it counts the amber answers: "AI cannot score unvalidated answers, they get fixed ROC values instead: N not validated", with an ⓘ that explains the Rank-Order Centroid method.
- **In Review & Adjust:** every tier and value the analysis built on your validated answers appears with its severity tiers, and you can change it, along with any value from an answer you did not validate.

---

## How it is tested

The questioning eval sends each question a series of answers, from vague to fully detailed, and checks where the AI decides an answer has enough detail, the tier it gives, and the quality of its follow-up questions. See [Staircases: how the questioning eval checks sufficiency](../../testing/how-the-tool-is-tested.md#staircases-how-the-questioning-eval-checks-sufficiency).

---

## Related documentation

- [User Guide](../../guides/user-guide.md#stage-2-assessment) — the Assessment page
- [Multicloud Readiness](../readiness.md) and [Gravity](../gravity.md) — what the tier is used for
- [How the AI Is Used](./how-the-ai-is-used.md) — the other AI tasks
- [Knowledge Files](../knowledge-files.md) and [Customising Knowledge Files](../../guides/customising-knowledge-files.md) — what the AI reads, and how to change it
