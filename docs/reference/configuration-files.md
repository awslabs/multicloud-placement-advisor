# Configuration Files

This page is for administrators and developers who set up the Multicloud Placement Advisor before deploying it. It explains how the app gets its configuration, lists every configuration file, and for each one says what it configures, which rules its values must follow, and how to change it.

To change the configuration of a running deployment from the browser instead, see [Configuring the Scoring Model](../guides/model-configuration.md).

---

## Words used on this page

- **Configuration file** — a JSON file in the repository's `data/` folder that sets how the app scores a workload or what it shows.
- **Configuration bucket** — the deployment's private S3 bucket for configuration (stack output **ConfigBucketName**).
- **Deployed files** — the copies of the configuration files a deployment uploads to the configuration bucket, under `base/`.
- **Saved changes** — the changes administrators save on the Configure Model page. The app keeps them in one file in the configuration bucket, `config-overrides.json`, as a list of the values that differ from the deployed files.
- **Configuration** — the seven scoring files the app loads together and checks together: the deployed files with the saved changes applied.
- **Snapshot** — the copy of the scoring documents (all seven files except `explanations.json`) an analysis result carries, so a saved report always shows the configuration that produced it.
- **Id** — the short code that names an item, such as `DRV001` (a driver), `F005` (a factor) or `REQ010` (a requirement). Files refer to each other by id.
- **Provider id** — the id of a provider, such as `aws` or `digitalocean`, built from the provider's name. The app keeps each provider's scores and results by it.
- **Tier band** — the range of numbers one tier (Small, Medium or Large) covers.

---

## In short

