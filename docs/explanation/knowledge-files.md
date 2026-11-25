# Knowledge Files

**Knowledge** gives the AI specific guidance on multicloud for each area the assessment covers, and carries the lessons learnt from real moves between providers. The AI judges your answers against it instead of on its own opinion. It is kept in **knowledge files** in your repository. This page explains what that knowledge is, what is in each kind of file, which AI task reads which part, and what you can change.

To make a change, see [Customising Knowledge Files](../guides/customising-knowledge-files.md).

---

## Words used in this guide

- **Knowledge file** — a Markdown file of reference material for one question or one factor.
- **Tier** — Small, Medium or Large: how strongly an answer applies.
- **Criterion** — a written condition an answer must meet, for example to reach a tier.
- **Finding** — a known pattern in a question's knowledge file, such as a particular kind of lock-in, with an ID like `WCQ001-L2`.
- **External knowledge** — the lessons learnt by AWS from working with customers, which ship with the tool.
- **Organisational knowledge** — your organisation's own lessons learnt, added to a knowledge file. Every file has a section for it, empty as shipped.
- **General knowledge** — what the AI model knows from its training, not from any knowledge file.
- **Factor** — one of the characteristics of the workload, such as Portability, that your answers move.

---

## In short

- **Knowledge** is the guidance the AI judges your answers against: lessons learnt by AWS, which ship with the tool, and your organisation's own.
- A question's **Severity Test** decides an answer's tier for that question.
- A factor's **criteria** (its tier rows, Example Responses and organisational examples) decide an answer's tier for that factor.
- Organisational knowledge in a question file helps the AI recognise your workloads and ask about them, but never decides a tier.
- The files live in your repository under `data/knowledge/`, and you change them there.

---

## What knowledge is

Knowledge gives the AI guidance that is specific to one area of multicloud placement, such as compute lock-in or data residency, and reflects the lessons learnt in that area. Without it, the AI would judge your answers on what it happens to know about cloud in general. With it, the AI judges them against criteria and lessons written for exactly that question.

### The three kinds of knowledge

| Kind | Where it comes from | Where it is kept |
|---|---|---|
| **Organisational knowledge** | Your organisation's own lessons learnt: your workloads, their constraints, your policies and what happened in your past moves. | The **Organisational Knowledge** section of each knowledge file. Empty as shipped; you add it. |
| **External knowledge** | Lessons learnt by AWS from talking to and working with customers. It ships with the tool. | The rest of each knowledge file: the tier criteria and the known patterns. |
| **General knowledge** | What the AI model knows from its training, for example what a named product does. | Not in any file. It is the model's own. |

Organisational and external knowledge are **subject-specific**: each piece is written for one question or one factor. General knowledge is not.

### How the AI is guided to use them

The app's instructions to the AI put subject-specific knowledge first:

- **Only the knowledge file's tier criteria decide a tier.** The AI must place an answer against the question's Severity Test, or link it to one of the factor's written criteria. General knowledge never sets a tier.
- **General knowledge fills the gaps.** The AI uses it to understand what an answer describes, such as the properties of a product the user names, and to draw a conclusion a competent reader would reach in one step. When an answer matches nothing in the knowledge file, the AI falls back on it to ask about the question's typical factors.
- **A source is used only when it matches.** When the AI looks for what an answer is about, no source wins just because of where it came from. Your organisational knowledge is used when the answer matches it, not otherwise.
- **When sources overlap, the most specific wins.** When the AI checks an answer to a question and the same words match items from more than one source, it follows organisational knowledge first, then external, then general. In a factor file, your organisational examples count exactly the same as the shipped Example Responses.
- **Your answer always wins over the knowledge.** Knowledge is never treated as a fact about your workload. Organisational knowledge can complete a required fact the answer raises, but never the condition that decides the tier, and when it disagrees with the answer, the answer is taken.

Each follow-up question shows the source it came from: **ORG-KB** (green) for organisational knowledge, **EXT-KB** for external knowledge, **MIXED-KB** for more than one, and **AI-DERIVED** for general knowledge.

### How the knowledge files deliver it

Each knowledge file holds the subject-specific knowledge for one question or one factor. Within a file, each part does one of three jobs:

