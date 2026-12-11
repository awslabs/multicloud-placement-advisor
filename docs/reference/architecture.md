# Architecture Guide

What you deploy when you deploy the Multicloud Placement Advisor: its AWS components, how an analysis flows through them, its security controls, and how running it locally differs from a deployment in an AWS account.

---

## Words used in this guide

- **SPA** — single-page app: the web interface, a set of static files the browser loads once.
- **CloudFront / OAC** — the AWS content delivery network that serves the SPA; Origin Access Control lets only CloudFront read its private S3 bucket.
- **API Gateway / JWT** — the AWS front door for the API; it checks the signed sign-in token (JWT) on each call before the request reaches the app.
- **Cognito** — the AWS sign-in service; each deployment has its own user pool.
- **Lambda / Mangum** — the AWS compute service that runs the Python API; Mangum is the adapter that lets the API run there.
- **FastAPI / router** — the Python web framework the API is built with; a router is the group of endpoints for one area (analysis, validation, config, ...).
- **Converse transport** — the app's one shared code path for calling a Bedrock model (`src/engine/converse_transport.py`).
- **Bedrock / Converse / guardrail** — the AWS AI service, the API every AI call uses, and the content filter applied to those calls.
- **KMS / CMK** — the AWS key service and the stack's own customer managed key, used to encrypt data.
- **CSP** — Content Security Policy: a browser rule listing which addresses the web app may contact.
- **TTL** — time to live: the expiry time on an analysis job record. The API stops serving a job once its TTL has passed; DynamoDB deletes the record some time later.
- **ROC** — Rank-Order Centroid, the method that sizes answers you didn't validate (see [Calculation Methods](./calculation-methods.md)).
- **DPQ** — decision-point question: the questions in the Gravity, Differentiation, Commercial and Organizational sections.

---

## In short