- The configuration files live in the repository's `data/` folder. Every deployment uploads them to the configuration bucket, and the app reads them from there.
- Seven of the files form the scoring **configuration**: the app loads them together, checks their rules and the references between them (see [Rules the tests check](#rules-the-tests-check) for the few it leaves to the tests), and refuses to run on a configuration that breaks a rule.
- Saving on the Configure Model page stores only what the administrator changed. A deployment replaces the deployed files and leaves the saved changes as they are, so a value you change in `data/` takes effect unless an administrator has changed that same value.
- `providers.json` fills the provider lists on Workload Context. The app reads it from the deployed files on every request; it has no saved changes. Each provider's id is built from its official name, by the rule in [Naming a provider](#naming-a-provider); `none` is the one exception.
- To set your own defaults: edit the files on a branch, run `python3 scripts/check_config.py` and the tests, commit, and deploy.

---

## How the app gets its configuration

### What a deployment uploads

When you deploy, the deployment script uploads the eight configuration files in `data/` to the configuration bucket, under `base/`: `base/drivers.json`, `base/factors.json` and so on, `providers.json` included. Each deployment replaces the files there with the `data/` folder as it was in your repository when you deployed.

The web app holds no configuration of its own. Every screen asks the API for the configuration it shows.

### The scoring configuration

The app loads these seven files together:

| File | Configures |
|---|---|
| `drivers.json` | The five drivers |
| `factors.json` | The factors |
| `questions.json` | The questions |
| `requirements.json` | The requirements |
| `model_config.json` | The scoring parameters |
| `synergies.json` | The synergies |
| `explanations.json` | The help texts behind the ⓘ icons |

To load them, the app reads the seven deployed files and applies the saved changes. It then checks each file against its rules (`explanations.json` has none), and checks that the ids one file names exist in the file they point to; the drivers a synergy names are left to the tests. A configuration whose deployed files fail any check is not used: analyses cannot run, and the Configure Model page shows "Configuration unavailable".

The app also works out a fingerprint of the whole configuration (a SHA-256 hash). Every analysis result records that fingerprint and a copy of the six scoring documents (not `explanations.json`), its snapshot.

### Why the seven files load together

- **The files depend on each other.** A question names the factors it moves, a driver names the factors that feed it, and a requirement names the drivers it affects. Checking them together means the app does not run with a factor, driver or question reference to something that is missing.
- **A save is checked whole.** A change saved on the Configure Model page is checked with the rest of the configuration before it is stored, so no analysis runs on a configuration that breaks a rule.
- **A result can be traced.** The fingerprint names exactly which configuration produced a result, and the snapshot lets a downloaded report show that configuration later.

### Deployed files and saved changes

```mermaid
graph TD
    A["Your repository: data/*.json"] -->|deploy uploads| B["Deployed files: base/*.json in the configuration bucket"]
    C["Configure Model page: Save"] -->|stores the values that differ| D["Saved changes: config-overrides.json"]
    B --> E["The app applies the saved changes to the deployed files"]
    D --> E
    E --> F["The configuration every analysis and screen uses"]
    B -->|"base/providers.json, read on every request"| G["Workload Context provider lists"]
```

- **Saved changes are the values that differ.** When an administrator saves, the app compares the configuration on the page with the deployed files and stores each difference: a changed value, an added or removed field, or an added or removed item such as a factor. Setting a value back to its deployed value removes that change.
- **A deployment never touches the saved changes.** It replaces the deployed files only. Every value an administrator has not changed follows your new `data/` files; every value an administrator has changed keeps the administrator's value.
- **A saved change that no longer applies is left out.** If a deployment removes what a change was made to (a factor that is no longer in `factors.json`, say), or the change would make the configuration break a rule, the app leaves that change out and records it in the API's log. When an administrator next opens the Configure Model page, the app deletes those changes and lists them on the page.
- **Reset to Default Configuration removes them all.** On the Configure Model page, a model administrator can remove every saved change at once, after a warning, so the configuration is the deployed files again (see [Reset to the default configuration](../guides/model-configuration.md#reset-to-the-default-configuration)).
- **Each analysis reads the configuration when it starts,** so a deployment or a save applies from the next analysis.
- **To keep your repository the source of the configuration,** make changes in `data/` and deploy. If administrators also save on the Configure Model page, copy each change back into the files, so the two do not drift apart.

To see a deployment's saved changes, download the file with your deployment's bucket name, region and AWS profile:

```bash
aws s3 cp s3://<ConfigBucketName>/config-overrides.json - --region <region> --profile <profile>
```

An error ending `(404) when calling the HeadObject operation: Not Found` means no one has saved a change, so the deployment uses the deployed files as they are. Otherwise each entry in `overrides` names the file (`document`), where in it (`path`), what it did (`op`: `set`, `remove` or `add`), the new value, the deployed value at the time, and when and by whom it was saved. The bucket is versioned, so an earlier version of the file can be restored.

### Running locally

When you run the app on your computer (see [Run locally](../guides/deployment.md#run-locally)), there is no configuration bucket. The app reads the files straight from your repository's `data/` folder, with no saved changes, and refuses saves on the Configure Model page. Edit the files in `data/` instead: each analysis reads them again when it starts, and the other screens show the change after the next analysis or after you restart the app.

### Where providers.json fits

`providers.json` is not part of the scoring configuration. The app reads it from the deployed files on every request and checks it against its rules. Its only job is to fill the two provider lists on the Workload Context page.

---

## Before You Start

You need:

- A copy of the repository, on a branch of your own. Run every command from the repository's top-level folder.
- Python 3.13 or newer with the backend packages installed in a virtual environment, as in [Running the Tests: Install the dependencies](../testing/running-the-tests.md#install-the-dependencies).
- A text editor that shows JSON errors, so you notice a missing comma or bracket straight away.

Check your setup:

```bash
python3 scripts/check_config.py
```

You should see:

```text
Configuration is valid
```

If you see `ModuleNotFoundError`, the backend packages are not installed in the Python you ran. Activate the virtual environment and run it again.

---

## Change a configuration file

1. **Create a branch** for the change, for example `git checkout -b my-config`.
2. **Edit the file** in `data/`. The sections below give each file's rules.
3. **Check it:**

   ```bash
   python3 scripts/check_config.py
   ```

   It applies the rules the app applies when it loads the configuration. It does not check one limit the app also applies: the seven files together must be at most 150,000 bytes as compact JSON. When a rule fails it names the file and the rule, for example:

   ```text
   invalid model_config.json
   1 validation error for ModelConfigDocument
   gravity.firm_lead_threshold
     Input should be less than or equal to 1 [type=less_than_equal, input_value=1.5, input_type=float]
       For further information visit https://errors.pydantic.dev/2.13/v/less_than_equal
   ```

   Here `gravity.firm_lead_threshold` is the path to the value inside the file, and the line under it is the rule it broke. Fix the value and run the check again until it says `Configuration is valid`.
4. **Run the tests.** They check a few rules the app does not check (see [Rules the tests check](#rules-the-tests-check)) and that the app still scores the test scenarios:

   ```bash
   python3 -m pytest tests
   ```

   A change to a weight, a band or a question can change the scores of the test scenarios, and some tests then fail with the scores they expected. See [Running the Tests](../testing/running-the-tests.md) for how to read the results.
5. **Commit** the change and have it reviewed.
6. **Deploy** it. See [Deploy](../guides/deployment.md#deploy).
7. **Confirm the deployment uses it.** A value an administrator has changed on the Configure Model page keeps the administrator's value (see [Deployed files and saved changes](#deployed-files-and-saved-changes)). To let your value take effect, set that value back to the one in your file on the Configure Model page, or remove its entry from `config-overrides.json`.

### Rules every file follows

- **No extra fields.** Every configuration file accepts only the fields described on this page. A misspelt or unknown field fails the check with `Extra inputs are not permitted`.
- **Exact types.** A number must be a JSON number (`5`, not `"5"`), and `true` and `false` must not be in quotes.
- **Unique ids.** Two items in one file may not share an id.
- **References must exist.** An id that names an item in another file must be an id in that file. The app checks every reference except the drivers a synergy names; the tests check those.
- **Fields that start with `_`** (such as `_rationale`) are explanations for the people who maintain the file. No calculation or screen uses them, but where a section lists one as required, it must be present. The results chat is given the whole configuration, so it can quote them.

---

## The files at a glance

| File | Configures | On the Configure Model page |
|---|---|---|
| [drivers.json](#driversjson) | The five drivers, their factor weights and the priority scale | Some fields |
| [factors.json](#factorsjson) | The factors and their tier bands | Some fields |
| [questions.json](#questionsjson) | The questions, the factors they move and the gravity they create | Some fields |
| [requirements.json](#requirementsjson) | The requirements, the drivers they affect and their difficulty | Some fields |
| [model_config.json](#model_configjson) | The scoring parameters: gravity, migration complexity, driver assessment and readiness bands | Some fields |
| [synergies.json](#synergiesjson) | The synergies: bonuses when factors line up | Some fields |
| [explanations.json](#explanationsjson) | The help texts behind the ⓘ icons | No |
| [providers.json](#providersjson) | The provider lists on Workload Context | No |

For what the page cannot change, see [What this page does not change](../guides/model-configuration.md#what-this-page-does-not-change). Everything in the files can be changed in the files.

Each question and factor also has a knowledge file under `data/knowledge/`. Those are not configuration files: see [Knowledge Files](../explanation/knowledge-files.md) and [Customising the Knowledge Files](../guides/customising-knowledge-files.md).

---

## drivers.json

### Where

`data/drivers.json`, one of the seven scoring files.

### What it configures

The drivers: the five things a workload's readiness is scored on. For each driver, it sets how much each factor counts towards the driver's score and the scale the user sets the driver's priority on.

### Fields

The file holds one list, `drivers`. Each driver has:

| Field | What it does | Rules |
|---|---|---|
| `id` | Names the driver | Exactly `DRV001`, `DRV002`, `DRV003`, `DRV004` and `DRV005`, one each (`FIXED_DRIVER_IDS`) |
| `name` | The driver's name on every screen | Required, not empty |
| `shortLabel` | The shorter name tiles and tables show | Optional; when absent, `name` is shown |
| `description` | The text under the driver's priority slider on Workload Context | Required |
| `type` | Describes the driver for the people who maintain the file | Required, not empty; no calculation or screen uses it |
| `activationGuidance` | Describes when the driver matters, for the people who maintain the file | Required; no calculation or screen uses it |
| `factorWeights` | The factors that feed the driver: one entry per factor id, each `{"weight": number, "rationale": text}` | Each key must be a factor id in `factors.json`; `weight` is a number; `rationale` is text |
| `priorityRange` | The scale the user sets this driver's priority on: `{"min": whole number, "max": whole number}` | The same range on every driver; `min` at least 1 and `max` above `min` |
| `gravityIsRisk` | Whether gravity on this driver is a risk rather than a benefit. When `true`, every gravity source on the driver is listed as a risk for the provider it pulls towards, and the driver raises no "missing gravity" risk for the other providers. The shipped file sets it on Vendor Lock-in Avoidance (`DRV005`) only | Required on every driver; `true` or `false` |

### Example

One driver from the shipped file, with its long texts shortened:

```json
{
  "id": "DRV001",
  "name": "Performance",
  "shortLabel": "Performance",
  "type": "performance",
  "description": "Maximizing workload performance and customer experience ...",
  "activationGuidance": "Activate when the user answer relates to latency, throughput ...",
  "factorWeights": {
    "F005": { "weight": -0.8, "rationale": "Data gravity is the dominant performance lever ..." },
    "F007": { "weight": -0.5, "rationale": "Specific accelerator/chip requirements ..." }
  },
  "priorityRange": { "min": 1, "max": 5 },
  "gravityIsRisk": false
}
```

### How to change it

- **A factor's weight on a driver:** set its `weight` as in [Setting a factor's weight on a driver](#setting-a-factors-weight-on-a-driver), and update the `rationale` to say why.
- **Make a factor feed a driver:** add an entry for the factor id under the driver's `factorWeights`. Remove the entry to stop it feeding the driver.
- **The priority scale:** change `priorityRange` on all five drivers to the same values. The sliders, the stars, the readiness weights and the report all follow it.
- **Names and descriptions:** change `name`, `shortLabel` and `description` freely.
- **Whether a driver's gravity is a risk:** set `gravityIsRisk`.
- **Adding or removing a driver** needs a code change: the set of driver ids is fixed by `FIXED_DRIVER_IDS` in `app/backend/app/config_validation.py`, and the scenario files carry one priority per driver id, so they change too. A driver's name, description, weights, priority range and `gravityIsRisk` are configured here; every other part of the app reads the driver ids from this file.

### Setting a factor's weight on a driver

A weight has a sign and a size. Work each one out for the factor and driver pair in turn.

**Step 1: the sign.** Every factor score runs the same way: it is positive when the workload is favourable for multicloud placement (the factor's `positiveImpactDescription`), and negative when it is unfavourable (its `negativeImpactDescription`). The driver's score goes up by factor score × weight. So ask one question:

> When this factor is favourable for multicloud, does that help this driver?

- **Yes:** the weight is positive. A favourable score raises the driver's score, and an unfavourable one lowers it.
- **No, the unfavourable side is what helps:** the weight is negative. An unfavourable score then raises the driver's score.

**Step 2: the size.** How strongly the factor moves the driver. The app reads a weight's size as:

| Size | Reads as |
|---|---|
| 0.2 | Slight |
| 0.5 | Moderate |
| 0.8 | Strong |

Use one of these three, so the Configure Model page and the results describe the pair the way you mean it.

**Worked example (the numbers are an example).** Take Data Gravity on Performance:

1. Data Gravity is favourable for multicloud when the workload has little data gravity, because it can be placed anywhere.
2. For Performance, the opposite helps: a workload next to its data avoids moving data across providers, which costs latency and throughput. So "favourable for multicloud" does **not** help Performance, and the weight is negative.
3. Data gravity is one of the biggest influences on performance, so the size is Strong: the weight is −0.8.
4. With that weight, a workload whose answers give Data Gravity a score of −6 (much data gravity) adds −6 × −0.8 = +4.8 to Performance. A driver that gives Data Gravity a positive weight, such as Cost, loses points from the same score, because for Cost being able to move the workload is what helps.

In the results, a driver's working labels each factor **Helps** or **Hurts** for this workload. The app works that out from the sign of factor score × weight, so a negative weight shows as Helps when the factor's score is negative too.

---

## factors.json

### Where

`data/factors.json`, one of the seven scoring files.

### What it configures

The factors: the characteristics of a workload that answers move and that feed the driver scores. A factor's score is positive when the workload is favourable for multicloud placement and negative when it is unfavourable.

### Fields

The file holds one list, `factors`. Each factor has:

| Field | What it does | Rules |
|---|---|---|
| `id` | Names the factor; other files refer to it | Required, unique |
| `name` | The factor's name on every screen | Required, not empty |
| `shortLabel` | The shorter name tiles and tables show | Optional; when absent, `name` is shown |
| `type` | Describes the factor for the people who maintain the file | Required, not empty; no calculation or screen uses it |
| `assessmentType` | How the AI judges the answers linked to this factor | `cross_provider_balance` (an imbalance between the target providers counts against the workload) or `workload_coupling` (the workload's own ties count against it) |
| `description` | What the factor means | Required |
| `positiveImpactDescription` | Why a favourable score helps; used in the reason shown for a contribution that is not the AI's | Required |
| `negativeImpactDescription` | Why an unfavourable score hurts; used the same way | Required |
| `tierBands` | The Small, Medium and Large bands one answer's contribution is sized in | See [Tier bands](#tier-bands) |

The factor's Large band max also sets its colour scale: a factor's tile deepens in colour at one and at two times that max.

### Example

One factor from the shipped file, with its long texts shortened:

```json
{
  "id": "F001",
  "name": "Portability",
  "shortLabel": "Portability",
  "type": "portability",
  "assessmentType": "workload_coupling",
  "description": "The ability to move workloads between cloud providers with minimal modification ...",
  "positiveImpactDescription": "High portability enables cost optimization through provider switching ...",
  "negativeImpactDescription": "Low portability creates vendor lock-in ...",
  "tierBands": {
    "Small":  { "min": 1, "max": 3 },
    "Medium": { "min": 4, "max": 6 },
    "Large":  { "min": 7, "max": 10 }
  }
}
```

### How to change it

- **The size of a contribution:** change the factor's `tierBands`. The Configure Model page, the AI and Review & Adjust all follow them.
- **A new factor:** add an entry with a new id, give it a knowledge file in `data/knowledge/factors/` (see [Customising the Knowledge Files](../guides/customising-knowledge-files.md)), then make it feed at least one driver in `drivers.json` and link questions to it in `questions.json`. Until a question links to it, it never gets a score.
- **Removing a factor:** first remove every reference to its id from `drivers.json`, `questions.json` and `synergies.json`; the check names any you miss.

### Tier bands

The same shape is used by factors, requirements and gravity:

```json
"tierBands": {
  "Small":  { "min": 1, "max": 3 },
  "Medium": { "min": 4, "max": 6 },
  "Large":  { "min": 7, "max": 10 }
}
```

The numbers above are an example. The rules:

- Each band is `{"min": whole number, "max": whole number}`, with `min` not above `max`.
- `Small.min` is 1.
- The bands follow on with no gap or overlap: `Medium.min` is `Small.max + 1`, and `Large.min` is `Medium.max + 1`.
- For factors and gravity, `Large.max` is at most 10.

---

## questions.json

### Where

`data/questions.json`, one of the seven scoring files.

### What it configures

The questions the assessment asks, which factors each answer moves, and which questions create gravity towards a provider.

### Fields

The file has two parts:

- `workloadContextQuestions`: a list of questions about the workload itself.
- `decisionPointQuestions`: questions grouped into four sections, each a list: `gravity`, `differentiation`, `commercial` and `organizational`. No other section names are allowed.

The assessment shows the sections in that structure and the questions in list order. Each question has:

| Field | What it does | Rules |
|---|---|---|
| `id` | Names the question; its knowledge file is `data/knowledge/questions/<id>.md` | Required, unique across both parts |
| `text` | The question as the user sees it | Required, not empty |
| `category` | The kind of question | `workload_context` for a question in `workloadContextQuestions`, `decision_point` for one in `decisionPointQuestions` |
| `responseType` | How the question is answered | Use `yes_no`. The app asks every question as Yes or No; a question with another value moves no factor |
| `shortLabel` | The short name on question chips | Required |
| `context` | The explanation shown with the question | Required |
| `examples` | Example answers shown with the question | A list of text |
| `affectedFactors` | What each answer does to each factor it moves | See below |
| `providerGravity` | Present on a question that creates gravity towards the providers the user names | Optional; see below |
| `influencesMigrationComplexity` | `true` on a question whose gravity counts towards the cost of leaving the current provider; such a question also offers the current provider | Optional, `false` when absent |

`affectedFactors` has one entry per factor id. Each entry says what a Yes and a No do:

```json
"affectedFactors": {
  "F005": {
    "yes": { "impact": "decrease", "rationale": "..." },
    "no":  { "impact": "neutral" }
  }
}
```

- Each key must be a factor id in `factors.json`.
- `impact` is `increase`, `decrease` or `neutral`.
- `rationale` is optional; when present it must not be empty. It records why the link exists; no calculation uses it, and the Configure Model page shows it when you edit the link.
- A No may not `decrease` a factor: the app has no way to size it. Use `increase` or `neutral`.

`providerGravity` has:

| Field | What it does | Rules |
|---|---|---|
| `extracts_provider` | `true` when the answer names providers and creates gravity towards them | Required, `true` or `false` |
| `affected_drivers` | The drivers whose priority weights this question's gravity, each with a short reason | Each key must be a driver id |
| `inverted` | `true` on a concentration-risk question: the gravity goes to the other providers, not the one named | Optional, `false` when absent |

### Example

A workload context question from the shipped file, with its long texts shortened and one of its two factors:

```json
{
  "id": "WCQ001",
  "text": "Does the compute layer have dependencies that tie it to specific infrastructure?",
  "category": "workload_context",
  "responseType": "yes_no",
  "shortLabel": "Compute Lock-in",
  "context": "Infrastructure dependencies reduce portability and increase migration complexity ...",
  "examples": ["OS-level customizations: Custom kernel modules, specific OS versions"],
  "affectedFactors": {
    "F001": {
      "yes": { "impact": "decrease", "rationale": "Compute dependencies exist (drag present)." },
      "no":  { "impact": "increase", "rationale": "The compute layer is clean of infrastructure ties ..." }
    }
  }
}
```

The `providerGravity` part of a gravity question (`DPQ_G001`, which also sets `"influencesMigrationComplexity": true`):

```json
"providerGravity": {
  "extracts_provider": true,
  "affected_drivers": {
    "DRV001": "Data locality reduces latency for data access",
    "DRV002": "Data locality avoids data transfer costs and egress charges"
  }
}
```

### How to change it

- **Wording:** change `text`, `context`, `examples` and `shortLabel` freely.
- **Which factors an answer moves:** add, change or remove entries under `affectedFactors`.
- **A new question:** add it to the right list with a new id and the matching `category`, and write its knowledge file, `data/knowledge/questions/<id>.md` (see [Customising the Knowledge Files](../guides/customising-knowledge-files.md)). The tests fail until the knowledge file exists, and until you update the expected question count in `tests/data/test_config.py`.
- **Removing a question:** remove it from the list, remove its answer from any test scenario in `tests/scenarios/` that answers it, and update the expected question count in `tests/data/test_config.py`.

---

## requirements.json

### Where

`data/requirements.json`, one of the seven scoring files.

### What it configures

The requirements: technical challenges the AI can find in the answers, such as running on two or more providers. A requirement that applies lowers the scores of the drivers it affects by its difficulty.

### Fields

The file holds one list, `requirements`. Each requirement has:

| Field | What it does | Rules |
|---|---|---|
| `id` | Names the requirement | Required, unique |
| `text` | The requirement as the user sees it; also sent to the AI | Required, not empty |
| `category` | Groups the requirement; sent to the AI | Required, not empty |
| `affectedDrivers` | The drivers the requirement's difficulty lowers | At least one; each a driver id |
| `difficultyLevel` | The highest difficulty the requirement can have | A whole number from 1 to 10 |
| `tierBands` | The Small, Medium and Large bands the AI sizes the requirement in | See [Tier bands](#tier-bands); `Large.max` must equal `difficultyLevel` |
| `activationCriteria` | When the requirement applies; the AI decides against it | Text; the tests require it not to be empty |
| `justification` | Why the requirement matters; sent to the AI | Required |
| `examples` | Example situations; sent to the AI | A list of text; the tests require at least one |
| `verificationMethod` | How the requirement would be checked, for the people who maintain the file | Required; no calculation or screen uses it |

### Example

One requirement from the shipped file, with its long texts shortened and one of its examples:

```json
{
  "id": "REQ001",
  "text": "Cross-region data consistency (strong/synchronous)",
  "category": "data_management",
  "affectedDrivers": ["DRV001", "DRV002", "DRV004", "DRV005"],
  "difficultyLevel": 10,
  "tierBands": {
    "Small":  { "min": 1, "max": 3 },
    "Medium": { "min": 4, "max": 6 },
    "Large":  { "min": 7, "max": 10 }
  },
  "activationCriteria": "Answers that describe a workload requiring strong or synchronous data consistency ...",
  "justification": "Multi-region strong consistency is one of the most challenging distributed system problems ...",
  "examples": ["Global payments ledger requiring synchronous writes across EU and US regions"],
  "verificationMethod": "Architecture review and testing"
}
```

### How to change it

- **How hard a requirement is:** change `difficultyLevel` and set `tierBands.Large.max` to the same number, then adjust the other bands so they still follow on.
- **When it applies:** reword `activationCriteria`, `justification` and `examples`. The AI reads all three, so test the change with the AI evals (see [Running the Tests](../testing/running-the-tests.md#running-the-live-ai-evals)).
- **Which drivers it affects:** change `affectedDrivers`.

---

## model_config.json

### Where

`data/model_config.json`, one of the seven scoring files.

### What it configures

The scoring parameters. Each section matches a tile in **Scoring Parameters** on the Configure Model page, which explains what each value does: see [Configuring the Scoring Model](../guides/model-configuration.md).

### Fields

The file has a required `_description` and four sections. Every field ending in `_rationale` is required text for the people who maintain the file.

**`gravity`**

| Field | Rules |
|---|---|
| `scale` | A number above 0 |
| `tier_bands` | The bands a gravity score is given in; see [Tier bands](#tier-bands). `Large.max` is at most 10. Required |
| `firm_lead_threshold` | A number above 0 and at most 1 (a share: 0.9 means 90%) |
| `_firm_lead_threshold_rationale`, `_rationale` | Required text |

**`migration_complexity`**

| Field | Rules |
|---|---|
| `portability_weight`, `gravity_weight` | Each from 0 to 1, and together exactly 1 |
| `bands.low`, `bands.medium` | Each from 0 to 100, with `low` below `medium` |
| `_rationale` | Required text |

**`driver_assessment`**

| Field | Rules |
|---|---|
| `difficulty_divisor` | A number above 0 |
| `priority_exponent` | A number above 0 |
| `compounding_difficulty_k` | From 0 to 1; 0 when absent |
| `_difficulty_divisor_rationale`, `_priority_exponent_rationale` | Required text |
| `_compounding_difficulty_k_rationale` | Optional text |

**`readiness`**

| Field | Rules |
|---|---|
| `bands` | A list of readiness bands, each `{"min": number, "category": text, "status": ...}` |
| `bands[].min` | From 0 to 100. List the bands from the highest `min` down, with no two the same; the last band's `min` is 0, so every score has a band |
| `bands[].category` | The band's name, shown on Results; unique |
| `bands[].status` | The band's colour: `success` (green), `warning` (amber) or `error` (red) |
| `_rationale` | Required text |

### Example

The shipped file, with each `_rationale` text shortened and two of the five readiness bands:

```json
{
  "_description": "Model tuning parameters that control how the engine calculates scores and provider gravity ...",
  "gravity": {
    "scale": 22.7,
    "tier_bands": {
      "Small":  { "min": 1, "max": 3 },
      "Medium": { "min": 4, "max": 6 },
      "Large":  { "min": 7, "max": 10 }
    },
    "firm_lead_threshold": 0.9,
    "_firm_lead_threshold_rationale": "...",
    "_rationale": "..."
  },
  "migration_complexity": {
    "portability_weight": 0.7,
    "gravity_weight": 0.3,
    "bands": { "low": 18, "medium": 52 },
    "_rationale": "..."
  },
  "driver_assessment": {
    "difficulty_divisor": 15,
    "_difficulty_divisor_rationale": "...",
    "priority_exponent": 1.0,
    "_priority_exponent_rationale": "...",
    "compounding_difficulty_k": 0.5,
    "_compounding_difficulty_k_rationale": "..."
  },
  "readiness": {
    "bands": [
      { "min": 80, "category": "Excellent", "status": "success" },
      { "min": 0, "category": "Critical", "status": "error" }
    ],
    "_rationale": "..."
  }
}
```

### How to change it

Change the values within the rules above. For what each one does to the scores, see [Configuring the Scoring Model](../guides/model-configuration.md) and [Calculation Methods](./calculation-methods.md). The Configure Model page's sliders offer fewer values than these rules allow; a value set in the file is shown on the page as it is, and is saved unchanged unless you move its slider.

---

## synergies.json

### Where

`data/synergies.json`, one of the seven scoring files.

### What it configures

The synergies: bonuses a driver gets when several factor scores line up, for example when two factors are both strongly favourable.

### Fields

The file holds one list, `synergies`. Each synergy has:

| Field | What it does | Rules |
|---|---|---|
| `id` | Names the synergy | Required, unique |
| `name`, `description` | Shown on the Configure Model page; `name` is also shown in the results | Required |
| `conditions` | The factor scores that must all hold for the bonus to apply | At least one; see below |
| `bonus` | The points added to each named driver's factor total when every condition holds | A number |
| `affectedDrivers` | The drivers that get the bonus | At least one; each must be a driver id (the tests check this) |
| `rationale` | Why the synergy exists | Required |

Each condition has:

| Field | Rules |
|---|---|
| `factorId` | A factor id in `factors.json` |
| `factorName` | The factor's name as the results show it; keep it the same as the factor's `name` |
| `operator` | `>`, `>=`, `<`, `<=` or `==` |
| `threshold` | A number; the condition holds when the factor's score compared with it by `operator` is true |

### Example

One synergy from the shipped file, with its long texts shortened:

```json
{
  "id": "SYN001",
  "name": "Portability + Skills Synergy",
  "description": "High portability is much more valuable when paired with strong multi-cloud skills ...",
  "conditions": [
    { "factorId": "F001", "factorName": "Portability", "operator": ">", "threshold": 15 },
    { "factorId": "F004", "factorName": "Multicloud Skills", "operator": ">", "threshold": 10 }
  ],
  "bonus": 15.0,
  "affectedDrivers": ["DRV005", "DRV003"],
  "rationale": "Portable workloads require skilled teams to operate effectively across clouds ..."
}
```

### How to change it

Change the thresholds, operators, bonus and drivers within the rules above, or add a synergy with a new id. When you rename a factor in `factors.json`, update `factorName` in every condition that names it.

---

## explanations.json

### Where

`data/explanations.json`, one of the seven scoring files.

### What it configures

The help text behind each ⓘ icon in the app. It is not on the Configure Model page; change it in the file.

### Fields

One object: each key is the name a screen uses for an icon, and each value is its text.

```json
{
  "firm_lead_threshold": "How sure the lead must be before it counts as firm. Learn more: https://example.com/page"
}
```

- A web address after `Learn more:` is shown as a link.
- The app does not check this file's content. A key that no screen uses is ignored, and an icon whose key is missing is not shown.

### How to change it

Change a value to change its text. Keep each key as it is: the screens look the text up by key.

---

## providers.json

### Where

`data/providers.json`. It is not one of the seven scoring files: the app reads it from the deployed files on every request, and it has no saved changes.

### What it configures

The two provider lists on the Workload Context page: the current provider (where the workload runs today) and the target providers (where it could run). Each entry says which of the two lists it is in. Both lists also offer **Other**, for a provider that is not in the file. A name typed under **Other** is checked against every entry in the file, whichever lists the entry is in (see [How a typed name is checked](#how-a-typed-name-is-checked)). The name of each provider the user selects is saved with the workload, and every later screen and the report use that saved name.

### Fields

One list, `providers`, with at least one entry. Each entry has:

| Field | What it does | Rules |
|---|---|---|
| `id` | Names the provider | Lower-case letters, digits and hyphens, starting and ending with a letter or digit, at most 64 characters; unique |
| `name` | The name shown in the lists | 1 to 80 characters |
| `isCurrent` | `true` to offer the provider in the current-provider list | Required; `true` or `false` |
| `isTarget` | `true` to offer the provider in the target list | Required; `true` or `false` |

An entry with the id `none` means the workload is not deployed anywhere yet: it has no current provider to move off. It is a current provider only, so the shipped file sets `isCurrent` to `true` and `isTarget` to `false`. Every other shipped entry, On-Premises included, is in both lists.

An example entry:

```json
{ "id": "on-premises", "name": "On-Premises", "isCurrent": true, "isTarget": true }
```

### Naming a provider

The app keeps each provider's scores and results by its id. A name typed under **Other** becomes an id by one rule, and the app compares that id with the ids in this file. Follow these rules for each entry, so that a user who types the provider's name gets its entry, not a second provider:

1. **Use the provider's official name**, written the way the provider writes it. Keep a one-word name as one word, and keep its capitals: `DigitalOcean`, `CoreWeave`.
2. **Build the id from the name with the id rule:**
   - lower-case every letter;
   - replace each run of spaces, hyphens, underscores, punctuation or other characters that are not a letter from a to z or a digit with one hyphen (an accented letter such as `é` counts as another character);
   - remove any hyphen at the start or end.
3. **Use a name that has a word of its own.** The shared-word check leaves out common words (see [How a typed name is checked](#how-a-typed-name-is-checked)), so a name made only of them, such as `Cloud Platform`, is caught by fewer checks when someone types it again.

| Name | Id |
|---|---|
| `DigitalOcean` | `digitalocean` |
| `CoreWeave` | `coreweave` |
| `On-Premises` | `on-premises` |
| `Oracle Cloud Infrastructure` | `oracle-cloud-infrastructure` |
| `IBM Cloud (EU)` | `ibm-cloud-eu` |

Every shipped entry follows the id rule except `none`, whose name is `Not Deployed`.

### How a typed name is checked

The Workload Context page checks a name typed under **Other** as the user types, after a short pause. It compares the name with every entry in this file, and, for a target, with the names already added under **Other**.

**The name is refused** when its id is already in use. The message names the provider that has the id. The user selects that provider from the list or changes the name.

**The user is asked to confirm** when the name resembles one or more providers. The message names each provider it resembles. A name resembles a provider when any of these is true:

| Check | What it compares | Example that resembles |
|---|---|---|
| Same letters | The names with everything except letters and digits removed | `Digital Ocean` and DigitalOcean |
| Shared word | The words of both names, leaving out words under three letters and the common words `cloud`, `platform`, `services`, `compute`, `online`, `inc`, `ltd`, `the`, `and` and `of` | `Hetzner Online` and Hetzner |
| Acronym | The first letters of a name of two or more words (every word counts) with the other name or id | `Amazon Web Services` and AWS |
| One letter apart | Names of five or more letters that differ by one letter added, removed or changed, or two neighbouring letters swapped | `Cloudfare` and Cloudflare |
| One inside the other | Whether one name, with only its letters and digits, appears inside the other; the shorter one has at least three letters | `AzureStack` and Azure |

A name that matches no check is used as typed. The API does not run these checks: it builds each id with the same id rule and refuses a request that lists a target id more than once (see [Completing an Assessment Through the API](../guides/using-the-api.md#step-2-create-the-workload-context)).

### How to change it

Add, remove, rename or reorder entries, and set each entry's two flags; each list on Workload Context shows its entries in file order. Name each new entry by the rules in [Naming a provider](#naming-a-provider). The flags only decide which list shows an entry. The app checks the file each time it reads it, and the Workload Context page cannot load its lists from a file that breaks a rule, so run `python3 scripts/check_config.py` before you deploy: it checks `providers.json` too.

---

## Rules the tests check

The app does not check these when it loads the configuration, but `python3 -m pytest tests` fails when one is broken:

- Every question has a knowledge file, `data/knowledge/questions/<id>.md`.
- Every factor's knowledge file follows the standard layout.
- Every requirement has a non-empty `activationCriteria` and at least one example.
- Every driver a synergy names in `affectedDrivers` exists in `drivers.json`.
- In `providers.json`, `none` is a current provider only, and every other shipped entry is in both lists.

---

## Troubleshooting

| You see | What it means | What to do |
|---|---|---|
| `data/<file> is not valid JSON` | A comma, quote or bracket is wrong | Go to the line and column the message gives |
| `Extra inputs are not permitted` | A field the file does not allow, often a misspelling | Correct or remove the field named in the message |
| `Field required` | A required field is missing | Add the field named in the message |
| `references unknown IDs` | An id points to an item that does not exist | Correct the id, or add the missing item |
| `Input should be a valid number` or `a valid integer` | A number is in quotes or has the wrong type | Remove the quotes, or use a whole number |
| `drivers must be exactly DRV001, …` | A driver was added, removed or renamed | Keep the five driver ids |
| The Configure Model page shows "Configuration unavailable" | The deployed files break a rule, or one is missing from the configuration bucket | Run the check on the deployed version of `data/`, fix it and deploy again |
| A deployed change does not show | An administrator has changed that value on the Configure Model page | See [Deployed files and saved changes](#deployed-files-and-saved-changes) |
| The Configure Model page lists "Saved changes removed" | A deployment removed what those changes were made to, or they no longer pass the rules | Make the change again on the page if it is still wanted |
