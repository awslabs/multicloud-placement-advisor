# Gravity

How the Multicloud Placement Advisor works out which provider your workload is tied to, and how strongly. This guide follows the app in order, so you can read each section while you are on that page: your workload details, the questions, Review & Adjust, then the results.

Gravity is one half of your results. The other half, how ready the workload is for multicloud, is in [Multicloud Readiness](./readiness.md).

---

## Words used in this guide

- **Gravity** — the pull your answers create towards a provider.
- **Decision question** — one of the questions in the Gravity, Differentiation, Commercial and Organizational sections. These are the questions that can create gravity.
- **Link** — one answer naming one provider. An answer naming AWS and GCP makes two links.
- **Driver** — one of the five things you prioritise. Each decision question affects a fixed set of drivers.
- **Severity test** — the question's description of what a Small, Medium and Large tie look like.

---

## In short

Gravity is worked out from three things only: your answers, the score each answer gets for each provider, and your driver priorities.

1. **Your workload details:** your targets are the providers compared; your priorities weight each tie.
2. **The questions:** a Yes that names a provider ties the workload to it, and the AI gives each tie a tier and then a score.
3. **Review & Adjust:** you check every score, then each provider's gravity is added up.
4. **The results:** the providers are compared, and the Findings Summary says which has the most gravity and how firm its lead is.

---

## 1. Your workload details

### What matters for gravity