- **What you deploy:** one CloudFormation stack per region. The browser loads the web app from CloudFront and calls an API Gateway API, which runs a Python Lambda. Sign-in is through Cognito; AI calls go to Amazon Bedrock through a guardrail; job status is in DynamoDB and job data in S3.
- **How an analysis runs:** in two passes. The AI proposes numbers, you review and change them in Review & Adjust, then the results are calculated from what you accepted, with no AI. See [How an analysis runs](#how-an-analysis-runs).
- **One Lambda, one API:** a single Lambda function is both the API and the analysis worker; API Gateway passes every request to it, and FastAPI routes it by path. See [The API](#the-api).
- **AI calls:** every call to a model goes through one shared Converse transport, which checks the model's output before the app uses it. See [How AI calls are made](#how-ai-calls-are-made).
- **Security:** the edge, identity, least-privilege, encryption, AI governance and logging controls are in [Security Architecture](#security-architecture).

---

## System Overview

The Multicloud Placement Advisor is a web application that assesses how ready a workload is for multicloud and where its provider gravity sits across the providers you choose (such as AWS, Azure and GCP). It combines a rule-based scoring engine with AI-assisted requirement, factor and provider analysis to produce explainable, data-driven findings: the highest-gravity provider, how firm its lead is, multicloud readiness and migration complexity.

In a deployment, the browser loads the single-page app from CloudFront and calls the API Gateway HTTP API directly:

```mermaid
graph TD
    Browser["Browser (React web app)"]
    CF["CloudFront"]
    S3Frontend["S3 frontend bucket"]
    Cognito["Cognito (sign-in, JWT)"]
    APIGW["API Gateway (HTTP API, JWT authorizer)"]
    Lambda["Lambda (FastAPI + scoring engine)"]
    Bedrock["Bedrock (Converse)"]
    Guardrail["Bedrock guardrail"]
    S3Config["S3 config bucket (versioned)"]
    DynamoDB["DynamoDB (job status)"]
    S3Results["S3 results bucket (job requests and results)"]
    Logs["CloudWatch Logs + S3 logs bucket"]
    KMS["KMS key"]

    Browser -->|HTTPS, web app files| CF
    CF -->|Origin Access Control| S3Frontend
    Browser -->|Sign in| Cognito
    Browser -->|HTTPS API calls + JWT| APIGW
    APIGW -.->|Checks the JWT against the user pool| Cognito
    APIGW -->|"$default route → FastAPI routers"| Lambda
    Lambda -->|"AI calls (Converse transport)"| Bedrock
    Bedrock -->|Your content is screened| Guardrail
    Lambda -->|Reads and saves configuration| S3Config
    Lambda -->|Job status| DynamoDB
    Lambda -->|Job request and result| S3Results
    Lambda -->|Runs each analysis job| Lambda
    Lambda -->|Logs| Logs
    S3Config -.->|Encrypted with| KMS
    S3Results -.->|Encrypted with| KMS
    DynamoDB -.->|Encrypted with| KMS
    Logs -.->|Encrypted with| KMS
```

Locally, the same frontend and API run on your machine, without CloudFront, API Gateway, Cognito, DynamoDB, the config bucket or the results bucket. See [Running locally vs a deployed stack](#running-locally-vs-a-deployed-stack).

### One Lambda: the API and the analysis worker

One Lambda function is both the API and the analysis worker. An API request reaches FastAPI through Mangum. To run an analysis job, the function invokes itself asynchronously with an `_analysis_job` marker in the event, and the handler (`app/backend/app/main.py`) sends that event to the worker path instead of FastAPI. The three AI stages run as threads inside that worker path, not as separate Lambdas: the calls wait on Bedrock, so threads already give full parallelism. The trade-off is that the API and the worker share one deployment artifact and one reserved concurrency of 10.

### The API

The stack has one API Gateway HTTP API with one Lambda integration and two routes (`app/infrastructure/cloudformation.yaml`):

- **`$default`** catches every request and, when sign-in is on (`EnableAuth=true`), requires a valid Cognito JWT.
- **`OPTIONS /{proxy+}`** has no authorizer, because browser preflight requests carry no JWT. It reaches the same Lambda, where FastAPI's CORS middleware answers it.

API Gateway does not route by path. FastAPI does, inside the Lambda, with one router per area (`app/backend/app/routes/`):

| Router | Endpoints | Used for |
|---|---|---|
| `validation` | `POST /api/v1/answer-validations`, `POST /api/v1/answer-validations/follow-ups` | Checking each answer during the assessment (AI) |
| `analysis` | `POST /api/v1/analyses`, `GET /api/v1/analyses/{job_id}` | Pass 1: submit an analysis job and poll it (AI) |
| `recompute` | `POST /api/v1/recompute` | Pass 2: the calculation from the numbers you accepted (no AI) |
| `chat` | `POST /api/v1/chat-messages` | Questions about the results (AI) |
| `reports` | `POST /api/v1/reports/audit-pdf` | The audit PDF (no AI) |
| `config` | `GET` and `PUT` under `/api/v1/config/` for questions, drivers, factors, requirements, synergies and the model; `GET` only for explanations, providers, `questions/{question_id}/severity-tiers` and `provenance` (the live configuration's fingerprint); `POST overrides/prune`, which deletes the saved changes that no longer apply and lists them; `DELETE overrides`, which removes every saved change (Reset to Default Configuration) | Reading the model configuration; the `PUT` endpoints, `overrides/prune` and `DELETE overrides` need the `model-admins` group (`app/backend/app/security.py`) |

Every router above declares the `security.require_caller` dependency, the backend's second check behind the JWT authorizer: when `AUTH_ENABLED` is on (set from the same `EnableAuth` parameter), a request whose API Gateway event carries no `sub` claim answers 401 before the handler runs.

To complete an assessment with these calls from your own program, see [Completing an Assessment Through the API](../guides/using-the-api.md).

`main.py` also serves `GET /` and `GET /api/v1/health` without that dependency. In a deployment these sit behind the `$default` route too, so they need a JWT.

### How AI calls are made

Every AI call in the app goes through one shared layer, the Bedrock Converse transport (`src/engine/converse_transport.py`). Its callers are answer validation (`app/backend/app/services/validation_service.py`), the three analysis stages (through `BedrockToolCaller`, `src/engine/bedrock_tool.py`) and chat (`app/backend/app/services/chat_service.py`). Validation and the analysis stages use tool mode: the model must return JSON for a named tool. Chat uses text mode.

- **Why Converse:** Converse is Bedrock's one request and response format for every model provider, so one code path serves every model the app can call.
- **Model capability checks:** the first time a model is used, the transport makes small test calls to find which tool-choice mode the model supports (`tool`, then `any`, then `auto`) and whether it accepts `temperature`; a model that does not accept it is sent none. The results are cached for the life of the Lambda container.
- **Output checks:** in tool mode, the transport finds the tool output in the reply and checks it against the tool's schema. If the JSON is missing or invalid, it asks the model again, up to two times (`REPAIR_ATTEMPTS`), then raises a flagged error; it never fills in a default. Answer validation runs its own retry loop, so it turns this repair off. A reply cut off at the output-token limit raises `OutputTruncated` and is never used. A reply the model's own content filter stopped (`stopReason` `content_filtered`) raises `ContentFiltered` without a repair attempt, and the failure is reported with cause `content_filtered`.
- **Retries:** throttling and timeouts are retried by botocore alone. Answer validation and the analysis stages set `max_attempts: 3` with `adaptive` mode; chat uses the client's default retry settings. The app adds no retry loop of its own for these failures.
- **Failure types:** `src/engine/ai_failure.py` classes each failure as `transport` (throttling, timeouts, service errors, out of time), `content` (the model answered but its output failed a check) or `config` (access denied, model not found, invalid request; retrying cannot help). The analysis eval reports count retries by these types, and a failed analysis returns `AI_FAILED` so the UI offers **Retry analysis**.
- **Guardrail:** in a deployed stack, every Converse call carries the stack's Bedrock guardrail, and only your content (answers and knowledge) is sent as `guardContent`, so the guardrail screens that and not the app's own instructions. See [AI Governance](#ai-governance).

---

## Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | React 19, TypeScript, Vite, Cloudscape Design System + custom CSS (versions in `app/frontend/package.json`; Node.js 22.12+) | Single-page assessment UI with dark mode (default) |
| API | FastAPI + Mangum (versions in `app/backend/requirements.txt`) | REST API; runs as the Lambda handler, or under uvicorn locally |
| Engine | Python 3.13 (on Lambda and locally), NumPy for the rank-acceptability draws | Scoring, gravity model, lead robustness, gravity spread, migration complexity |
| PDF | WeasyPrint and Jinja2 (versions in `app/backend/requirements.txt`); Pango, HarfBuzz, fontconfig, GLib and the Liberation fonts in a Lambda layer | The audit PDF: PDF/A-3b, rendered in the API from an HTML template, with the report attached |
| AI | Amazon Bedrock Converse API (`src/engine/converse_transport.py`), the model set by the stack's `BedrockModel` parameter (default Claude Sonnet 4.6), through the region's inference profile | Answer validation, requirement analysis, factor tiering, provider scoring, chat |
| Infrastructure | Regional CloudFormation | S3, CloudFront, API Gateway, Lambda (with the PDF renderer's layer), DynamoDB, Cognito, Bedrock Guardrail, KMS, CloudWatch Logs |
| Security | Cognito JWT, backend group claims, Bedrock Guardrails, KMS, OAC, IAM | Authentication, administrator authorisation boundary, content filtering, encryption, least privilege |

The runtime derives its AWS region from the Lambda environment and uses the profile CloudFormation builds from the `BedrockModel` parameter (default `anthropic.claude-sonnet-4-6`; any Claude Sonnet, Claude Opus or GPT model) and the region's profile prefix. The Lambda calls the model through `<prefix>.<model>`, for example `eu.anthropic.claude-sonnet-4-6` for the default model in `eu-west-1`. The repository-tested deployment map is:

| Region | Geography | Inference-profile prefix | Name suffix |
|---|---|---|---|
| `us-east-1` | US | `us` | none (US resource names have no suffix) |
| `eu-west-1` | EU | `eu` | `euw1` |
| `ap-southeast-2` | AU (Australia) | `au` | `aps2` |
| `ap-northeast-1` | JP (Japan) | `jp` | `apn1` |

Regional inference is the default. Explicit global mode uses the model's global profile, for example `global.anthropic.claude-sonnet-4-6`, and may route outside the deployment geography. Availability can change; operators must revalidate profile access in AWS.

---

## Running locally vs a deployed stack

`scripts/run_local.py` runs the same backend and frontend code on your machine (see [Run locally](../guides/deployment.md#run-locally)). It leaves out the AWS resources by clearing the variables that point at them (`JOBS_TABLE`, `CONFIG_BUCKET`, `AWS_LAMBDA_FUNCTION_NAME`, `BEDROCK_GUARDRAIL_ID`, `VITE_COGNITO_*`), so the code takes its local paths:

| Aspect | Local (`scripts/run_local.py`) | Deployed stack |
|---|---|---|
| Hosting | uvicorn on `127.0.0.1:8000` and the Vite dev server on `127.0.0.1:5173`, loopback only, plain HTTP | Lambda (Mangum) behind the API Gateway HTTP API stage `dev`; SPA on private S3 behind CloudFront (OAC, TLS 1.2+, security headers) |
| API address the SPA calls | `VITE_API_URL=http://127.0.0.1:<port>` | `VITE_API_URL` = the stack's API Gateway URL, set at build time by `deploy.py` |
| Login | None. The SPA has no Cognito settings, so `AuthGate` passes through and there is no Logout; the backend runs with `AUTH_ENABLED=false` | Cognito Hosted UI (OIDC code + PKCE); the API Gateway JWT authorizer verifies the token and the backend reads its claims |
| Analysis | Runs inside the request: with no `JOBS_TABLE`, `POST /api/v1/analyses` returns the review-stage result with 200, and the browser uses it directly | Asynchronous: a job record in DynamoDB holds the status, the request and result are stored in the results bucket, the Lambda invokes itself with the job id, and the browser polls `GET /api/v1/analyses/{job_id}`; deadline and heartbeat apply |
| Time limits | AI-stage budget = 600 s − 60 s reserve; no Lambda or API Gateway limit | AI-stage budget from the Lambda's remaining time; the synchronous routes are capped at API Gateway's 30 s |
| Model configuration | Read from the repository's `data/` files, with no saved changes; Configure Model saves return 503 (no config bucket). Edit `data/*.json` instead: each analysis reads them again, the other screens after a restart | The deployed files (`base/*.json`) in the versioned, KMS-encrypted config bucket, with the saved changes in `config-overrides.json` applied; saves need the `model-admins` group |
| Knowledge files | Read from `data/knowledge/` | Read from `data/knowledge/` packaged with the Lambda; change them in your repository and deploy |
| Bedrock | Your AWS profile or default credentials; the regional profile for `--region` (no global option) | The Lambda execution role; the profile CloudFormation selected (regional, or acknowledged global) |
| Audit PDF | Pango from your machine (`run_local.py` checks for it, and installs it with Homebrew on macOS); the machine's fonts | The layer's libraries and Liberation fonts |
| Guardrail | None; prompts are sent without a guardrail | The stack guardrail on every Converse call; user content is sent as `guardContent` |
| CORS | The local frontend origins only | FastAPI and API Gateway allow the CloudFront origin only |
| Limits | One uvicorn process; no throttling | API Gateway 50 requests/s, 100 burst; Lambda reserved concurrency 10 |
| Logs | Standard `logging` to the terminal | Lambda stdout to its KMS-encrypted log group (90 days), plus API Gateway access logs |
| Data kept server-side | None; the session lives in the browser | Job status in DynamoDB; job requests and results in the results bucket (a result is served for one hour after its job completes, and the bucket expires anything left after one day); versioned config in S3; 90-day logs |

`Settings` also reads a `.env` file from the working directory, which is `app/backend` for a local run. `run_local.py` clears variables from the environment, but a `.env` file that sets `JOBS_TABLE` or `CONFIG_BUCKET` would bring them back, so do not keep one with deployment values.

### Environment variables

The backend reads its configuration from environment variables. A deployed stack sets them on the Lambda; `run_local.py` sets the ones a local run needs. Most are typed in `app/backend/app/settings.py`; the Bedrock region and model are resolved in `src/utils/aws_runtime_config.py`, and the rest are read where they are used.

| Variable | Default | Description |
|----------|---------|-------------|
| `AWS_REGION` | None | Region for Bedrock (falls back to `AWS_DEFAULT_REGION`, then the boto3 session). Required |
| `BEDROCK_MODEL_ID` | None | Bedrock inference profile ID, for example `us.anthropic.claude-sonnet-4-6`. Required; there is no fallback model. The model must support at least 32,000 output tokens (see [AI Governance](#ai-governance)) |
| `CORS_ORIGINS` | `""` | Comma-separated allowed browser origins. Locally, the web interface's origin |
| `CONFIG_BUCKET` | None | S3 bucket holding the deployed configuration files (`base/`) and the saved changes (`config-overrides.json`). Unset: read from `data/`, and saving is unavailable |
| `JOBS_TABLE` | None | DynamoDB table for asynchronous analysis jobs. Unset: analysis runs in the request |
| `RESULTS_BUCKET` | None | S3 bucket holding each job's request and result |
| `JOB_TTL_SECONDS` | `3600` | How long a finished job is served |
| `AWS_LAMBDA_FUNCTION_NAME` | None | Set by the Lambda runtime: the function an analysis job invokes asynchronously. Unset means a local run |
| `ANALYSIS_TIMEOUT_S` | `600` | Analysis timeout in seconds; the AI-stage budget is this minus a 60 s finish reserve. The stack sets it from `AnalysisTimeoutSeconds` |
| `ANALYSIS_PARALLEL` | `8` | How many AI calls the analysis stages run at once |
| `REQUIREMENT_PARALLEL` | `8` | How many requirement link calls run at once |
| `AI_CONTENT_ATTEMPTS` | `3` | Attempts per AI call when its output fails a check |
| `BEDROCK_GUARDRAIL_ID` | None | Bedrock guardrail for content filtering. Unset: no guardrail |
| `BEDROCK_GUARDRAIL_VERSION` | `"DRAFT"` | Guardrail version |
| `BEDROCK_MAX_OUTPUT_TOKENS` | `32000` | Output-token ceiling for every structured AI call. It can only be raised; values below 32000 are ignored |
| `APP_VERSION` | `""` | The commit the stack was built from, recorded in each run record. The stack sets it from `AppVersion` |
| `AUTH_ENABLED` | `false` | Require an authenticated API Gateway caller |
| `ALLOW_PUBLIC_CONFIG_WRITES` | `false` | Allow configuration saves from a remote caller when authentication is off |
| `LOG_RAW_MODEL_OUTPUT` | `false` | Debug only: when an AI output fails its checks, also log the raw output: answer validation (truncated to 2000 characters) and the analysis stages (`src/engine/raw_output_log.py`, 20,000 characters). It quotes the user's answers, so turn it on only while debugging a stack you control. The stack sets it from `LogRawModelOutput` (`deploy.py --log-raw-model-output`) |

---

## How an analysis runs

In a deployment, analysis runs asynchronously: `POST /api/v1/analyses` creates a job and the client polls `GET /api/v1/analyses/{job_id}` until the review-stage result is ready. Locally, with no jobs table, the same request returns the result directly.

### Where a job's data is kept

An analysis request and its result are too large to travel with the job: an asynchronous Lambda invocation payload is capped at 1 MB and a DynamoDB item at 400 KB. Both are stored as objects in the stack's results bucket, and the job carries only its id; the object keys are derived from the job id (`app/backend/app/services/job_payload_store.py`).

- **Job record (DynamoDB):** status, stage, heartbeat (`started_at`, `updated_at`), `deadline_at`, owner (`owner_sub`, when sign-in is on), TTL, and for a finished job either the result size (`result_bytes`) or the error. It holds no request or result.
- **Submit:** the route creates the job record, stores the request as `requests/{job_id}.json`, and the Lambda invokes itself asynchronously with only the job id. If that invocation fails, the request object is deleted and the job is marked failed.
- **Worker:** reads the request and deletes it, runs the analysis, writes the result to `results/{job_id}.json`, and only then marks the job done, so a done job always has a result to fetch. If the job was already closed (the poll failed it), the worker deletes the result it wrote.
- **Poll:** for a done job, reads `results/{job_id}.json` and returns it. If the object is missing, the poll reports an error asking you to run the analysis again; if S3 cannot be reached, it returns 503.

**Size limit.** A result can be up to 5 MB (`MAX_DELIVERABLE_RESULT_BYTES` in `app/backend/app/models/requests.py`). The poll response is a synchronous Lambda response, which is capped at 6 MB, and 5 MB leaves room for the response envelope. The worker fails a larger result with "Analysis result is too large to deliver" rather than storing one the browser could not fetch.

**Retention.**

- The request is deleted as soon as the worker has read it.
- A job's TTL is one hour (`JOB_TTL_SECONDS`, 3600 s) from submit, and is reset to one hour from completion when the job is done. The poll answers 404 for any job past its TTL and deletes a done job's result object. DynamoDB deletes expired records lazily, often days later, so the poll enforces the hour itself.
- The results bucket's lifecycle rule expires every object one day after it was written, as a backstop for anything the API did not delete.

### Deadline and heartbeat

One setting, the CloudFormation parameter `AnalysisTimeoutSeconds` (default 600 s, 120 to 900 s), sets the Lambda `Timeout` and the `ANALYSIS_TIMEOUT_S` env var. `deploy.py` does not pass this parameter, so a deployment uses the default. Everything else is derived from it (`src/utils/analysis_budget.py`):

- **AI-stage budget:** the worker builds an `AnalysisRun` from the Lambda's own remaining time minus a 60 s finish reserve. The parallel AI stages and the requirement-analysis retry decision use it, so the worker always records its own outcome (done, or failed with a cause) before it could be killed. Without a Lambda (a local run) the budget is the configured timeout minus the reserve.
- **Job deadline:** a new job stores `deadline_at` = submit + timeout + 60 s dispatch grace.
- **Heartbeat:** the worker records `started_at` and then its `stage` (`starting` → `preparing` → `ai_stages` → `scoring` → `finishing`), and refreshes `updated_at` every 30 s while it runs. Writes are conditional on the job still being `pending`, so a heartbeat or a late worker never overwrites an outcome, and the worker does not run a job that is no longer pending.
- **Poll:** a pending job reports `stage` and `deadline_in_s`. The poll route fails a pending job that is past its deadline ("did not complete within N seconds") or that started but has had no heartbeat for 90 s ("stopped responding"). A job still queued (not started) is only failed at its deadline.
- **Browser:** no timer of its own. It polls until the server reports done or error, shows the reported stage, and stops only if the server still says pending 30 s after reporting its deadline as reached.
- **No automatic re-runs:** `ApiLambdaAsyncConfig` sets `MaximumRetryAttempts: 0`; retrying is the user's decision.

The synchronous API requests (answer validation, chat, config, recompute, the audit PDF) are limited by API Gateway's 30-second integration timeout.

### Two passes: AI proposal, then your review

1. **Pass 1, the analysis** (`POST /api/v1/analyses`). Three AI stages run in parallel and propose numbers:
   - requirement tiers and scores;
   - a link decision for each validated Yes answer with detail that can move a factor, and a value for each linked one;
   - a score for each provider a gravity answer names, inside the band of the tier answer validation gave it.

   The result holds only what Review & Adjust shows. It does not calculate drivers, readiness or the Findings Summary.
2. **Review & Adjust** (in the browser). You keep or change each number. The tiles follow your edits (`utils/reviewScores.ts`).
3. **Pass 2, the calculation** (`POST /api/v1/recompute`). It runs once, on **Accept and Continue**, and makes no AI calls. It calculates factor scores, requirement and driver difficulty, driver scores, readiness, gravity and the [Findings Summary](../explanation/findings-summary.md) (highest-gravity provider, lead robustness, gravity spread and migration complexity) from the numbers you accepted. Each factor value is sent marked `ai`, `user` or `not_linked`, and each gravity score `ai` or `user`.

Your changes are saved with a scenario or report as `review_edits`. An uploaded report goes straight to Results and is never recalculated.

---

## Infrastructure

The infrastructure is one AWS CloudFormation template, `app/infrastructure/cloudformation.yaml`.

The single template deploys the full stack in one of four allowlisted regions. `RegionConfiguration` maps each region to its geography, inference-profile prefix, and physical-name suffix; the Lambda calls the `BedrockModel` model through `<prefix>.<model>`. Regional inference is the default; a template Rule requires explicit acknowledgement before selecting the global profile. CSP/API/Cognito endpoints are derived from `AWS::Region`, and globally unique resource names outside `us-east-1` end in `euw1`, `aps2` or `apn1`; in `us-east-1` they have no suffix.

### Packaging and configuration storage

- **The Lambda package** is one zip built by `scripts/deploy.py`. It holds the API (`app/backend/app`), its prompts, the scoring engine (`src`) and the `data/` folder, with Python dependencies built for Linux. The Lambda reads only the knowledge files from it (`data/knowledge/`); the configuration comes from the config bucket.
- **The PDF renderer's layer** holds the native libraries and fonts WeasyPrint needs, built for Amazon Linux 2023 in AWS CodeBuild by `scripts/build_layer.py` and kept in the deployment artifact bucket (`layers/weasyprint-<hash>.zip`). `deploy.py` builds it when it is missing and attaches it to the Lambda by its S3 version, so a zip rebuilt with `build_layer.py --force` is attached on the next deploy. A zip with no S3 version id (uploaded while the bucket was not versioned) stops the deploy until it is rebuilt with `--force`. The artifact bucket is versioned, with old versions expiring after 30 days.
- **The web app** is built from `app/frontend` and uploaded to the private frontend bucket.
- **The results bucket** holds each analysis job's request and result (see [Where a job's data is kept](#where-a-jobs-data-is-kept)). It is not versioned.
- **The config bucket** receives every configuration file in `data/` at each deploy, under `base/`, replacing the previous deploy's. The API reads the seven scoring files from there and applies the changes saved on the Configure Model page, which it stores as the differences from those files in `config-overrides.json`; it reads `base/providers.json` on every request. A deploy never writes `config-overrides.json`. A saved change that no longer applies to the deployed files is left out and logged, and deleted when a model administrator next opens Configure Model. The bucket is versioned and KMS-encrypted.

The stack exposes region/geography/inference outputs for operational verification. It does not provision AWS WAF, CloudWatch alarms, or SNS notifications; those remain operator integrations.

---

## Data Flow

### Assessment Flow

```mermaid
graph TD
    A["User sets priorities and answers questions"] -->|"each answer: POST /api/v1/answer-validations"| B["Answers validated"]
    B --> P1["PASS 1: POST /api/v1/analyses<br/>async job in a deployment; synchronous locally"]
    P1 --> RS["analysis_stages.run_stages()<br/>threads, at most 8 calls at once (env ANALYSIS_PARALLEL)<br/>stage budget = analysis timeout − 60 s reserve"]
    RS --> S1["Requirements<br/>ai_requirement_analyzer<br/>1 link call per requirement, then 1 critique + score call"]
    RS --> S2["Factor tiering<br/>factor_tiering<br/>1 call per factor, up to 40 answer–factor pairs"]
    RS --> S3["Provider scoring<br/>provider_scoring<br/>1 call per up to 12 items per question category"]
    S1 --> J{"Every stage usable?"}
    S2 --> J
    S3 --> J
    J -->|"No: a call failed, or checks still fail after 3 content attempts (env AI_CONTENT_ATTEMPTS)"| F["AnalysisFailed(causes)<br/>503 AI_FAILED / job failure<br/>UI offers Retry analysis; no fallback numbers"]
    J -->|Yes| R1["Response, stage review:<br/>factor_assessments, requirement_assessments,<br/>review_gravity, question_impacts, ai_metadata"]
    R1 --> RA["Review & Adjust (browser)<br/>the user keeps or changes each number"]
    RA -->|Accept and Continue| P2["PASS 2: POST /api/v1/recompute<br/>synchronous, no AI"]
    P2 --> C1["calculator.calculate_factor_assessments()<br/>question impacts + reviewed factor values → factor scores"]
    C1 --> C2["calculator.calculate_driver_assessments()<br/>factor scores × weights → linear value function → difficulty penalty → driver scores"]
    C2 --> C3["calculator.calculate_overall_alignment()<br/>priority-weighted mean of driver scores → overall readiness"]
    C3 --> C4["provider_analyzer.analyze_provider_fit()<br/>gravity from reviewed scores → ranking → highest-gravity provider or tie<br/>→ lead robustness → gravity spread → migration complexity"]
    C4 --> R2["Response: overall_score, readiness, driver_assessments, factor_assessments,<br/>provider_gravity, requirement_assessments, question_impacts"]
```

Unvalidated answers are never sent to the AI for sizing: their factor values, gravity and requirement scores are ROC values.

The stages run as threads in the same Lambda, on its worker path, not as separate Lambdas. Reserved concurrency is 10, shared by the API and the worker.

### Audit PDF Flow

```mermaid
graph TD
    A["Results: Generate PDF Report<br/>sends the saved report (the object Download Full Report writes)"] --> B["POST /api/v1/reports/audit-pdf<br/>synchronous, no AI"]
    B --> C["AuditReportRequest<br/>scenario validated; analysis_results must be accepted"]
    C --> D["audit_report.build_view()<br/>every value the PDF prints, from the report and its configuration snapshot"]
    D --> E["audit_pdf.render_pdf() (WeasyPrint)<br/>lay out the report, re-lay the cover with the contents page numbers,<br/>write PDF/A-3b with report.json attached<br/>fingerprint = SHA-256 of report.json"]
    E --> G{"PDF over 4.5 MB?"}
    G -->|Yes| H["413: the PDF is too large to download"]
    G -->|No| I["application/pdf, Content-Disposition: attachment<br/>nothing stored; the browser saves the file"]
```

A PDF over 4.5 MB is refused with 413: the Lambda returns the body base64-encoded, inside the 6 MB synchronous response limit. See [The PDF Audit Report](./audit-report.md) for what the PDF holds.

### Gravity Model (core algorithm)

The methods are explained, with their sources, in [Calculation Methods](./calculation-methods.md#4-answers--provider-gravity). This is how the code applies them.

For each DPQ question, for each provider the answer names (`provider_answers` keys), the score comes from the first source that applies:

```mermaid
graph TD
    Q["A provider the answer names"] --> U{"User set a score in Review & Adjust?"}
    U -->|"Yes (0 up to the top of the Large band; 0 removes the link)"| SU["score_source user"]
    U -->|No| V{"Answer validated?"}
    V -->|No| SR["ROC of the question's authored tier examples on the gravity bands<br/>score_source roc_unvalidated"]
    V -->|Yes| AI{"Analysis AI gave a score?"}
    AI -->|Yes| SA["AI score, clamped to its tier band<br/>score_source ai_provider_score"]
    AI -->|No| FAIL["The analysis fails (no_ai_score)"]
```

Then, for each driver in the question's `affected_drivers`:

```
weight = driver_priority / sum(all_priorities)
points = score × weight × gravity.scale          ← gravity.scale (model_config.json)
```

A question marked inverted (the concentration-risk question) gives its points to every other candidate provider.

### Lead robustness and gravity spread

Explained in [Calculation Methods](./calculation-methods.md#5-how-firm-is-the-lead) and [Findings Summary](../explanation/findings-summary.md).

```
Highest-gravity provider = the provider with the largest total; if two or more share the top, none is named
  and the tied providers are listed.

Rank acceptability (SMAA-2), 5,000 draws seeded from the workload's name (src/engine/lead_robustness.py):
  each AI gravity score ("ai_provider_score") is drawn uniformly from its validated tier band;
  user and ROC scores stay fixed; totals recomputed with the same weights.
  leader_share = share of draws in which the leader has the most gravity
  firm         = leader_share ≥ gravity.firm_lead_threshold    ← gravity.firm_lead_threshold (model_config.json)

Leave one out: remove each answer that created gravity in turn, recompute the totals, and list the
  answers whose removal changes the leader.

Tie reading (tied providers only): move_together | within_margin | lean | no_cause

Gravity spread: each provider's share of the total gravity, against an equal share.
```

Because the draws are seeded from the workload's name, the same workload always gives the same result, and a saved report keeps it. See [Findings Summary](../explanation/findings-summary.md).

---

## Security Architecture

This section describes a deployed stack. A local run has none of the edge, identity or guardrail controls; see [Running locally vs a deployed stack](#running-locally-vs-a-deployed-stack).

### Network Access Controls

| Control | Implementation | Purpose |
|---------|---------------|---------|
| Cognito ESSENTIALS + JWT Authorizer | Enabled by default in the deployment region; invite-only user pool and API JWT validation, without Plus-only advanced threat protection | Rejects unauthenticated API calls; public exception requires explicit deploy acknowledgement |
| Backend caller check | `security.require_caller` on every `/api/v1` router except health | Refuses a request without an authorizer `sub` claim (401) when `AUTH_ENABLED` is on, behind the JWT authorizer |
| Backend group authorisation | `model-admins` from the JWT `cognito:groups` claim | Required for model configuration writes; authentication alone does not grant admin access |
| Inference profile selection | Geography-mapped profile by default; explicit acknowledged global profile | Keeps normal inference geography-scoped and makes broader routing deliberate |
| Rate Limiting | API Gateway: 50 req/s rate, 100 burst | Reduces DoS/cost exposure; not a spending cap |
| CORS | FastAPI and API Gateway CORS allow the CloudFront origin only | Limits which browser origins can call the API. API calls still need a valid JWT when auth is on |
| TLS (viewer) | CloudFront `MinimumProtocolVersion: TLSv1.2_2021`, on the default `*.cloudfront.net` certificate | With the default certificate CloudFront applies the `TLSv1` security policy whatever this value says; enforcing TLS 1.2 needs a custom domain with an ACM certificate (accepted risk on the dev stack) |
| TLS-Only Buckets | `DenyInsecureTransport` bucket policies on the four stack S3 buckets: frontend, config, results and logs (the external deployment artifact bucket has none) | Prevents unencrypted transport |
| Security Headers | CloudFront Response Headers Policy (HSTS, nosniff, frame DENY, referrer policy, region-derived CSP endpoints) | CSP endpoints are derived from the deployment region |
| Lambda limits | ReservedConcurrentExecutions: 10; timeout `AnalysisTimeoutSeconds` (default 600 s); 1024 MB | Limits blast radius of runaway invocations |

The audit PDF route renders user and AI text. The template escapes all of it, the renderer loads no resource except `data:` URIs (a URL in an answer is never fetched), and request data never reaches the renderer's stylesheet or metadata options.

AWS WAF, CloudWatch alarms, and SNS notifications are not created by this stack. Operators must add organisation-managed edge protection, monitoring, and notification routing when required.

### Least Privilege (IAM)

The Lambda execution role is scoped to what the function needs:

| Permission | Scope | Purpose |
|-----------|-------|---------|
| `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream` | The Claude Sonnet, Claude Opus and GPT families (`anthropic.claude-sonnet-*`, `anthropic.claude-opus-*`, `openai.gpt-*`): their foundation models in any region (inference profiles route across regions) and their geography or global inference profiles in the stack's account and region | Any model in these families can be selected with `BedrockModel`, including new versions, without changing the role; models outside them cannot be called |
| `bedrock:ApplyGuardrail` | Specific regional guardrail ARN | Can only use the configured guardrail |
| `s3:ListBucket` | Config bucket | A read of a missing object answers `NoSuchKey` instead of access denied; the configuration loader relies on that before the first save, when there is no `config-overrides.json` |
| `s3:GetObject` | Config bucket, `base/*.json` and `config-overrides.json` only | Reads the deployed configuration files and the saved changes |
| `s3:PutObject` | Config bucket, `config-overrides.json` only | Configure Model saves, the removal of saved changes that no longer apply, and a reset (an empty list of changes). The deploy, not the API, writes `base/` |
| `s3:ListBucket`; `s3:GetObject`, `s3:PutObject`, `s3:DeleteObject` | Results bucket; the object actions on `requests/*` and `results/*` only | Stores, reads and deletes job requests and results. The role has no access to the frontend or logs bucket |
| DynamoDB item operations | Analysis jobs table only | Reads/writes async job status |
| `lambda:InvokeFunction` | This stack's named API function | Starts the asynchronous worker invocation |
| CloudWatch Logs writes | Stack Lambda/log-group ARN patterns, plus the AWS managed `AWSLambdaBasicExecutionRole` policy (which grants log writes more broadly) | Writes application logs |
| `kms:Decrypt`, `kms:GenerateDataKey` | The stack KMS key ARN, only when S3 or DynamoDB uses it on the function's behalf (`kms:ViaService`) | Cannot use other keys, or call KMS with this key directly; the code never calls KMS itself |

The role contains wildcard-shaped resource ARNs where AWS resource models require them (for example foundation model/inference profile and log-stream suffixes). Review these scopes and the configured Bedrock model before production.

### Encryption

| Data | Encryption | Key |
|------|-----------|-----|
| Application S3 objects (frontend, config, results) | SSE-KMS; the results bucket also uses an S3 Bucket Key | Regional stack CMK with rotation |
| Async jobs table (DynamoDB) | SSE-KMS; point-in-time recovery enabled | Same regional CMK |
| CloudWatch Logs | KMS | Same regional CMK |
| Service access logs | Service-supported S3 encryption; review destination behaviour | Regional logs bucket |
| Data in transit | TLS 1.2+ | CloudFront + API Gateway managed certificates |

### AI Governance

| Control | Implementation | Purpose |
|---------|---------------|---------|
| Bedrock Guardrail | Attached to every Converse call (answer validation, analysis stages, chat) in a deployed stack, version `DRAFT`. Only user-derived content is sent as `guardContent`, so the app's own instructions are not scanned. Not configured locally | Content safety layer |
| Output-token ceiling | Structured AI calls (answer validation, analysis stages) are sent with `max_tokens` = 32000 (`constants.output_token_limit`; `BEDROCK_MAX_OUTPUT_TOKENS` can only raise it); chat uses 1024. Calls are sized far below the ceiling (provider-scoring batches of at most 12 links, factor batches of at most 40 answer–factor pairs); a response cut off at the limit raises `OutputTruncated` (batch split in two, or the attempt retried), never read as a short answer. The model must support at least 32000 output tokens (`src/engine/constants.py`) | A cut-off response is never used as an answer |
| Prompt Attack filter (input HIGH) | Bedrock Guardrail prompt-attack filter on user content | Content safety |
| Misconduct filter (input HIGH, output HIGH) | Bedrock Guardrail misconduct filter | Content safety |
| Hate filter (input LOW, output MEDIUM) | Bedrock Guardrail hate filter | Content safety |
| Insults/Sexual/Violence (input and output MEDIUM) | Bedrock Guardrail filters | Content safety |
| Chat system prompt boundaries | Externalised prompt with role definition, hard boundaries, redirection protocol, few-shot examples | Prevents off-topic usage |
| Chat scope restriction | Model can ONLY discuss analysis results; refuses general knowledge, code generation, creative content | Topic containment |
| Input validation | Notes field capped at 5000 chars; LLM response validated (type checks, list bounds, string length) | Prevents oversized inputs and malformed outputs |
| Evidence and transparency | The AI must quote the user's answer for every decision that rests on it (code-checked, `evidence_check.py`) and give a rationale; the UI labels each number's source (AI-DERIVED or USER) | Users can verify AI reasoning and see what is AI-generated |
| Deterministic scoring | Factors, weights, and the scoring formula are fixed; AI determines requirement applicability and score within the requirement's tier band, the magnitude of a Yes factor contribution within the factor's `tierBands` (the sign stays authored), and the per-provider gravity score within the provider's Pass 1 tier band | AI influence is bounded and auditable |

Guardrail filter strengths are set in `app/infrastructure/cloudformation.yaml` (`AWS::Bedrock::Guardrail`); check there before relying on this table.

### Access Logging

| Source | Destination | Retention |
|--------|-------------|-----------|
| S3 frontend access | Logs bucket (`s3-access/` prefix) | 90 days |
| S3 config access | Logs bucket (`config-access/` prefix) | 90 days |
| S3 results access | Logs bucket (`results-access/` prefix) | 90 days |
| CloudFront access | Logs bucket (`cloudfront/` prefix) | 90 days |
| Lambda execution | CloudWatch Log Group (KMS encrypted) | 90 days |
| API Gateway | CloudWatch Log Group (KMS encrypted) | 90 days |
| Logs bucket self-logging | Logs bucket (`logs-bucket-access/` prefix) | 90 days |

The logs bucket lifecycle and CloudWatch retention are configured for 90 days, but S3 versioning and asynchronous lifecycle processing can extend physical retention. Assessment prompts are sent to Bedrock. Async job status is stored in DynamoDB, and each job's request and result in the results bucket: the request is deleted once read, a result is served for one hour after its job completes and then deleted, and the bucket expires anything left after one day (see [Where a job's data is kept](#where-a-jobs-data-is-kept)). DynamoDB deletes expired job records lazily. The audit PDF is rendered in the request and not stored. Mutable model configuration is versioned in S3. Operators must classify data and approve retention before use.

---

## Deployment and regional migration

Deploying, updating, moving to another region and cleaning up are in the [Deployment and Operations Guide](../guides/deployment.md), which also covers [running the app locally](../guides/deployment.md#run-locally).
