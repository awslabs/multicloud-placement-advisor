# Scoring Gravity

How the AI decides how strongly each answer ties the workload to each provider. This runs when you finish the questions, as part of the analysis, at the same time as [Sizing factors](./sizing-factors.md) and [Finding requirements](./finding-requirements.md).

Part of [How the AI Is Used](./how-the-ai-is-used.md). Where the scores go next is in [Gravity](../gravity.md).

---

## Words used in this guide

- **Link** — one answer naming one provider. An answer naming AWS and GCP makes two links.
- **Severity test** — the question's description of what a Small, Medium and Large tie look like.
- **Validated tier** — the tier each provider's details were given when you validated the answer.

---

## In short

For each link, the AI gives a **score** for how strong the tie is. It stays inside the band of the provider's validated tier, and it must quote that provider's details to support it.

---

## What the AI reads

- each validated decision answer, with each provider's details separately;
- the question's severity test;
- each provider's validated tier;
- whether the question is the concentration question;
- the other providers on the same answer that were validated in the same tier. The AI may compare with them only to place the score inside the tier.

It is not shown your driver priorities: priorities are applied afterwards, in the calculation. A link from an answer you did not validate is not sent: it gets a fixed score instead.

There are one or more calls per question group, never splitting a question, and the calls run at the same time.

---

## What the AI decides

For each link:

- whether the tie sits **low**, in the **middle** or **high** in its validated tier;
- a **score** inside the tier's band;
- the **quote** from that provider's details the score rests on, and its reasoning.

The tier itself is not the AI's choice here: it was decided when you validated the answer.

---

## The checks on its output

- **The quote is that provider's words.** It must appear in the details you gave for that provider, not another's. Its reasoning may mention another provider only to place the score inside the tier.
- **Every link gets a result.** A missing link or score is a failed check.
- **The score stays in range.** It is kept inside the tier's band, and inside the part of the band that matches low, middle or high. The method is in [Calculation Methods](../../reference/calculation-methods.md#in-band-placement).

If a check fails, the call is made again with the failed checks listed, up to 3 attempts in all as shipped; if a response could not be used at all, the retry says why. Links that already passed keep their score.

---

## When it fails

If a link still has no verified score, or a call fails or runs out of time, **the whole analysis fails**. It shows the cause and offers **Retry analysis**. No default score is filled in and no partial result is shown.

---

## How you review it

In Review & Adjust, under **Provider Gravity**, click a provider, then a question. You see your answer, the severity tiers with the tier marked, a slider from 0 to the top of the Large band, labelled with the Small, Medium and Large bands in use, and **How is this calculated?**.

- **Change a score.** The tier follows it, and a box appears for your reason.
- **Set a score to 0** to remove that provider's gravity on that question.

See [Gravity](../gravity.md#3-review-and-adjust).

---

## How it is tested

The analysis eval runs each reference scenario through the live AI, and a panel of judge models checks every gravity score: that the score is justified, that it uses only that provider's facts, and that its reasoning is faithful to your answer. See [How the Tool Is Tested](../../testing/how-the-tool-is-tested.md#how-the-live-ai-evals-judge-the-ai).

---

## Related documentation

- [Gravity](../gravity.md) — how the scores become each provider's gravity
- [Validating your answers](./validating-answers.md) — where each provider's tier comes from
- [How the AI Is Used](./how-the-ai-is-used.md) — the other AI tasks
