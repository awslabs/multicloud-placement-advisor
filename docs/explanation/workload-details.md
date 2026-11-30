# Your Workload Details

What the details you give on the **Workload Context** page do: which parts of your results each one affects, and why it matters to get them right.

This is the first step of every assessment, and the first step in [Multicloud Readiness](./readiness.md), [Gravity](./gravity.md) and [How the AI Is Used](./ai/how-the-ai-is-used.md). How to fill the page in is in the [User Guide](../guides/user-guide.md#stage-1-workload-context).

---

## Words used in this guide

- **Readiness** — how ready the workload is to run on more than one provider, judged on its own merits.
- **Gravity** — the pull your answers create towards a provider.
- **Driver** — one of five things you care about: Performance, Cost, Resilience, Compliance & Regulatory, and Vendor Lock-in Avoidance.
- **Migration complexity** — how hard it would be to move the workload off its current provider.
- **Provider id** — the short code the tool keeps a provider's scores and results by, such as `aws` or `digitalocean`. It is built from the provider's name.

---

## In short

| Detail | Readiness | Gravity | The AI |
|---|---|---|---|
| **Workload name and description** | — | — | — |
| **Current provider** | Compared with your targets when the AI sizes the factors that compare providers | Can have gravity; its gravity is the **leaving cost** used in migration complexity | Is told it when checking your answers and sizing factors |
| **Target providers** | Compared when the AI sizes the factors that compare providers | The providers that are compared and ranked | Checks and scores your answers for each of them |
| **Strategic priorities** | Weight each driver in the overall readiness score | Weight the gravity each answer creates | — |

A provider name you type under **Other** is checked so it does not repeat a provider already offered (see [Provider names you type](#provider-names-you-type)).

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

The **current provider** is where the workload runs today. Select a listed provider, On-Premises, Not Deployed, or **Other** to enter a name (see [Provider names you type](#provider-names-you-type)). The name of the provider you select, or the name you type, is shown wherever the provider appears, in the PDF report too.

- **Gravity.** If your current provider is also a target, it is ranked like any target. If it is not, it can still have gravity on the leaving-cost questions, but it is not ranked. Its gravity from the leaving-cost questions is the **leaving cost**: how strongly the workload is tied to where it is.
- **Migration complexity.** The leaving cost and your readiness score together give migration complexity: how hard it would be to move off the current provider. With **Not Deployed**, migration complexity is **Not applicable**.
- **The questions.** If your current provider is not one of your targets, the questions that count towards the leaving cost also list it as "(current)", so you can answer for it.
- **The AI** is told your current and target providers when it checks each answer, and when it sizes the factors that compare providers.

### Why does this matter?

Name the current provider accurately. Migration complexity measures the move off that provider, so the wrong one measures the wrong move.

---

## Target providers

### What it does

The **target providers** are the providers the tool compares: at least two and at most six. Choose from the target list or enter additional names under **Other providers**, within the same limit (see [Provider names you type](#provider-names-you-type)). For each decision question you answer Yes, you say which targets it applies to and give details for each.

- **Gravity.** Only targets are ranked. The highest-gravity provider in the Findings Summary is always a target.
- **The AI** checks and scores your answer for each target you name, separately.

Target providers do not enter the readiness formula. But some factors ask whether the organisation can do something equally well on every target, such as Multicloud Skills. When the AI sizes those, it compares your answers across all your targets and your current provider, and a target an answer does not name counts as a No. See [Sizing Factors](./ai/sizing-factors.md#factors-that-compare-providers).

### Why does this matter?

Choose the providers you are really considering. A provider that is not a target cannot be the highest-gravity provider, however strongly your answers point to it.

---

## Provider names you type

### What it does

Every provider has a **provider id**, built from its name: lower-case letters and digits, with a hyphen for each run of spaces or other characters. `Oracle Cloud` becomes `oracle-cloud`. A name you type under **Other** is checked against the providers already offered, in either list, and for a target against the names you added before it. The check runs as you type, after a short pause, and again when you click **Add** or **Confirm**.

- **The name gives an id already in use.** The name can't be used. The message names the provider that has that id. Select that provider from the list, or change the name so it gives a different id.
- **The name resembles a provider.** The message names each provider it may duplicate, such as AWS for `Amazon Web Services` or Cloudflare for `Cloudfare`. Click **Confirm** if it is a different provider, **Cancel** and select it from the list, or change the name.
- **The name is too long or has no letters or digits.** The name can't be used. Change it.
- **The name matches nothing.** It is used as you typed it.

The checks that decide whether a name resembles a provider are listed in [How a typed name is checked](../reference/configuration-files.md#how-a-typed-name-is-checked).

### Why does this matter?

The tool keeps each provider's scores and results by its id. Two providers with the same id would share them, and the results and the report would mix them up. One provider entered under two different names would split its gravity between two cards, so neither shows its full pull.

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
