# Customising Knowledge Files

This guide shows you how to change the knowledge the AI uses: how to add your organisation's own lessons learnt, how to make the questioning cover areas that are specific to you, and how to change the criteria that decide a tier. It assumes you have never edited a knowledge file before.

Read [Knowledge Files](../explanation/knowledge-files.md) first. It explains what knowledge is, what is in each file and which AI task reads which part.

---

## Words used in this guide

- **Knowledge file** — a Markdown file of reference material for one question (`data/knowledge/questions/`) or one factor (`data/knowledge/factors/`).
- **Tier** — Small, Medium or Large: how strongly an answer applies.
- **Severity Test** — the table in a question file that decides an answer's tier for that question.
- **Magnitude Test** — the table in a factor file that, with the Example Responses, decides an answer's tier for that factor.
- **Organisational entry** — one lesson learnt in a question file: a workload or situation your organisation knows about, what it knows, and what the AI should ask.
- **Organisational example** — one of your own example answers in a factor file, under the tier it represents.
- **Required fact** — something every answer to a question must state before it is accepted.
- **Repository** — your copy of this project's code, under version control with Git.

---

## Before you start

You need:

1. **Your own copy of the repository**, cloned with Git, where you can commit changes. This is the copy you deploy from.
2. **A text editor.** The files are plain Markdown.
3. **Python set up for the tests**, as described in [Running the Tests](../testing/running-the-tests.md#before-you-start).

### Why you edit the files in your repository

The app reads its knowledge files only from the `data/` folder that the deploy script packages; it never reads them from anywhere else. Editing them in your repository and committing them means:

- every change is recorded, with who made it and why;
- a colleague can review a change before it reaches the app;
- you can undo a change by reverting its commit;
- a new deployment, in any region, gets the same knowledge.

### Work on a branch

Make each change on its own branch so it can be reviewed before it is used:

```bash
git checkout -b knowledge/ledger-x86
```

---

## Choose what to change

| You want to… | Change | Section |
|---|---|---|
| Teach the AI about one of your workloads or situations, and what to ask about it | Add an organisational entry to the question file | [Add a lesson learnt to a question](#add-a-lesson-learnt-to-a-question) |
| Make sure every user is asked about something specific to your organisation | Add a required fact to the question's Severity Test | [Make the questioning cover something specific to you](#make-the-questioning-cover-something-specific-to-you) |
| Change what an answer must state to reach Small, Medium or Large for a question | Edit the question's Severity Test | [Change a question's tier criteria](#change-a-questions-tier-criteria) |
| Add your own examples of what a Small, Medium or Large drag on a factor looks like | Add organisational examples to the factor file | [Change a factor's tier criteria](#change-a-factors-tier-criteria) |
| Change what counts as a Small, Medium or Large drag on a factor | Edit the factor's Magnitude Test or Example Responses | [Change a factor's tier criteria](#change-a-factors-tier-criteria) |

Adding organisational entries to a question file is the safest change: it never moves the line between tiers. Changing tier criteria changes the result of every assessment that answers that question, so it needs more care and more testing.

To find the right question, read the `## Question` and `## Scope` sections at the top of each file in `data/knowledge/questions/`. **Scope** says what the question covers and which question covers the rest.

---

## Add a lesson learnt to a question

An organisational entry tells the AI about one workload or situation your organisation knows, and what it should ask when an answer mentions it. Use it for lessons learnt such as "the Ledger service has x86-only native code" or "anything on the trading network needs the risk team's sign-off to move".

Open the question's file, for example `data/knowledge/questions/WCQ001.md`, and find the line `## Organisational Knowledge`.

Under it is a comment that starts with `<!--` and ends with `-->`. It holds the template. **Write your entries below the `-->` line, not inside the comment.** The app removes this comment, which starts `ORGANISATIONAL KNOWLEDGE:`, before the AI sees the file, so anything inside it is ignored. Leave the comment and its first line as they are, for the next person. Any other comment you add is sent to the AI.

### The template

Put each entry under the heading for the tier it supports. Use only the tier headings you need.

```markdown
### Large Constraints
#### WCQ001-ORG-L1. <Workload>: <constraint>
**Synopsis**: <ONE sentence: the workload and the constraint it carries. At most about 150 characters.>

**Matches when the answer shows**:
- <how to recognise the workload: name it as your users would, for example the workload's name>

**What the organisation knows**:
- <a fact your organisation knows about it: the constraint, policy or past experience>

**Not a match**:
- <a situation that looks similar but is not this one>

**Why this tier**: <one line: why this puts the workload in this tier>

**The agent should ask:**
- <a specific question>
```

For Medium and Small entries, use `### Medium Constraints` or `### Small Constraints`, and IDs ending `-ORG-M1` or `-ORG-S1`. Number entries in the same tier 1, 2, 3 and so on.

### What to write in each part

| Part | What to write |
|---|---|
| **Heading** | `#### ` then the ID, a full stop, and a short title. The ID is the question ID, `-ORG-`, the tier letter (L, M or S) and a number, for example `WCQ001-ORG-L1`. The ID is optional, but give one: the AI records it with each follow-up question that draws on the entry. |
| **Synopsis** | One sentence naming the workload and its constraint, at most about 150 characters. It is the line that tells the AI what the entry is about, so make it specific. Do not use the words "probe", "follow up" or "the agent should ask" in it; the tests refuse them. |
| **Matches when the answer shows** | How the AI can tell an answer is about this workload. Use the names people actually type, such as the service name or its usual nickname. A general description ("a payments system") is not enough: the AI must be able to match it without guessing. |
| **What the organisation knows** | The lesson learnt: what the constraint is, a policy, a past migration, an assessment result. The answer does not have to repeat these. |
| **Not a match** | Something that looks similar but is different, such as another workload with a similar name, or a later version that no longer has the constraint. |
| **Why this tier** | One line linking the facts to the tier, in the words of the question's Severity Test. |
| **The agent should ask** | The directed questions: what you want the AI to find out when an answer mentions this workload. One question per line, starting with `- `. |

### Writing directed questions

The questions under **The agent should ask** are how you steer the questioning towards what matters in your organisation. When an answer names the workload but is not yet complete, the AI uses them to shape its follow-up question. It writes its own wording, asks one question at a time, and asks only for what is missing.

So that the AI can use them well:

- **Ask for the fact that decides the tier,** in the question's own terms. A question about something the Severity Test does not use will not change the result.
- **Offer options, not a premise.** The AI must not lead the user. Write the question as a choice that includes your organisation's facts among other typical answers, a "none of these" option and "something else". For example: "Which processor architectures does the matching engine run on today: x86 only, x86 and ARM, or something else?"
- **One question per line.** Each line is a separate question.

### Rules that keep it working

- **Your knowledge never sets the tier.** The AI only uses it to fill in a fact when that does not change the tier, and the condition that decides the tier must still come from the answer. A user who names the workload but says nothing about the constraint gets a follow-up question; their answer is not accepted on your knowledge alone. [Validating Your Answers](../explanation/ai/validating-answers.md#how-organisational-knowledge-is-used) explains why.
- **Answers are not overridden.** When your knowledge disagrees with what an answer says, the AI goes with the answer.
- **Name providers only where it matters.** Organisational entries are the one place provider names may appear, because they describe your real estate.
- **Keep secrets out.** Knowledge is sent to the AI with every answer to that question. Do not include passwords, keys, personal data or anything your Bedrock use is not approved for.
- **Each entry counts once in a calculation.** When an answer to the question was not validated, the app gives its gravity and requirement links a tier and score by counting the entries under each `### … Constraints` heading, yours included; each entry is counted by its **Synopsis** line. See [Rank-Order Centroid (ROC)](../reference/calculation-methods.md#rank-order-centroid-roc). Put each entry under the tier it really supports.

### Example

A filled-in Medium entry for WCQ001, Compute Lock-in:

```markdown
### Medium Constraints
#### WCQ001-ORG-M1. Ledger: x86-only native code in the matching engine
**Synopsis**: The Ledger service's matching engine uses x86 SIMD intrinsics, so it needs recompiling and testing to run on ARM.

**Matches when the answer shows**:
- the answer names Ledger, the Ledger service or the matching engine

**What the organisation knows**:
- the matching engine is C++ with AVX2 intrinsics in its order-matching path
- the 2025 architecture review estimated three months to port and re-test it on ARM

**Not a match**:
- Ledger Reporting, a separate Python service with no native code

**Why this tier**: architecture-specific native code needs recompilation and validation, not a rewrite.

**The agent should ask:**
- Which processor architectures does the matching engine run on today: x86 only, x86 and ARM, or something else?
- Has any part of it been built and tested on another architecture, or none?
```

---

## Make the questioning cover something specific to you

An organisational entry is used only when an answer mentions what it describes. To make sure **every** user is asked about something, whatever they write, add a **required fact** to the question.

Below the Severity Test table is a line saying when an answer is complete. Most questions have:

```markdown
The answer is **sufficient** when it meets one tier's resolution criterion.
```

Change it to list the facts every answer must also state:

```markdown
The answer is **sufficient** when it meets one tier's resolution criterion AND states:
- **<Short name of the fact>:** WHETHER <one possibility>, OR <another>, OR <another>. "<an example of a complete answer>" is a complete answer.
```

A fact that applies only in some cases starts with a condition in brackets: `- **<Short name>** (WHEN the answer describes <the case>): WHETHER …`.

When an answer leaves a required fact out, the AI asks for it before the answer is accepted.

For example, an organisation where moving anything that holds card data needs its security team's approval could add to the right question:

```markdown
- **Card data approval** (WHEN the answer describes a workload that stores or processes card data): WHETHER the security team has approved a move, OR it has not been asked, OR it refused. "The security team approved it in March" is a complete answer.
```

Questions DPQ_D001, DPQ_D002, DPQ_D009, DPQ_D012 and DPQ_G002 already have required facts you can copy the form from.

Keep required facts few. Each one is a question that every user who answers that question may be asked.

You can combine the two. A required fact makes sure the question is asked; organisational entries for the workloads you already know about can let the AI complete the fact from your knowledge when the answer raises it, as long as that does not change the tier, so those users need not be asked again.

---

## Change a question's tier criteria

The **Severity Test** decides an answer's tier for the question. Change it when the line between Small, Medium and Large does not fit your organisation, for example when something the shipped test treats as Medium is a Large problem for you.

A change here affects more than the check on answers. The Severity Test is also what the AI uses to score [requirements](../explanation/ai/finding-requirements.md) and [gravity](../explanation/ai/scoring-gravity.md) for the question, and Review & Adjust shows it. Every assessment that answers the question can get a different result.

### The table

```markdown
| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | <the tier in plain words> | <the resolution criterion> | <conditions that grade a case up, separated by ;> | <conditions that grade it down> |
| **Medium** | … | … | … | … |
| **Small** | … | … | … | … |
```

Keep all three rows and fill all five columns.

### Rules for the resolution criterion (column 3)

Column 3 alone decides the tier, so write it carefully:

- **Make the logic explicit.** Write "ALL of: (1) …; AND (2) …", "ANY ONE of: (1) …; OR (2) …", or "EITHER (A) … OR (B) …". The AI follows the logic as written.
- **Use conditions the answer can show.** Write what the user can tell you about their workload. Do not use facts only your organisation could know; those belong in an organisational entry.
- **Describe the quality, not a brand.** "a provider-exclusive accelerator" works for every provider; a product name works only for one. Examples can follow "e.g.".
- **Keep tiers apart.** An answer should meet only one row. If two rows can both be met, say which wins, as the shipped Medium row of WCQ001 does ("enough detail to distinguish it from a Large dependency").
- **Put size and scale in columns 4 and 5.** How much, how long or how many grade a case within its tier. They never choose the tier.
- **Keep the table header word for word,** and keep Stronger and Weaker conditions in their own columns, not written into column 3.

### How to add your own criterion

1. Open the question's file and find `## Severity Test`.
2. Find the row for the tier your situation belongs in.
3. Add your condition to column 3, inside its existing logic:
   - In an **ANY ONE of** list, add it as the next numbered item. Answers that state it now reach this tier.
   - In an **ALL of** list, a new item is one more thing every answer must state, so the tier becomes harder to reach. Add it only if that is what you mean.
4. If your condition could also meet another row, say in the other row's cell which wins.
5. Add any size or scale that matters for it to column 4 or 5, not to column 3.

For example, an organisation whose in-house GPU scheduler is written against one provider's instance types could add a fifth item to the ANY ONE list of a Large row:

```markdown
ANY ONE of: (1) …; (2) …; (3) …; (4) …; OR (5) describes a GPU job scheduler built in-house that calls one provider's instance and accelerator APIs directly.
```

Write it as a quality, as here, not as the name of your system. To make the AI recognise the system by name, also add an organisational entry for it (see [Add a lesson learnt to a question](#add-a-lesson-learnt-to-a-question)).

---

## Change a factor's tier criteria

A factor file's **Magnitude Test**, **Example Responses** and **Organisational Knowledge** examples decide how much an answer affects that factor. Add to them, or change them, when what counts as a Small, Medium or Large drag on the factor is different in your organisation.

### What the AI links on

The app turns the factor file into a numbered list of **criteria**, and the AI must link each answer to exactly one of them. Each of these is one criterion:

- the **"For this factor, this means"** cell of each tier row;
- each item, separated by `;`, in the **"A response resolves this tier when it describes…"** cell;
- each bullet under **Example Responses**;
- each bullet under a tier heading in **Organisational Knowledge**.

The criterion's tier is the tier the answer gets. So:

- **Separate criteria with `;`** in the "resolves" cell. Each item is matched on its own.
- **Each example is a criterion,** shipped or organisational. Adding one gives the AI another way to link an answer at that tier. Put it under the tier it represents.
- **An answer that meets no criterion is not linked** to the factor, so a drag your criteria do not describe is not counted.

### Primary and secondary facts

Write the word **AND in capitals** where a criterion needs two separate facts. The text before the first AND is the **primary fact**; each part after an AND is a **secondary fact**.

| Fact | Where the AI must find it |
|---|---|
| **Primary** | In the answer being linked, and only there. |
| **Secondary** | In that answer, or else in any other answer in the assessment that could affect the same factor. |

Use this to write criteria that combine facts users give in different answers. For example:

```markdown
- **(process)** A single-provider licence or BYOL restriction AND no FinOps, procurement or vendor-vetting practice across providers
```

The licence restriction must be in the answer being linked. The missing practice can come from another answer, such as one about operating skills.

When you write one:

- **Put first the fact that makes this answer the right one to link.** The primary fact must be in the answer itself.
- **Use AND in capitals only to split facts.** A lower-case "and" is ordinary wording and never splits: "egress cost and transfer time" stays one fact.
- **Use a secondary fact only when it really is needed.** If no answer states it, the answer is not linked.
- **Tag people, process and controls criteria** with **(people)**, **(process)** or **(controls)** at the start, as the shipped files do. The app removes the tag before the AI reads the criterion. A people, process or controls secondary fact cannot be inferred from a technology fact alone.

### How to add your own criterion

There are three ways, and all three are criteria the AI links on.

**Add an organisational example** (the usual way for your own lessons learnt). Open the factor's file and find `## Organisational Knowledge`. Under it is a comment that starts with `<!--` and ends with `-->`, holding the template. Write your examples **below the `-->` line**, one bullet per example under the heading for its tier. Write each one as an answer would describe the situation. If it runs over several lines, indent the extra lines by two spaces:

```markdown
### Medium
- A batch scheduler built in-house that calls one provider's instance APIs directly and must be
  rewritten against a second provider's APIs, then re-tested.
```

Use exactly `### Large`, `### Medium` and `### Small`, and only the headings you need. An example under any other heading, or under none, is ignored. Your examples are used exactly like the shipped Example Responses, and keeping them in this section keeps them apart from the shipped knowledge.

**Change the Example Responses.** Add, change or remove a bullet under `## Example Responses`, in the same form. Do this when a shipped example is wrong for your organisation.

**Add an item to a tier row.** In the Magnitude Test, add your condition to the end of the tier's **"A response resolves this tier when it describes…"** cell, after a `;`:

```markdown
…; a copyleft/licence review with no redesign; <your condition>. |
```

Use an item in the row for a general condition and an Example Response for a concrete case. Either way, use a capital AND only if the criterion needs a second, separate fact (see [Primary and secondary facts](#primary-and-secondary-facts)).

### What not to change

- **The definition under `## Factor`** must match the factor's description in `data/factors.json`. The tests check it.
- **The four `##` sections** must stay as they are, in order: Factor, Magnitude Test, Organisational Knowledge, Example Responses.
- **The tier names** must be exactly Large, Medium and Small.
- **The note under the definition** that says it is frozen, and exactly one paragraph after it, starting **What this factor is — and is not.**
- **No other `###` headings in the Magnitude Test,** except **Balance across targets** in the factors that compare providers.

### Examples also set a calculated value

For a Yes answer that was not validated, the app gives the factor a value by counting the examples under each tier heading, shipped and organisational. See [Rank-Order Centroid (ROC)](../reference/calculation-methods.md#rank-order-centroid-roc). So adding, removing or moving an example also changes that value. Put each one under the tier it really represents.

---

## Check your change

From the repository root, run the knowledge file tests:

```bash
python -m pytest tests/data/test_knowledge.py tests/backend/test_factor_knowledge_schema.py tests/backend/test_factor_secondary.py tests/backend/test_factor_org_knowledge.py
```

They check that each question file has every section, three filled tier rows with five columns, and entries with the labels the AI matches against (Synopsis, Matches when the answer shows, Not a match, Why this tier, The agent should ask), probe questions as a list, a unique ID in the right form, and no probing words in a synopsis. For factor files they check the sections, the definition, that every capital AND is inside a criterion, and that the editing template is never read as an example. If a test fails, its message names the file and the line. Fix it and run the tests again.

Then run the whole suite, `python -m pytest`, which also checks the shipped test scenarios. Their frozen scores are calculated from the factor files' examples, so adding, removing or moving a factor example can move them. If `tests/e2e/test_scenario_scores.py` fails after such a change, check that the moved score is what you intended, then update that scenario's value in `EXPECTED_OVERALL` in the same commit.

**If you changed tier criteria,** also run the live AI evals: the questioning eval for each question you changed, which checks the tier each staircase rung gets, and the analysis eval for the scenarios that answer those questions, which checks each scenario's expected findings. They call the AI in your account, so they cost money. See [Running the live AI evals](../testing/running-the-tests.md#running-the-live-ai-evals). A scenario whose expected result your change makes wrong needs its oracle updated, as described in [Writing a Scenario and Its Oracle](../testing/writing-a-scenario-and-oracle.md). The questioning eval tests its own copy of each question's knowledge file, so make the same change to that copy, and to the question's staircase where the tier lines moved, before you run it. See [Staircases: how the questioning eval checks sufficiency](../testing/how-the-tool-is-tested.md#staircases-how-the-questioning-eval-checks-sufficiency).

---

## Try it in the app

Run the app on your own computer, which reads your edited files directly:

```bash
python scripts/run_local.py --profile <your-aws-profile>
```

See [Run locally](./deployment.md#run-locally) for what you need. If the app was already running, stop and start it again, because it keeps knowledge files in memory once read. Each try calls Amazon Bedrock with your credentials and costs a small amount.

- **For an organisational entry,** answer the question naming your workload but leaving out a detail the tier needs, and validate it. The follow-up should draw on your entry and show a green **ORG-KB** badge. The [User Guide](./user-guide.md#how-each-answer-is-checked) shows where these appear.
- **For a required fact,** give an answer that reaches a tier but leaves the fact out. The AI should ask for it.
- **For tier criteria,** give answers you expect at each tier and check the tier on the Review & Adjust page.

---

## Commit and deploy

1. Commit the change with a message that says what you changed and why:

   ```bash
   git add data/knowledge
   git commit -m "knowledge(WCQ001): add Ledger x86 native code entry"
   ```

2. Ask a colleague who knows the area to review it, through your usual pull request.
3. Once it is merged, deploy from the merged copy with the same command you used before. The deploy script packages `data/`, so the change reaches the app. See [Deploy](./deployment.md#deploy).

To undo a change later, revert its commit and deploy again.

---

## Related documentation

- [Knowledge Files](../explanation/knowledge-files.md) — what knowledge is, and how each part is used
- [Validating Your Answers](../explanation/ai/validating-answers.md) — how the AI uses organisational knowledge and required facts
- [Sizing Factors](../explanation/ai/sizing-factors.md) — how the AI links answers to factor criteria
- [Running the Tests](../testing/running-the-tests.md) — setting up and running the tests
