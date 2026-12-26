# User Guide

This guide walks you through the Multicloud Placement Advisor, from opening it to saving your results. It assumes you know nothing about the tool. For each stage it tells you **what happens**, **what you'll see**, and **the decisions you'll make**.

The tool helps you weigh where a workload could run — on AWS, Azure, GCP or another provider, or across more than one of them. It shows its findings in two halves:

- **Readiness** — how ready the workload is to run on more than one provider, judged on its own merits.
- **Gravity** — which provider your answers tie the workload to, weighted by your priorities.

You don't need the mathematics to use the tool. If you want it, every number is explained in [Calculation Methods](../reference/calculation-methods.md).

> [!IMPORTANT]
> Generative AI can make mistakes. Check the AI's interpretation of your answers in **Stage 3: Review and Adjust**,
> and read the findings critically before acting on them: they inform a placement decision, they do not make it.
> See the [AWS Responsible AI Policy](https://aws.amazon.com/ai/responsible-ai/policy/).

---

## In short

1. **Workload Context:** you describe the workload, choose the providers to compare, and set your priorities.
2. **Assessment:** you answer the questions, and the AI checks each answer before you move on.
3. **Review and Adjust:** you check every value the analysis proposes and change any you disagree with. You can come back to it from Results to change a decision.
4. **Results:** you read readiness, provider gravity and the Findings Summary, compare migration costs from your own estimates, and can save, export or ask the chat about them.

---

## Words used in this guide

- **Provider** — a cloud provider such as AWS, Azure or GCP, or another one you add.
- **Provider id** — the short code the tool keeps a provider's scores and results by, such as `aws` or `digitalocean`. It is built from the provider's name.
- **Driver** — one of five things you care about: Performance, Cost, Resilience, Compliance & Regulatory, and Vendor Lock-in Avoidance.
- **Factor** — one of the characteristics of the workload, such as Portability. Your answers move factor scores; factor scores feed the driver scores.
- **Requirement** — a technical challenge the analysis finds in your answers. Each has a difficulty that lowers the scores of the drivers it affects.
- **Tier** — Small, Medium or Large: how strongly something applies.
- **Validation** — the AI check of each answer while you take the assessment.

---

## Before You Start

The tool runs in your browser. You need:

| You need | Why |
|----------|-----|
| The address of your deployment | That's where the tool runs |
| A login, if your deployment has one | Deployments require a sign-in by default. An administrator adds you (see [Managing Users and Roles](./managing-users.md)) |

You can also run the tool on your own computer, with no sign-in (see [Run locally](./deployment.md#run-locally)).

You don't have to prepare anything or finish in one sitting. You can save your progress at any point and continue later (see [Saving and returning](#saving-and-returning)).

---

## Three Ways In

The home page has three buttons:

| Button | Use it when… |
|--------|--------------|
| **Start Interactive Assessment** | You are assessing a workload for the first time |
| **Upload Scenario** | You have a saved scenario file and want to run the analysis on it again |
| **Upload Analysis Report** | You want to look at the results of an analysis someone exported |

The first two lead to the same analysis and the same Results page. The third opens saved results without recalculating them.

---

## Path A: Interactive Assessment

### Stage 1: Workload Context

#### What Happens

You describe the workload and say what matters to you. Opening this page clears any assessment in progress in the browser.

#### What You'll See

One page, **Workload Context**, with four parts:

- **Workload Information** — a name and a description, both required.
- **Current Provider** — where the workload runs today. Select a listed provider, On-Premises, Not Deployed, or Other to enter a name.
- **Target Providers** — the providers to compare. Choose from the list, which includes providers such as Cloudflare, CoreWeave, and DigitalOcean, or type others under **Other providers** and click **Add** (up to 80 characters each). You need at least two and can have up to six.
- **Strategic Priorities** — one slider per driver, from 1 (low) to 5 (high). Each starts at 3.

#### Typing a provider name

A name you type under **Other** is checked against the providers already offered, and for a target against the names you added before it. The check shows under the box a moment after you stop typing:

| You see | What it means | What to do |
|---|---|---|
| An error: "can't be added. This name produces the provider ID …, which … already uses" | The name gives the same provider id as a provider already offered. The tool keeps scores and results by that id, so it can't hold two providers with it | Click **Cancel** and select that provider from the list, or change the name, for example by adding the region or product name |
| A warning: "may be a duplicate of …" | The name resembles the providers it names, such as AWS for `Amazon Web Services` | Click **Confirm** if it is a different provider, **Cancel** and select it from the list, or change the name |
| An error: "Provider names must be 80 characters or fewer" or "Use a provider name containing letters or numbers" | The name is too long, or has no letters or digits to build a provider id from | Change the name |
| Nothing | The name matches no provider | For a target, click **Add**. A current provider is used as typed |

**Cancel** clears the name you typed; for the current provider it also clears **Other**, so you can select from the list. If you change a name after you confirm it, it is checked again. Why the check matters is in [Your Workload Details](../explanation/workload-details.md#provider-names-you-type).

#### Decisions You'll Make

- **Name your current provider accurately.** Migration complexity measures how hard it would be to move off it.
- **Confirm a typed name only for a different provider.** If the warning names the provider you mean, select it from the list, so its answers and gravity stay on one provider.
- **Choose priorities honestly.** If every driver is 5, nothing stands out.

Click **Start Assessment** when every field is filled in.

---

### Stage 2: Assessment

#### What Happens

You answer the questions about the workload. Each answer is checked by the AI before you move on. You don't score anything yourself; you describe the workload.

#### What You'll See

The questions come in five groups:

| Group | About |
|-------|-------|
| Workload Context | How the workload is built |
| Gravity | Where your data lives and how it moves |
| Differentiation | Provider-specific services and capabilities |
| Commercial | Contracts, commitments, licensing |
| Organizational | Team skills and ways of working |

The progress bar at the top shows how many questions each group has.

Each question shows a short note on why it matters, asks **"Does this apply to your workload?"** with **Yes** and **No**, and has an **Examples** section you can open.

- For a Workload Context question, a **Yes** asks for details in one box, up to 2,000 characters.
- For the other questions, a **Yes** shows **Applies to:** with one switch per target provider. You give details for each provider you switch on, up to 2,000 characters each. If your current provider is not one of your targets, questions that affect migration complexity also list it as "(current)". Its answers are used to work out the cost of leaving it, not where to place the workload.

You can't continue from a **Yes** without details.

#### How each answer is checked

When you click **Validate & Continue**, the AI checks your answer against the question's **severity tiers** (Small, Medium, Large). For a question with providers, it checks each provider's details separately. The answer passes only when every provider you named has enough detail to place it in a tier.

- **If it needs more detail,** you see "Please add these details to your answer, in your own words:" with follow-up questions, and a reminder that the answer is checked on its own, so a reply like "c" cannot be understood. Add the details to your answer in a full sentence. They cover every provider that is missing detail in one go. Each follow-up carries a badge showing where it came from: ORG-KB (your organisation's knowledge), EXT-KB (external knowledge), MIXED-KB (both) or AI-DERIVED (the AI, with no knowledge source). Click **Validate & Continue** to send your extra detail, or **Continue without validation** to move on.
- **If the check itself fails,** you see "This answer could not be checked" with **Retry check** and **Continue without validation**.
- **A very short answer**, under 10 characters, is sent back straight away, without the AI, asking for more detail.

While the check runs, you cannot change the answer: the Yes/No choice, the provider toggles and the text boxes are locked. They unlock when the check asks for more detail or fails, and the next question opens when it passes. After the last question, **Validate & Continue** and **Continue without validation** open the first question again.

**If you change an answer,** it is not validated until you check it or move on without checking. While the question you are on has an answer that is not validated, you cannot go back, click another question on the progress bar, or click **Save Scenario**. If you try, you see **Your answer is not validated**: you cannot continue without selecting **Validate & Continue** or **Continue without validation**. Select one, then go back, jump or save again. This applies to a new answer you have not checked as well as to a change to one you have.

Validation sets each answer's tier for the question. The analysis keeps that tier when it scores gravity and requirements, and sets the score within it. For each factor an answer can affect, the analysis decides the factor's own tier from the factor's criteria (see [Sizing Factors](../explanation/ai/sizing-factors.md)).

#### The progress bar

At the top of the page is a progress bar with one cell per question, grouped by section. It shows "Question N of" the total, how many answers are validated, continued without validation, or not answered, and how many of each section's questions you have answered.

| Cell | Means |
|------|-------|
| ✓ green | Answered and validated (or a No, which needs no check) |
| ! amber | Answered, but you moved on with **Continue without validation** |
| grey | Not answered yet, an answer that is not validated (you changed it, or typed it and have not checked it), or a question an uploaded scenario flagged for clarification that you have not validated or continued yet |

Click any cell to jump to that question, unless the question you are on has an answer that is not validated (see above).

An amber answer is not sized by the AI. It gets a fixed value calculated with the Rank-Order Centroid method, from how many examples each factor it affects has in each tier (for readiness), or how many findings the question has in each tier (for gravity and requirements) (see [Calculation Methods](../reference/calculation-methods.md)). You can change it in Review & Adjust.

The bar along the bottom of the screen shows where you are in the whole journey: **Assessment**, **Review & Adjust**, **Analysis**.

#### Saving and returning

**Save Scenario**, at the top of the Assessment page, downloads your answers so far, including which questions are validated, amber or not answered. You cannot save while the question you are on has an answer that is not validated: select **Validate & Continue** or **Continue without validation** first. Upload the file later with **Upload Scenario** to carry on (see [Path B](#path-b-upload-a-scenario)).

#### Decisions You'll Make

- **Answer as the workload is today**, not as you'd like it to be.
- **Give specific detail.** "Yes — the order service uses one provider's managed queue and its own SDK" tells the AI much more than "Yes".

#### Getting your findings

**Get Findings**, at the top of the Assessment page beside **Save Scenario**, runs the analysis. You can answer the questions in any order and use it when you are ready. It is greyed out until every question is green or amber. One line under it says where you are:

- **Answer every question to get findings: N not answered** — while any question is grey: not answered yet, or changed and not yet checked.
- **AI cannot score unvalidated answers, they get fixed ROC values instead: N not validated** — once no question is grey, if N answers are amber. They get the fixed Rank-Order Centroid (ROC) value described above, not a score from the AI; the ⓘ explains the method. Validate them for a score from your answers, or change them in Review & Adjust.

The analysis shows its progress. Then **Review & Adjust** opens.

---

### Stage 3: Review and Adjust

#### What Happens

The analysis proposes numbers from your answers. Here you see them and correct anything you disagree with. The tiles update as you edit. The readiness score, driver scores and findings are worked out once, when you click **Accept and Continue**, from the values you accepted.

#### What You'll See

Two sections you can open:

**Readiness** — factors and requirements. Changes here affect the readiness score.

- **Factor tiles** — each factor's total. Green is positive (helps), red is negative (holds it back), grey is neutral. Click a factor to see the questions that affect it, then a question to see the question's severity tiers with the tier the analysis chose for this factor marked (judged against the factor's own criteria), a slider from 0 to the top of the Large band, labelled with the Small, Medium and Large bands in use, and **How is this calculated?**.
  - Where you answered **No** to a question about a problem, and the question says a No raises that factor, the factor is credited with its tier maximum, the top of the factor's Large band. The rationale says so and the panel shows the number.
  - A **Yes** you didn't validate shows its calculated value and how it was worked out.
  - Each question shows a **Link assessment**: whether the analysis linked your answer to this factor, and why. A question it did not link is marked *not linked* and adds nothing. A question configured as neutral for your answer shows *0* and its Link assessment is *Neutral*; only Model Configuration can change it. A question that cannot affect the factor is marked — and faded.
  - With no factor selected, each question shows its total across the factors, or *not linked* if the analysis linked it to none of the factors it can affect. Click it to see each of those factors with its link assessment.
- **Requirement tiles** — every requirement. An active requirement shows its score: the highest score among the questions linked to it. Others are grey at 0. With a requirement selected, a question not linked to it is marked *not linked*. Click one, then a question, to see its **Link assessment**: whether the analysis linked your answer to that requirement, and why.

**Provider Gravity** — how strongly each answer ties the workload to each provider. Changes here affect gravity only.

- **Provider tiles** with each provider's current gravity total.
- **A question map** showing the strongest provider score on each question, or one provider's tier and score when you select it.
- **A question panel** showing your answer for that provider, the severity tiers with the AI's tier marked, a slider from 0 to the top of the Large band, labelled with the Small, Medium and Large bands in use, and **How is this calculated?**. Each driver the question affects gets: score × (driver priority ÷ sum of all priorities) × the gravity scale. **How is this calculated?** shows the numbers.
- On the concentration-risk question, the panel says which providers your score sends gravity to. A higher score there pulls the workload away from the provider you named.

Values from answers you didn't validate are marked ⚠.

#### Decisions You'll Make

- **Change any value you disagree with.** Move the slider; the tier follows the score, using the bands set for that factor, requirement or gravity on the **Configure Model** page or in the model configuration. A box appears for your rationale.
- **Link a factor contribution** the analysis did not link: click **Link**, choose a tier and score, and write your rationale.
- **Unlink a requirement** that doesn't apply, or **Link** one the AI missed. A new link starts as **Not Set**, and you must choose a level before you can accept the section.
- **Set a provider's gravity score to 0** to remove it on that question. You can't link or unlink providers here; they come from your answer.
- **Make a ⚠ value your own** by changing its score or its rationale; its ⚠ goes.
- **Accept each section.** While any ⚠ is left in a section, its button reads **Accept unvalidated factors**, **Accept unvalidated requirements** or **Accept unvalidated gravity** and is amber: clicking it keeps those values as they are. Once none are left, it reads **Accept factors**, **Accept requirements** or **Accept gravity**.
- **Accept and Continue** is available once all three sections are accepted.

**Accept and Continue** calculates the result and opens Results. If the calculation fails, the page stays open with "Could not recompute scores. Your edits are kept; adjust again to retry."

#### Coming back to Review and Adjust

You can go back to Review and Adjust from Results, for example to change a decision. The page first checks whether the configuration has changed since the analysis ran:

- **The configuration has not changed:** choose **Keep my changes** to carry on with the values you accepted, or **Start again from the AI's values** to clear your changes. Either way, **Accept and Continue** calculates the result again.
- **The configuration has changed:** the AI's values were judged under the old configuration, so your changes cannot be carried over. Choose **Run the analysis again**: the analysis runs with your answers and Review and Adjust starts afresh. **Back to Results** leaves the result as it is.

Your changes are kept. They are saved with the scenario, and the chat on the Results page knows about your factor, requirement and gravity changes.

---

## Path B: Upload a Scenario

### What Happens

You load a scenario file saved earlier. The **Scenario Validation** page checks whether every question was answered. Every answer with details is checked by the AI again, and the analysis runs against the current configuration.

### If the scenario is complete

The checks and the analysis start straight away, and then **Review & Adjust** opens. Any changes saved in the scenario are applied to the new analysis.

### If the scenario is incomplete

You see "This assessment is incomplete", how many questions are answered in each section, and three buttons:

| Button | What it does |
|--------|--------------|
| **Cancel** | Discards the upload and returns to the home page |
| **Assessment** | Opens the questions at the first unanswered one. Nothing is analysed yet |
| **Review & Adjust** | Carries on straight away, treating every unanswered question as **No** |

Choosing **Review & Adjust** doesn't record those questions as answered. If you save the scenario again and upload it, you are asked to complete it again.

### If some answers need attention

- **"N answers could not be checked"** — choose **Retry failed checks**, or **Continue without validation** (those answers become amber).
- **"N areas require clarification"** — each shows your current answer and what is needed. **Provide Clarifications** opens just those questions. Each one counts as not answered until you select **Validate & Continue** or **Continue without validation** on it, even if the file marked it validated. **Get Findings** counts only those questions.

---

## Understanding Your Results

The Results page is headed **Workload Placement Analysis**. Read it from the top down: **Multicloud Readiness**, then **Provider Gravity Analysis**, then the **Findings Summary**. When the workload is deployed on a provider and has another target provider, the **When does moving clouds pay off?** comparison follows it.

### Multicloud Readiness

A score from 0 to 100: how ready this workload is to run on more than one provider. It is a priority-weighted average of the five driver scores.

The score falls in a band, from **Critical** up to **Excellent**. The ⓘ on the score shows the bands in use; an administrator sets them on the **Configure Model** page.

Click the score to open **Driver Readiness**, **Factors** and **Questions**.

### Driver and factor detail

For each driver you see:
- **How is this calculated?** — every step, with your numbers.
- Five cards. **Priority** shows the priority you gave the driver, which counts only when the drivers are combined into the overall score. Then, in the order they are applied: **Factor Adj** (the weighted sum of the driver's factor scores), **Synergy** (bonus points when two factors are both strong), **Base Score** (the factor adjustment placed on a 0–100 scale) and **Difficulty** (the reduction for requirement difficulty).
- **Factor Influences** — each factor's score, its weight for this driver, its contribution and its effect: Helps, Hurts or No effect.
- **Requirement Links** — under the driver's difficulty, each question linked to the driver's requirements, with its tier and score, its source, its **Link** assessment and its explanation. Links the analysis proposed and then refused are listed too, each with its reason.

Under **Factors**, click a factor to filter the **Questions** list below to that factor: each question shows its value for that factor, *not linked* if the analysis did not link it, or — if it cannot affect that factor. Open a question to see its **Factor Impacts** for that factor. With no factor selected, each question shows its total and all its factors, or *not linked* if the analysis linked it to none of them.

The same factor can help one driver and hurt another. For example, needing specific hardware helps Performance but hurts Vendor Lock-in Avoidance.

### Provider Gravity Analysis

One card per provider, with a strength index from 0 to 100 and its gravity points. Your current provider has a **Current** badge. **How is this calculated?** shows each provider's total, its gravity by driver, and how the strength index is scaled. Click a provider to see its benefits and risks, its gravity by driver (with the formula), and the questions that created it. Click a driver to see its gravity sources and any **Risks**: each risk names the question, the provider and the gravity behind it — for example, gravity another provider has on that driver that this one does not, or a concentration risk on the provider you named, whose gravity goes to every other target. Every number traces back to an answer.

### The Findings Summary

#### What Happens

The Findings Summary brings together what your answers and priorities show: the provider with the most gravity, how firm its lead is, readiness, and migration complexity. It is hidden until you ask for it.

#### What You'll See

Under **See the Findings Summary**, click **Get a Summary of Findings**. An **Important Notice** reminds you to have the findings checked by your technical and business teams. Then come four tiles:

| Tile | Shows |
|------|-------|
| **Highest Gravity Provider** | The provider with the highest gravity total and its points. Providers with exactly the same highest total are shown together as tied. **None** when no answer gives any provider gravity |
| **Gravity Lead** | How often that provider stays on top when each AI score is varied within its tier, against the firm-lead threshold shown on the tile: **Firm lead** in green, or **Lead not firm** in amber with the provider close behind. On a tie it shows **Tied** in red, with "Neither is ahead" or which way the tie leans |
| **Multicloud Readiness** | The readiness band, coloured by the band, and the score out of 100 |
| **Migration Complexity** | **Low** (green), **Medium** (amber) or **High** (red), with the score and the provider you would move off. **Not applicable** when the current provider is Not Deployed |

Click a tile to open its detail below the tiles; one is open at a time:

- **Highest Gravity Provider** — the **Benefits & Risks** of the provider, or of each tied provider side by side, and **How is gravity spread?**: each provider's share of all the gravity against an equal share.
- **Gravity Lead** — **How solid is the lead?**: a bar per provider against the threshold, the answers the lead depends on, and **How is this calculated?** with every step.
- **Multicloud Readiness** — **Readiness considerations**: the readiness losses to consider before moving the workload, that is how many of the points short of 100 each driver loses, how many come from its factors and how many from requirement difficulty, and the biggest cause of each.
- **Migration Complexity** — the calculation table, the bands, **How is migration complexity calculated?** and **How are leaving costs calculated?**.

A lean on a tie means one tied provider comes out on top clearly more often in the varied scores, because its scores have more room to rise in their tiers. The providers are still tied on gravity.

Every tile and its working is explained in [Findings Summary](../explanation/findings-summary.md).

#### Decisions You'll Make

- **Look into a lead that is not firm.** Open **How solid is the lead?** to see which scores can move it and which answers it depends on.
- **Use the findings with your own knowledge.** The tool shows where gravity sits, how firm the lead is, readiness and complexity. The placement decision is yours.

### Compare migration costs

On Results, for a workload deployed on a current provider with at least one other target provider, open **When does moving clouds pay off?** to compare the cash cost of staying, moving now, and moving when your commitment expires. Choose a destination and enter a monthly cost after moving and a one-time migration cost for it. Enter 0 when a cost does not apply. You can switch between destinations and return to the estimates you entered for each. **Load example** fills in illustrative costs for a portable media workload, and **Restore my inputs** returns to your earlier comparison.

The comparison shows cumulative, undiscounted USD totals for staying and moving now. It also shows moving at expiry when an active commitment ends early enough for the move to happen inside the comparison period. For an active commitment, enter its months until expiry, the monthly commitment this workload uses (as part of its monthly cost to stay), and how much other workloads can absorb each month. Enter a different monthly cost to stay after expiry if the rate changes; leave it blank to use the same amount throughout. For moving now, the comparison shows the additional unused commitment left each month through expiry, and if the commitment runs past the comparison period, the unused amount due after the period is shown separately and excluded from the move-now total.

Break-even is the first month at or after cutover when moving costs at most as much as staying and stays at most as much through the end of the comparison period; an option that matches staying every month says so. **How costs are calculated** lists the operation before the move, the operation after it, extra unused commitment, the one-time migration cost and the total for each option. Monthly costs are constant within each phase, and a move starts at the beginning of a month.

This comparison is calculated in your browser from the separate cost inputs only. It does not change the assessment results, provider gravity or findings, calls no API, and is kept out of saved scenarios, the downloaded full report and the audit PDF. Inputs reset when you leave the page.

---

## Asking the AI About Your Results

**Ask About This Report** opens a chat about your results. It knows your answers, scores, findings and the changes you made in Review & Adjust, and explains the numbers and how each was calculated. It does not choose a provider for you; see [Chat Agent](../explanation/ai/results-chat.md). It suggests questions such as:

- "Why does GCP have more gravity than AWS?"
- "What's driving my low resilience score?"
- "What should we improve first?"
- "Explain the migration complexity rating"

**Close Chat** hides it.

---

## Saving Your Work

| Button | File | Contains | Use it to |
|--------|------|----------|-----------|
| **Save Scenario** | `scenario-<name>-<date>.json` | Your inputs: workload details, priorities, answers and their validation results, your Review & Adjust changes, and which questions are answered. No results | Continue later, share with a colleague, or run the analysis again |
| **Download Full Report** | `report-<name>-<date>.json` | Your inputs, the results including the Findings Summary, and the configuration that produced them | Keep a fixed record of this result |
| **Generate PDF Report** | `audit-report-<name>-<date>.pdf` | A readable audit record: the findings, the readiness considerations, provider gravity, every answer, and the scoring configuration on the day, with the full report attached inside the PDF | Keep or print a record for audit, or share the result with people who don't use the tool |

**Save Scenario** is on the Assessment page and the Results page. **Download Full Report** and **Generate PDF Report** are on the Results page. **View Report Config**, on the Results page, shows the configuration that produced these results.

A scenario is analysed again each time you upload it, against the configuration at that time. A report is never recalculated. To read a report file in another tool, see [The Report File](../reference/report-file.md), which describes every field.

### The PDF report

Click **Generate PDF Report**. The button shows **Generating…** for a few seconds, then your browser saves the PDF. Each section starts on a new page, and the cover lists the pages to print if you want the report without its appendices. The PDF carries a fingerprint you can use to check that it matches the data inside it. See [The PDF Audit Report](../reference/audit-report.md) for what each section holds and how to verify it.

### Uploading a report

**Upload Analysis Report** on the home page opens the results exactly as they were saved, including the Findings Summary and the names you typed for any other providers. Nothing is recalculated. If not every question was answered, a notice appears first ("…questions were treated as “No”…"), and you click **I understand — show the report**.

---

## If Something Goes Wrong

| You see | What it means | What to do |
|---|---|---|
| **Unable to load configuration** (Workload Context) or **Unable to load assessment** | The page could not fetch the questions or settings from the app | Click **Retry**. If it keeps failing, check you are still signed in, or ask whoever runs the deployment |
| **Your answer is not validated** | You changed the answer on this question, or typed one you have not checked, and tried to go back, jump to another question or save | Select **Validate & Continue** to check it, or **Continue without validation** to keep it unvalidated, then repeat what you were doing |
| **This answer could not be checked** | The AI check on one answer failed | Click **Retry check**, or **Continue without validation** to move on with the answer unvalidated |
| **The analysis failed** | One of the analysis tasks failed; the cause is shown, and no partial result is kept | Click **Retry analysis**. Your answers are kept |
| **Scenario could not be processed** | The uploaded scenario file could not be read | Click **Retry**, or check you uploaded a scenario file saved by the tool |
| **Could not recompute scores** (Review and Adjust) | The final calculation failed | Your edits are kept; adjust a value again to retry |
| **Sorry, something went wrong. Please try again.** (chat) | The chat could not answer | Ask again; keep messages under 2,000 characters |

---

## Changing How the Model Scores

The **Configure Model** page (the cog icon) shows the scoring settings: weights, tier bands, readiness bands, migration complexity bands, the firm-lead threshold and more. Anyone who can open the app can view it. On a deployment with sign-in, saving changes requires the `model-admins` group (see [Managing Users and Roles](./managing-users.md)). See [Configuring the Scoring Model](./model-configuration.md).

---

## Related Documentation

- [Calculation Methods](../reference/calculation-methods.md) — every method the tool uses, with its published source
- [Configuring the Scoring Model](./model-configuration.md) — viewing and changing the scoring settings
- [Gravity](../explanation/gravity.md) — how gravity is worked out
- [Findings Summary](../explanation/findings-summary.md) — the Findings Summary tiles and how each is calculated
- [The PDF Audit Report](../reference/audit-report.md) — what the PDF holds and how to verify it
- [The Report File](../reference/report-file.md) — every field of the report file
- [Architecture](../reference/architecture.md) — what you deploy and how it fits together
