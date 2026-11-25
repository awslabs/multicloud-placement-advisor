# Finding Requirements

How the AI finds the technical requirements your answers show, and how difficult each one is. This runs when you finish the questions, as part of the analysis, at the same time as [Sizing factors](./sizing-factors.md) and [Scoring gravity](./scoring-gravity.md).

Part of [How the AI Is Used](./how-the-ai-is-used.md). How difficulty then lowers your driver scores is in [Multicloud Readiness](../readiness.md#when-you-click-accept-and-continue).

---

## Words used in this guide

- **Requirement** — an entry in a fixed library of technical challenges a multicloud workload can face, such as running on two or more providers or meeting a regulation. Each has a description, examples, the conditions that make it apply (its **activation criteria**), the drivers it affects, and **tier bands**: the score range for a Small, Medium and Large case of it.
- **Link** — a connection between a requirement and one of your Yes answers that shows it applies.
- **Validated tier** — the Small, Medium or Large tier your answer was given when you validated it.

---

## In short

The AI reads your Yes answers against every requirement, decides which answers show a requirement applies, and scores each link inside the band of the answer's validated tier. A requirement's **difficulty** is its highest link score.

---

## What the AI reads

- in Pass 1: each requirement's description, examples and activation criteria, and each Yes answer;
- in Pass 2: also each answer's validated tier and the evidence for it, the question's severity test, and the requirement's tier bands.

It is not shown your driver priorities.

---

## What the AI decides

The task works in two passes.

### Pass 1: link answers to requirements

For each requirement, separately and in parallel (up to 8 calls at a time as shipped), the AI judges every Yes answer and decides which show the requirement applies. For each link it gives:

- a quote from your answer;
- the condition the quote meets;
- a short justification.

### Pass 2: check and score

One more call reviews every proposed link. For each one it first writes a critique and decides whether the link is valid. For each valid link it then:

- keeps the answer's **validated tier**;
- says whether the case sits low, in the middle or high in that tier;
- picks a **score** inside this requirement's band for that tier.

Different requirements can have different bands, so the same answer can score differently for two requirements.

### The requirement's difficulty

A requirement's **difficulty** is the **highest** score among its links, and its tier is that link's tier. A requirement with no link does not apply and scores 0.

---

## The checks on its output

The tool checks the result in code:

- **The quote is your words.** It must appear in your answer, ignoring case and punctuation. Each quoted passage must be at least 3 words and come from one answer. For a question with providers, each passage must come from one provider's details; a quote can join passages with "…".
- **The tier is the validated tier,** whatever the AI returned.
- **The score stays in range.** It is kept inside the tier's band, and inside the part of the band that matches low, middle or high.
- **Every link is justified.** A link with an empty critique, or one the critique marks invalid, is dropped.
- **Every fact is cited.** A requirement whose reasoning uses facts from an answer it does not cite is refused.

In Pass 1, a link whose quote is not your words is retried with that failure listed, up to 3 attempts in all as shipped; a link still failing after the last attempt is not proposed, and a link verified on any attempt is kept. If a Pass 2 check fails, the call is repeated with the failed checks listed, up to 3 attempts in all as shipped. A repeat runs only if there is enough time left in the analysis. If no attempt passes every check, the analysis fails (see below).

### Answers you didn't validate

For an answer you continued without validating, the AI decides only whether it is linked. Its tier and score come from the Rank-Order Centroid (ROC) method, using how many findings the question's knowledge file lists under each tier, and this requirement's bands. These links are marked ⚠ in Review & Adjust. The method is in [Calculation Methods](../../reference/calculation-methods.md).

---

## When it fails

If checks still fail, or a call fails or runs out of time, **the whole analysis fails**. It shows the cause and offers **Retry analysis**. No default difficulty is filled in and no partial result is shown.

---

## How you review it

### Why each answer is linked or not

Every Yes answer gets a **link assessment** for every requirement:

- **Linked** — the critique from Pass 2, saying why the answer meets the requirement.
- **Not linked** — which step decided it:
  - the **link step** found the answer does not meet the requirement;
  - the **critique step** refused a proposed link, and its critique says why;
  - a **code check** refused the link, for example because its quote is not your answer's own words.

### In Review & Adjust

Under **Readiness**, **Requirements**, every requirement has a tile. An applicable one shows its difficulty; the others are grey at 0. Click a requirement, then a question, to see its **Link assessment**: **Linked**, **Not linked**, **Not a candidate** (you did not answer Yes: requirements are linked only from Yes answers), **Linked by you** or **Unlinked by you**.

For a linked question you also see the severity tiers, the rationale, **How is this calculated?** and a slider from 0 to the top of the Large band, labelled with the Small, Medium and Large bands in use. You can:

- **change a score** — the tier follows it, and a box appears for your reason;
- **Unlink** a question that doesn't show the requirement applies;
- **Link** a question the AI missed — it starts as **Not Set**, and you must choose a level;
- **make a ⚠ link your own** by changing its score or its reason; its ⚠ goes.

The section's accept button is available once no link is Not Set. While any ⚠ link is left, it reads **Accept unvalidated requirements** and is amber: clicking it keeps those links as they are. Once none are left, it reads **Accept requirements**.

### On the Results page

Under each driver in **Driver Readiness**, **Requirement Links** lists each question linked to the driver's requirements, with its tier, score and link assessment. Links the analysis proposed and then refused are listed too, each with its reason.

---

## How it is tested

The analysis eval runs each reference scenario through the live AI, and a panel of judge models checks every requirement link: whether it is valid, whether its score is justified, and whether its reasoning is faithful to your answer. See [How the Tool Is Tested](../../testing/how-the-tool-is-tested.md#how-the-live-ai-evals-judge-the-ai).

---

## Related documentation

- [Multicloud Readiness](../readiness.md) — how difficulty lowers the driver scores
- [Calculation Methods](../../reference/calculation-methods.md) — the formulas and their sources
- [Configuring the Scoring Model](../../guides/model-configuration.md) — requirement tier bands and the difficulty settings
- [How the AI Is Used](./how-the-ai-is-used.md) — the other AI tasks
