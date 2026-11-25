# Configuring the Scoring Model

The **Model Configuration** page shows the numbers and rules the Multicloud Placement Advisor uses to score a workload, and lets a model administrator change them. This guide explains what each part of the page controls and what happens when you change it.

You open it with **Configure Model** (the cog icon) in the top navigation.

---

## Words used in this guide

- **Driver** — one of five things you care about for a workload: Performance, Cost, Resilience, Compliance & Regulatory, and Vendor Lock-in Avoidance. Each gets a readiness score from 0 to 100.
- **Factor** — one of eight characteristics of the workload, such as Portability or Multicloud Skills. Your answers move factor scores, and factor scores feed the driver scores.
- **Requirement** — a technical challenge the analysis can find in your answers, such as running on two or more providers. A requirement has a difficulty that lowers the scores of the drivers it affects.
- **Tier** — Small, Medium or Large: how strongly an answer applies. Each tier covers a range of numbers, called its **band**, on a scale from 1 up to at most 10. The top of the Large band is where the scale ends.
- **Gravity** — how strongly your answers tie the workload to a particular provider.

---

## In short

- The **Configure Model** page shows every scoring setting: scoring parameters, drivers, synergies, factors, requirements and questions.
- Anyone who can open the app can view it. On a deployment with sign-in, only members of the `model-admins` group can save.
- A saved change applies to the next analysis, for everyone.
- A save stores only the values you changed. A later deployment keeps them, and every value you have not changed follows the deployed files (see [Configuration Files](../reference/configuration-files.md)).

---

## Who can view and change the configuration

- **On a deployment with login (the default),** you sign in to view the page. To save changes you must be in the **`model-admins`** group in the deployment's sign-in directory (its Amazon Cognito user pool). Otherwise a save is refused with "Model administrator access required". Signing in does not add you to that group; an administrator does that (see [Managing Users and Roles](./managing-users.md)).
- **On a deployment without login,** saves from the browser are refused with "Remote config writes are disabled".
- **When you run the app locally,** there is nowhere to store configuration, so saves are refused with "Config persistence is unavailable". Locally the page shows the configuration in the repository's `data/` folder.

The page shows the same edit controls to everyone; the server decides whether a save is allowed.

### The read-only report view

On the Results page, **View Report Config** opens **Report Configuration Snapshot**: the configuration that produced that result, read-only. It is available for a new analysis and for an uploaded report, since every result carries its configuration snapshot.

---

## When your changes take effect

- **A new analysis** reads the configuration when it starts, so it uses your saved changes.
- **Accept and Continue** on Review & Adjust also reads the saved configuration when it calculates the result.
- **A downloaded report** keeps its own configuration snapshot. Later changes do not alter it.

### Where your changes are stored

A save stores the values that differ from the deployment's configuration files in `config-overrides.json`, in the deployment's configuration bucket. Setting a value back to the deployed value removes that change. A redeploy replaces the deployed files and keeps your changes: a value you changed keeps your value, and every other value follows the new files. Each save is kept as a version of the file, so earlier changes can be restored from the bucket.

When a redeploy removes what one of your changes was made to, such as a factor, or the change no longer passes the configuration's rules, the app leaves that change out. The next time a member of `model-admins` opens the page, the app deletes those changes and lists them under **Saved changes removed**. Make a change again if it is still wanted.

### Reset to the default configuration

**Reset to Default Configuration**, at the top right of the page, removes every saved change, for everyone, so the configuration goes back to the deployed files. A warning asks you to confirm: "This will reset all non-default configuration." Choose **Reset** to go ahead or **Cancel** to keep your changes. After a reset the page reloads the configuration, discards any unsaved changes on the page, and says how many saved changes were removed. Only members of `model-admins` can reset; for anyone else the page shows "Model administrator access required", and when you run the app locally "Config persistence is unavailable". The configuration bucket keeps the earlier saved changes as a version, so whoever runs the deployment can restore them.

