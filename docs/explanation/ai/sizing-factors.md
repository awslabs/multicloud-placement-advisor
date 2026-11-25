# Sizing Factors

How the AI decides how far each of your validated Yes answers moves each readiness factor. This runs when you finish the questions, as part of the analysis, at the same time as [Finding requirements](./finding-requirements.md) and [Scoring gravity](./scoring-gravity.md).

Part of [How the AI Is Used](./how-the-ai-is-used.md). Where the values go next is in [Multicloud Readiness](../readiness.md).

---

## Words used in this guide

- **Factor** — one of the characteristics of the workload, such as Portability or Data Gravity.
- **Pair** — one Yes answer and one factor it can move. An answer that can move three factors makes three pairs.
- **Magnitude test** — a factor's written description of what a Small, Medium and Large case looks like, and the criteria an answer must meet to affect the factor.
- **Statement** — one sentence of your answer. Your answer is split into numbered statements so the AI can point at your exact words.

---

## In short

For each pair, the AI first decides whether your answer is **linked** to the factor at all. If it is, it judges the answer against the factor's magnitude test, picks a **tier**, and gives a **value** inside that tier's band. It points at the statements in your answer that show it.

The direction (whether the answer raises or lowers the factor) is fixed by the configuration. The AI only sets the size.

---

## What the AI reads

- each validated Yes answer with details, split into numbered statements;
- each factor the answer can move: its definition, its magnitude test, and its examples (the shipped Example Responses with your organisation's examples), with the tier bands;
- the factor's criteria as a numbered list, each split into its primary fact and any secondary facts (see [Knowledge Files](../knowledge-files.md#how-the-ai-links-an-answer-to-a-factor));
- for criteria that need a second fact, your other answers that the factor considers.

Answers you did not validate, and a Yes with no details, are not sent: they are sized by a fixed calculation instead. No answers are never sized by the AI: a No that raises a factor gets the top of the factor's Large band.

There is one call per factor, which judges all of that factor's answers together, and the calls run at the same time.

---

## What the AI decides

### Is the answer linked to the factor?

To link a pair, the AI names the factor criterion your answer meets and points at the statements that show it. Some criteria need a second fact, which can come from this answer or from another of your answers the factor considers. If any fact the criterion needs is not supported, the pair is **not linked** and adds nothing to the factor.

### How far does it move the factor?

For a linked pair, the AI returns:

- a **tier**: the tier of the criterion your answer meets;
- whether the case sits **low**, in the **middle** or **high** in that tier;
- a **value** inside the tier's band;
- the statements it rests on, and its reasoning.

### Factors that compare providers

Some factors ask whether the organisation can do something **equally well on every target provider**: as shipped, Multicloud Maturity, Multicloud Skills and Controls Maturity. For these, on a decision question, the AI sees your answer for every target provider and your current provider. A target the answer does not select counts as a No. The AI judges how uneven the providers are, and sizes that imbalance. Each of these factors' magnitude tests has a **Balance across targets** section that says how.

### Why the factor's tier can differ

The factor's tier is judged on its own. It can differ from the tier your answer was given when you validated it, because each factor asks a different question of the same answer.

---

## The checks on its output

- **The evidence is your words.** The AI returns statement numbers and quotes the words that state each fact. The tool checks each number belongs to that pair's answer, that each quote is copied word for word from the statements it cites (separate passages may be joined with "...", each at least 3 words), and builds the evidence from your own sentences.
- **The tier is the criterion's tier.** The AI must choose one of the factor's criteria, and the tier it returns must be that criterion's tier.
- **Every pair gets a result.** A missing pair, a missing link decision, an unknown criterion or tier, a statement number that is not the answer's, or a missing value is a failed check.
- **The value stays in range.** It is kept inside the tier's band, and inside the part of the band that matches low, middle or high. The method is in [Calculation Methods](../../reference/calculation-methods.md#in-band-placement).

If a check fails, the call is made again with the failed checks listed, up to 3 attempts in all as shipped; if a response could not be used at all, the retry says why. Pairs that already passed keep their result.

---

## When it fails

If a pair still fails its checks, or a call fails or runs out of time, **the whole analysis fails**. It shows the cause and offers **Retry analysis**. No default value is filled in and no partial result is shown.

---

## How you review it

In Review & Adjust, under **Readiness**, **Factors**: click a factor, then a question, to see the tier, the value, and the AI's reasoning.

- **Change a value.** The tier follows it, and a box appears for your reason.
- **Link** a pair the AI did not link: choose a tier and value, and give your reason.

Each pair shows a **Link assessment**: **Linked**, **Not linked**, **Linked by you**, **Neutral** (the question is configured as neutral for your answer, so only Model Configuration can change it) or **Not a candidate**.

See [Multicloud Readiness](../readiness.md#factors).

---

## How it is tested

The analysis eval runs each reference scenario through the live AI, and a panel of judge models checks every factor decision: whether the link decision, the tier and the value are justified by your answer. See [How the Tool Is Tested](../../testing/how-the-tool-is-tested.md#how-the-live-ai-evals-judge-the-ai).

---

## Related documentation

- [Multicloud Readiness](../readiness.md) — what happens to the factor values
- [Calculation Methods](../../reference/calculation-methods.md) — in-band placement and the fixed calculation for unvalidated answers
- [How the AI Is Used](./how-the-ai-is-used.md) — the other AI tasks
