# Deployment and Operations Guide

This guide covers the two ways to run the Multicloud Placement Advisor:

- **Deploy to an AWS account** you control: the full app, with login, for real use. Most of this guide covers this, including regional migration and removal.
- **[Run locally](#run-locally)**: the same web interface on your machine, to try it or develop it. Nothing is created in AWS.

Both use one Python script each, `scripts/deploy.py` and `scripts/run_local.py`, which run on Windows, macOS and Linux with the same arguments. The commands below use `python3`; on Windows use `py`.

This repository is self-deployed software, not a managed service; your organisation owns identity, data classification, inference-geography decisions, cost, monitoring, incident response, and lifecycle decisions.

---

## Words used in this guide

- **Stack** — the set of AWS resources one deployment creates, managed together by AWS CloudFormation. Its name is `<prefix>-dev`, for example `mcp-agent-dev`.
- **Region** — the AWS region the stack runs in. Four are supported (see [Supported regions](#supported-regions)).
- **Inference profile** — the Amazon Bedrock route used to reach the AI model. A **regional** (geography) profile keeps AI processing within one geography, such as the EU; the **global** profile can route anywhere.
- **Cognito** — the AWS sign-in service. Each deployment has its own user pool, and the **`model-admins`** group in it controls who can save configuration changes.
- **Artifact bucket** — an S3 bucket the deploy script uses to upload the packaged application. It sits outside the stack, every deployment reuses it, and the cleanup script deletes it.
- **Preflight** — the read-only checks the deploy script runs before it changes anything.
- **JWT** — the signed sign-in token the browser sends with each API call; API Gateway checks it before the request reaches the app.
- **OAC (Origin Access Control)** — lets CloudFront, and nothing else, read the web app's files from its private S3 bucket.
- **SSE-S3 / SSE-KMS** — S3 server-side encryption with an S3-managed key, or with the stack's own KMS key.
- **TTL** — time to live: an analysis job expires one hour after you submit it, or one hour after it completes when it succeeds. The app stops serving an expired job at once; DynamoDB deletes its record automatically some time later.

---

## In short

1. **Deploy:** from the repository root, run `python3 scripts/deploy.py dev <prefix> <region> --user-email <your email>`. See [Deploy](#deploy).
2. **Open the app:** the script ends by printing the **Application** web address. Sign in with the invitation email Cognito sends you. See [Open the app](#open-the-app).
3. **Remove it:** run `python3 scripts/cleanup.py dev <prefix> <region>` and confirm. See [Cleanup](#cleanup).

To try the app on your own computer without deploying, see [Run locally](#run-locally).

---

## Before You Start

| Tool | Requirement | Purpose |
|---|---:|---|
| AWS CLI | v2 | Identity/profile preflight and deployment operations |
| Node.js | 20+ (enforced) | Frontend tests, typecheck, and build |
| npm | Installed; no repository minimum | Deterministic frontend install, tests, build, and dependency audit |
| Python | 3.13+ | Runs the deploy and cleanup scripts on any OS, the backend tests and a local run; 3.13 is the deployed Lambda runtime |
| pip | Installed; no repository minimum | Lambda dependency packaging |
| `uvicorn` | 0.38.0 pinned in `app/backend/requirements-dev.txt` | Local API server for [Run locally](#run-locally) only |
| Pango | Current from Homebrew or your package manager | The audit PDF renderer's system library, for [Run locally](#run-locally) only (a deployment gets it from the Lambda layer). On macOS the run-local script installs it with Homebrew |
| `pytest` | 9.1.1 pinned in `app/backend/requirements-dev.txt` | The Python tests, before you deploy a change |
| `pip-audit` | Separately installed; not pinned | Audit of the locked Python dependencies, before you deploy a change |

Enable or obtain access to the selected Bedrock inference profile in the destination account and region. Use a dedicated least-privilege deployment role/profile rather than long-lived administrator credentials. Scope CloudFormation, S3, Lambda, API Gateway, CloudFront, KMS, IAM, Logs/CloudWatch, DynamoDB, Bedrock, Cognito, CodeBuild and STS permissions to the intended account, region, stack, and naming prefix where possible.

Before changing AWS, independently determine the 12-digit target account ID. Do not copy it from an untrusted script or deployment output.

### Supported regions

The repository-tested region allowlist is shown below:

| AWS deployment region | Geography | Inference-profile prefix | Naming suffix |
|---|---|---|---|
| `us-east-1` | US | `us` | none (US resource names have no suffix) |
| `eu-west-1` | EU | `eu` | `euw1` |
| `ap-southeast-2` | AU (Australia) | `au` | `aps2` |
| `ap-northeast-1` | JP (Japan) | `jp` | `apn1` |

The deploy calls the model through `<prefix>.<model>`, for example `eu.anthropic.claude-sonnet-4-6` for the default model in `eu-west-1`, or `eu.anthropic.claude-opus-4-8` with `--model anthropic.claude-opus-4-8` (see [Choose the AI model](#choose-the-ai-model)). The regional geography profile is the default. `--allow-global-inference` explicitly selects the model's global profile, for example `global.anthropic.claude-sonnet-4-6`; global inference can route outside the deployment region's geography. AWS model and inference-profile availability can change, so treat this table as the repository-tested allowlist rather than a guarantee. Revalidate availability and account access before each deployment.

### Check your setup

If you have changed anything in the repository, run the tests and the dependency audits before you deploy: see [Running the Tests: Before you release](../testing/running-the-tests.md#before-you-release).

---

## Deploy

The deploy and cleanup logic is in two Python scripts, `scripts/deploy.py` and `scripts/cleanup.py`. They run on Windows, macOS and Linux with the same arguments and behaviour. Run them from the repository root. On Windows, see [Deploying from Windows](#deploying-from-windows).

### What the script checks first

The lifecycle scripts use `AWS_PROFILE`, then `AWS_DEFAULT_PROFILE`, when present; otherwise they use the normal default AWS credential chain. An explicit `--profile PROFILE` overrides that selection for every AWS CLI call.

Before mutation, `deploy.py`:

1. validates environment, region, and all arguments locally;
2. resolves the caller with read-only `sts get-caller-identity`;
3. prints account, ARN, region, inference geography/mode/profile, authentication mode, and requested user;
4. completes any required public-access confirmation; and
5. calls read-only `bedrock get-inference-profile` for the selected profile in the deployment region.

Review the displayed identity and selected inference profile. A successful preflight confirms current visibility/access, but does not guarantee future AWS availability.

### Secure default (US)

```bash
python3 scripts/deploy.py dev mcp-agent us-east-1 \
  --user-email owner@example.com
```

### Europe, Australia, and Japan

```bash
# Europe — EU geography profile
python3 scripts/deploy.py dev mcp-agent eu-west-1 \
  --user-email owner@example.com

# Australia — AU geography profile
python3 scripts/deploy.py dev mcp-agent ap-southeast-2 \
  --user-email owner@example.com

# Japan — JP geography profile
python3 scripts/deploy.py dev mcp-agent ap-northeast-1 \
  --user-email owner@example.com
```

The deployment packages the Python 3.13 Lambda (installing the locked packages in `app/backend/requirements.txt`), creates or reuses the regional artifact bucket, makes sure the PDF renderer's library layer is in it (see below), packages and deploys CloudFormation, uploads the configuration files in `data/` to the config bucket, reads exact outputs, applies the requested Cognito user action, builds the SPA (the single-page web app) with regional API/Cognito values, uploads it, and invalidates the CloudFront cache.

### Deploying from Windows

Install the prerequisites natively on Windows; no WSL or Bash is needed:

- AWS CLI v2 (the Windows installer), configured with your profile.
- Node.js 22.12 or newer (the LTS installer, which includes npm).
- Python 3.13 or newer from python.org, with "Add python.exe to PATH" selected.

Then run the Python script from PowerShell or Windows Terminal, with the same arguments as on macOS and Linux:

```powershell
cd <repository root>
py scripts\deploy.py dev mcp-agent us-east-1 --user-email owner@example.com
```

Cleanup works the same way:

```powershell
py scripts\cleanup.py dev mcp-agent us-east-1
```

The typed confirmations work in PowerShell and Windows Terminal. They refuse to run when input is not a terminal, as on macOS and Linux. The Lambda is always packaged with Linux wheels for the Python 3.13 runtime, whichever OS builds it: `manylinux2014_x86_64` wheels first, and `manylinux_2_28_x86_64` for a package that publishes no `manylinux2014` wheel. [Managing Dependencies](./managing-dependencies.md) explains the lock file.

### Choose the AI model

```bash
python3 scripts/deploy.py dev mcp-agent eu-west-1 \
  --model anthropic.claude-opus-4-8 \
  --user-email owner@example.com
```

`--model` sets the Bedrock model every AI step uses. It takes a Claude Sonnet, Claude Opus or GPT model id, written without an inference-profile prefix (the Bedrock ID in the README's [Models tested](../../README.md#models-tested) table without its `us.`). Any other value stops the deploy before it calls AWS. A model that is not in the Models tested table deploys, and the summary shows it as `UNTESTED`: run the [AI evals](../testing/running-the-tests.md#running-the-live-ai-evals) on it before you rely on its results. The deploy calls the model through the region's geography profile (`eu.anthropic.claude-opus-4-8` in this example), or through its global profile with `--allow-global-inference`, and checks that the profile exists in the region before it changes anything. A model is not available in every geography: when the check fails, choose another model or region.

The model is a stack parameter, `BedrockModel`. A deploy without `--model` uses the default, `anthropic.claude-sonnet-4-6`, so pass `--model` on every deploy of a stack that uses another model. The Lambda's IAM role allows the three model families, so changing the model, or moving to a new version in a family, changes only the `BEDROCK_MODEL_ID` the Lambda reads.

### Explicit global inference

```bash
python3 scripts/deploy.py dev mcp-agent eu-west-1 \
  --allow-global-inference \
  --user-email owner@example.com
```

It selects the global profile instead of the mapped geography profile and can route inference outside the deployment geography. The CloudFormation acknowledgement rule prevents `InferenceMode=global` without explicit acknowledgement.

### Debug logging of the raw AI output

`--log-raw-model-output` turns on a debug log of what the AI returned when its output fails a check. It is **off by default**: a deploy without the flag always deploys with it off.

#### What it records

Every AI output is checked before the app uses it: quotes must be the answer's own words, tiers must match the chosen criterion, and required fields must be present. When an output still fails after its retries, the app logs which check failed. With this flag on, it also logs the output of every attempt that fails a check, so you can see exactly what the AI sent:

- `ai_raw_output` lines for the analysis tasks (factor sizing, gravity scoring and requirement linking), one per failed attempt, each capped at 20,000 characters;
- `answer_validation_pass1_malformed_raw` and `answer_validation_pass1_verify_failed_raw` lines for the answer check, capped at 2,000 characters.

The lines go to the API Lambda's CloudWatch log group, `/aws/lambda/<prefix>-api-dev`, which keeps log events for 90 days.

#### When to use it

Turn it on only to find out why an analysis or an answer check keeps failing, for example when **The analysis failed** shows "The AI response failed its evidence checks" for the same item each time you click **Retry analysis**.

Leave it off at all other times. The logged output quotes the answers in the assessment, so anyone who can read the stack's CloudWatch logs can read those answers. Use it on a stack you control, with test answers where you can.

#### Turn it on

```bash
python3 scripts/deploy.py dev mcp-agent us-east-1 --log-raw-model-output
```

The summary the script prints before deploying shows `Raw AI logging:  ON (debug: quotes users' answers)`.

#### Read the log

Run the failing analysis or check again, then search the log group for `ai_raw_output` (or `answer_validation_pass1`) in the CloudWatch console, or with the AWS CLI:

```bash
aws logs filter-log-events --log-group-name /aws/lambda/mcp-agent-api-dev \
  --filter-pattern '"ai_raw_output"' --start-time <epoch milliseconds> --region us-east-1
```

Each line names the task and attempt (`stage=factor_tiering:F003#1:retry1 attempt=2`), the checks it failed (`failures=[...]`) and the output (`raw={...}`).

#### Turn it off

Deploy again without the flag:

```bash
python3 scripts/deploy.py dev mcp-agent us-east-1
```

The summary shows `Raw AI logging:  off`. Lines already logged stay in the log group until its 90-day retention removes them.

### Explicit unauthenticated public access

```bash
python3 scripts/deploy.py dev mcp-agent us-east-1 \
  --allow-unauthenticated-public-access
```

The script warns that any internet caller can invoke paid API/Lambda/Bedrock capacity and requires the exact phrase it displays. CI must add `--ci-acknowledge-unauthenticated-public-access`. Public mode cannot be combined with `--user-email`. API throttling and Lambda reserved concurrency reduce but do not remove cost or abuse exposure.

`--enable-auth` is an explicit restatement of the default.

In this mode nobody can save changes on the **Configure Model** page: a save is refused with "Remote config writes are disabled". Change the configuration in your repository's `data/` files and deploy instead.

---

## Open the app

When the deployment finishes, the script prints a summary. The **Application** line is the app's web address. You can also find it later as the **CloudFrontURL** output of the stack, on the **Outputs** tab in the CloudFormation console.

With sign-in on, open the address and sign in with the email address and temporary password from your invitation. To add more people, see [Managing Users and Roles](./managing-users.md).

---

## Update an existing deployment

To deploy a newer version of your repository, run the same deploy command again from the repository root, with the same environment, prefix and region. The script updates the stack in place: CloudFormation changes only the resources that differ, and the web app is rebuilt and uploaded again.

- **Kept:** Cognito users and the `model-admins` group, the changes saved on the **Configure Model** page (`config-overrides.json`), and the stack's buckets and their other contents.
- **Replaced:** the app code and the knowledge files packaged with it, the web app, and the deployed configuration files (`base/*.json` in the config bucket).

Deploy when no one is using the app. While the stack updates, an analysis that is running or a page that is loading can fail, and the user then runs it again.

### What is packaged and where configuration is stored

| What | Where it goes |
|---|---|
| The API (`app/backend/app`), its prompts (`app/backend/prompts`), the scoring engine (`src`) and the knowledge files (`data/knowledge`), with the Python dependencies built for Linux | One zip in the artifact bucket, deployed as the Lambda function |
| The web app, built from `app/frontend` | The private frontend bucket, served through CloudFront |
| The configuration files, `data/*.json`: the seven scoring files and the provider list (`providers.json`) | The config bucket, under `base/` (`base/drivers.json` and so on), replaced on every deployment |
| The PDF renderer's native libraries and fonts (Pango, HarfBuzz, fontconfig, GLib, Liberation fonts), built for Amazon Linux 2023 | A layer zip in the artifact bucket (`layers/weasyprint-<hash>.zip`), attached to the Lambda |

The first deployment into an artifact bucket builds the layer in AWS CodeBuild, which adds about five minutes. It creates a CodeBuild project, `<prefix>-weasyprint-layer-dev`, and its IAM role, `<prefix>-layer-build-dev`, which can write only its own build logs and objects under the bucket's `layers/` prefix. Later deployments reuse it until `app/layers/weasyprint/buildspec.yml` changes, which builds a new one. Cleanup deletes the project, the role and the build's log group. A new role or policy takes a few seconds to reach CodeBuild, so a failed project step or layer build is tried again after growing waits; only an invalid buildspec stops at once (see [Troubleshooting](#troubleshooting)). To rebuild the layer with current Amazon Linux packages, for example after a security fix, run `python3 scripts/build_layer.py dev <prefix> <region> --profile <profile> --force`, then deploy again. The rebuilt zip keeps its name but gets a new S3 version, and the deployment attaches it as a new layer version. A deployment stops with an error when the layer zip has no S3 version id (it was uploaded while the bucket was not versioned); rebuild it with `--force`, then deploy again.

The app reads its configuration from the deployed files under `base/` and applies the changes saved on the Configure Model page, which it keeps in `config-overrides.json` in the same bucket. A deployment never writes `config-overrides.json`, so a saved change survives every redeploy, and every value no one has changed follows your `data/` files. [How the app gets its configuration](../reference/configuration-files.md#how-the-app-gets-its-configuration) explains both.

---

## Authentication and administrator authorisation

Authentication proves identity; it does not grant model-administration rights. The backend enforces the JWT `cognito:groups` claim for `model-admins` on configuration-changing endpoints.

Pass `--user-email` to request login-user handling. If the user is missing, the script creates it and Cognito handles invitation delivery. If the existing status is `FORCE_CHANGE_PASSWORD`, the script requests `RESEND`; `CONFIRMED` and every other existing status are left unchanged and no invitation is requested. This creates or updates a login only—`model-admins` membership is a separate administrator action. A user created in one region does not exist in another region's user pool.

```bash
STACK_NAME=mcp-agent-dev
REGION=eu-west-1
EMAIL=owner@example.com
USER_POOL_ID=$(aws cloudformation describe-stacks \
  --stack-name "$STACK_NAME" --region "$REGION" \
  --query 'Stacks[0].Outputs[?OutputKey==`CognitoUserPoolId`].OutputValue' \
  --output text)

aws cognito-idp admin-add-user-to-group \
  --user-pool-id "$USER_POOL_ID" --username "$EMAIL" \
  --group-name model-admins --region "$REGION"

aws cognito-idp admin-remove-user-from-group \
  --user-pool-id "$USER_POOL_ID" --username "$EMAIL" \
  --group-name model-admins --region "$REGION"
```

To add more users, give or remove administrator rights, and remove access, see [Managing Users and Roles](./managing-users.md).

Configure federation, MFA, offboarding, access reviews, and break-glass procedures according to organisational policy.

On a brand-new authenticated deployment, `--user-email` creates the Cognito user and requests an invitation email containing a temporary password. On subsequent deployments, the script preserves confirmed users, requests `RESEND` only when an existing user is in `FORCE_CHANGE_PASSWORD`, and leaves users in other statuses unchanged. Cognito handles invitation delivery.

---

## Cleanup

Cleanup is destructive and region-specific:

```bash
python3 scripts/cleanup.py dev mcp-agent eu-west-1
```

On Windows, run `py scripts\cleanup.py dev mcp-agent eu-west-1` from the repository root.

Before any mutation, the script validates the region, resolves caller identity, describes the exact stack, and verifies both the returned stack name and stack ARN against the requested stack, caller account, and region. It reads the stack-managed bucket names only from stack outputs: the frontend, config, logs and results buckets are all required. It refuses missing, guessed, or duplicate names.

It also finds what the deploy script created outside the stack:

- **The deployment artifact bucket**, by its exact region-specific name. The script checks its owner and region, and deletes it only when it carries the tag `mpa:stack=<stack name>`, which the deploy script adds. A bucket without that tag, or with another stack's, is kept and reported.
- **The PDF renderer's layer build**: the CodeBuild project `<prefix>-weasyprint-layer-dev`, its IAM role `<prefix>-layer-build-dev` and the log group `/aws/codebuild/<prefix>-weasyprint-layer-dev`, each by its exact name and only when it exists.

The summary lists everything that will be deleted. One confirmation covers it, and includes stack, region, and account:

```text
DELETE mcp-agent-dev IN eu-west-1 FROM 123456789012
```

After you confirm, cleanup runs in this order. All S3 list and delete calls use `--expected-bucket-owner`.

1. **Empty the stack's buckets.** Every current object, object version and delete marker is removed from the four stack-managed buckets.
2. **Delete the stack,** and wait for CloudFormation to report that it is gone. This permanently removes the Cognito pool, its users, groups, client and Hosted UI domain; the DynamoDB jobs table; the CloudWatch log groups; the frontend, API, CloudFront and Lambda resources; the Bedrock guardrail; the IAM role; and the other stack resources. AWS schedules deletion of the KMS key.
3. **Delete the layer build:** the CodeBuild project, its IAM role and policy, and its log group.
4. **Empty and delete the deployment artifact bucket,** with every version.

If waiting for the stack deletion fails, cleanup reports the failure, tries to show the stack's status, and stops: the layer build and the artifact bucket are left in place.

Back up any configuration, logs, assessment records and identity records you need before you confirm.

The layer build's IAM role has no region suffix, so stacks with the same prefix in several regions of one account share it. Cleaning up one region deletes it; the next layer build in another region (`build_layer.py`, or a deployment into a bucket without the layer) creates it again. During migration, clean up the source only after destination verification and approved data/configuration transfer.

---

## Run locally

Running locally starts the same web interface and API on your machine. Use it to try the app or develop it. It needs Python 3.13 or newer, Node.js 22.12 or newer, Pango (the system library the audit PDF renderer uses), and AWS credentials that can call Amazon Bedrock in the chosen region. It creates nothing in AWS.

From the repository root, create and activate a virtual environment, then start the app. The script installs the Python and npm dependencies when they are missing; `--install` refreshes them, for example after pulling changes:

```bash
python3 -m venv .venv
source .venv/bin/activate
python scripts/run_local.py --install --profile <your-aws-profile>
```

On Windows, in PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python scripts\run_local.py --install --profile <your-aws-profile>
```

Before it starts anything, the script checks its dependencies: Python, Node.js and npm; the Python and npm packages, which it installs when they are missing; and Pango. On macOS it installs Pango with Homebrew (`brew install pango`) when it is missing and points the API at Homebrew's libraries. On Linux and Windows, installing Pango needs administrator rights, so the script stops and tells you the command to run.

The script starts the API on `http://127.0.0.1:8000`, waits until it is healthy, then starts the web interface on `http://127.0.0.1:5173`. Open the web interface in your browser. Both listen on this machine only. Ctrl+C stops both. The script installs Python packages only inside a virtual environment, so it never changes your system Python.

| Option | Default | Purpose |
|---|---|---|
| `--profile` | `$AWS_PROFILE`, then the default credential chain | AWS profile for the Bedrock calls |
| `--region` | `us-east-1` | Bedrock region, from the [region allowlist](#supported-regions); selects that region's geography inference profile |
| `--backend-port` / `--frontend-port` | `8000` / `5173` | Ports, if those are taken |
| `--install` | off | Reinstall the Python and npm dependencies first |

To run the two pieces yourself instead, for example under a debugger, use the settings `run_local.py` uses (see [Environment variables](../reference/architecture.md#environment-variables)):

```bash
# API, from app/backend
CORS_ORIGINS=http://127.0.0.1:5173,http://localhost:5173 AUTH_ENABLED=false AWS_REGION=us-east-1 \
  BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-6 AWS_PROFILE=<profile> \
  python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
# Web interface, from app/frontend
VITE_API_URL=http://127.0.0.1:8000 npm run dev -- --host 127.0.0.1 --port 5173
```

On Windows PowerShell, set each variable first with `$env:NAME = "value"`.

What is different from a deployment in an AWS account:

- **No login.** Cognito is off, so there are no users and no `model-admins` group.
- **Analysis runs inside the API process** instead of as an async job, because there is no DynamoDB job table. The web interface handles both.
- **The configuration is read from `data/` and cannot be saved** from the Configure Model page. With no config bucket, a save returns an error. To change the configuration locally, edit `data/*.json`: each analysis reads the files again, and the other screens show the change after a restart.
- **No guardrail.** The Bedrock guardrail is a stack resource, so local calls run without it.
- **Bedrock is still called** for analysis, answer validation and chat, with your credentials and at your cost.
- **The PDF uses the fonts on your machine**, so a local PDF can look slightly different from a deployed one.

| Problem | Check |
|---|---|
| `Node.js 22.12 or newer is required` | Install the current Node.js LTS and reopen the terminal |
| `Python dependencies ... need installing; use a virtual environment` | Create and activate `.venv` as shown above, then run the script again |
| A port is already in use | Stop the other process, or pass `--backend-port` / `--frontend-port` |
| `Pango is required ... and was not found` | Install Pango with the command the message gives (Linux: your package manager; Windows: the GTK 3 runtime), then run the script again. On macOS the script installs it with Homebrew; without Homebrew, install Homebrew or Pango first |
| `Pango is installed but the PDF renderer still cannot load it` | Check `brew --prefix`: the script looks in `/opt/homebrew/lib` and `/usr/local/lib`. For another location, set `DYLD_FALLBACK_LIBRARY_PATH` to its `lib` directory before running the script |
| Analysis fails with an access or credentials error | Check `--profile`, your Bedrock model access, and the region |

---

## Troubleshooting

| Problem | Check |
|---|---|
| Unexpected caller identity | Verify active/default credentials or pass `--profile`; review account and ARN before proceeding |
| Region rejected | Use exactly one repository-tested region from the allowlist |
| Inference profile preflight fails | Revalidate current AWS availability, model access, source-region support, and selected credentials |
| The layer build prints "… failed (…); retrying in N s (1/3)…" | Nothing to do yet: the failure is often short-lived (a new build role or policy takes a few seconds to reach CodeBuild and CloudWatch Logs), so the deploy waits 15, 30, then 60 seconds and tries again. When it still fails after three retries, the error quotes the failed phase and CodeBuild's message: fix what it names (for a permission, check the role `<prefix>-layer-build-dev` and its `LayerBuild` policy), then deploy again. An invalid buildspec (`YAML_FILE_ERROR`) is not retried |
| CloudFormation deploy failed | Open the stack's **Events** tab in the CloudFormation console for the resource that failed. A first deployment that rolled back (`ROLLBACK_COMPLETE`) must be removed with the cleanup script before you deploy again |
| Run locally: the API did not become healthy within 60 seconds | Read the API output above the message. A missing Python package (run with `--install`) or a port already in use is the usual cause |
| Data-geography concern | Use the mapped regional profile; do not pass `--allow-global-inference` unless external routing is approved |
| Cognito invitation missing after deployment or migration | Confirm the destination-region pool and user status. `--user-email` creates a missing user, requests `RESEND` only for `FORCE_CHANGE_PASSWORD`, and leaves `CONFIRMED` or other existing statuses unchanged; Cognito handles delivery. Login creation does not grant `model-admins`. |
| Saved configuration changes missing after migration | Copy only the approved `config-overrides.json` deliberately; jobs and users are not copied |
| Login works but configuration write is denied | Confirm destination `model-admins` membership and backend group enforcement |
| Stack cleanup waiter fails | Inspect regional stack events; do not assume deletion completed |
| Cleanup reports the deployment bucket `kept: not tagged mpa:stack=...` | The bucket was not tagged by this stack's deploy. Deploy once more to tag it, then run cleanup again, or delete the bucket yourself if you know it is this deployment's |
| An analysis keeps failing its evidence checks for the same item | Deploy with `--log-raw-model-output`, run it again, and read the `ai_raw_output` lines to see what the AI returned; deploy again without the flag afterwards. See [Debug logging of the raw AI output](#debug-logging-of-the-raw-ai-output) |
| Unexpected cost | Inspect Bedrock, API, Lambda, DynamoDB, logs, versions, and active callers; use external budget/anomaly alerts |

---

## Security and operations reference

The rest of this guide is reference detail for whoever runs the deployment: what it creates, how data and logs are kept, cost, the threat model, and moving to another region.

### Supported deployment shape

- **Environment:** `dev` only. The stack and API stage names end in `dev`.
- **Authentication:** Cognito JWT authentication is enabled by default. Unauthenticated public access requires explicit acknowledgement.
- **Infrastructure:** one regional CloudFormation stack plus a deployment artifact S3 bucket created or reused by the deploy script outside the stack (tagged with the stack name), and the PDF renderer's layer build in CodeBuild. Newly created artifact buckets receive an S3 public-access block and SSE-S3 (`AES256`) default encryption, but no TLS-only bucket policy. Every deployment turns on versioning in the artifact bucket and a lifecycle rule that deletes old object versions after 30 days.
- **Monitoring/edge controls:** the stack does not provision AWS WAF, CloudWatch alarms, custom CloudWatch metrics, or SNS topics/subscriptions. Add organisation-managed controls when required.

### Resource names

Outside `us-east-1`, suffixes apply only to collision-sensitive explicitly named resources: the four stack S3 buckets, external deployment artifact bucket, IAM role, CloudFront OAC and response-headers policy, and Cognito Hosted UI domain. Region-scoped Lambda, DynamoDB table, API and log groups, Cognito user pool/client, Bedrock guardrail, and KMS alias have no suffix. In `us-east-1` no resource name has a suffix. The US deployment artifact bucket is `${prefix}-deploy-dev-${account}`; non-US artifact buckets are `${prefix}-deploy-dev-${suffix}-${account}`.

### Stack resources and controls

| Resource | Purpose / control |
|---|---|
| Three versioned stack S3 buckets | Private frontend, mutable model configuration, and access logs; TLS-only bucket policies on these three buckets. ACLs are disabled (bucket owner enforced) on the frontend and config buckets; the logs bucket keeps ACLs, with the `LogDeliveryWrite` grant, because S3 server access logs and CloudFront standard logs are delivered through it |
| Results S3 bucket | Each analysis job's request and result; not versioned, objects expire after one day, SSE-KMS with the stack key and an S3 Bucket Key, Block Public Access, bucket-owner-enforced object ownership, access logs to the logs bucket, TLS-only bucket policy |
| External deployment artifact S3 bucket | Lambda packaging artifacts and the PDF renderer's layer zip; created/reused outside the stack and tagged `mpa:stack=<stack name>`; when newly created receives public-access block plus SSE-S3 but no TLS-only policy; deleted by cleanup |
| CloudFront + OAC | Public static SPA delivery, HTTPS on the default CloudFront certificate (which accepts TLS 1.0 and later; TLS 1.2 only needs a custom domain and ACM certificate), dynamic regional security headers, private S3 origin |
| API Gateway HTTP API | Regional Lambda proxy, CORS, 50 requests/second and 100 burst limits |
| Lambda | Python API, 600-second timeout, 1024 MB, reserved concurrency 10, with the PDF renderer's library layer |
| DynamoDB | Regional KMS-encrypted, on-demand async job status with TTL and PITR; requests and results are in the results bucket |
| Bedrock profile + guardrail | Mapped regional or explicit global inference plus content filtering |
| CloudWatch Logs | KMS encrypted, 90-day log-event retention |
| Cognito ESSENTIALS | Regional invite-only user pool, Hosted UI, JWT authorizer, `model-admins`; no Plus threat protection |

Outputs identify the deployment region, inference geography/mode/profile, authentication mode, application/API URLs, bucket names, Lambda, CloudFront distribution, and Cognito resources when authentication is enabled. The stack has no WAF, CloudWatch alarm, custom metric, or SNS resources/outputs.

### Data and logging behaviour

- Workload text and chat/validation prompts are sent through regional API Gateway/Lambda to Bedrock using the selected inference profile.
- Regional profiles are geography-scoped; explicit global inference can route outside that geography.
- Async job status is stored in the regional DynamoDB table; each job's request and result are stored in the regional results bucket. The request is deleted once the worker has read it. A result is served for one hour after its job completes; after that a poll for the job answers 404 and deletes the result object. The bucket's lifecycle rule expires anything left after one day. DynamoDB deletes expired job records asynchronously. Jobs are not migration records.
- The deployed configuration files and the saved changes (`config-overrides.json`) are versioned in the regional config bucket. Regional migration requires deliberate copy and review.
- Browser session state/tokens remain client-side for the active session.
- CloudWatch Lambda and API Gateway log groups retain log events for 90 days.
- The Lambda logs the AI's raw output, which quotes the assessment answers, only when the stack is deployed with `--log-raw-model-output` (`LogRawModelOutput=true`). The default is off.
- The versioned LogsBucket lifecycle expires current objects after 90 days, but no `NoncurrentVersionExpiration` is configured, so noncurrent log versions may persist until explicit removal or cleanup. The versioned frontend and configuration buckets have no lifecycle expiration. The results bucket is not versioned; its lifecycle expires every object after one day.
- The external deployment artifact bucket is versioned, and old object versions are deleted after 30 days. It is kept between deployments and deleted by cleanup, with every version.
- Application errors and model interactions still require review for sensitive fields.

Choose data classifications and retention periods before use. Do not submit secrets, regulated data, personal data, or confidential architecture details unless your AWS/Bedrock configuration, selected inference mode, and organisational approvals permit them.

### Cost and security operations

API throttling, Lambda reserved concurrency, DynamoDB on-demand billing, CloudWatch log-group 90-day event retention, LogsBucket current-object expiry after 90 days, CloudFront `PriceClass_100`, and Cognito `ESSENTIALS` are guardrails, not spending caps. Noncurrent LogsBucket versions, all frontend/config versions, and the artifact bucket can continue accruing storage charges until cleanup removes them. Pricing and availability vary by region and inference mode. Bedrock tokens, Cognito MAUs, logs, S3 versions, KMS calls, and public or compromised authenticated callers remain variable exposure.

The stack does not create budgets, WAF protection, CloudWatch alarms, custom CloudWatch metrics, or SNS notifications. Before operational use, configure AWS Budgets and Cost Anomaly Detection, route alerts through approved organisation-managed channels, decide whether edge WAF is required, and monitor Bedrock/API/Lambda/DynamoDB/S3 usage.

### Self-deployed threat model

Primary assets include workload descriptions, assessment results, model configuration, identity/session tokens, logs, AWS credentials, and paid Bedrock capacity. Trust boundaries include browser, CloudFront, Cognito, API Gateway, Lambda, S3/DynamoDB, Bedrock inference routing, deployment workstation/CI, and the AWS account control plane.

Repository controls do not protect against compromised credentials/accounts, malicious or over-privileged users, vulnerable dependencies, browser compromise, unsafe configuration copies, poor identity lifecycle, inappropriate inference geography, absent external WAF/monitoring, or accumulated spend. Operators must integrate organisational controls.

### Regional migration

Changing the positional region does **not** move an existing stack in place. CloudFormation stacks, Cognito users, DynamoDB jobs, KMS keys, and S3 buckets are regional resources; deploy a new destination stack and treat migration as a deliberate operation:

1. Revalidate target-region model/profile availability, pricing, quotas, and organisational approval.
2. Deploy the destination stack using the intended regional profile or explicit global opt-in. Only collision-sensitive explicitly named resources receive the non-US region suffix; other region-scoped names remain unchanged and can coexist because they are regional.
3. Request destination Cognito users with `--user-email` as needed, account for the status-specific invitation behaviour, and reapply only required `model-admins` memberships.
4. Deliberately copy and review the approved saved changes (`config-overrides.json`) into the destination config bucket; the destination's deployment uploads the configuration files itself. Do not blindly copy credentials, session data, or unapproved versions.
5. Do not migrate async analysis jobs or the results bucket's objects; they are ephemeral and expire by TTL and the bucket's one-day lifecycle rule.
6. Verify authentication, configuration version, analysis behaviour, logs, and cost controls in the destination.
7. Back up records that must be retained, then clean up the old regional stack explicitly.

Both regional stacks can temporarily share the logical stack name because CloudFormation stack names and the unsuffixed Lambda, DynamoDB, API/log-group, Cognito pool/client, guardrail, and KMS alias names are region-scoped. Suffixes distinguish only the collision-sensitive explicitly named resources listed above.
