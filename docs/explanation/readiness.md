# Multicloud Readiness

How the Multicloud Placement Advisor works out how ready your workload is to run on more than one provider. This guide follows the app in order, so you can read each section while you are on that page: your workload details, the questions, Review & Adjust, then the results.

Readiness is one half of your results. It is judged on the workload's own merits, independent of any provider. The other half, which provider your answers tie the workload to, is in [Gravity](./gravity.md).

---

## Words used in this guide

- **Factor** — one of eight characteristics of the workload, such as Portability or Data Gravity. Your answers move factor scores.
- **Driver** — one of five things you care about: Performance, Cost, Resilience, Compliance & Regulatory, and Vendor Lock-in Avoidance.
- **Weight** — how much a factor counts towards a driver, and in which direction.
- **Requirement** — a technical challenge your answers show the workload faces, such as running on two providers at once. Each has a **difficulty** that lowers the drivers it affects.
- **Tier** — Small, Medium or Large: how strongly something applies. Each tier covers a band of a scale from 1 up to at most 10; the bands are set on Configure Model.
- **Validated** — an answer the AI checked during the assessment, which gave it its tier.

---

## In short

1. **Your workload details:** your priorities say how much each driver counts.
2. **The questions:** each Yes answer moves the factors it affects, and can show that a requirement applies.
3. **Review & Adjust:** you check every factor value and requirement the AI proposed, then the scores are calculated.
4. **The results:** each driver adds up its factors, is lowered by the difficulty of its requirements, and the five drivers become one readiness score.

Every formula and its published source is in [Calculation Methods](../reference/calculation-methods.md).

---

## 1. Your workload details

### What matters for readiness

