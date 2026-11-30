# Completing an Assessment Through the API

The web app is one client of the Multicloud Placement Advisor API. Anything the app does, a program can do with the same calls. This guide walks through a whole assessment as API calls, in the order the app makes them, and names what your client has to do itself.

---

## Words used in this guide

- **Client** — your program: a script, a pipeline or another application that calls the API.
- **Provider id** — the short code the API keeps a provider's scores and results by, such as `aws` or `oracle-cloud`. It is built from the provider's name.
- **Envelope** — the wrapper around every successful JSON response: `{"data": <payload>, "meta": {"requestId", "timestamp"}}`. The payloads below are what sits inside `data`.
- **Answer check** — the AI's judgement of one answer. **Pass 1** decides whether the answer gives enough detail and sets its **tier** (Small, Medium or Large). **Pass 2** writes follow-up questions when it does not.
- **Review result** — what the analysis returns: the AI's numbers, before anyone accepts them (`"stage": "review"`).
- **Accepted result** — the full calculation from the numbers you accept (`"stage": "accepted"`). This is what Results shows and what the audit report prints.
- **Unvalidated question response** — a question response sent without a check result from Pass 1. The AI does not size it; the Rank-Order Centroid (ROC) method does (see [Calculation Methods](../reference/calculation-methods.md)).

---

## In short

1. Read the configuration: the questions, drivers and providers (`GET /api/v1/config/...`).
2. Create the workload context.
3. Create a question response for each question, check it (`POST /api/v1/answer-validations`, and `.../follow-ups` when it needs more detail), and add the check result to it.
4. Submit the analysis (`POST /api/v1/analyses`) and poll the job for the review result (`GET /api/v1/analyses/{job_id}`).
5. Create the accepted result from the reviewed numbers, changed or not (`POST /api/v1/recompute`).
6. Create the audit PDF (`POST /api/v1/reports/audit-pdf`) and chat replies (`POST /api/v1/chat-messages`) from the accepted result.

The API holds no assessment between calls. Your client keeps the workload context, the question responses, their check results and the review result, and sends what each step needs.

---

## The API flow

The steps run top to bottom, each box with the call it makes; each diamond is a decision your client makes on a response. Step 3 loops once per question. Inside it, Pass 1 checks the question response; when it is not sufficient, Pass 2 returns follow-up questions, and the next step either creates the question response again with the detail they ask for, which goes back to Pass 1, or keeps it without a check result.

```mermaid
flowchart TD
    S1["Step 1: Read the configuration<br/>GET /api/v1/config/questions, /drivers, /providers"]
    S2["Step 2: Create the workload context<br/>no call"]
    Q["Step 3: Select the next question"]
    YES{"Answer is Yes?"}
    J3(( ))
    J1(( ))
    P1["Check the question response (Pass 1)<br/>POST /api/v1/answer-validations"]
    OK{"Sufficient?"}
    KEEP["Add the check result<br/>to the question response"]
    P2["Get the follow-up questions (Pass 2)<br/>POST /api/v1/answer-validations/follow-ups"]
    CHOOSE{"Add the detail?"}
    EDIT["Create the question response<br/>with the detail the follow-ups ask for"]
    SKIP["Keep the question response<br/>without a check result: sized by ROC"]
    MORE{"More questions?"}
    S4["Step 4: Submit the analysis<br/>POST /api/v1/analyses"]
    POLL["Poll the analysis job<br/>GET /api/v1/analyses/{job_id}"]
    STATUS{"Job status?"}
    S5["Step 5: Create the accepted result<br/>POST /api/v1/recompute"]
    S6["Step 6: Create the audit PDF and chat replies<br/>POST /api/v1/reports/audit-pdf<br/>POST /api/v1/chat-messages"]

    S1 --> S2 --- J3 --> Q --> YES
    YES ---|Yes| J1 --> P1 --> OK
    OK -->|Yes| KEEP --> MORE
    OK -->|No| P2 --> CHOOSE
    CHOOSE -->|Yes| EDIT ---|check again| J1
    CHOOSE -->|No| SKIP --> MORE
    YES -->|No| MORE
    MORE ---|Yes| J3
    MORE -->|No| S4
    S4 -->|"202: job_id"| POLL --> STATUS
    STATUS -->|pending| POLL
    STATUS -->|"done: review result"| S5
    S4 -->|"200: review result (local run)"| S5
    S5 --> S6
    linkStyle default interpolate stepAfter
    style J3 fill:#333,stroke:#333
    style J1 fill:#333,stroke:#333
```

