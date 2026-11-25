# Your Workload Details

What the details you give on the **Workload Context** page do: which parts of your results each one affects, and why it matters to get them right.

This is the first step of every assessment, and the first step in [Multicloud Readiness](./readiness.md), [Gravity](./gravity.md) and [How the AI Is Used](./ai/how-the-ai-is-used.md). How to fill the page in is in the [User Guide](../guides/user-guide.md#stage-1-workload-context).

---

## Words used in this guide

- **Readiness** — how ready the workload is to run on more than one provider, judged on its own merits.
- **Gravity** — the pull your answers create towards a provider.
- **Driver** — one of five things you care about: Performance, Cost, Resilience, Compliance & Regulatory, and Vendor Lock-in Avoidance.
- **Migration complexity** — how hard it would be to move the workload off its current provider.

---

## In short

| Detail | Readiness | Gravity | The AI |
|---|---|---|---|
| **Workload name and description** | — | — | — |
| **Current provider** | Compared with your targets when the AI sizes the factors that compare providers | Can have gravity; its gravity is the **leaving cost** used in migration complexity | Is told it when checking your answers and sizing factors |
| **Target providers** | Compared when the AI sizes the factors that compare providers | The providers that are compared and ranked | Checks and scores your answers for each of them |
| **Strategic priorities** | Weight each driver in the overall readiness score | Weight the gravity each answer creates | — |

The sections below follow the page from top to bottom.

---

## Workload information

### What it does

The **name** and **description** identify the workload. They appear in the files you save and on the PDF report. The AI does not use them: everything it judges comes from your answers to the questions.

### Why does this matter?

Describe the workload in your answers, not only in the description. An answer the AI cannot read on its own gets follow-up questions, however much the description says.

---

## Current provider

### What it does

The **current provider** is where the workload runs today: one provider from the current-provider list (AWS, Azure, GCP, On-Premises or Not Deployed), or one you name with **Other**. The name of the provider you select, or the name you type, is shown wherever the provider appears, in the PDF report too.

- **Gravity.** If your current provider is also a target, it is ranked like any target. If it is not, it can still have gravity on the leaving-cost questions, but it is not ranked. Its gravity from the leaving-cost questions is the **leaving cost**: how strongly the workload is tied to where it is.
- **Migration complexity.** The leaving cost and your readiness score together give migration complexity: how hard it would be to move off the current provider. With **Not Deployed**, migration complexity is **Not applicable**.
- **The questions.** If your current provider is not one of your targets, the questions that count towards the leaving cost also list it as "(current)", so you can answer for it.
- **The AI** is told your current and target providers when it checks each answer, and when it sizes the factors that compare providers.

### Why does this matter?

Name the current provider accurately. Migration complexity measures the move off that provider, so the wrong one measures the wrong move.

---

## Target providers

### What it does

The **target providers** are the providers the tool compares: at least two and at most six. You choose them from the target list (AWS, Azure, GCP and On-Premises), and you can add any number of others by name with **Other providers**. A name you type may not stand for a provider in either list, so `Google` is refused because GCP is there. For each decision question you answer Yes, you say which targets it applies to and give details for each.

- **Gravity.** Only targets are ranked. The highest-gravity provider in the Findings Summary is always a target.
- **The AI** checks and scores your answer for each target you name, separately.

Target providers do not enter the readiness formula. But some factors ask whether the organisation can do something equally well on every target, such as Multicloud Skills. When the AI sizes those, it compares your answers across all your targets and your current provider, and a target an answer does not name counts as a No. See [Sizing Factors](./ai/sizing-factors.md#factors-that-compare-providers).

### Why does this matter?

Choose the providers you are really considering. A provider that is not a target cannot be the highest-gravity provider, however strongly your answers point to it.

---

## Strategic priorities

### What it does

There is one slider per driver, from 1 (low) to 5 (high). Each starts at 3.

- **Readiness.** The overall readiness score is the average of the five driver scores, weighted by your priorities. A priority does not change that driver's own score.
- **Gravity.** Each answer's gravity is shared among the drivers its question affects, in proportion to your priorities. A tie that matters to a high-priority driver creates more gravity.

### Why does this matter?

Choose priorities honestly. If every driver is 5, nothing stands out, and the results describe no particular preference.

---

## Related documentation

- [User Guide](../guides/user-guide.md) — filling in the Workload Context page
- [Multicloud Readiness](./readiness.md) — how priorities weight the readiness score
- [Gravity](./gravity.md) — how providers and priorities shape gravity
- [How the AI Is Used](./ai/how-the-ai-is-used.md) — what the AI reads and decides