Only your **strategic priorities**. The overall readiness score is the average of the five driver scores, weighted by your priorities. Your providers do not enter the readiness formula, but the AI compares your answers across your targets and current provider when it sizes the factors that compare providers (see [Your Workload Details](./workload-details.md#target-providers)). All the details are explained in [Your Workload Details](./workload-details.md).

---

## 2. The questions

### What Happens

Each question you answer can move the workload's **factors**. A factor is one characteristic that makes a workload easier or harder to run on more than one provider. The shipped factors are:

| Factor | What it measures |
|---|---|
| Portability | How easily the workload can move between providers with little change |
| Interoperability | How well the workload's parts work together across platforms using standard protocols |
| Multicloud Maturity | The organisation's experience, processes and tooling for running workloads across providers |
| Multicloud Skills | The team's expertise across providers and multicloud practices |
| Data Gravity | How strongly large datasets hold the workload where they are |
| Provider-Specific Service Dependencies | How much the workload relies on services, APIs or features unique to one provider (cloud or on-premises) that a target does not offer |
| Hardware/Platform Specifics | Requirements for specific hardware, accelerators or platform features |
| Controls Maturity | How well security and operational controls carry across providers |

Their full descriptions are on the **Configure Model** page under **Factors**.

### Which way an answer moves a factor

Each question lists the factors it affects, with a direction for a Yes and for a No:

- **In the shipped questions, a Yes decreases** the factors it affects. Saying Yes means the workload has the problem the factor measures.
- **A No either increases the factor or leaves it unchanged.**

Some questions affect no factor. They still create provider gravity, and a Yes can still show that a requirement applies. To see which factors a question affects, open **Configure Model**, choose **Questions**, then the question (see [Configuring the Scoring Model](../guides/model-configuration.md#6-questions)).

### When you validate an answer

When you click **Validate & Continue**, the AI checks that your answer has enough detail and gives it a **tier**: Small, Medium or Large. That tier is kept for the requirements your answer shows. Factors are judged separately, each against its own test. See [Validating your answers](./ai/validating-answers.md).

An answer you move on from with **Continue without validation** or **Continue Without Update →** (amber on the progress bar) has no AI tier. It is sized by a fixed calculation instead, as described in [step 3](#factors).

### When you finish the questions

After the last question, the analysis runs. Two of its AI tasks are for readiness:

- **Sizing factors.** For each validated Yes and each factor it can move, the AI decides whether your answer is linked to that factor and, if it is, how far it moves it: it judges the answer against that factor's own description of a Small, Medium and Large case, picks a tier, and gives a value inside that tier's band. See [Sizing factors](./ai/sizing-factors.md).
- **Finding requirements.** The AI reads your Yes answers against the library of requirements, decides which apply, and scores how difficult each one is, inside the band of your validated tier. An answer you did not validate can still be linked; its difficulty is then calculated by the Rank-Order Centroid method and marked ⚠. See [Finding requirements](./ai/finding-requirements.md).

Nothing is calculated yet. Review & Adjust opens with what the AI proposed.

---

## 3. Review and Adjust

The **Readiness** section comes first, with factors and then requirements. Changes here affect readiness only.

### Factors

#### What You'll See

One tile per factor, with its total: green when positive (it helps), red when negative (it holds the workload back), grey when neutral. Click a factor to see the questions that affect it, then a question to see its severity tiers and the value it adds.

#### Where each value comes from

| Answer | Value |
|---|---|
| A validated Yes the AI linked | The AI's value, inside the band of the tier the AI chose for that factor |
| A validated Yes the AI did not link | Nothing (0), marked *not linked* |
| A Yes you didn't validate | A fixed value calculated from the factor's examples of each tier (the Rank-Order Centroid method), marked ⚠ |
| A No that increases the factor | The top of the factor's Large band (the panel shows the number) |

#### Decisions You'll Make

- **Change any value you disagree with.** The tier follows the value, and a box appears for your reason.
- **Link** an answer the AI did not link: choose a tier and value, and give your reason.
- **Make a ⚠ value your own** by changing its value or reason.
- Click **Accept factors** (or **Accept unvalidated factors** while any ⚠ is left).

### Requirements

#### What You'll See

One tile per requirement. An active requirement shows its difficulty: the highest score among the questions linked to it. Others are grey at 0. Click a requirement, then a question, to see whether the AI linked your answer to it and why.

#### Where each value comes from

| Link | Value |
|---|---|
| A validated Yes the AI linked | The AI's score, inside this requirement's band for your validated tier |
| A Yes you didn't validate that the AI linked | A fixed value calculated by the Rank-Order Centroid method on this requirement's bands, marked ⚠ |
| A link you add | **Not Set** until you choose a level |

#### Decisions You'll Make

- **Change a score.** The tier follows it, and a box appears for your reason.
- **Unlink** a question that does not show the requirement applies, or **Link** one the AI missed. A new link starts as **Not Set**, and you must choose a level.
- Click **Accept requirements** (or **Accept unvalidated requirements** while any ⚠ is left).

The **Provider Gravity** section comes next and must also be accepted; it is explained in [Gravity](./gravity.md#3-review-and-adjust).

### When you click Accept and Continue

Once factors, requirements and gravity are all accepted, **Accept and Continue** calculates the results from the values you accepted. There is no AI in this calculation. It runs in four steps, which the results then show.

**1. Factor scores.** Each factor's score is the sum of the values its questions add.

**2. Driver base scores.** Each driver gives a **weight** to each factor it uses, and adds up:

```
contribution = factor score × weight
```

The total, plus a bonus when two particular factors are both strong (a **synergy**), is placed on a 0 to 100 scale: the driver's **base score**.

A factor score goes negative when the workload has the problem the factor measures. With a **positive** weight, that lowers the driver: the problem hurts it. With a **negative** weight, it raises the driver: the problem helps it. So the same factor can help one driver and hurt another. For example, needing specific hardware helps Performance and hurts Vendor Lock-in Avoidance. Each weight has a size and a sign; they are shown on the **Configure Model** page under **Drivers** (see [Configuring the Scoring Model](../guides/model-configuration.md#2-drivers)).

**3. Driver difficulty.** Each requirement lists the drivers it affects. A driver's difficulty combines all of them: the hardest counts in full, and each further one counts less, by the **Compounding Difficulty** setting. For example, with Compounding Difficulty at a half, requirements of 8, 6 and 5 give 8 + 3 + 1.25, rounded to 12. The difficulty then lowers the base score:

```
driver score = base score × 1 ÷ (1 + driver difficulty ÷ divisor)
```

The divisor is the **Difficulty Influence** setting. A difficulty of 0 leaves the score unchanged; the higher the difficulty, the more the score is reduced. The driver's **Difficulty** card shows the working with your numbers, and both settings are on the **Configure Model** page.

**4. Overall readiness.** The five driver scores are averaged, weighted by your priorities. How much more a high priority counts is the **Priority Influence** setting on the **Configure Model** page.

---

## 4. The results

### Multicloud Readiness

#### What You'll See

At the top of the Results page, the readiness score from 0 to 100 and its band, from **Critical** up to **Excellent**. The ⓘ on the score shows the bands in use; an administrator sets them on the **Configure Model** page.

### Driver Readiness and Factors

Click the score to open **Driver Readiness**, **Factors** and **Questions**. For each driver you see, in the order they are applied:

- **Priority** — the priority you gave it, which counts only when the drivers are combined;
- **Factor Adj** — the weighted sum of its factor scores (step 2);
- **Synergy** — any bonus;
- **Base Score** — the 0 to 100 score before difficulty;
- **Difficulty** — the reduction from its requirements (step 3).

Under each driver, **Factor Influences** shows each factor's score, weight, contribution and effect (Helps, Hurts or No effect), and **Requirement Links** shows each question linked to the driver's requirements, with its score and why it was linked. **How is this calculated?** shows every step with your numbers.

### The Findings Summary

Further down, **Get a Summary of Findings** opens the Findings Summary. Its **Multicloud Readiness** tile shows the score and band, and **Readiness considerations** shows where points were lost: from weak factors and from requirement difficulty, driver by driver. See [Findings Summary](./findings-summary.md#multicloud-readiness).

Readiness also feeds **Migration Complexity**, together with the leaving cost; see [Gravity](./gravity.md#migration-complexity).

---

## How it is checked

- **Every factor and driver reference resolves** — `tests/data/test_config.py`.
- **The calculation chain** from factor scores to the overall score is checked against hand-calculated values — `tests/engine/test_static_pipeline.py`.
- **Thirty reference scenarios keep their scores** — `tests/e2e/test_scenario_scores.py`.

See [How the Tool Is Tested](../testing/how-the-tool-is-tested.md).

---

## Related documentation

- [Your Workload Details](./workload-details.md) — what each detail on the Workload Context page does
- [How the AI Is Used](./ai/how-the-ai-is-used.md) — the AI tasks behind the factor values and requirements
- [Calculation Methods](../reference/calculation-methods.md) — every calculation and its source
- [Configuring the Scoring Model](../guides/model-configuration.md) — changing links, weights and difficulty settings
