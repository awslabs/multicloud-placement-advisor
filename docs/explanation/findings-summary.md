# Findings Summary

What the Findings Summary on the Results page shows, and how each of its numbers is worked out.

---

## Words used in this guide

- **Target provider** — one of the providers you chose to compare in Workload Context.
- **Gravity total** — the sum of all the gravity your answers give one target provider.
- **Tier** — Small, Medium or Large. Each tier covers a band of scores on a scale from 1 up to at most 10; the bands are set on Configure Model.
- **Draw** — one simulated re-run of the gravity calculation, with each AI score set to a random value inside its tier.

---

## In short

The Findings Summary brings together four findings from your answers and priorities:

- **Highest Gravity Provider** — the provider your answers tie the workload to most strongly.
- **Gravity Lead** — how firm that provider's lead is.
- **Multicloud Readiness** — how ready the workload is to run on more than one provider, and where its points are lost.
- **Migration Complexity** — how hard it would be to move off the provider the workload runs on today.

These are findings to inform your own decision. The tool shows where gravity sits, how firm the lead is, readiness and complexity; it does not choose a provider for you.

**Gravity** is the pull your answers create towards a provider. How it is calculated is in [Gravity](./gravity.md).

---

---

## Opening the Findings Summary

### What You'll See

Below **Provider Gravity Analysis** is a card headed **See the Findings Summary**. Click **Get a Summary of Findings** to open it.

An **Important Notice** reminds you that the findings come from the information you gave and should be checked by your technical and business teams.

Then come four tiles. Click a tile to see its detail and how it is calculated, below the tiles. A tile with nothing to show, such as **Gravity Lead** when no provider has gravity, cannot be opened. One tile is open at a time. The close button (✕) hides the Findings Summary again.

---

## Highest Gravity Provider

### What the tile shows

- **One provider** — the provider with the highest gravity total, with "Most gravity from your answers" and its points.
- **Two or more providers** — when they have exactly the same, highest total, they are shown together, for example "AWS and GCP", with "Tied on gravity: see the benefits and risks of each".
- **None** — when none of your answers gives any provider gravity.

### How it is worked out

Each target provider's gravity total is compared. The provider with the highest total has the most gravity. Providers whose totals are equal are tied; none of them is shown ahead of the others.

### The detail

Click the tile to see:

- **Benefits & Risks** for the provider, or for each tied provider side by side. Each benefit and risk comes from the gravity your answers created.
- **How is gravity spread?** — each provider's share of all the gravity, against an equal share (see [Gravity spread](#gravity-spread)).

---

## Gravity Lead

### What the tile shows