| Part | What it does | In a question file | In a factor file |
|---|---|---|---|
| **Tier criteria** (external) | **Decide the tier.** They say what an answer must state to reach Small, Medium or Large. | The **Severity Test** | The **Magnitude Test** and the **Example Responses** |
| **Known patterns** (external) | **Help the AI recognise an answer and ask about it.** Each pattern says what an answer must show to match it, what looks similar but is not, and what to ask. | The **findings** under External Knowledge | (The Example Responses do this job too) |
| **Organisational knowledge** | **Adds your own lessons learnt.** | The **Organisational Knowledge** section. It helps the AI recognise your workloads and situations and ask about them, but never decides a tier. | The **Organisational Knowledge** section. Your examples are tier criteria, used exactly like the Example Responses. |

Two things follow from this:

- **To change what earns a tier for a question,** you change its Severity Test. Adding findings or organisational knowledge to a question file does not move the line between tiers. **For a factor,** adding an organisational example adds a criterion at its tier, just as adding an Example Response does.
- **To get the AI to ask about something specific to your organisation,** you add it as organisational knowledge with the questions you want asked, or make it a required fact of the question (see [What makes an answer complete](#what-makes-an-answer-complete)).

### How the files are written for the AI to match

The files are written for the AI to match answers against, not for people to read as guidance. The AI does not look for an answer that is on the same topic as a finding. It looks for an answer that is **an instance of the same thing**: its own words show the qualities the finding describes. So the files are written to make that kind of matching reliable:

- **Characteristics, not narrative.** Each finding lists what an answer must show, under **Matches when the answer shows**, instead of telling a story. There is no research write-up or tour of providers to distract the AI.
- **Qualities, not brands.** A finding describes the quality that creates the cost of moving, such as "a provider-exclusive accelerator", so it matches every product with that quality. Provider and product names appear only as examples.
- **The deciding quality only.** **Matches when** states what decides the match. Incidental detail such as size, term or "significant" is left out of it; that goes in the Stronger and Weaker columns, where it grades a case within its tier.
- **Near-misses are spelled out.** **Not a match** describes a different situation that looks similar, and where it belongs, so the AI can tell them apart.
- **Unequivocal matches.** A match must follow from the user's words with no other reasonable reading. A named product matches when the quality is a known property of it.
- **Conditions an answer can show.** Criteria use what a user can tell you about their workload, never facts only the organisation could know.
- **Explicit logic.** Tier criteria spell out their logic in capitals, "ALL of", "ANY ONE of" or "EITHER … OR", so the AI does not have to guess whether one condition or all of them are needed.
- **A one-line synopsis.** The AI's first check reads only each finding's title and synopsis, so the synopsis states the characteristic in one sentence of at most about 150 characters. The full finding is read only when a follow-up question is needed.
- **Criteria split by the app, not the AI.** In factor files, `;` separates criteria and a capital AND separates primary and secondary facts. The app splits them into a numbered list before the AI sees it, so the AI links to exactly one criterion and cites it by number.

Following these rules when you add your own knowledge keeps it matching as well as the shipped knowledge does. [Customising Knowledge Files](../guides/customising-knowledge-files.md) applies them to each kind of change.

---

## Where the files are

```
data/knowledge/
  questions/
    WCQ001.md … WCQ010.md          one file per question, named by question ID
    DPQ_C001.md … DPQ_O005.md
    SCHEMA.md                      the format rules for question files (not read by the app)
  factors/
    F001.md … F008.md              one file per factor
```

The deploy script packages the whole `data/` folder with the app, and a local run reads the same folder. So the files in your repository are the files the app uses.

---

## Question knowledge files

Each question has a file, such as `data/knowledge/questions/WCQ001.md` for WCQ001, Compute Lock-in.

### What is in a question file

| Section | Kind | What it holds |
|---|---|---|
| **Question** | — | The question as the app asks it. |
| **Question Goal** | — | What the question decides for the placement assessment. |
| **Scope** | — | What the question covers, and which other questions cover the topics it does not. |
| **Severity Test** | Tier criteria | A line saying what the question measures, a table with one row per tier, and a line saying when an answer is complete. |
| **Organisational Knowledge** | Organisational | Your organisation's own entries. Empty as shipped. |
| **External Knowledge** | Known patterns | Lessons learnt by AWS from working with customers, written as patterns and grouped by tier. |

### How the Severity Test decides the tier

Each row of the table has five columns:

1. **Severity** — Large, Medium or Small.
2. **For this question, this means** — the tier in plain words. The Review & Adjust page shows this column.
3. **The answer resolves this tier when it tells you** — the tier's **resolution criterion**: what the answer must state to reach the tier. This column alone decides the tier. Its logic is written out: "ALL of: (1) …; AND (2) …", "ANY ONE of: (1) …; OR (2) …", or "EITHER (A) … OR (B) …". Review & Adjust shows it too.
4. **Stronger within this tier when the answer states** — conditions that place a case higher within the tier's band.
5. **Weaker within this tier when the answer states** — conditions that place it lower.

Columns 4 and 5 never choose or change the tier. They only grade a case inside the tier it already reached.

### What makes an answer complete

Below the table is one line saying when an answer is **sufficient**: complete enough to accept. Usually it is:

> The answer is **sufficient** when it meets one tier's resolution criterion.

Some questions add **required facts**, which the answer must also state, whatever its tier:

> The answer is **sufficient** when it meets one tier's resolution criterion AND states:
> - **Source of the requirement:** WHETHER a law, a regulator … requires it, OR it was adopted voluntarily.

A required fact can start with a condition in capitals, "(WHEN the answer describes a mandate …)", so it is needed only in that case.

When an answer is not sufficient, the AI asks a follow-up question for the missing fact. So a required fact is a way to make sure every user is asked about something, even when their answer already reaches a tier.

### Which AI task reads which part

| AI task | What it reads |
|---|---|
| [Validating your answers](./ai/validating-answers.md), first check | The Severity Test (with the sufficiency line), the Organisational Knowledge section, and each finding's title and one-line synopsis |
| [Validating your answers](./ai/validating-answers.md), follow-up question | The whole file |
| [Finding requirements](./ai/finding-requirements.md) | The Severity Test only |
| [Scoring gravity](./ai/scoring-gravity.md) | The Severity Test only |

So a change to a **Severity Test** changes how answers are checked, how requirements and gravity are scored, and what Review & Adjust shows. A change to **findings** or **organisational knowledge** changes how answers are checked and which follow-up questions are asked. It also changes the calculated tier and score of an answer that was not validated, because that calculation counts the entries under each tier heading (see [Rank-Order Centroid (ROC)](../reference/calculation-methods.md#rank-order-centroid-roc)).

### How organisational knowledge is used in a question

An organisational entry describes one workload or situation: how to recognise it in an answer, what your organisation knows about it, and what the AI should ask. During the check:

- It helps the AI **recognise** the workload when an answer names it.
- It can complete a **required fact** (see [What makes an answer complete](#what-makes-an-answer-complete)) when the answer raises that matter, as long as this does not change the tier. The condition in column 3 must always come from the answer itself.
- When the answer is not yet complete, it shapes the **follow-up question**. The AI writes its own question, using the entry's questions as guidance, and offers your organisation's facts as options alongside others, so it does not lead the user.
- When the entry disagrees with what the answer says, the **answer wins**.

[Validating Your Answers](./ai/validating-answers.md#how-organisational-knowledge-is-used) explains these rules.

To add your own, see [Add a lesson learnt to a question](../guides/customising-knowledge-files.md#add-a-lesson-learnt-to-a-question), [Make the questioning cover something specific to you](../guides/customising-knowledge-files.md#make-the-questioning-cover-something-specific-to-you) and [Change a question's tier criteria](../guides/customising-knowledge-files.md#change-a-questions-tier-criteria).

---

## Factor knowledge files

Each factor has a file, such as `data/knowledge/factors/F001.md` for Portability.

### What is in a factor file

| Section | Kind | What it holds |
|---|---|---|
| **Factor** | — | The factor's definition, which must match its description in `data/factors.json`, a note that the definition is frozen, and one paragraph on what the factor is and is not. |
| **Magnitude Test** | Tier criteria | A table with one row per tier, in the same five-column shape as a Severity Test, with "response" for "answer". The factors that compare providers also have a **Balance across targets** section. |
| **Organisational Knowledge** | Tier criteria (organisational) | Your organisation's own examples, each under a Large, Medium or Small heading. They are used exactly like the Example Responses. Empty as shipped: the section holds only an editing template, in a comment the app removes. |
| **Example Responses** | Tier criteria | Example answers, each under the tier it represents. |

### How the AI links an answer to a factor

When you answer Yes to a question that can affect a factor, the AI decides whether your answer really affects that factor, and how much. See [Sizing Factors](./ai/sizing-factors.md). It does this against a numbered list of **criteria** that the app builds from the factor file. Each of these is one criterion:

- the **"For this factor, this means"** cell of each tier row;
- each item, separated by `;`, in the **"A response resolves this tier when it describes…"** cell;
- each bullet under **Example Responses**;
- each bullet under a tier heading in **Organisational Knowledge**.

The AI must pick the one criterion your answer meets. That criterion's tier is the tier your answer gets for the factor. If your answer meets no criterion, it is not linked to the factor.

### Primary and secondary facts

Some criteria need two separate facts. The author marks this with the word **AND in capitals**. The app splits the criterion there:

- the text before the first AND is the **primary fact**;
- each part after an AND is a **secondary fact**.

For example, this Example Response for Multicloud Maturity:

> A binding regulatory diversification or exit-strategy mandate AND no established multicloud operational process, so a governance build-out is needed before the move.

has the primary fact "a binding regulatory diversification or exit-strategy mandate" and the secondary fact "no established multicloud operational process, so a governance build-out is needed before the move".

The two kinds of fact are found in different places:

| Fact | Where it must come from |
|---|---|
| **Primary** | The answer being linked, and only that answer. |
| **Secondary** | That answer if it says it; otherwise another validated Yes answer that is being linked to the same factor. The AI says in its rationale which answer it took it from. |

This lets one criterion combine facts the user gave in different answers. A regulatory mandate in one answer and a missing multicloud process in another can together meet the criterion above. The AI must quote the words each fact rests on. If any fact is not supported by a quote, the app does not link the answer.

A lower-case "and" is ordinary wording and never splits a criterion. Some criteria start with a tag such as **(process)**, **(people)**, **(controls)** or **(technology)**: the app removes the tag before the AI reads the criterion. A people, process or controls secondary fact cannot be inferred from a technology fact alone.

### How the factor files are used

- **When the AI sizes a factor** from a validated Yes answer, it reads the Factor section, the Magnitude Test and the examples: the Example Responses with your organisational examples shown under the same tier headings.
- **When a Yes answer was not validated,** no AI task sizes it. The app works out the factor's value by counting the examples under each tier heading, shipped and organisational. It is a calculation, not an AI task: see [Rank-Order Centroid (ROC)](../reference/calculation-methods.md#rank-order-centroid-roc).

So adding, removing or moving an example, shipped or organisational, changes both what the AI links on and that count.

To add your own, see [Change a factor's tier criteria](../guides/customising-knowledge-files.md#change-a-factors-tier-criteria).

---

## What knowledge files do not change

Some things that look related are set elsewhere:

- **The example answers shown under each question** in the assessment come from `data/questions.json`, not from the knowledge files.
- **Which factors a question can affect, and in which direction,** are set on the **Configure Model** page. See [Configuring the Scoring Model](../guides/model-configuration.md#6-questions).
- **The number range for each tier** (its band) is set on the **Configure Model** page, not in the knowledge files.

---

## How the files are kept correct

The test suite checks the structure of every knowledge file: that each question's Severity Test has its five-column header and three filled rows, every finding has the labels the AI matches against and a unique ID, each factor file has its four sections in order and a definition matching `data/factors.json`, every capital AND in a factor file is inside a criterion, and the editing templates are never read as content. [Customising Knowledge Files](../guides/customising-knowledge-files.md#check-your-change) shows how to run these checks.

---

## Related documentation

- [Customising Knowledge Files](../guides/customising-knowledge-files.md) — changing tier criteria and adding organisational knowledge, with templates
- [How the AI Is Used](./ai/how-the-ai-is-used.md) — every AI task, and when it runs
- [Validating Your Answers](./ai/validating-answers.md) — the task that reads organisational knowledge
- [Sizing Factors](./ai/sizing-factors.md) — the task that links answers to factor criteria