---

## Before You Start

You need:

- **The API address.** It is the stack's **ApiGatewayURL** output (on the **Outputs** tab of the stack in the CloudFormation console), and it ends in `/dev`. For a local run it is `http://127.0.0.1:8000` (see [Run locally](./deployment.md#run-locally)).
- **A signed-in user**, when sign-in is on (the default). Every call needs that user's token; see [Get a token](#get-a-token).
- **The model administrator role**, only if your client saves configuration (`PUT /api/v1/config/...`). An assessment does not need it. See [Managing Users and Roles](./managing-users.md).
- An HTTP library that sends and reads JSON. The example uses Python's `httpx`.

### Get a token

The API Gateway in front of the API checks a Cognito JSON Web Token (JWT) on every request. Send the user's **ID token**, the token the web app sends, in the `Authorization` header:

```text
Authorization: Bearer <ID token>
```

#### How a program signs in

The stack's Cognito app client allows two ways to sign in:

- the **Hosted UI**, with the authorisation code flow and PKCE. Its only callback address is the web app's, so it signs users in to the web app, not to your program;
- **SRP** (Secure Remote Password), the sign-in for a program. Your program runs it with the user's email address and password and a Cognito library that supports SRP. The AWS CLI and the AWS SDKs send the request, but do not do the SRP calculation themselves.

SRP needs no AWS credentials. It needs three values, all stack outputs: the region (**DeploymentRegion**), **CognitoUserPoolId** and **CognitoClientId**. See [Authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html) and [Using tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html) in the Amazon Cognito documentation.

#### Before your program signs in

- **The user exists.** Users are invited by an administrator; there is no self sign-up. See [Managing Users and Roles](./managing-users.md).
- **The user has set a permanent password.** An invited user has a temporary password, and their first sign-in must set a new one. Sign in to the web app once to do that. Until then, an SRP sign-in answers with a new-password challenge instead of tokens.
- **The program signs in as a user.** Every token belongs to one user, and the API records that user on each analysis job: only the user who started a job can read it.

#### Keep the token current

The ID token lasts an hour. The sign-in also returns a refresh token, which the app client accepts for 30 days: use it to get a new ID token before the old one expires. When the refresh token expires, sign in again.

#### Other sign-in methods

SRP and the Hosted UI are the only sign-in methods the stack provides. Any other is outside what this project supports: whether to set one up is your decision, against your organisation's security requirements.

A local run has no sign-in, so no token is needed.

---

## Responses and errors

### What Happens

A successful JSON response is wrapped in the envelope; read the payload from `data`. The audit PDF is a file, so it is not wrapped. An error has its own body:

```json
{"error": {"code": "VALIDATION_ERROR", "message": "Request validation failed", "details": [...]}, "meta": {...}}
```

| Status | `error.code` | What it means |
|---|---|---|
| 400 | `VALIDATION_ERROR` | The body does not match the request model: an unknown field, a wrong type or a value out of range. `details` lists each problem |
| 401 | `UNAUTHORIZED` | No token, or the token is not valid |
| 403 | `FORBIDDEN` | The token is valid but not allowed: a configuration save without the model administrator role |
| 404 | `NOT_FOUND` | An unknown question, or an analysis job that does not exist, has expired or belongs to another user |
| 422 | `VALIDATION_ERROR` | The body is well formed but does not fit the configuration: an unknown question id, an answer's text in the wrong object, a missing driver priority |
| 503 | `AI_FAILED` | An AI step failed (answer check or analysis), including when the AI service is busy. `error.failure` holds the `kind` (`transport`, `content` or `config`), a `summary` and the `causes`. No number is made up: try again |
| 429, 502, 504 | `TOO_MANY_REQUESTS`, `HTTP_502`, `HTTP_504` | Chat only: the AI service is busy, failed or timed out |
| 500 | `INTERNAL_ERROR` | Anything else |

### Decisions You'll Make