[How the app gets its configuration](../reference/configuration-files.md#how-the-app-gets-its-configuration) explains the deployed files and the saved changes. To keep your repository the source of the configuration, change the files in `data/` and deploy, as in [Change a configuration file](../reference/configuration-files.md#change-a-configuration-file).

---

## Editing and saving

Changes are held on the page until you save. While anything differs from the saved configuration, a bar at the top says "You have unsaved configuration changes", with the number of changed sections when there are several.

- **Save changes** saves each changed section in turn. When all succeed you see "Configuration saved successfully." If one fails, the sections saved before it stay saved and the page shows the error.
- **Cancel** puts back the saved values.
- If you reload, close the tab or follow the title link with unsaved changes, the page asks "You have unsaved configuration changes. Leave without saving?"

The most recent save wins. Two administrators saving at the same time do not merge their changes.

Every section starts collapsed. Click a section header to open it, and click a driver, factor, requirement or question to see its detail.

### When a save fails

The page shows "Error:" followed by one of these:

| Message | What it means | What to do |
|---|---|---|
| Model administrator access required | You are not in the `model-admins` group | Ask an administrator to add you (see [Managing Users and Roles](./managing-users.md)) |
| Remote config writes are disabled | The deployment has no sign-in, so saves are refused | Change the configuration in your repository and deploy |
| Config persistence is unavailable | There is nowhere to store the change, as when you run the app locally | Edit `data/*.json` in your repository and restart the app |
| Invalid configuration document or cross-reference | The change breaks a rule, for example it names a factor or driver that does not exist | Correct the change and save again |
| Failed to save config | The change could not be written to the configuration bucket | Try again; if it keeps failing, ask whoever runs the deployment to check its logs |

---

## 1. Scoring Parameters

Settings that apply to every analysis. Each tile has an ⓘ explanation.

### Difficulty Influence

How much a driver's difficulty lowers its score. The score is multiplied by `1 / (1 + difficulty ÷ divisor)`, so a **smaller divisor** means a **bigger** reduction.

The slider has three settings, and the tile shows how much each reduces a score at a driver difficulty of 10:

| Setting | Divisor | Reduction at difficulty 10 |
|---|---|---|
| High | 10 | 50% |
| Moderate | 15 | 40% |
| Low | 20 | 33% |

A driver's difficulty can be higher than 10 when several requirements affect it, and the reduction is then larger.

### Priority Influence

How much the priorities you give the drivers affect the overall readiness score. Each driver's weight in the overall score is `(priority ÷ top of the priority scale) ^ exponent`. The three settings are Low (exponent 0.5), Moderate (1) and High (2). Priority never changes an individual driver's score, only how the drivers are combined.

### Compounding Difficulty

How difficulties add up when several requirements affect one driver. The difficulties are sorted hardest first and combined as `first + k × second + k² × third + …`. The settings are None (k = 0), Low (0.25), Medium (0.5), High (0.75) and Full (1).

- At **None**, only the hardest requirement counts.
- At **Medium**, each further requirement adds half as much as the one before it.
- At **Full**, every requirement counts in full.

The combined difficulty can be higher than 10.

### Migration Complexity

How the migration complexity score balances two things: how ready the workload is, and how strongly it is tied to its current provider (the leaving cost). The slider sets the readiness ("portability") weight from 0 to 1 in steps of 0.05; the gravity weight is whatever remains, so the two always add up to 1. The tile shows the current weights. See [Calculation Methods](../reference/calculation-methods.md) for the formula.

### Firm Lead Threshold

How solid the highest-gravity provider's lead must be for the Findings Summary to call it firm. The tool redraws each AI gravity score many times inside the tier band it was validated in, and counts the share of draws in which the leading provider still has the most gravity (its rank acceptability). The lead is firm when that share reaches this threshold; below it, the lead is shown as not firm and the provider close behind is named.

The tile shows the threshold as a percentage. The slider runs from 50% to 100% in steps of 1. See [Findings Summary](../explanation/findings-summary.md).

### Migration Complexity Bands

The score ranges that give the migration complexity score its band. The tile sits beside Workload Readiness Bands and works the same way, and shows the current ranges for Low, Medium and High. A score on a boundary falls in the lower band.

High and Medium each have a slider for where they start. The sliders keep the bands in order with no gaps: the Medium boundary runs from 1 to one below the High boundary, and the High boundary from one above the Medium boundary to 99. The Low band always starts at 0.

### Workload Readiness Bands

The score ranges that give the overall readiness score its band, from Critical up to Excellent. The tile shows where each band starts.

Each band except the bottom one has a slider for where it starts, and the sliders keep the bands in order. The bottom band always starts at 0. You cannot change the band names here.

---

## 2. Drivers

The five drivers: Performance, Cost, Resilience, Compliance & Regulatory, and Vendor Lock-in Avoidance. Click a driver to see its **factor weights**: how much each factor counts towards that driver's score. You can change a weight, add a factor, or remove one. Each weight has a **rationale**, a sentence saying why the factor carries that weight in the driver; hover over a weight to read it, and edit it with the weight. The factors listed for a driver are exactly the ones it has a weight for, and a factor's **Affects drivers** line lists the drivers that weight it.

### Reading a weight

A factor's contribution to a driver is the factor score × the weight. Weights run from −1 to +1 in steps of 0.05.

- A **+** weight means a higher factor score helps this driver.
- A **−** weight means a lower (more negative) factor score helps this driver.

For example, if Hardware/Platform Specifics has a + weight on Vendor Lock-in Avoidance and a − weight on Performance, a workload that needs specific hardware, such as GPUs, gets a negative score on that factor. That helps Performance and hurts Vendor Lock-in Avoidance.

The ends of the weight slider are labelled to match: `-1.0 (hurts)` and `+1.0 (helps)` for a + weight, and the other way round for a − weight. The labels are set when the slider opens. A new factor link starts at 0. The Factor Influences table on the Results page uses the same idea and labels each contribution Helps, Hurts or No effect.

---

## 3. Synergies

Synergies add bonus points to drivers when two factor scores are both above set thresholds. The section lists each rule with its bonus.

Click a rule to see its conditions, drivers and rationale. You can change the bonus (0 to 30), the thresholds and the drivers. A synergy applies only to the drivers it lists and must keep at least one, so the last driver has no remove control. A saved change is checked against the rest of the configuration, for example that every factor and driver it names exists, and is used from the next analysis.

---

## 4. Factors

The factors. Click a factor to see its description, what a positive and a negative score mean, which drivers it affects, and its **tier bands**.

### Changing a factor's tier bands

- **Small / Medium boundary** — where Small ends.
- **Medium / Large boundary** — where Medium ends.
- **Scale maximum (Large upper)** — the top of the Large band, from 3 to 10.

The bar redraws as you move a slider, and the bands always stay in order with no gaps.

### What a factor's tier bands change

- **A "No" that raises a factor** is credited with the top of the factor's Large band. This only applies where the question sets the No answer to raise that factor.
- **A "Yes" that was not validated** gets a value from the band midpoints, using the Rank-Order Centroid (ROC) method. See [Calculation Methods](../reference/calculation-methods.md).
- **The driver scaling range** — the range used to turn a driver's factor total into a 0–100 score — is built from each linked factor's top value.

A validated "Yes" gets its value from the analysis: the tier of the factor criterion your answer meets, and a value inside that tier of the factor's bands.

---

## 5. Requirements

The requirements the analysis can find. Click a requirement to see its description and category, change which drivers it affects, and edit its **tier bands**.

A requirement's tier bands also set its **base difficulty**: the base difficulty is the top of its Large band. Moving **Scale maximum (Large upper)** (3 to 10) changes both, and the lower bands adjust to fit.

### How a requirement's difficulty is set

1. The analysis links the requirement to the "Yes" answers that show it applies.
2. Each linked answer keeps the tier it was validated at. The analysis gives it a score inside this requirement's band for that tier. An answer that was not validated gets an ROC score on this requirement's bands.
3. The requirement's difficulty is the **highest** of its linked scores.
4. A driver's difficulty combines the difficulties of all the requirements that affect it, using **Compounding Difficulty**.

---

## 6. Questions

The assessment questions, grouped as Workload Context, Gravity, Differentiation, Commercial and Organizational; each group shows how many questions it has. Click a question to edit it.

### Factor impacts

Each factor a question affects shows as a chip such as `Portability: Yes ↓ / No –`. ↑ means the answer raises the factor score, ↓ lowers it, and – leaves it unchanged.

Click a chip to choose **Increase**, **Decrease** or **Neutral** for **Impact when Yes** and **Impact when No**. Each choice shows its reason underneath. You can also add a factor (a new link starts as Yes Decrease, No Neutral) or remove one.

You set only the direction here, never the size. The size comes from the analysis, and you can change it in Review & Adjust.

**Impact when No** can be **Increase** or **Neutral**. **Decrease** is not available for a No: a No is never sized by the analysis, and only a No that raises a factor has a size (the top of the factor's Large band), so there would be nothing to decrease by. A configuration that sets a No to decrease is refused when it is saved.

### Gravity configuration

The decision-point questions (Gravity, Differentiation, Commercial and Organizational) also show **Gravity Configuration:**

- **Normal gravity / Inverted (concentration risk)** — normally, a provider you name in your answer gains gravity. When inverted, the other providers gain it instead.
- **Gravity drivers** — the drivers the question's gravity counts towards. You can add or remove them.

The gravity score for each provider you name is not set here. It comes from the analysis (or, for an answer that was not validated, from ROC), and you can change it in Review & Adjust.

---

## What this page does not change

You cannot change these on this page:
- the provider list;
- the ⓘ explanation texts;
- the gravity scale and gravity tier bands;
- which questions count towards the leaving cost;
- the knowledge files the AI reads (see [Customising Knowledge Files](./customising-knowledge-files.md));
- any names, short labels, descriptions, categories or example texts. A driver's or factor's `shortLabel` in `data/drivers.json` or `data/factors.json` is the label tiles, diagrams and tables show (its `name` when there is none); edit it in your repository (see [Configuration Files](../reference/configuration-files.md));
- the readiness and migration complexity band names.

You also cannot add or remove drivers, factors, requirements, questions or synergy rules here. The five drivers are fixed: configuration validation rejects a `data/drivers.json` that adds or removes one, and adding or removing a driver needs a code change and new scenario files, which carry one priority per driver. Their names, short labels, descriptions, factor weights, priority range and `gravityIsRisk` (whether gravity on the driver is a risk) are set in `data/drivers.json` (see [Configuration Files](../reference/configuration-files.md#driversjson)).

---

## Related documentation

- [Calculation Methods](../reference/calculation-methods.md) — every calculation these settings feed.
- [Configuration Files](../reference/configuration-files.md) — every configuration file, its rules, and how to change it before deploying.
- [Architecture](../reference/architecture.md) — where the configuration is stored and served.
- [Multicloud Readiness](../explanation/readiness.md) — how factor and driver scores are worked out.