- **Target providers** are the providers compared and ranked. The highest-gravity provider is always a target.
- **Your current provider** can also have gravity. When it is one of your targets it is compared and ranked like the others. When it is not, it is not ranked, but its gravity from the leaving-cost questions is the leaving cost used in [migration complexity](#migration-complexity).
- **Strategic priorities** weight the gravity each answer creates.

All the details are explained in [Your Workload Details](./workload-details.md).

---

## 2. The questions

### Which answers create gravity

Only decision questions create gravity, and only a **Yes** with details. For a Yes, **Applies to:** shows one switch per target provider, plus your current provider, marked "(current)", on the leaving-cost questions when it is not a target. You switch on each provider the answer is about and give details for each. Each provider you switch on makes one **link**. Provider names are never picked out of your answer text.

### When you validate an answer

The AI checks each provider's details separately against the question's severity test and gives each a **tier**: Small, Medium or Large. The answer passes only when every provider you named has enough detail. See [Validating your answers](./ai/validating-answers.md).

### Concentration risk

One question asks: "Are there concentration-based drivers to place this workload away from a provider?" On that question the effect is turned round: the score you give the provider you name goes to **every other target provider**. A higher score means a stronger push away from the provider you named. If there is no other target provider, no gravity is added, and that provider's **Risks** on the Results page say so.

### When you finish the questions

When you click **Get Findings**, the analysis runs. Its gravity task gives each link a **score** inside the band of its validated tier:

| Tier | Score band |
|---|---|
| Small | 1 to 3 |
| Medium | 4 to 6 |
| Large | 7 to 10 |

The AI must quote words from that provider's details to support each score, and it is not shown your driver priorities. See [Scoring gravity](./ai/scoring-gravity.md).

Nothing is added up yet. Review & Adjust opens with the scores the AI proposed.

---

## 3. Review and Adjust

The **Provider Gravity** section comes after Readiness. Changes here affect gravity only.

### What You'll See

- each provider's gravity total, updating as you edit;
- a question map;
- when you click a provider, then a question: your answer, the severity tiers with the AI's tier marked, the AI's **Rationale**, a slider from 0 to the top of the Large band, labelled with the Small, Medium and Large bands in use, and **How is this calculated?**. On the concentration question, a **Concentration risk** note names the providers the score goes to.

### Where each score comes from

1. **Your score**, if you change it (from 0 up to the top of the Large band; 0 removes that provider's gravity on that question).
2. **The AI's score**, for an answer you validated.
3. **A calculated score**, for an answer you continued without validating. It uses the Rank-Order Centroid (ROC) method on how many findings the question's knowledge file lists under each tier, so every unvalidated answer to that question gets the same score. It is marked ⚠.

### Decisions You'll Make

- **Change any score you disagree with.** The tier follows it, and a box appears for your reason.
- **Change a ⚠ score, or its reason,** to make it your own; its ⚠ goes. Accepting keeps the calculated score.
- **Set a score to 0** to remove a provider's gravity on that question. You cannot add or remove links here: they come from your answers.
- Click **Accept gravity** (or **Accept unvalidated gravity** while any ⚠ is left).

### When you click Accept and Continue

Each link's gravity is calculated from the score you accepted. There is no AI in this calculation. For every driver the question affects, a link adds:

```
points = score × (driver priority ÷ total of all priorities) × 22.7
```

**22.7** is the gravity scale this example uses; the scale is set in the model configuration, and **How is this calculated?** shows it in each formula. A question that affects four drivers adds four amounts per link. A provider's **gravity total** is the sum of all its points. It has no upper limit.

### Worked example

**Priorities:** Performance 5, Cost 1, Resilience 3, Compliance & Regulatory 1, Vendor Lock-in Avoidance 2. The total is 12. The targets are AWS, GCP and Azure.

**Answers and scores:**

- **Team skills** (affects Performance, Cost, Resilience, Vendor Lock-in Avoidance) names AWS. Tier Large, score 8.
- **Data hosted in one provider** (affects Performance, Cost) names AWS and GCP. AWS: Small, score 3. GCP: Medium, score 6.
- **Concentration** (affects Resilience, Compliance & Regulatory) names AWS. Tier Medium, score 5. This is the turned-round question, so the points go to GCP and Azure.

**AWS:**
```
Team skills   Performance  8 × 5/12 × 22.7 = 75.67
Team skills   Cost         8 × 1/12 × 22.7 = 15.13
Team skills   Resilience   8 × 3/12 × 22.7 = 45.40
Team skills   Lock-in      8 × 2/12 × 22.7 = 30.27
Data hosted   Performance  3 × 5/12 × 22.7 = 28.38
Data hosted   Cost         3 × 1/12 × 22.7 =  5.67
Total 200.52
```

**GCP:**
```
Data hosted   Performance  6 × 5/12 × 22.7 = 56.75
Data hosted   Cost         6 × 1/12 × 22.7 = 11.35
Concentration Resilience   5 × 3/12 × 22.7 = 28.38
Concentration Compliance   5 × 1/12 × 22.7 =  9.46
Total 105.93
```

**Azure:**
```
Concentration Resilience   5 × 3/12 × 22.7 = 28.38
Concentration Compliance   5 × 1/12 × 22.7 =  9.46
Total 37.83
```

Each line is rounded to two decimal places; the totals are calculated from the unrounded values. AWS and GCP are named in the same answer but get different gravity, because the details for each differ.

---

## 4. The results

### Provider Gravity Analysis

#### What You'll See

One card per provider, with its gravity points and a **strength index** from 0 to 100, and a **Current** badge on your current provider. The strength index is the provider's total as a share of the most any provider could reach from your answered questions (every link at score 10). It is for display only: the ranking and the Findings Summary use the gravity totals.

Click a provider to see:

- **Benefits & Risks** for that provider;
- **Driver Gravity** — its gravity by driver, with the formula;
- **Questions Creating Gravity** — every question behind it.

Click a driver to see its gravity sources and any **Risks**, each naming the question, the provider and the gravity behind it.

**How is this calculated?** shows the working with your numbers: each provider's total, its gravity by driver, and its strength index.

### The Findings Summary

**Get a Summary of Findings** opens four tiles. Two are about gravity, and a third uses it:

- **Highest Gravity Provider** — the target with the most gravity, the providers tied on top, or none.
- **Gravity Lead** — how firm that lead is: how often the provider stays on top when each AI score is varied within its tier, and which answers the lead depends on.
- **Migration Complexity** — described below.

How the first two are worked out is in [Findings Summary](./findings-summary.md).

### Migration Complexity

Gravity towards your **current** provider measures how hard it is to leave. The questions marked as **leaving-cost** questions count towards this **leaving cost**. As shipped they cover data, interfaces, licences, spend commitments, compliance, skills and the cloud foundation. **How are leaving costs calculated?** on the Results page lists each one with its working.

The leaving cost is the current provider's gravity from those questions, as a share of the most they could give if every one scored 10, capped at 100. The most they could give depends on your priorities, so one strong tie gives a modest leaving cost, and it rises as ties add up.

**Migration complexity** combines the two: how far the workload is from ready (100 minus readiness) and the leaving cost, each weighted, then placed in the **Low**, **Medium** or **High** band. An administrator sets the weights and the band limits on the **Configure Model** page.

With **Not Deployed** as the current provider, migration complexity is **Not applicable**. On the Results page, **How is migration complexity calculated?** and **How are leaving costs calculated?** show the working with your numbers. The formula is in [Calculation Methods](../reference/calculation-methods.md#migration-complexity-weighted-additive-with-min-max-normalisation).

---

## Related documentation

- [Your Workload Details](./workload-details.md) — what each detail on the Workload Context page does
- [How the AI Is Used](./ai/how-the-ai-is-used.md) — the AI tasks behind each tier and score
- [Findings Summary](./findings-summary.md) — the highest gravity provider, how firm its lead is, and how gravity is spread
- [Calculation Methods](../reference/calculation-methods.md) — every method and its source
- [Configuring the Scoring Model](../guides/model-configuration.md) — gravity settings on questions