- **Requests are strict.** Every request model refuses fields it does not define and does not convert types: `"3"` is not the number `3`. Send exactly the fields this guide names.
- **Send provider ids.** The API builds a provider id from the name alone, so send the `id` from Step 1 for a listed provider (see [How a provider name becomes its provider id](#how-a-provider-name-becomes-its-provider-id)).
- **Retry with care.** Retry a 429, 502, 504 or a 503 whose failure `kind` is `transport` or `content` with a growing wait. A `config` failure (access or model) does not go away on retry. Do not retry a 400, 403, 404 or 422 without changing the request.

---

## Step 1: Read the configuration

### What Happens

The questions, drivers and providers are configuration, so read them rather than hard-coding them. Each is one `GET`:

| Call | What your client takes from it |
|---|---|
| `GET /api/v1/config/questions` | Every question: its `id`, `text` and `category`. The questions are in `workloadContextQuestions` and in the groups under `decisionPointQuestions` |
| `GET /api/v1/config/drivers` | Every driver's `id` and `priorityRange` (`min` and `max`) |
| `GET /api/v1/config/providers` | The providers a user can pick, each with an `id`, a `name`, and whether it is offered as the current provider (`isCurrent`) and as a target (`isTarget`) |

### Decisions You'll Make

- **Which object an answer's text goes in.** A question whose `category` is `decision_point` takes its text per provider, in `provider_answers`. Every other question takes one text, in `workload_answer`.
- **The priorities.** Give every configured driver a priority, a whole number inside its `priorityRange`. No more drivers and no fewer.

---

## Step 2: Create the workload context

### What Happens

The workload context goes, unchanged, into the analysis, the recompute and the audit report. It is the first part of every request from Step 4 on:

```json
{
  "name": "ML/AI Recommendation Engine",
  "description": "Machine learning platform processing petabyte-scale data...",
  "current_provider": "gcp",
  "target_platforms": ["aws", "azure", "gcp"],
  "provider_labels": {"aws": "AWS", "azure": "Azure", "gcp": "GCP"},
  "operating_model": "single"
}
```

| Field | Rule |
|---|---|
| `name` | Required, 1 to 500 characters |
| `description` | Required, up to 10,000 characters (can be empty) |
| `target_platforms` | At least two providers, at most ten, each given once. A provider is an `id` from Step 1, or a name of your own, which becomes its provider id (see below) |
| `current_provider` | Optional: where the workload runs today, as an `id` from Step 1 (`on-premises` and `none` included) or a name of your own, which becomes its provider id |
| `provider_labels` | Required: a display name for every target and for the current provider, and for no other, keyed by provider id. Every screen and the PDF use these names. A listed provider can carry a name other than its configured `name` |
| `operating_model` | Optional: `primary_secondary`, `distributed` (the default) or `single` |

The model also accepts `business_objectives`, `services`, `data_volume` and `regions`.

#### How a provider name becomes its provider id

The API builds the provider id from the name alone, with the same rule as `providers.json` (see [Naming a provider](../reference/configuration-files.md#naming-a-provider)):

1. Lower-case every letter.
2. Replace each run of characters that are not a letter from a to z or a digit with one hyphen.
3. Remove any hyphen at the start or end.

| You send | Provider id |
|---|---|
| `"aws"` or `"AWS"` | `aws` |
| `"Oracle Cloud"` | `oracle-cloud` |
| `"Amazon Web Services"` | `amazon-web-services`, a provider of its own, not `aws` |

Send the `id` from Step 1 for a listed provider. The API does not match a name to a listed provider: only the Workload Context page checks typed names for possible duplicates.

A request whose targets give the same provider id more than once is refused with a 400 `VALIDATION_ERROR`. Its `details` entry names each repeated id, for example `target_platforms lists aws more than once`.

---

## Step 3: Create and check each question response

### What Happens

For each question, create a question response: `question_id`, `answer` (`true` for Yes, `false` for No) and, for a Yes, the answer text. Check every Yes with Pass 1, and with Pass 2 when Pass 1 asks for more. A No has no text and is not checked.

### Why does sufficiency matter?

Only a question response that Pass 1 finds sufficient is sized from what it says. The analysis then has the AI judge its factors, requirements and gravity against the tier Pass 1 set.

A question response without a check result is sized by ROC instead, which does not read the answer text at all: every unvalidated answer to the same question gets the same tier and score, however much or little it says. Your results then rest on the authored examples, not on your workload.

So take every Yes through Pass 1, and through Pass 2 and Pass 1 again, until Pass 1 finds it sufficient. Keep a question response without a check result only when the detail is not available.

**Pass 1** — `POST /api/v1/answer-validations`:

```json
{
  "question_id": "WCQ001",
  "workload_info": "{\"currentProvider\": \"gcp\", \"targetPlatforms\": [\"aws\", \"azure\", \"gcp\"], \"providerLabels\": {\"aws\": \"AWS\", \"azure\": \"Azure\", \"gcp\": \"GCP\"}}",
  "workload_answer": "The compute layer has deep dependencies on GCP-specific infrastructure..."
}
```

- `workload_info` is a **JSON string**, not an object, with the camel-case keys `currentProvider`, `targetPlatforms` and `providerLabels`. Without it, the check knows no providers.
- The answer text goes in `workload_answer` or in `provider_answers` (`{"aws": "...", "gcp": "..."}`, keyed by provider id), as Step 1 decides.

### What You'll See

```json
{
  "is_complete": true,
  "needs_clarification": false,
  "follow_up_questions": [],
  "ai_metadata": {
    "pass": "pass1_sufficient",
    "severity_tier": "Large",
    "supporting_finding_id": "...",
    "supporting_evidence": "...",
    "provider_tiers": [{"provider": "gcp", "severity_tier": "Large", "is_sufficient": true, "rationale": "..."}]
  }
}
```

`provider_tiers` is there for a question response with per-provider text.

When the answer text is not enough, `is_complete` is `false`, `needs_clarification` is `true` and `ai_metadata.pass` is `pass1_insufficient`, with the gap in `ai_metadata.pass1_reasoning`. Then get the follow-up questions.

**Pass 2** — `POST /api/v1/answer-validations/follow-ups`, with the same fields as Pass 1 plus the gap:

```json
{
  "question_id": "WCQ001",
  "workload_info": "...",
  "workload_answer": "...",
  "pass1_reasoning": "<ai_metadata.pass1_reasoning from Pass 1>"
}
```

It answers in the same shape, with the questions in `follow_up_questions`. Each question has an entry at the same position in `knowledge_attributions`, whose `knowledge_source` says where it came from: `organisational`, `external`, `mixed`, or `general` (no entry in the knowledge files).

### Refining the question response

The follow-up questions say what detail the answer text is missing. Then:

1. **Create the question response with the detail the follow-up questions ask for.** There is no separate field for replies: the answer's text is the only input, and it is checked on its own. A reply such as "yes" or "c" cannot be understood without the question it answers, so put the detail into the answer text itself.
2. **Check it with Pass 1 again.**
3. **Repeat** until Pass 1 says it is sufficient, or keep the question response without a check result.

For a question response with text per provider, one round of follow-up questions covers every provider Pass 1 found insufficient. `ai_metadata.provider_tiers` shows which providers already have a tier.

Answer text under 10 characters comes back insufficient without an AI call and without `pass1_insufficient`; it has a single request for more detail, and Pass 2 does not apply.

### Decisions You'll Make

- **Add the check result to the question response.** When Pass 1 says it is sufficient (`is_complete` is `true`), copy `severity_tier`, `supporting_finding_id`, `supporting_evidence` and `provider_tiers` from `ai_metadata` into the question response (Step 4). The analysis reads the tier from there.
- **Never copy from an insufficient check.** An insufficient Pass 1 response can still carry a `severity_tier` in `ai_metadata`. The analysis treats any question response with a `severity_tier` of Small, Medium or Large as checked, so copying it would have the AI size an answer Pass 1 did not accept.
- **Keep a question response without a check result.** Send `question_id`, `answer` and the answer text only, and leave all four check fields out, `provider_tiers` included. For a question response with text per provider, do not keep the providers Pass 1 did accept: the web app drops the whole check result, and a partial `provider_tiers` mixes AI and ROC scores in one answer. Never keep a check result from an earlier check of different text.
- **Send only what the check returned.** The server does not re-check that a tier came from Pass 1. A tier your client makes up is used as if the AI had set it, and the audit report cannot tell the difference.
- **When the check fails** (503 `AI_FAILED`), retry it, or keep the question response without a check result.

---

## Step 4: Submit the analysis

### What Happens

`POST /api/v1/analyses` with the workload context, the question responses and the priorities.

#### Example: every Yes validated

Each Yes carries the check result Pass 1 returned when it found the answer sufficient. This is the request to aim for.

```json
{
  "workload_context": { ... Step 2 ... },
  "question_responses": [
    {"question_id": "WCQ001", "answer": true, "workload_answer": "...", "severity_tier": "Large",
     "supporting_finding_id": "...", "supporting_evidence": "..."},
    {"question_id": "DPQ_G001", "answer": true, "provider_answers": {"gcp": "..."},
     "severity_tier": "Large", "supporting_finding_id": "...", "supporting_evidence": "...",
     "provider_tiers": [{"provider": "gcp", "severity_tier": "Large", "is_sufficient": true, "rationale": "..."}]},
    {"question_id": "WCQ002", "answer": false}
  ],
  "driver_priorities": {"DRV001": 5, "DRV002": 3, "DRV003": 2, "DRV004": 1, "DRV005": 2}
}
```

#### Example: one or more Yes answers unvalidated

> [!WARNING]
> We do not recommend relying on unvalidated question responses. ROC gives every unvalidated answer to a question the same tier and score whatever it says, so the result no longer reflects your workload. Take each Yes through Pass 1 and Pass 2 until it is sufficient, and keep one unvalidated only when the detail is not available.

`WCQ003` and `DPQ_G002` are kept without a check result: their text is there, and none of the four check fields is. The analysis sizes both by ROC. The other question responses are as in the first example.

```json
{
  "workload_context": { ... Step 2 ... },
  "question_responses": [
    {"question_id": "WCQ001", "answer": true, "workload_answer": "...", "severity_tier": "Large",
     "supporting_finding_id": "...", "supporting_evidence": "..."},
    {"question_id": "WCQ003", "answer": true, "workload_answer": "..."},
    {"question_id": "DPQ_G002", "answer": true, "provider_answers": {"aws": "...", "gcp": "..."}},
    {"question_id": "WCQ002", "answer": false}
  ],
  "driver_priorities": {"DRV001": 5, "DRV002": 3, "DRV003": 2, "DRV004": 1, "DRV005": 2}
}
```

In the review result (below), every number that rests on an unvalidated question response is marked: `source` `roc_unvalidated` on its factor contributions, `score_source` `roc_unvalidated` on its gravity links, and its id in `informing_question_unvalidated` on each requirement it is linked to. The AI still decides which requirements an unvalidated answer activates; ROC sets only the size.

- Each question appears at most once. A No carries no text.
- The app sends every question. The analysis accepts fewer, but a question you leave out is not answered, which is not the same as answering No. To get the result the app would give, answer every question.

A deployed stack answers **202** with a job to poll:

```json
{"job_id": "3f2c...e9", "status": "pending"}
```

Poll `GET /api/v1/analyses/{job_id}` every few seconds, as the same user:

| `status` | Other fields | What to do |
|---|---|---|
| `pending` | `stage` (`starting`, `preparing`, `ai_stages`, `scoring`, `finishing`) and `deadline_in_s` | Wait and poll again |
| `done` | `result`: the review result | Go to Step 5 |
| `error` | `detail`, and `failure` when an AI step failed | Run the analysis again |

The server fails a job that cannot finish in time, so your client needs no timer of its own. A finished job is served for an hour; after that, polling answers 404. See [Deadline and heartbeat](../reference/architecture.md#deadline-and-heartbeat).

A local run has no job table, so it answers **200** with the review result itself, after the analysis finishes. Allow several minutes for that one request.

### What You'll See

The review result has `"stage": "review"`. It holds only what Review & Adjust needs:

| Field | What it holds |
|---|---|
| `factor_assessments` | Per factor, its `contributing_questions`: each answer's `impact`, `tier`, `source` (`ai`, `not_linked`, or the source of a number the AI did not set) and rationale |
| `requirement_assessments` | Every requirement, activated or not, with its linked questions and their tiers, scores, quotes and conditions |
| `review_gravity` | Per target and driver, the gravity `sources`: each link's `question_id`, `scored_provider`, `score`, `tier`, `score_source` and `score_rationale` |
| `run_record` | When the analysis ran, the model and the app version. Send it back unchanged in Step 5 |
| `model_configuration` | The configuration the result was produced with |

The readiness, driver and provider sections are empty until Step 5.

---

## Step 5: Create the accepted result

### What Happens

`POST /api/v1/recompute` runs the full calculation from the numbers you accept, with no AI calls, and answers at once. Its body is the analysis request plus the reviewed numbers and the run record:

```json
{
  "workload_context": { ... },
  "question_responses": [ ... ],
  "driver_priorities": { ... },
  "factor_contributions": [ ... ],
  "requirement_assessments": [ ... ],
  "gravity_scores": [ ... ],
  "run_record": { ... from the review result ... }
}
```

Recompute does not call the AI, so anything the AI decided must be in this body. To accept the review result **unchanged**, build the three lists from it:

| List | What to send |
|---|---|
| `factor_contributions` | For every `contributing_questions` entry with `source` `ai`: `question_id`, `factor_id`, `tier`, `value` (the whole number nearest the impact's size, without its sign), `source: "ai"`, and its `rationale` and `link_rationale`. For every entry with `source` `not_linked`: `tier: "Small"`, `value: 0`, `source: "not_linked"`. Leave out the other sources; the calculation works them out again |
| `requirement_assessments` | Every requirement from the review result, with these fields as they came: `requirement_id`, `applicable`, `difficulty_level`, `difficulty_tier`, `informing_questions`, `activated_drivers`, `notes`, `informing_question_tiers`, `informing_question_scores`, `informing_question_rationales`, `informing_question_quotes`, `informing_question_conditions`, `informing_question_unvalidated` and `link_assessments`. Leave out a field that is `null` |
| `gravity_scores` | For every `review_gravity` source whose `score_source` is `ai_provider_score`, once per question and provider: `question_id`, `provider` (the `scored_provider`), `tier`, `score` (a whole number), `source: "ai"` and the `score_rationale` as `rationale`. Leave out the other sources; the calculation works them out again |

To **change** a number, change it in the list and say so: a factor contribution or a gravity score with `source: "user"` and the reason in `rationale` (a gravity score of 0 removes the link); a requirement with its changed `informing_questions`, `informing_question_tiers`, `informing_question_scores` and `informing_question_rationales`, and `source: "user"` on the requirement. A requirement's difficulty is the highest score among its linked questions.

### What You'll See

The accepted result has `"stage": "accepted"` and the full calculation: `overall_score` and `readiness`, `driver_assessments`, and `provider_gravity`, which holds the highest-gravity provider, how firm its lead is, the gravity spread, every provider's ranking and the migration complexity. [Understanding your results](./user-guide.md#understanding-your-results) explains each part.

### Decisions You'll Make

Review & Adjust applies rules the API does not. Your client owns them:

- **Unvalidated items.** The app does not accept a section until each item that rests on an unvalidated answer is either changed with a reason or accepted as unvalidated. The API accepts the body either way.
- **Requirement links with no score.** The app does not accept a requirement link the user left unscored. Send a score from 1 to 10 for every link you keep.
- **Provenance.** The app keeps a record of each edit in the saved files. The API keeps nothing; record your own changes if you need them.

---

## Step 6: Create the audit PDF and chat replies

### The audit PDF

`POST /api/v1/reports/audit-pdf` takes a saved report and answers with the PDF file (`application/pdf`), not JSON. The report is the object the app's **Download Full Report** saves:

```json
{
  "report_version": "1.0",
  "workload_context": { ... },
  "question_responses": [ ... ],
  "driver_priorities": { ... },
  "analysis_results": { ... the accepted result, without model_configuration ... },
  "model_configuration": { ... the accepted result's model_configuration ... }
}
```

`analysis_results` must be an accepted result. `exported_at`, `analysis_metadata`, `review_edits` and `question_completion` are optional. The whole report, as you send it, is attached inside the PDF as `report.json`. [Audit Report](../reference/audit-report.md) explains what the PDF holds and how to check it.

### Chat

`POST /api/v1/chat-messages` answers a question about the accepted result:

```json
{
  "message": "Why does GCP have the most gravity?",
  "conversation_history": [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}],
  "analysis_context": { ... the accepted result ... }
}
```

It answers `{"response": "..."}`. Keep the conversation yourself and send it back each time.

---

## Limits

| Limit | Value |
|---|---|
| Target providers | 2 to 10 |
| Question responses in one request | 100 |
| One answer's text (each provider's, or the workload answer) | 2,000 characters |
| All answers in one analysis, as compact JSON | 750,000 bytes |
| An analysis result | 5 MB |
| A chat message | 2,000 characters, with up to 20 earlier messages |
| A chat `analysis_context`, as compact JSON | 1 MB |
| An audit PDF | 4.5 MB |

Every call except the analysis job is answered in the same request, inside API Gateway's 30-second limit. API Gateway's request rate and the Lambda's concurrency are in [Running locally vs a deployed stack](../reference/architecture.md#running-locally-vs-a-deployed-stack).

---

## Example

This Python script runs Steps 3 to 6 for a saved scenario: it checks one question response, submits the analysis, creates the accepted result from the review result unchanged and saves the audit PDF. A scenario file is what the app's **Save Scenario** writes; `tests/scenarios/complete/` has examples.

```python
"""Complete one assessment through the API: check a question response, analyse, accept unchanged, get the PDF."""

import json
import os
import sys
import time

import httpx

API = os.environ["MPA_API"]  # the ApiGatewayURL output, or http://127.0.0.1:8000 for a local run
TOKEN = os.environ.get("MPA_TOKEN")  # a Cognito ID token; leave unset for a local run
HEADERS = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}
client = httpx.Client(base_url=API, headers=HEADERS, timeout=httpx.Timeout(60, read=900))


def call(method, path, body=None):
    """Send one request and return the payload inside the {data, meta} envelope."""
    response = client.request(method, path, json=body)
    if response.status_code >= 400:
        sys.exit(f"{method} {path} -> {response.status_code}: {response.text}")
    return response.json()["data"]


scenario = json.load(open(sys.argv[1]))
workload = scenario["workload_context"]
answers = scenario["question_responses"]
priorities = scenario["driver_priorities"]

# Step 3: check one question response (Pass 1) and add the check result to it.
workload_info = json.dumps({
    "currentProvider": workload.get("current_provider"),
    "targetPlatforms": workload["target_platforms"],
    "providerLabels": workload["provider_labels"],
})
answer = next(a for a in answers if a["question_id"] == "WCQ001")
check = call("POST", "/api/v1/answer-validations", {
    "question_id": "WCQ001", "workload_info": workload_info, "workload_answer": answer["workload_answer"],
})
meta = check["ai_metadata"]
print("Pass 1:", "sufficient" if check["is_complete"] else "insufficient", meta.get("severity_tier"))
if check["is_complete"]:
    for key in ("severity_tier", "supporting_finding_id", "supporting_evidence"):
        if meta.get(key):
            answer[key] = meta[key]

# Step 4: submit the analysis. 202 means a job to poll; 200 (a local run) carries the result.
request = {"workload_context": workload, "question_responses": answers, "driver_priorities": priorities}
response = client.post("/api/v1/analyses", json=request)
if response.status_code >= 400:
    sys.exit(f"POST /api/v1/analyses -> {response.status_code}: {response.text}")
review = response.json()["data"]
if response.status_code == 202:
    while True:
        time.sleep(3)
        poll = call("GET", f"/api/v1/analyses/{review['job_id']}")
        if poll["status"] == "done":
            review = poll["result"]
            break
        if poll["status"] == "error":
            sys.exit(f"analysis failed: {poll.get('failure') or poll.get('detail')}")
        print("pending:", poll.get("stage"))

# Step 5: create the accepted result from the review result unchanged.
factor_contributions = []
for factor_id, assessment in review["factor_assessments"].items():
    for cq in assessment.get("contributing_questions") or []:
        if cq.get("source") == "not_linked":
            factor_contributions.append({"question_id": cq["question_id"], "factor_id": factor_id,
                                         "tier": "Small", "value": 0, "source": "not_linked"})
        elif cq.get("source") == "ai":
            factor_contributions.append({"question_id": cq["question_id"], "factor_id": factor_id,
                                         "tier": cq["tier"], "value": round(abs(cq["impact"])), "source": "ai",
                                         "rationale": cq.get("rationale") or "",
                                         "link_rationale": cq.get("link_rationale") or ""})
REQUIREMENT_FIELDS = ("requirement_id", "applicable", "difficulty_level", "difficulty_tier", "informing_questions",
                      "activated_drivers", "notes", "informing_question_tiers", "informing_question_scores",
                      "informing_question_rationales", "informing_question_quotes",
                      "informing_question_conditions", "informing_question_unvalidated", "link_assessments")
requirements = [{k: r[k] for k in REQUIREMENT_FIELDS if r.get(k) is not None}
                for r in review["requirement_assessments"]]
gravity_scores, seen = [], set()
for target, by_driver in review["review_gravity"].items():
    for detail in by_driver.values():
        for source in detail.get("sources") or []:
            key = (source["question_id"], source.get("scored_provider") or target)
            if source.get("score_source") != "ai_provider_score" or key in seen:
                continue
            seen.add(key)
            gravity_scores.append({"question_id": key[0], "provider": key[1], "tier": source.get("tier"),
                                   "score": round(source["score"]), "source": "ai",
                                   "rationale": source.get("score_rationale") or ""})
accepted = call("POST", "/api/v1/recompute", {
    **request, "factor_contributions": factor_contributions, "requirement_assessments": requirements,
    "gravity_scores": gravity_scores, "run_record": review["run_record"],
})
print("readiness:", accepted["overall_score"],
      "highest gravity:", accepted["provider_gravity"]["highest_gravity_provider"])

# Step 6: create the audit PDF of the accepted result.
model_configuration = accepted.pop("model_configuration")
report = {"report_version": "1.0", **request, "analysis_results": accepted,
          "model_configuration": model_configuration}
pdf = client.post("/api/v1/reports/audit-pdf", json=report)
if pdf.status_code >= 400:
    sys.exit(f"POST /api/v1/reports/audit-pdf -> {pdf.status_code}: {pdf.text}")
open("audit-report.pdf", "wb").write(pdf.content)
print("PDF:", len(pdf.content), "bytes")
```

Run it from the repository root, with your virtual environment active (`httpx` is in `app/backend/requirements-dev.txt`):

```bash
MPA_API=http://127.0.0.1:8000 python complete_assessment.py tests/scenarios/complete/gcp-ml-data-gravity/scenario.json
```

### What You'll See

```text
Pass 1: sufficient Large
readiness: 30.5 highest gravity: gcp
PDF: 172891 bytes
```

The numbers vary from run to run, because the analysis runs the AI. A deployed stack also prints `pending: <stage>` while the job runs.

---

## What your client owns

The API is stateless and checks each request on its own. The app does these things for you; a client does them itself:

| The app does | Your client does |
|---|---|
| Asks every question in order, and holds the answers | Creates a question response for every question and keeps them |
| Checks each answer before moving on, and asks the follow-up questions | Checks each question response with Pass 1, gets the follow-up questions with Pass 2 when needed, and creates the question response again with the detail |
| Keeps the check result on the answer, and drops it when the text changes | Adds `severity_tier`, `supporting_finding_id`, `supporting_evidence` and `provider_tiers` to the question response, and removes them when the text changes |
| Polls the analysis job and shows its stage | Polls the analysis job until `done` or `error`, as the same user |
| Sends the AI's untouched numbers back on Accept | Creates `factor_contributions`, `requirement_assessments` and `gravity_scores` from the review result |
| Makes the user resolve unvalidated items and unscored links before Accept | Applies the same rules if your results must match the app's |
| Saves the scenario, the report and each edit | Keeps its own records |
| Refreshes the sign-in | Refreshes the token |

---

## Related documentation

- [Architecture: The API](../reference/architecture.md#the-api) — every route, and how sign-in reaches the backend
- [How the AI Is Used](../explanation/ai/how-the-ai-is-used.md) — what each AI step does and what happens when it fails
- [Validating Your Answers](../explanation/ai/validating-answers.md) — Pass 1 and Pass 2 in detail
- [User Guide](./user-guide.md) — the same journey in the app