- **A percentage of draws** — how often the provider with the most gravity stays on top when the AI scores are varied within their tiers. This is its **rank acceptability**.
- **A bar** with a marker at the **firm-lead threshold**, which an administrator sets on the **Configure Model** page.
- **Firm lead** (green) when the rank acceptability reaches the threshold.
- **Lead not firm** (amber) when it does not, naming the provider close behind.
- **Tied** (red) when providers are tied on gravity, with what the draws say about the tie (see [Ties](#ties)).
- **—** when no provider has gravity, so there is no lead.

### Why the lead is tested

Each AI score is placed inside the tier the answer was validated at. A Large tie could score anywhere in the Large band. A lead that holds wherever in its tier each score falls is firm. A lead that depends on exactly where a few scores fall is not.

### Step 1: Which scores vary

- A score from the AI can take any value in its tier.
- A score you set in Review & Adjust stays fixed.
- A score from the Rank-Order Centroid (ROC) rule, for an answer you did not validate, stays fixed.

### Step 2: The draws

Every varying score is drawn at random, evenly across its tier, 5,000 times. In each draw every provider's gravity total is recalculated with the same weights as Provider Gravity. The draw counts for the provider with the most gravity. When two or more are equal on top in a draw, they share it equally.

The draws use a starting point (seed) taken from the workload's name, so the same workload always gives the same result, and a change you make in Review & Adjust moves the lead only by its own effect. The result is saved with the analysis, so a saved report never changes.

### Step 3: Rank acceptability

A provider's **rank acceptability** is the share of the draws in which it has the most gravity. The lead is **firm** when the leading provider's rank acceptability is at or above the firm-lead threshold. An administrator can set the threshold from 50% to 100% on the **Configure Model** page.

The method is **Stochastic Multicriteria Acceptability Analysis (SMAA)**: Lahdelma, R. & Salminen, P. (2001), "SMAA-2: Stochastic Multicriteria Acceptability Analysis for Group Decision Making", *Operations Research*, 49(3), 444–454. [Learn more](https://en.wikipedia.org/wiki/Stochastic_multicriteria_acceptability_analysis).

### Step 4: Deciding answers

Each answer that created gravity is removed in turn, and every provider's gravity total is recalculated without it. If a different provider then has the most gravity, or providers tie, that answer is a **deciding answer**: the lead depends on it.

The detail names each deciding answer, for example "Without your answer to Team skills, GCP leads." When no answer changes the lead, it says "No single answer changes which provider leads."

The method is **one-at-a-time (OAT) sensitivity analysis**. [Learn more](https://en.wikipedia.org/wiki/Sensitivity_analysis#One-at-a-time_(OAT)).

### The detail

Click the tile to open **How solid is the lead?**: a bar per provider showing its rank acceptability against the threshold, and a sentence saying who has the most gravity in what share of draws. **How is this calculated?** shows the four steps with your numbers: the range of every score, the draws each provider won, the division, and the table of answers removed.

---

## Ties

When two or more providers have exactly the same, highest gravity total, the draws are used to say more about the tie. A tie is always a tie on gravity: whatever the draws show, no tied provider leads.

### The four readings

| Reading | What it means | What the tile says |
|---|---|---|
| **Move together** | The tied providers stay equal in every draw. Their gravity comes from the same answers, for example one concentration answer that sends its score to each of them, or from scores that do not vary. | Neither is ahead |
| **Within the margin** | Each comes out on top about equally often: the highest share is within the sampling margin of an equal share. | Neither is ahead |
| **No cause** | One comes out on top a little more often, outside the sampling margin, but its scores have no more room to rise than the others'. Nothing in your answers explains the difference. | Neither is ahead |
| **Lean** | One comes out on top clearly more often, beyond the sampling margin, **and** its scores have the most room to rise within their tiers. | Leans *provider* (*n*% of draws) |

### How the readings are worked out

Each tied provider's share of the draws is compared with an **equal share**, half each for two providers. A small difference from an equal share is expected from random draws alone, so a **sampling margin** allows for it: about ±1.4% for two tied providers. A provider's **room to rise** is how far its varying scores sit below the middle of their tiers: a score low in its tier has more room to rise than to fall.

The formulas are in [Tie readings](../reference/calculation-methods.md#tie-readings).

A lean needs both conditions: a share clearly above an equal one, and the cause behind it. A share above the margin with no more room to rise than the others is random variation in the draws, so it is not a lean.

---

## Gravity spread

### What it shows

**How is gravity spread?**, under the Highest Gravity Provider tile, shows how the total gravity from your answers is divided between the target providers.

### How it is worked out

Each provider's **share** is its gravity total as a percentage of all the providers' gravity. Each bar shows that share against an **equal share** marker, the share each provider would have if gravity were spread evenly: green above it, red below it. The formula is in [Gravity spread: percentage share](../reference/calculation-methods.md#gravity-spread-percentage-share).

---

## Multicloud Readiness

### What the tile shows

The readiness band, such as **Good**, coloured by the band, and the score out of 100. The bands are explained in [Calculation Methods](../reference/calculation-methods.md#readiness-bands).

### Readiness considerations

Click the tile to open **Readiness considerations**: the readiness losses to consider before moving the workload, and why readiness is not 100.

Each driver loses points in proportion to its priority and to how far its score is below 100. Those points are split in two: the points lost **from its factors** (how far its base score is below 100) and the points lost **from requirement difficulty** (how much difficulty lowered it from its base score). The base score is the driver's factors plus any synergy bonus, before requirement difficulty. The points lost by all drivers add up to exactly 100 minus readiness. The formulas are in [Where readiness points are lost](../reference/calculation-methods.md#where-readiness-points-are-lost).

The table shows, for each driver: its priority, its score, the points it loses, how many come from its factors and how many from requirement difficulty, and the **biggest cause** — the factor pulling it down most and the hardest requirement on it. The driver that loses most comes first.

Above the table, one sentence gives readiness, the points the drivers lose between them, and the driver that loses most in words: how many of its points come from its factors and how many from requirement difficulty, with the factor pulling it down most and its hardest requirement. For example: *Performance loses the most (12.6 points): 8.6 from its factors, the one pulling it down most being Hardware/Platform Specifics (-5.0), and 4.1 from requirement difficulty, the hardest being Provider concentration risk mitigation (difficulty 9).* A source that loses nothing is left out.

The method is the weighted additive model of **Multi-Attribute Utility Theory (MAUT)**. [Learn more](https://en.wikipedia.org/wiki/Multi-attribute_utility).

---

## Migration Complexity

### What the tile shows

- **Low** (green), **Medium** (amber) or **High** (red), with the score out of 100 and "moving off" your current provider.
- **Not applicable** with "No current provider to move off" when the current provider is **Not Deployed**.

### How it is worked out

Migration complexity combines two things: how far the workload is from ready (100 minus readiness), and the **leaving cost**, the gravity your answers create towards your current provider on the questions that measure how hard it is to leave. The leaving cost is capped at 100. The two are weighted and added, and the score is placed in the Low, Medium or High band; a score on a band edge falls in the lower band. An administrator sets the weights and the bands on the **Configure Model** page.

[Gravity](./gravity.md#migration-complexity) explains the leaving-cost questions, and [Migration complexity](../reference/calculation-methods.md#migration-complexity-weighted-additive-with-min-max-normalisation) gives the formula.

### The detail

Click the tile to see the calculation table and the bands, with **How is migration complexity calculated?** and **How are leaving costs calculated?** showing the working with your numbers.

---

## Worked example

This uses the answers in the [Gravity worked example](./gravity.md#worked-example). The priorities are Performance 5, Cost 1, Resilience 3, Compliance & Regulatory 1 and Vendor Lock-in Avoidance 2, the targets are AWS, GCP and Azure, and every score comes from the AI.

### Highest Gravity Provider

| Provider | Gravity |
|---|---|
| AWS | 200.5 |
| GCP | 105.9 |
| Azure | 37.8 |

AWS has the most gravity.

### Gravity Lead

The four scores vary within their tiers: Team skills (AWS, Large, 7 to 10), Data hosted (AWS, Small, 1 to 3), Data hosted (GCP, Medium, 4 to 6) and Concentration (Medium, 4 to 6).

| Provider | Draws with the most gravity | Rank acceptability |
|---|---|---|
| AWS | 5,000 | 100.0% |
| GCP | 0 | 0.0% |
| Azure | 0 | 0.0% |

With a firm-lead threshold of 90%, 100% reaches it, so the lead is **firm**.

Deciding answers:

| Answer removed | AWS | GCP | Azure | Most gravity without it |
|---|---|---|---|---|
| Concentration | 200.5 | 68.1 | 0.0 | AWS |
| Data hosted | 166.5 | 37.8 | 37.8 | AWS |
| Team skills | 34.1 | 105.9 | 37.8 | GCP |

The detail says: "Without your answer to Team skills, GCP leads." The lead holds wherever in their tiers the scores fall, but it rests on that one answer.

### Gravity spread

The total is 344.3 points, and an equal share is 100 ÷ 3 = 33.3%.

| Provider | Share | Against an equal share |
|---|---|---|
| AWS | 58.2% | +24.9 points |
| GCP | 30.8% | −2.5 points |
| Azure | 11.0% | −22.3 points |

### A lead that is not firm

Change the answers so that Data hosted scores AWS 9 (Large) and GCP 5 (Medium), and the concentration answer names AWS at 5 (Medium), with no Team skills answer. The totals are AWS 102.2, GCP 94.6 and Azure 37.8. AWS has the most gravity in 2,770 of 5,000 draws (55.4%) and GCP in 2,230 (44.6%). 55.4% is below 90%, so the tile says "Lead not firm (threshold 90%): GCP close behind". Without the Data hosted answer, GCP and Azure tie, so it is a deciding answer.

### A tie

If one answer gives AWS and GCP the same AI score in the same tier, for example Medium 6 for each, both total 68.1. Across the draws AWS comes out on top in 51.7% and GCP in 48.3%. 51.7% is a little outside the ±1.4% margin, but both scores sit at the same place in the same tier, so neither has more room to rise: this is the **No cause** reading, not a lean. The tile says "Tied" and "Neither is ahead".

If instead you set GCP's score to 7 yourself and the AI scores AWS 7 (Large), both still total 79.5, but only AWS's score varies, from 7 to 10. AWS comes out on top in 100% of draws and has all the room to rise, so the tile says "Leans AWS (100.0% of draws)". It is still a tie on gravity.

---

## Related documentation

- [Gravity](./gravity.md) — how gravity totals are calculated
- [Calculation Methods](../reference/calculation-methods.md) — every method and its source
- [User Guide](../guides/user-guide.md) — reading the Results page
- [Configuring the Scoring Model](../guides/model-configuration.md) — the firm-lead threshold and the migration complexity settings
