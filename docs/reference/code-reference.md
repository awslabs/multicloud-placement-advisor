# Code Reference

This page lists every file that holds application code and says, for each one, what language it is in, what its code does, what uses it, and what you need to know before you extend or change it. It is for developers working on the Multicloud Placement Advisor.

For how to set up and test the code, see [Running the Tests](../testing/running-the-tests.md); to run it, see [Run locally](../guides/deployment.md#run-locally); to contribute a change, see [CONTRIBUTING.md](../../CONTRIBUTING.md). For the configuration files in `data/`, see [Configuration Files](./configuration-files.md). Test files, test fixtures and the knowledge files are not listed.

---

## Words used on this page

- **Application code** — the code that makes up the app, its deployment and its tools. Tests, test data, configuration files and knowledge files are not listed.
- **Web app** — the part that runs in your browser (`app/frontend/`).
- **API** — the backend the web app calls over HTTPS (`app/backend/`). It runs in AWS Lambda when deployed and on your machine when run locally.
- **Scoring engine** — the Python modules that do the calculations and run the AI stages (`src/`).
- **Route** — an API address the web app calls, such as `POST /api/v1/analyses`.
- **Service** — backend code a route hands its work to.
- **Snapshot** — the copy of the configuration the app loaded, which an analysis result also carries.

---

## In short

- The web app (TypeScript) calls the API (Python, FastAPI), which uses the scoring engine (Python) and Amazon Bedrock.
- All scoring maths is in the Python engine; the web app only shows the numbers it returns.
- Each file below has the same four parts: its language, what it does, what uses it, and what to know before you change it.
- Files are grouped by area, then by folder.

---

## How the code fits together

```mermaid
graph TD
    A["Web app: app/frontend (React, TypeScript)"] -->|"HTTPS, JSON"| B["API: app/backend/app (FastAPI on AWS Lambda)"]
    B --> C["Scoring engine: src/engine (Python)"]
    B -->|"Converse API"| D["Amazon Bedrock"]
    C -->|"Converse API, through converse_transport.py"| D
    B --> E["Configuration: base/*.json and config-overrides.json in the config bucket (data/*.json locally)"]
    B --> F["DynamoDB job table and results bucket (async analysis)"]
    G["Deployment: scripts/deploy.py, app/infrastructure/cloudformation.yaml"] -->|"packages and deploys"| B
    G -->|"builds and uploads"| A
```

- **Web app** (`app/frontend/`): a React single-page app in TypeScript, built with Vite and the Cloudscape design system. It holds no scoring maths or configuration of its own: it reads the configuration from the API and posts answers and Review & Adjust edits for the backend to score.
- **API** (`app/backend/app/`): a FastAPI app. Routes validate requests with Pydantic models and hand them to services, which load the configuration, call the engine and Amazon Bedrock, and build the responses.
- **Scoring engine** (`src/`): plain Python modules that do the calculations (factors, drivers, readiness, gravity, migration complexity) and the AI stages. It does not depend on FastAPI.
- **Deployment and tools** (`app/*.py`, `app/infrastructure/`, `scripts/`): the scripts that deploy, run locally, clean up and validate, and the CloudFormation template.

---

## Conventions that apply everywhere

- **One place for the maths.** Scores are calculated only by the Python engine. Where the web app shows a calculation, it reads the numbers the engine returned.
- **Configuration is read, not written into code.** Values the Configure Model page or a `data/` file sets are read from the configuration at run time. The backend and engine read the loaded configuration snapshot; the web app reads the result's `model_configuration` or the config API.
- **Mirrored helpers.** A few rules exist once in Python and once in TypeScript (for example the priority scale and provider names). Each such file names its twin under "Before you change it"; change both together.
- **AI calls** go through `src/engine/converse_transport.py` (the Bedrock Converse API). A stage that needs structured output gives the model a tool it must call and validates the result against that tool's schema before using it.
- **Response envelope.** API routes return `{data, meta}` and errors return `{error, meta}`; the web app's API client unwraps them.
- **Tests sit beside the area they cover:** `tests/backend/`, `tests/engine/`, `tests/e2e/`, `tests/data/` for Python, and `*.test.ts(x)` files next to the frontend code.

---

## Web app (`app/frontend/`)

The web app is a single-page application written in TypeScript with React 19, built with Vite and styled with the Cloudscape design system plus one shared stylesheet. `main.tsx` mounts `App.tsx`, which sets up routing to one page component per step of the journey (Workload Context, Assessment, Review and Adjust, Results, Configure Model). The app calls the backend only through `app/frontend/src/api/client.ts`, convert data at the boundary with `app/frontend/src/utils/adapters.ts`, and pass state between steps in `sessionStorage`. Shared display logic lives in small pure modules under `app/frontend/src/utils/`, and reusable UI pieces under `app/frontend/src/components/`.

### Build files (`app/frontend/`)

#### `app/frontend/index.html`

- **Language:** HTML.
- **What it does:** The HTML shell Vite serves and builds from. It sets the page title and holds the empty `#root` element, and loads `/src/main.tsx` as an ES module.
- **Used by:** Loaded by Vite (`npm run dev`, `npm run build`).
- **Before you change it:**
  - `main.tsx` mounts into `document.getElementById('root')`; keep the id in step.

#### `app/frontend/package.json`

- **Language:** JSON (npm manifest).
- **What it does:** Names the package and lists its scripts: `dev` (Vite dev server), `build` (`tsc` type check, then `vite build`), `preview` and `test` (Vitest). It pins exact versions of React, React Router, Cloudscape, axios, `react-markdown` and the OIDC libraries, and requires Node 24.15 or later.
- **Used by:** npm (`npm run dev`, `npm test`, `npm run build`); `scripts/deploy.py` runs the build.
- **Before you change it:**
  - Versions are pinned exactly (no `^`); keep `package-lock.json` in step by running `npm install`.
  - `build` fails on any type error because `tsc` runs first.

#### `app/frontend/vite.config.ts`

- **Language:** TypeScript (Vite and Vitest config).
- **What it does:** Enables the React plugin, sets the dev server port and writes the build to `dist/` without source maps. Its `test` block runs Vitest in `jsdom`, clears and restores mocks between tests, and starts the test workers with `--no-experimental-webstorage`, so jsdom's `localStorage` is used and not the one Node.js 25 and newer define.
- **Used by:** Loaded by Vite and Vitest.
- **Before you change it:**
  - It imports `defineConfig` from `vitest/config` so one file configures both build and tests.
  - The tests assume mocks are cleared and restored between tests; turning `clearMocks` or `restoreMocks` off can leak mocks from one test into the next.

#### `app/frontend/tsconfig.json`

- **Language:** JSON (TypeScript compiler config).
- **What it does:** Type-checks `app/frontend/src/` with `strict` mode, `noUnusedLocals`, `noUnusedParameters` and `noFallthroughCasesInSwitch`. It uses `jsx: react-jsx`, bundler module resolution and `noEmit` (Vite does the bundling).
- **Used by:** `tsc` in `npm run build`; editors.
- **Before you change it:**
  - An unused import or parameter fails the build.
  - It references `tsconfig.node.json` for the Vite config file.

#### `app/frontend/tsconfig.node.json`

- **Language:** JSON (TypeScript compiler config).
- **What it does:** A composite TypeScript project that covers only `vite.config.ts`. It uses bundler module resolution and allows synthetic default imports for the Vite config.
- **Used by:** Referenced by `tsconfig.json`.
- **Before you change it:**
  - Keep `composite: true`; project references need it.

### App root (`app/frontend/src/`)

#### `app/frontend/src/main.tsx`

- **Language:** TypeScript (React, TSX).
- **What it does:** The browser entry point. It imports the Cloudscape global styles and `index.css`, then renders `<App />` inside `<AuthGate>` and `React.StrictMode` into `#root`.
- **Used by:** Entry point (loaded by `index.html`).
- **Before you change it:**
  - `AuthGate` must wrap `App` so no page renders before sign-in when auth is on.
  - Cloudscape global styles load before `index.css`, so app styles can override them.

#### `app/frontend/src/App.tsx`

- **Language:** TypeScript (React, TSX; React Router, Cloudscape).
- **What it does:** Defines the route table (`/`, `/workload-context`, `/upload-review`, `/assessment`, `/review`, `/results`, `/config`, and `/config/report` which opens `Config` read-only). It renders the Cloudscape `TopNavigation` with a theme toggle, a "Configure Model" button and, when auth is on, a Logout button, and wraps routes in `AppLayout`. Providers are nested as `ThemeProvider`, `ExplanationsProvider`, then `BrowserRouter`.
- **Used by:** `app/frontend/src/main.tsx`.
- **Before you change it:**
  - The title link calls `confirmDiscardUnsaved()` (`app/frontend/src/utils/unsavedGuard.ts`) before going home, so unsaved Config edits are not lost; add the same check to any new in-app navigation control.
  - Logout clears all `sessionStorage` and `localStorage`, then redirects to the Cognito `/logout` URL built from `VITE_COGNITO_DOMAIN` and `VITE_COGNITO_CLIENT_ID`.
  - `AppLayout` is keyed by `location.pathname`, so every route change remounts the page.
  - A new page needs a `<Route>` here.

#### `app/frontend/src/ThemeContext.tsx`

- **Language:** TypeScript (React context; Cloudscape global styles).
- **What it does:** Provides `ThemeProvider` and `useTheme()`, holding `'light' | 'dark'`. The theme is read from and saved to `localStorage` key `app-theme` (dark when unset) and applied with Cloudscape `applyMode`.
- **Used by:** `app/frontend/src/App.tsx`, `app/frontend/src/components/InfoTip.tsx`, `app/frontend/src/components/JourneyBar.tsx`, `app/frontend/src/components/ChatDrawer.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/Config.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - Components read `theme` to pick inline colours, so a third theme needs changes in each of them.
  - Logout clears `localStorage`, which resets the theme.

#### `app/frontend/src/index.css`

- **Language:** CSS.
- **What it does:** The one app stylesheet. It defines the heat-map classes for tiles and chips (`heatmap-tile--*`, `heatmap-chip--*`, including `--selected` and `--inactive`), the unvalidated marker and amber accept button (`unvalidated-mark`, `accept-unvalidated`, `unvalidated-review`), chat Markdown styles, priority slider cards, detail panels, provider gravity cards and the Results screen layout. Many rules have a dark-mode twin scoped under `.awsui-dark-mode`, the class Cloudscape `applyMode` sets.
- **Used by:** Loaded by `app/frontend/src/main.tsx`.
- **Before you change it:**
  - Class names are built as strings in `app/frontend/src/utils/factorHeat.ts`, `app/frontend/src/utils/gravityHeat.ts`, `app/frontend/src/components/ProgressBar.tsx`, `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/FlowDiagram.tsx` and the pages; renaming a class here breaks them silently.
  - Add a dark-mode rule beside any new colour rule.
  - Some rules target Cloudscape internal class fragments (`[class*="awsui_..."]`), which can change when Cloudscape is upgraded.

### Authentication (`app/frontend/src/auth/`)

#### `app/frontend/src/auth/AuthGate.tsx`

- **Language:** TypeScript (React; `react-oidc-context`).
- **What it does:** Exports `authEnabled`, true only when the build has both `VITE_COGNITO_CLIENT_ID` and `VITE_COGNITO_ISSUER`. When it is true, `AuthGate` wraps the app in an OIDC `AuthProvider` (Authorization Code with PKCE, scopes `openid email profile`) and a `Gate` that shows a loading or error message and redirects to sign-in until the user is authenticated. When it is false, `AuthGate` renders its children unchanged.
- **Used by:** `app/frontend/src/main.tsx`, `app/frontend/src/App.tsx`.
- **Before you change it:**
  - The `VITE_COGNITO_*` values are fixed at build time, so changing auth needs a rebuild.
  - `onSigninCallback` strips `code` and `state` from the URL after the redirect.
  - `app/frontend/src/api/client.ts` reads the token `react-oidc-context` stores in `sessionStorage` under `oidc.user:<issuer>:<clientId>`; keep the issuer and client id the same in both files.

### API client (`app/frontend/src/api/`)

#### `app/frontend/src/api/client.ts`

- **Language:** TypeScript (axios).
- **What it does:** Creates the shared axios instance `api` with base URL `VITE_API_URL` (a localhost default otherwise). A request interceptor adds `Authorization: Bearer <token>` from the OIDC session when auth is built in, and a response interceptor unwraps the `{data, meta}` envelope when `meta.requestId` is present. It exports one function per backend call: config documents (`getConfigDocument`, `putConfigDocument`, `pruneConfigOverrides`, `resetConfigOverrides`, `getQuestions`, `getDrivers`, `getProviders`, `getExplanations`, `getQuestionSeverityTiers`), `submitAnalysis` (submit then poll a job, or accept a synchronous result), `postRecompute`, `validateAnswer` (Pass 1, then Pass 2 follow-ups when Pass 1 says insufficient), `chatAboutAnalysis` and `downloadAuditPdf`. `AiFailedError` and `failureFromError` turn any failure into an `AiFailure` with at least one cause for the UI.
- **Used by:** Every page in `app/frontend/src/pages/`, plus `app/frontend/src/components/ExplanationsProvider.tsx`, `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/ChatDrawer.tsx`, `app/frontend/src/components/TierGrid.tsx`.
- **Before you change it:**
  - All backend calls go through `api`; a new route should be added here so it gets the token and the envelope unwrap.
  - `submitAnalysis` and `postRecompute` send only the request fields and re-validate `workload_context` with `strictTargets`, because the backend request models reject unknown fields. Keep them in step with `app/backend/app/models/requests.py`.
  - `submitAnalysis` has no client timeout by default: the server owns the deadline. It stops only when the server reports `deadline_in_s` of 0 for longer than `SERVER_DEADLINE_GRACE_MS`, or the caller aborts.
  - `getQuestions` calls `rememberQuestionIndex` (`app/frontend/src/utils/questionSections.ts`), which id-only lookups elsewhere depend on.
  - Covered by `app/frontend/src/api/client.test.ts`.

### Types (`app/frontend/src/types/`)

#### `app/frontend/src/types/contracts.ts`

- **Language:** TypeScript (types only).
- **What it does:** Declares the wire shapes the browser sends to the API and writes to saved files. They include: `WorkloadInfo` (camelCase, in session) and `WorkloadContextWire` (snake_case, on the wire), `QuestionResponseWire`, `StoredAnswer`, `DriverPriorities`, the analysis and recompute requests, answer-check request and response, `AiFailure`, `AnalysisPollResponse`, `ModelConfigSnapshot`, and the saved files `ScenarioFileWire` and `ReportFileWire` with their `ReviewEditsWire` (factor, requirement and gravity edits that keep the AI original beside the user's value).
- **Used by:** `app/frontend/src/api/client.ts`, `app/frontend/src/utils/adapters.ts` and most utils, components and pages.
- **Before you change it:**
  - The request shapes mirror the strict backend models in `app/backend/app/models/requests.py` (for example `WorkloadInfoRequest`, `QuestionResponseRequest`, `RecomputeRequest`, `AuditReportRequest`), which reject unknown fields; a field added on one side must be added on the other.
  - `question_completion` sits outside `question_responses` because the backend analysis request forbids unknown fields.
  - `DriverPriorities` names fixed driver ids as required keys, matching `DriverPrioritiesRequest` in `app/backend/app/models/requests.py`; `driverPrioritiesFromWire` in `app/frontend/src/utils/adapters.ts` checks the same ids.
  - A Yes answer's text goes in `provider_answers` (decision question) or `workload_answer` (workload question), never joined into one string.

#### `app/frontend/src/types/index.ts`

- **Language:** TypeScript (types only).
- **What it does:** Declares the config shapes `Question` and `Driver`, AI and config provenance metadata, answer-validation events, and the full `AnalysisResponse` the backend returns. `AnalysisResponse` covers both stages (`stage: 'review'` from `POST /analyses`, `'accepted'` from `POST /recompute`) with driver details, factor assessments, provider gravity (rankings, `LeadRobustness`, `GravitySpread`, migration complexity), question impacts, requirement assessments, readiness bands and the `run_record`.
- **Used by:** `app/frontend/src/api/client.ts`, `app/frontend/src/utils/adapters.ts`, `app/frontend/src/utils/answerValidation.ts`, `app/frontend/src/utils/readiness.ts`, `app/frontend/src/utils/driverRisks.ts`, and most components and pages.
- **Before you change it:**
  - Shapes mirror backend and engine output, for example `LeadRobustness` from `src/engine/lead_robustness.py` and `DriverRiskSource` from `src/engine/provider_scorer.py` `_risk_record`.
  - A review-stage result has empty driver, readiness and provider sections; code that reads them must handle both stages.
  - Runtime checks of these shapes live in `analysisResponseFromWire` (`app/frontend/src/utils/adapters.ts`); update both together.

### Utilities (`app/frontend/src/utils/`)

#### `app/frontend/src/utils/adapters.ts`

- **Language:** TypeScript.
- **What it does:** Converts and validates data at the trust boundary between the browser and the API or an uploaded file. It turns provider names into provider ids (`normalizeTargetProviderId`, which uses `providerIdFromName` from `providerMatching.ts`) and gives display names (`resolveProviderLabel`), converts the workload context between session and wire form, and converts answers (`questionResponseFromWire`, `storedAnswerFromResponse`, `questionResponsesFromStored`, `answerTexts`, `answerCheckFields`). `scenarioFromWire` and `reportFromWire` parse uploaded files strictly: each `review_edits` entry must carry every field `editsToWire` writes, in snake_case, and each `question_completion` value must be `validated`, `skipped` or `not_answered`. `reportFromWire` also requires a full `model_configuration` snapshot and gives it back to the result. `analysisResponseFromWire` checks an analysis result for its stage and requires `ai_metadata`, `config_provenance`, a `run_record` with all three fields and a full `model_configuration`. It also builds export metadata.
- **Used by:** `app/frontend/src/api/client.ts`, `app/frontend/src/utils/scenarioFile.ts`, `app/frontend/src/utils/providerDisplay.ts`, `app/frontend/src/components/InteractiveQuestionCard.tsx`, and the pages `Home`, `Assessment`, `UploadReview`, `ReviewAdjust`, `Results`, `Config`.
- **Before you change it:**
  - Limits mirror `app/backend/app/models/requests.py`: `MAX_PROVIDER_LABEL_LENGTH` matches `MAX_TARGET_PROVIDER_NAME_LENGTH` and `ANSWER_MAX_CHARS` matches `PER_ANSWER_MAX_CHARS`.
  - The strict target parser requires at least two targets with each provider id given once (a repeated id is refused with a message naming it), a valid current provider and a name in `provider_labels` for every selected provider; `workloadContextToWire` always applies the target check.
  - Only report version `1.x` is accepted by `reportFromWire`.
  - A malformed review edit or completion value rejects the whole file with an error naming the field.
  - Covered by `app/frontend/src/utils/adapters.test.ts`, `app/frontend/src/utils/adapters.review-stage.test.ts`, `app/frontend/src/utils/providerAnswers.test.ts`, `app/frontend/src/utils/providerLabels.test.ts`, `app/frontend/src/utils/reportRoundTrip.test.ts`, `app/frontend/src/utils/incompleteScenarioFixture.test.ts`.

#### `app/frontend/src/utils/answerValidation.ts`

- **Language:** TypeScript.
- **What it does:** Records each answer-check outcome as an `AnswerValidationEvent` (complete, clarification or skipped, and whether the AI or config reported degradation). `recordAnswerValidationEvent` appends it to `sessionStorage` key `answerValidationMetadata`, and `mergeAnswerValidationMetadata` folds those events into an analysis result's `analysis_metadata.answer_validation`.
- **Used by:** `app/frontend/src/pages/Assessment.tsx`, `app/frontend/src/pages/UploadReview.tsx`.
- **Before you change it:**
  - Degradation is detected by flags or by the words fallback, degraded, unavailable or failed in `outcome` or `status`.
  - The session key is listed in `app/frontend/src/utils/session.ts` so a new assessment clears it.
  - Covered by `app/frontend/src/utils/answerValidation.test.ts`.

#### `app/frontend/src/utils/assessmentCompletion.ts`

- **Language:** TypeScript.
- **What it does:** Works out how complete an assessment is for save-and-return. A question counts as answered when its state is `validated` or `skipped`; absent or `not_answered` counts as open. `computeCompletionSummary` returns the answered and total counts, the first open question and a per-section breakdown.
- **Used by:** `app/frontend/src/components/ProgressBar.tsx`, `app/frontend/src/pages/Home.tsx`, `app/frontend/src/pages/UploadReview.tsx`.
- **Before you change it:**
  - Sections come from `app/frontend/src/utils/questionSections.ts`, so they follow configured order.
  - It is pure and makes no network call.
  - Covered by `app/frontend/src/utils/assessmentCompletion.test.ts`, `app/frontend/src/utils/incompleteScenarioFixture.test.ts`.

#### `app/frontend/src/utils/configChanges.ts`

- **Language:** TypeScript.
- **What it does:** `describeRemovedChange` words one saved change the server removed (a `RemovedConfigChange` from `pruneConfigOverrides`) as one line: the file and path with item ids, what it did (changed, removed or added, with the added item's id), and the date and author when known.
- **Used by:** `app/frontend/src/pages/Config.tsx`.
- **Before you change it:**
  - Covered by `app/frontend/src/utils/configChanges.test.ts` and `app/frontend/src/pages/Config.prune.test.tsx`.

#### `app/frontend/src/utils/configLabels.ts`

- **Language:** TypeScript.
- **What it does:** `configuredLabels` reads driver and factor ids and labels (`shortLabel`, else `name`, else the id) from a result's `model_configuration` snapshot, in configured order. An id the snapshot does not list is shown as the id.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - Labels come from the result's own snapshot, not the live config, so an old report shows the labels it was made with.
  - Covered by `app/frontend/src/utils/configLabels.test.ts`.

#### `app/frontend/src/utils/difficultyInfluence.ts`

- **Language:** TypeScript.
- **What it does:** Supports the difficulty divisor slider on Configure Model. It gives a High, Moderate or Low label for a divisor and the percentage a driver score is reduced by at difficulty 10, using the multiplier `1 / (1 + difficulty / divisor)`.
- **Used by:** `app/frontend/src/pages/Config.tsx`.
- **Before you change it:**
  - The formula must match the engine's difficulty damping.
  - Covered by `app/frontend/src/utils/difficultyInfluence.test.ts`.

#### `app/frontend/src/utils/driverRisks.ts`

- **Language:** TypeScript.
- **What it does:** `parseRiskSources` keeps only well-formed driver risk records (kinds `own`, `concentration`, `missing_gravity`) from a provider ranking. `risksForDriver` filters them by driver, and `riskExplanation` writes one sentence per risk plus its rationale.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - The record shape and kinds come from `src/engine/provider_scorer.py` `_risk_record`; a new kind must be added to `KINDS` and to `riskExplanation`.
  - Covered by `app/frontend/src/utils/driverRisks.test.ts`.

#### `app/frontend/src/utils/driverWeights.ts`

- **Language:** TypeScript (type only).
- **What it does:** Declares `FactorWeight` (`weight`, `rationale`), the value type of `drivers[].factorWeights`. The keys of that map are the factors that feed a driver.
- **Used by:** `app/frontend/src/pages/Config.tsx`.
- **Before you change it:**
  - Mirrors `src/engine/driver_weights.py`; keep the shape in step.

#### `app/frontend/src/utils/factorEffect.ts`

- **Language:** TypeScript.
- **What it does:** `factorEffect` says whether a factor helps, hurts or has no effect on a driver from the sign of factor score times weight. `weightAxisLabels` gives the end labels for a factor-weight slider from the stored weight sign, and `weightStrength` turns a weight's size into strong, moderate, slight or none.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Config.tsx`.
- **Before you change it:**
  - Never read the effect from the weight sign alone; a negative weight helps when the factor score is negative. This matches `_calculate_base_score` in `src/engine/calculator.py`.
  - `weightAxisLabels` reads the stored weight, not the value being dragged, so the labels stay still while editing.
  - The `weightStrength` cut-offs sit between the Small, Medium and Large weight levels; change them if those levels change.
  - Covered by `app/frontend/src/utils/factorEffect.test.ts`.

#### `app/frontend/src/utils/factorHeat.ts`

- **Language:** TypeScript.
- **What it does:** Maps a factor's total score to a heat-map CSS class, measured against the factor's configured Large-band maximum (one strong answer). `factorHeatClass` serves tiles and chips; `factorTileClass` is the tile variant with a light-negative shade.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - The returned class names must exist in `app/frontend/src/index.css` (`heatmap-tile--*`, `heatmap-chip--*`).
  - Results and Review and Adjust both use it, so a change shows on both.
  - Covered by `app/frontend/src/utils/factorHeat.test.ts`.

#### `app/frontend/src/utils/gravityHeat.ts`

- **Language:** TypeScript.
- **What it does:** Gives heat-map classes for question gravity chips (`gravityChipClass`) and per-driver gravity tiles (`driverGravityTileClass`) on Results. The point cut-offs scale with the result's `gravity.scale` (`resultGravityScale` reads it from the snapshot and throws when the snapshot has none), so a colour does not depend on the scale chosen.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - `REFERENCE_SCALE` is the scale the point cut-offs were set at, and equals the shipped `gravity.scale` in `data/model_config.json`. Changing the configured scale needs no change here; changing the cut-offs means editing `STRONG_CHIP_POINTS` or `GOOD_TILE_POINTS`.
  - Class names must exist in `app/frontend/src/index.css`.
  - Covered by `app/frontend/src/utils/gravityHeat.test.ts`.

#### `app/frontend/src/utils/gravityStrength.ts`

- **Language:** TypeScript.
- **What it does:** `gravityStrengthIndex` rescales a provider's raw gravity total onto 0 to 100 against the largest total any provider could reach (`gravity_max_possible`). It returns null when an input is missing or the maximum is not positive.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - Display only: the engine, lead robustness and gravity spread use the raw total.
  - Every provider shares the same denominator, so the ranking never changes.
  - Covered by `app/frontend/src/utils/gravityStrength.test.ts`.

#### `app/frontend/src/utils/linkAssessment.ts`

- **Language:** TypeScript.
- **What it does:** `linkAssessment` gives the status label and reason for one (question, factor) pair in Review and Adjust: not a candidate (not mapped to the factor), neutral (mapped, with a neutral impact for the answer given; the reason names where in Model Configuration to set an impact), not linked, linked by you, not assessed (unvalidated), linked by configuration (a No credited with the tier maximum) or linked. The reason is the analysis rationale where it has one.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - It branches on contribution `source` values set by the backend (`not_linked`, `user`, `roc_unvalidated`, `tier_max_no`); the constants come from `app/frontend/src/utils/unvalidated.ts`. A new source needs a branch here.
  - Covered by `app/frontend/src/utils/linkAssessment.test.ts`.

#### `app/frontend/src/utils/migrationEconomics.ts`

- **Language:** TypeScript.
- **What it does:** Parses the comparison's USD amounts (nonnegative, up to two cents, optional `$` and comma grouping) to integer cents and its month counts (whole numbers within `MAX_COMPARISON_MONTHS`), then compares staying, moving now and moving at expiry. `compareMigrationCosts` returns cumulative source, destination, unused commitment and migration costs per option, the exact lowest-cost option(s), savings against staying, break-even month (the first month at or after cutover at or below staying that stays so through the period), whether moving matches staying every month, the monthly unused commitment for moving now and the part due after the period.
- **Used by:** `app/frontend/src/components/MigrationEconomics.tsx`.
- **Before you change it:**
  - It is display-only: it never reads assessment results or calls the API, so changes here cannot change scores, gravity or findings.
  - Amounts stay within `Number.MAX_SAFE_INTEGER` by capping each monthly amount at `floor(MAX_SAFE_INTEGER / (2 × MAX_COMPARISON_MONTHS + 1))`; keep the cap in step when adding cost terms.
  - Break-even is cumulative and must hold through the comparison period; a temporary dip below staying does not count.
  - Covered by `app/frontend/src/utils/migrationEconomics.test.ts`.

#### `app/frontend/src/utils/overrideLabels.ts`

- **Language:** TypeScript.
- **What it does:** Writes the text that shows a user override against what the AI said, for example "AI picked ... ; you set ...". It has helpers for factor, score and link changes, `rationaleOverridden`, `aiSaidText`, `factorContributionRationale` (the AI's sentence only when the source is `ai`), and the per-edit line builders `factorOverrideLines`, `gravityOverrideLines`, `requirementOverrideLines`.
- **Used by:** `app/frontend/src/utils/requirementLinks.ts`, `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - Review and Adjust and Results share these strings so a value reads the same on both screens.
  - A rationale counts as overridden only when there is an AI original; a link the user added has none, so it never shows "AI said".
  - Covered by `app/frontend/src/utils/overrideLabels.test.ts`.

#### `app/frontend/src/utils/priorityScale.ts`

- **Language:** TypeScript.
- **What it does:** Reads the driver priority range from `drivers[].priorityRange` (`priorityRangeOf`) or from a result's snapshot (`resultPriorityRange`); both throw when no driver sets one. `midPriority` gives the starting value for a slider.
- **Used by:** `app/frontend/src/components/ReadinessPoints.tsx`, `app/frontend/src/components/PrioritySlider.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/Config.tsx`, `app/frontend/src/pages/WorkloadContext.tsx`, `app/frontend/src/pages/Assessment.tsx`.
- **Before you change it:**
  - Mirrors `src/engine/priority_scale.py`; change both together.
  - It reads only the first driver with a range because config validation keeps them equal.
  - Covered by `app/frontend/src/utils/priorityScale.test.ts`.

#### `app/frontend/src/utils/providerDisplay.ts`

- **Language:** TypeScript.
- **What it does:** `displayProviderName` gives the display name for a provider id in the current assessment. It looks the id up in `workloadInfo.providerLabels` in `sessionStorage` through `resolveProviderLabel`, and falls back to the id.
- **Used by:** `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/ChatDrawer.tsx`, `app/frontend/src/components/AnswerText.tsx`, `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - It reads session state, so it reflects the workload in this browser tab, not a loaded report's own labels unless the report was written to session.

#### `app/frontend/src/utils/providerMatching.ts`

- **Language:** TypeScript.
- **What it does:** Holds the provider id rule and the duplicate check for a provider name typed under Other. `providerIdFromName` lower-cases the name, replaces each run of characters other than letters and digits with one hyphen and trims hyphens from both ends. `checkProviderName` compares a typed name with the providers already offered and returns `empty`, `invalid`, `duplicate` (the id is in use; names the provider that has it), `similar` (names every provider the name resembles: same letters, shared word, acronym, one letter apart, one inside the other) or `unique`, with the message to show.
- **Used by:** `app/frontend/src/pages/WorkloadContext.tsx`, `app/frontend/src/utils/adapters.ts`.
- **Before you change it:**
  - The id rule matches `_normalize_target_provider` in `app/backend/app/models/requests.py` and `_normalize_provider_reference` in `src/engine/gravity_extractor.py`; change all three together.
  - The common words (`COMMON_PROVIDER_WORDS`) and the minimum lengths are listed in `docs/reference/configuration-files.md` ("How a typed name is checked"); keep the page in step.
  - Covered by `app/frontend/src/utils/providerMatching.test.ts` and `app/frontend/src/pages/WorkloadContext.providers.test.tsx`.

#### `app/frontend/src/utils/questionImpact.ts`

- **Language:** TypeScript.
- **What it does:** Models a question's link to a factor (`questions.json` `affectedFactors`): what a Yes and a No do to the factor (increase, decrease or neutral) with an optional rationale. It exports the editor options (`IMPACT_OPTIONS`, `NO_IMPACT_OPTIONS` with decrease disabled for No), the default `NEW_LINK`, `factorLinks`, `impactSymbol`, and the mutating `setFactorImpact` and `removeFactorImpact`.
- **Used by:** `app/frontend/src/pages/Config.tsx`.
- **Before you change it:**
  - Config holds only the direction; the size comes from the analysis or the user.
  - A No that decreases a factor is refused by the server, which is why it is disabled here.
  - `setFactorImpact` and `removeFactorImpact` mutate the question object they are given.
  - Covered by `app/frontend/src/utils/questionImpact.test.ts`.

#### `app/frontend/src/utils/questionLens.ts`

- **Language:** TypeScript.
- **What it does:** `questionChipView` decides what a question chip on a factor question map shows: with a factor selected, that factor's applied impact (0 for a factor configured as neutral for the answer), a faded dash when the question cannot move it, or "not linked"; with none selected, the question's total or "not linked" when every candidate factor was judged not linked. `lensFactorRows` picks the factor rows an expanded question shows.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - A `null` score means a grey, inactive chip; `0` keeps the neutral colour.
  - Covered by `app/frontend/src/utils/questionLens.test.ts`.

#### `app/frontend/src/utils/questionSections.ts`

- **Language:** TypeScript.
- **What it does:** Decides a question's type and section from config, never from its id: `category` gives the type, and a decision question's section is the `decisionPointQuestions` list it sits in (`group`, or `decision_type` in a result). It flattens the questions document (`flattenQuestionsDoc`), lists and groups sections in configured order, and stores an id-to-section index in `sessionStorage` key `questionIndex` (`rememberQuestionIndex`) for code that has only an id (`isDecisionId`, `sectionKeyOfId`, `rememberedSections`).
- **Used by:** `app/frontend/src/api/client.ts`, `app/frontend/src/utils/adapters.ts`, `app/frontend/src/utils/assessmentCompletion.ts`, `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/ProgressBar.tsx`, `app/frontend/src/components/InteractiveQuestionCard.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, and the pages `Results`, `Config`, `ReviewAdjust`, `UploadReview`.
- **Before you change it:**
  - Do not infer type from an id prefix; use these helpers.
  - When the index is missing, `isDecisionId` falls back to the answer shape (per-provider text means a decision answer).
  - Config validation in the backend keeps `category` in step with the list a question sits in.
  - Covered by `app/frontend/src/utils/questionSections.test.ts`, `app/frontend/src/utils/incompleteScenarioFixture.test.ts`.

#### `app/frontend/src/utils/readiness.ts`

- **Language:** TypeScript.
- **What it does:** Display helpers for Workload Readiness. It exports `READINESS_MAX`, a text colour per band status, `bandRange` (the score range a band covers, handling a decimal minimum) and `readinessBand` (the band the result reports).
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - Band thresholds and names come from the result (`readiness`, read by the backend from `data/model_config.json`); never hard-code a threshold here.
  - `READINESS_MAX` matches `MAX_SCORE` in `src/engine/calculator.py`.
  - Covered by `app/frontend/src/utils/readiness.test.ts`.

#### `app/frontend/src/utils/readinessWeights.ts`

- **Language:** TypeScript.
- **What it does:** Builds the overall-readiness working shown on Results. `readinessRows` uses each driver's `overall_weight` and `overall_weighted_contribution` from `driver_details` as the engine reported them, so the total equals the headline score. `priorityExponent` reads the configured exponent (`driver_assessment.priority_exponent`) that the working names, and throws when the result's configuration has none.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`.
- **Before you change it:**
  - It calculates no weights; they come from `calculate_overall_alignment` in `src/engine/calculator.py` through `analysis_service._build_response`.
  - Covered by `app/frontend/src/utils/readinessWeights.test.ts`.

#### `app/frontend/src/utils/requirementLinkAssessment.ts`

- **Language:** TypeScript.
- **What it does:** `requirementLinkAssessment` gives the status and reason for one (question, requirement) pair: linked by you, unlinked by you, linked, not linked (with the step that decided: link, critique or code check), not a candidate (No answer) or not assessed. `LINK_HINT` is the Review and Adjust prompt to link, which Results removes.
- **Used by:** `app/frontend/src/utils/requirementLinks.ts`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - `decided_by` values come from `src/engine/requirement_critique.py` `merge_link_assessments`; a new value needs an entry in `STEP`.
  - Covered by `app/frontend/src/utils/requirementLinkAssessment.test.ts`.

#### `app/frontend/src/utils/requirementLinks.ts`

- **Language:** TypeScript.
- **What it does:** `requirementLinkRows` builds the rows Results shows for each requirement's question links from the accepted result and the saved `review_edits`. Each row has the tier and score, the source (AI, you, you added, removed by you, not linked), evidence lines (rationale, quote, condition met), override lines, and the read-only link assessment. It also lists links the user removed and links the critique or a code check refused.
- **Used by:** `app/frontend/src/components/RequirementLinksTable.tsx`.
- **Before you change it:**
  - Nothing is recalculated; it reads the accepted result as it is.
  - Edits are matched by key `question_id|requirement_id`.
  - Covered by `app/frontend/src/utils/requirementLinks.test.ts`.

#### `app/frontend/src/utils/requirements.ts`

- **Language:** TypeScript.
- **What it does:** `activatedRequirements` keeps the requirements whose `applicable` is not false. An accepted result lists every configured requirement, and only activated ones are findings.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - Every requirement row carries `applicable`; rows where it is false are left out.
  - Covered by `app/frontend/src/utils/requirements.test.ts`.

#### `app/frontend/src/utils/reviewEdits.ts`

- **Language:** TypeScript.
- **What it does:** Defines the Review and Adjust edit types `FactorEdit` and `ReqQEdit`, and the tests for a real override (`isFactorOverride`, `isRequirementOverride`, `isGravityOverride`). `editsToWire` saves only real overrides, each with the user's value and the AI original. `applySavedEdits` re-applies saved edits on a new analysis: the user's value wins, the AI fields come from the new analysis, and an item the analysis no longer has is dropped (a kept requirement link becomes one the user added).
- **Used by:** `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - Edit keys are `question_id|factor_id`, `question_id|requirement_id` and `question_id|provider`; the same keys are used in `app/frontend/src/utils/reviewScores.ts` and `ReviewAdjust.tsx`.
  - Wire shapes are `FactorEditWire`, `RequirementEditWire`, `GravityEditWire` in `app/frontend/src/types/contracts.ts`; `app/frontend/src/utils/adapters.ts` parses them back.
  - `GravityEdit` is imported from `app/frontend/src/components/ProviderGravityReview.tsx`.
  - Covered by `app/frontend/src/utils/reviewEdits.test.ts`, `app/frontend/src/utils/reportRoundTrip.test.ts`, `app/frontend/src/utils/requirementLinks.test.ts`.

#### `app/frontend/src/utils/reviewReturn.ts`

- **Language:** TypeScript.
- **What it does:** Decides what Review & Adjust opens with when the user comes back from Results. `returnState` compares the review-stage result Accept kept (`reviewResult` in session storage) with the live configuration's fingerprint and returns `not-a-return`, `no-review-result`, `unchanged` or `changed`. `keepChanges` and `startAgain` put the kept review-stage result back as `analysisResults` (with or without the saved `reviewEdits`), and `prepareRerun` clears the edits and both results and sets `rerunAnalysis` so the Assessment page runs the analysis again.
- **Used by:** `app/frontend/src/components/ReviewReturnGate.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`, `app/frontend/src/pages/Assessment.tsx`, `app/frontend/src/pages/Home.tsx`, `app/frontend/src/pages/UploadReview.tsx`.
- **Before you change it:**
  - Accept (`ReviewAdjust.tsx`) writes `reviewResult` before it stores the accepted result; every other place that stores a new result (`Assessment.tsx`, `UploadReview.tsx`, `Home.tsx`) removes it, so a return never reopens an older review.
  - The fingerprint comes from `GET /api/v1/config/provenance` (`app/backend/app/routes/config.py`) and a result's `config_provenance.hash`; both are the SHA-256 hash of the configuration's seven documents from `app/backend/app/config_loader.py`.
  - Covered by `app/frontend/src/utils/reviewReturn.test.ts`.

#### `app/frontend/src/utils/reviewScores.ts`

- **Language:** TypeScript.
- **What it does:** Computes Review and Adjust's live tile numbers in the browser while the user edits. `reviewedFactorScore` sums sign times value; `reviewedRequirement` takes the highest linked score above 0 (no such link means not activated). `reviewedRequirementsWire` builds the Accept payload's requirement assessments, passing the AI's quotes, conditions and link assessments through, and tags a changed requirement `source: 'user'`.
- **Used by:** `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - The rules mirror `calculate_factor_assessments` and `resolve_requirement_assessment` in `src/engine/calculator.py`; change them together.
  - These numbers are for display; the recompute on Accept is the authority.
  - Covered by `app/frontend/src/utils/reviewScores.test.ts`.

#### `app/frontend/src/utils/scenarioFile.ts`

- **Language:** TypeScript.
- **What it does:** `buildScenarioFromSession` builds the scenario file from `sessionStorage` (`workloadInfo`, `driverPriorities`, `answers`, `reviewEdits`, `questionCompletion`) and throws when there is no workload. It also provides `downloadBlob`, `downloadJson` and `scenarioFilename` (a dated, slugged name).
- **Used by:** `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/Assessment.tsx`.
- **Before you change it:**
  - It is the one builder for Save Scenario on both pages, so saves match wherever they start.
  - The output must parse with `scenarioFromWire` in `app/frontend/src/utils/adapters.ts`.
  - Covered by `app/frontend/src/utils/reportRoundTrip.test.ts`.

#### `app/frontend/src/utils/session.ts`

- **Language:** TypeScript.
- **What it does:** Lists every `sessionStorage` key that belongs to an assessment and clears them with `clearAssessmentSession`. `readSessionJson` parses a key and removes it if it holds bad JSON.
- **Used by:** Most pages, plus `app/frontend/src/utils/answerValidation.ts`, `app/frontend/src/utils/scenarioFile.ts`, `app/frontend/src/utils/providerDisplay.ts`, `app/frontend/src/components/ChatDrawer.tsx`, `app/frontend/src/components/InteractiveQuestionCard.tsx`, `app/frontend/src/components/FlowDiagram.tsx`.
- **Before you change it:**
  - A new assessment session key must be added to `ASSESSMENT_SESSION_KEYS`, or it survives into the next assessment.
  - `UNVALIDATED_ANSWER_KEY` and `PENDING_CLARIFICATIONS_KEY` are browser-only: no scenario or report file holds them.
  - Covered by `app/frontend/src/utils/session.test.ts`.

#### `app/frontend/src/utils/synergyConditions.ts`

- **Language:** TypeScript.
- **What it does:** `synergyConditionMet` checks one synergy condition (factor score against a threshold) for the Active Synergies table. It supports `>`, `>=`, `<`, `<=`, `==`, defaults to `>`, and treats an unknown operator as not met.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`.
- **Before you change it:**
  - The operators mirror `OP_MAP` in `src/engine/calculator.py` and the operators allowed by `app/backend/app/config_validation.py`; add a new one in all three.
  - Covered by `app/frontend/src/utils/synergyConditions.test.ts`.

#### `app/frontend/src/utils/tierBands.ts`

- **Language:** TypeScript.
- **What it does:** Reads Small, Medium and Large bands from a result's configuration snapshot (`configuredBands`: per factor `tierBands`, per requirement `tierBands`, and `model_config.gravity.tier_bands`). `tierForValue`, `midpointForTier` and `tierForGravityScore` map between a value and its tier.
- **Used by:** `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/TierBandLabels.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - A look-up throws when the snapshot has no well-formed bands for the item (`asTierBands`); there are no fixed cut-offs to fall back to.
  - A gravity score below the Small band (including 0) has no tier.
  - Covered by `app/frontend/src/utils/tierBands.test.ts`.

#### `app/frontend/src/utils/unsavedGuard.ts`

- **Language:** TypeScript.
- **What it does:** Holds one module-level unsaved-changes message. `setUnsavedGuard` sets or clears it, and `confirmDiscardUnsaved` returns true when nothing is pending or the user confirms leaving.
- **Used by:** `app/frontend/src/App.tsx`, `app/frontend/src/pages/Config.tsx`.
- **Before you change it:**
  - In-app navigation does not fire `beforeunload`, so any control that leaves a page with unsaved edits must call `confirmDiscardUnsaved`.
  - A page that sets the guard must clear it (pass `null`) after saving or on unmount.
  - Covered by `app/frontend/src/utils/unsavedGuard.test.ts`.

#### `app/frontend/src/utils/useDebouncedValue.ts`

- **Language:** TypeScript (React hook).
- **What it does:** `useDebouncedValue(value, delayMs)` returns a value that follows `value` once it has stopped changing for `delayMs`, and a function that makes it follow at once.
- **Used by:** `app/frontend/src/pages/WorkloadContext.tsx` (the typed provider name checks).
- **Before you change it:**
  - Covered through `app/frontend/src/pages/WorkloadContext.providers.test.tsx`.

#### `app/frontend/src/utils/unvalidated.ts`

- **Language:** TypeScript.
- **What it does:** Holds the rules for values scored by ROC because their answer was not validated. It exports the source constants `NOT_LINKED_SOURCE` and `ROC_UNVALIDATED_SOURCE`, the prefilled `UNVALIDATED_REVIEW_RATIONALE`, and helpers that decide when the user has reworked an item (`isReworked`, `resolutionAfterEdit`), accept every open item in a section (`acceptOpenUnvalidated`), and count open items (`isOpenUnvalidated`, `countOpenUnvalidated`). `UNVALIDATED_MARK` is the marker shown on chips and tiles.
- **Used by:** `app/frontend/src/utils/questionLens.ts`, `app/frontend/src/utils/reviewEdits.ts`, `app/frontend/src/utils/linkAssessment.ts`, `app/frontend/src/utils/overrideLabels.ts`, `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/UnvalidatedReview.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - The source strings must match the backend (`roc_unvalidated` in the engine and `chat_service.py`, `not_linked` in `app/backend/app/models/requests.py` and `recompute_service.py`).
  - Editing an item back to its ROC value with the prefilled rationale re-opens it.
  - An open item blocks its section's normal Accept.
  - Covered by `app/frontend/src/utils/unvalidated.test.ts`, `app/frontend/src/utils/questionLens.test.ts`, `app/frontend/src/components/FailureReview.test.tsx`.

### Components (`app/frontend/src/components/`)

#### `app/frontend/src/components/AcceptSectionButton.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The accept button for one Review and Adjust section (factors, requirements or gravity). While the section has open unvalidated values it reads "Accept unvalidated <section>" and is wrapped in the `accept-unvalidated` span that colours it amber; otherwise it reads "Accept <section>", and once accepted it shows the accepted label.
- **Used by:** `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - The amber style comes from `.accept-unvalidated` in `app/frontend/src/index.css`.
  - The click handler in `ReviewAdjust.tsx` resolves the open items with `acceptOpenUnvalidated` (`app/frontend/src/utils/unvalidated.ts`); this component only shows state.
  - Covered by `app/frontend/src/components/FailureReview.test.tsx` (uses `data-testid="accept-unvalidated"`).

#### `app/frontend/src/components/AnswerText.tsx`

- **Language:** TypeScript (React, TSX).
- **What it does:** Renders one answer for display: "No", a dash when unknown, the workload answer text, or each provider's entry on its own line with the provider name in bold. An optional `provider` prop shows only that provider's entry.
- **Used by:** `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`, `app/frontend/src/pages/UploadReview.tsx`.
- **Before you change it:**
  - Provider entries are never joined into one string; keep them separate.
  - Provider names come from `displayProviderName` (`app/frontend/src/utils/providerDisplay.ts`), which reads session state.

#### `app/frontend/src/components/ChatDrawer.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape, `react-markdown`).
- **What it does:** The "Ask About This Report" chat panel on Results. It sends the message, the recent history and the full result (plus `reviewEdits` and the provider labels from session) to `chatAboutAnalysis`, and renders replies as Markdown with an "AI Derived" badge. It shows example prompts, the first naming the two highest-gravity providers when one is ahead.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - `MAX_CHAT_HISTORY_MESSAGES` and `MAX_CHAT_MESSAGE_CHARS` match the limits of the same names in `app/backend/app/models/requests.py`.
  - The context sent is the whole `AnalysisResponse`, including the configuration snapshot, so the backend chat service can explain methods from it.
  - Any error shows a generic retry message; the cause is not shown.
  - Covered by `app/frontend/src/components/ChatDrawer.test.tsx`.

#### `app/frontend/src/components/ExplanationsProvider.tsx`

- **Language:** TypeScript (React context).
- **What it does:** Loads the explanation texts once on mount with `getExplanations()` (`/api/v1/config/explanations`, served from `data/explanations.json`). It provides the term-to-text map through `useExplanations()`.
- **Used by:** `app/frontend/src/App.tsx`, `app/frontend/src/components/InfoTip.tsx`.
- **Before you change it:**
  - A load failure is ignored on purpose: tips simply do not show.

#### `app/frontend/src/components/FailurePanel.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The red alert shown when an analysis or answer check fails. It lists one line per stage and cause code (`groupCauses` merges causes split across batches), shows up to `MAX_ITEMS_SHOWN` affected items, gives retry advice for the failure kind (`RETRY_ADVICE`), and offers a Retry button plus optional secondary actions.
- **Used by:** `app/frontend/src/pages/Assessment.tsx`, `app/frontend/src/pages/UploadReview.tsx`.
- **Before you change it:**
  - Stage keys in `STAGE_LABEL` and the kinds in `RETRY_ADVICE` follow the backend failure model (`src/engine/ai_failure.py`); add a label when a new stage appears.
  - No partial result is shown with a failure.
  - Covered by `app/frontend/src/components/FailureReview.test.tsx`.

#### `app/frontend/src/components/FindingTile.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** One tile in the Results Findings Summary. When `onToggle` is given it acts as a button (click, Enter or Space) that opens and closes its detail, with a chevron and a blue border while open.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - Clicks inside an InfoTip (`.infotip-wrapper`) do not toggle the tile; keep that check if you change the click handler.

#### `app/frontend/src/components/FitText.tsx`

- **Language:** TypeScript (React, TSX).
- **What it does:** Renders one line of text that shrinks from `maxPx` towards `minPx` until it fits its container, then clips with an ellipsis. It re-measures on resize with a `ResizeObserver`.
- **Used by:** `app/frontend/src/pages/Results.tsx` (Findings Summary tiles).
- **Before you change it:**
  - Where layout cannot be measured (jsdom tests) the text stays at `maxPx`.

#### `app/frontend/src/components/FlowDiagram.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The Results "How the score is built" view. It shows the overall readiness tile with its MAUT working, driver tiles with a detail panel (factor signal, synergy, base score, difficulty damping, requirements), factor tiles with contributing questions and effect on drivers, and a question map with a factor lens. All per-question, per-factor numbers come from `factor_assessments[].contributing_questions`; the user's saved `reviewEdits` from session are shown as override lines. It exports `driverTileClass`, which colours a driver tile by the configured readiness band it falls in.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - Labels, bands and the priority range come from the result's own `model_configuration` (`configLabels`, `tierBands`, `priorityScale`), not the live config.
  - `baseScoreWorking` restates `_calculate_base_score` in `src/engine/calculator.py`; keep them in step.
  - `CATEGORY_INFOTIP_TERM` maps section labels to explanation keys, so a renamed section loses its tip until this map is updated.
  - Each driver's working (`difficulty_divisor`, `driver_min`, `driver_max`, `base_score_bound` and the other fields) is read from `driver_details` as the engine wrote it; the view supplies no defaults.
  - `driverTileClass` is covered by `app/frontend/src/utils/factorHeat.test.ts`; the view is rendered by the `app/frontend/src/pages/Results.*.test.tsx` files.

#### `app/frontend/src/components/GravitySpreadView.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The "How is gravity spread?" panel. It draws each provider's share of total gravity against an equal share, with a legend and a "How is this calculated?" section that shows the percentage-share working.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - It only displays `provider_gravity.gravity_spread` from the engine; it computes nothing that changes the result.
  - InfoTip terms used here (`gravity_spread`, `equal_share`, `percentage_share`) must exist in `data/explanations.json`.

#### `app/frontend/src/components/InfoTip.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape `Popover`).
- **What it does:** A small info icon with a popover. The text comes from `term` (looked up in the explanations context) or from children; URLs in the text become links that open in a new tab. It renders nothing when there is no text.
- **Used by:** `app/frontend/src/components/ReadinessPoints.tsx`, `app/frontend/src/components/GravitySpreadView.tsx`, `app/frontend/src/components/LeadSolidity.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`, `app/frontend/src/pages/Config.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - A new `term` needs an entry in `data/explanations.json`, or the tip does not show.
  - The popover renders in a portal so a faded parent label does not fade it; Cloudscape does not support that inside a `Modal`.
  - The `.infotip-wrapper` class is used by tiles to ignore clicks on the icon.
  - Covered by `app/frontend/src/components/InfoTip.test.tsx`.

#### `app/frontend/src/components/InteractiveQuestionCard.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The card for one assessment question: text, context, examples, a Yes/No choice and, for a Yes, either one text box (workload question) or a toggle and text box per provider (decision question). It reports a `CardAnswer` with `providerAnswers` keyed by provider id or `workloadAnswer`. `offeredProviders` lists the targets and, for a question that sets `influencesMigrationComplexity`, the current provider marked "(current)" when it is not a target.
- **Used by:** `app/frontend/src/pages/Assessment.tsx`.
- **Before you change it:**
  - Text is capped at `ANSWER_MAX_CHARS` (`app/frontend/src/utils/adapters.ts`), which mirrors the backend limit.
  - The question type comes from `isDecisionQuestion` (`app/frontend/src/utils/questionSections.ts`), never from the id.
  - Providers are read from `workloadInfo` in `sessionStorage`; shown labels are mapped back to ids through `providerIdByLabel`.
  - `disabled` locks every control (the Yes/No choice, the provider toggles, the text boxes). A new control must take it too, or it can change an answer while it is being checked.
  - Covered by `app/frontend/src/components/InteractiveQuestionCard.test.tsx`, `app/frontend/src/utils/providerLabels.test.ts`.

#### `app/frontend/src/components/JourneyBar.tsx`

- **Language:** TypeScript (React, TSX).
- **What it does:** A bar fixed to the bottom of the viewport showing the three phases (Assessment, Review and Adjust, Analysis) with a fill for the current phase's progress. It adds a spacer so page content is not hidden behind it.
- **Used by:** `app/frontend/src/pages/Assessment.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`, `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - It sits outside Cloudscape's token scope, so it sets explicit light and dark colours from `useTheme()` rather than CSS variables.

#### `app/frontend/src/components/LeadSolidity.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The "How solid is the lead?" panel. It shows each provider's rank acceptability against the firm-lead threshold, a sentence on who leads and whether the lead is firm, and the answers the lead depends on (leave-one-out). The "How is this calculated?" section shows score ranges, draws, rank acceptability and the one-at-a-time table. `tieNarrative` explains a tie from `lead.tie.reason`.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - It only displays `provider_gravity.lead_robustness` from `src/engine/lead_robustness.py`; a new `TieReading.reason` needs a branch in `tieNarrative`.
  - On a tie the tied providers are listed first in name order so the bar order does not suggest a leader.

#### `app/frontend/src/components/MigrationEconomics.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The "When does moving clouds pay off?" card on Results. It collects a destination, monthly stay and move costs, a one-time migration cost, the months to compare and, for an active commitment, its expiry, the workload's monthly share, what other workloads can absorb and an optional post-expiry stay cost. It compares staying, moving now and moving at expiry (when expiry falls inside the period), shows each total, the lowest-cost option, savings against staying, break-even month, additional unused commitment, a cost breakdown table, and a Load example / Restore my inputs toggle. Entered values stay in component state and are never sent or saved.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - Its state resets when the page is left; it must not write migration inputs to `sessionStorage` or read them into a report.
  - It is rendered only for a deployed current provider with another target provider (Results filters provider views, excluding `none`, `unknown` and the current provider).
  - Calculations come from `app/frontend/src/utils/migrationEconomics.ts`; labels and error text are checked by `app/frontend/src/pages/Results.migrationEconomics.test.tsx`.

#### `app/frontend/src/components/PrioritySlider.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** One driver's priority slider card: name, description, a range input and the current value. The range comes from the driver's `priorityRange`.
- **Used by:** `app/frontend/src/pages/WorkloadContext.tsx`.
- **Before you change it:**
  - Dark-mode styles come from `.priority-slider-card` in `app/frontend/src/index.css`.

#### `app/frontend/src/components/ProgressBar.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape design tokens).
- **What it does:** The assessment progress strip: one clickable cell per question, grouped by section, coloured by completion state (validated, continued without validation, not answered) with the current question outlined. A summary line shows the position and the count per state. It draws the `completion` it is given: the Assessment page passes `not_answered` for a question whose answer is not validated.
- **Used by:** `app/frontend/src/pages/Assessment.tsx`.
- **Before you change it:**
  - Status is also shown by a symbol and an `aria-label`, never by colour alone; keep both.
  - It reuses the `heatmap-chip--*` classes from `app/frontend/src/index.css`.
  - Covered by `app/frontend/src/components/ProgressBar.test.tsx`.

#### `app/frontend/src/components/ProviderGravityReview.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The Provider Gravity section of Review and Adjust: provider tiles with live totals, a question map (strongest score per question, or one provider's), and a panel to change a (question, provider) score with a slider and rationale. It exports the `GravityEdit` type, `gravityKey`, `gravitySources`, `seedGravityEdits` (one edit per question and named provider from the result), `reviewedWeightedGravity` and `providerTotals`.
- **Used by:** `app/frontend/src/pages/ReviewAdjust.tsx`; `app/frontend/src/utils/reviewEdits.ts` imports `GravityEdit`.
- **Before you change it:**
  - It reads `review_gravity` on a review-stage result and `provider_rankings[].gravity_details` otherwise.
  - Live totals rescale `weighted_gravity` linearly by the edited score, which holds because the engine's gravity is linear in the score (`src/engine/gravity_extractor.py` `_add_link`).
  - An unvalidated score is seeded with `UNVALIDATED_REVIEW_RATIONALE` and marked until reworked or accepted.
  - The slider runs from 0 to the configured gravity Large maximum; a score of 0 removes that provider's gravity on the question.
  - Covered indirectly by `app/frontend/src/utils/reviewEdits.test.ts`, `app/frontend/src/utils/reportRoundTrip.test.ts`.

#### `app/frontend/src/components/ReadinessPoints.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The "Readiness considerations" detail on Results. `pointsLostByDriver` splits `100 - readiness` into each driver's weight share times its shortfall, and splits that into the part from factors (base score) and from requirement difficulty, naming the worst factor and hardest requirement. `topDriverSentence` describes the driver that loses most, and the panel shows a table and the MAUT working.
- **Used by:** `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - It uses `overall_weight`, `base_score` and `final_score` from `driver_details`; with no weights it returns no rows.
  - It assumes a 0 to 100 score scale, matching `READINESS_MAX` in `app/frontend/src/utils/readiness.ts`.
  - Covered by `app/frontend/src/components/ReadinessPoints.test.ts`.

#### `app/frontend/src/components/RecordTable.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape `Table`).
- **What it does:** A generic headed table for lists of records. Only columns marked `text` wrap; every other cell stays on one line. It supports right alignment, bold total rows, an empty message and a smaller font for wide tables.
- **Used by:** `app/frontend/src/components/ReadinessPoints.tsx`, `app/frontend/src/components/RequirementLinksTable.tsx`, `app/frontend/src/components/FlowDiagram.tsx`, `app/frontend/src/pages/Results.tsx`.
- **Before you change it:**
  - The app's rule: any list where each item carries more than one value is shown in this table, with a Source column, and a Total row where the rows add up to a figure on a tile. Use it for any new list of that kind.

#### `app/frontend/src/components/ReviewReturnGate.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The screen shown before Review & Adjust when the user comes back from Results. It reads the live configuration's fingerprint (`getConfigProvenance`) and, through `utils/reviewReturn.ts`, offers **Keep my changes** or **Start again from the AI's values** when the configuration is unchanged, or **Run the analysis again** and **Back to Results** when it has changed. When there is no review to return to, it opens Review & Adjust directly. A failed check shows an error with **Retry**.
- **Used by:** `app/frontend/src/pages/ReviewAdjust.tsx` (its default export renders the gate first when the session holds an accepted result).
- **Before you change it:**
  - It calls `onReady` only after the session holds the result Review & Adjust should open with; the page reads the session once, when it mounts.
  - Covered by `app/frontend/src/components/ReviewReturnGate.test.tsx`.

#### `app/frontend/src/components/RequirementLinksTable.tsx`

- **Language:** TypeScript (React, TSX).
- **What it does:** A read-only table of a driver's requirement links on Results, built from `requirementLinkRows` (`app/frontend/src/utils/requirementLinks.ts`): requirement, question, tier and score, source, link assessment and explanation lines. It renders nothing when there are no rows.
- **Used by:** `app/frontend/src/components/FlowDiagram.tsx`.
- **Before you change it:**
  - Row content is decided in `app/frontend/src/utils/requirementLinks.ts`; change it there.

#### `app/frontend/src/components/StageProgress.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** A spinner with a progress message while work runs. When the analysis worker reports a known stage it shows that stage's text (`REPORTED_STAGE_TEXT`); otherwise it cycles through a list of stage messages on a timer.
- **Used by:** `app/frontend/src/pages/Assessment.tsx`, `app/frontend/src/pages/UploadReview.tsx`.
- **Before you change it:**
  - The stage keys match the stages the worker reports through `AnalysisRun.progress` in `src/utils/analysis_budget.py`; a new stage needs text here.

#### `app/frontend/src/components/TierBandLabels.tsx`

- **Language:** TypeScript (React, TSX).
- **What it does:** Shows the Small, Medium and Large labels with their ranges under a score slider. A band whose min equals its max shows one number.
- **Used by:** `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - Pass the configured bands (`app/frontend/src/utils/tierBands.ts`), not fixed values.

#### `app/frontend/src/components/TierGrid.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape `Table`).
- **What it does:** A compact table of a question's severity tiers: tier, what it means, and what resolves it. When `selected` is given it marks the tier the AI assessed; it renders nothing for an empty list.
- **Used by:** `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - Tiers come from `getQuestionSeverityTiers` (`/api/v1/config/questions/{id}/severity-tiers`); `ReviewAdjust.tsx` fetches them when a question is opened.

#### `app/frontend/src/components/UnvalidatedReview.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The note shown on an unvalidated (ROC-scored) value in Review and Adjust. It explains that the value was calculated by ROC and shows whether the user accepted it as unvalidated or set their own.
- **Used by:** `app/frontend/src/components/ProviderGravityReview.tsx`, `app/frontend/src/pages/ReviewAdjust.tsx`.
- **Before you change it:**
  - There is no per-item accept; resolution rules live in `app/frontend/src/utils/unvalidated.ts`.
  - Covered by `app/frontend/src/components/FailureReview.test.tsx`.

### Pages (`app/frontend/src/pages/`)

#### `app/frontend/src/pages/Home.tsx`

- **Language:** TypeScript (React, TSX; React Router, Cloudscape).
- **What it does:** The start page with three actions: start an assessment, upload a scenario and upload a report. A scenario is parsed with `scenarioFromWire`, stored as `uploadedScenario` and opens `/upload-review`. A report is parsed with `reportFromWire`, written to session (results, workload, priorities, answers, review edits, completion, snapshot, report info) and opens `/results`; if the report's assessment is incomplete it sets `reportIncompleteAck` so Results asks the user to acknowledge it.
- **Used by:** `app/frontend/src/App.tsx` (route `/`).
- **Before you change it:**
  - Both uploads call `clearAssessmentSession()` first so nothing from an earlier assessment leaks in.
  - The completeness check loads questions from the API; if that fails the report still opens.
  - Covered by `app/frontend/src/pages/reportFindings.roundtrip.test.tsx`.

#### `app/frontend/src/pages/WorkloadContext.tsx`

- **Language:** TypeScript (React, TSX; React Router, Cloudscape).
- **What it does:** The first step of an assessment. It loads drivers and providers, collects the workload name, description, current provider (listed or typed "Other"), target providers (listed plus any number of typed ones) and a priority per driver. On Continue it saves `workloadInfo` (with `providerLabels` for every selected provider) and `driverPriorities` to session and opens `/assessment`.
- **Used by:** `app/frontend/src/App.tsx` (route `/workload-context`).
- **Before you change it:**
  - It clears the assessment session on mount.
  - The current-provider list shows the `providers.json` entries with `isCurrent` and the target list those with `isTarget` (`currentProviderOptions`, `targetProviderOptions`); both lists also offer Other.
  - A typed provider name goes through `checkProviderName` (`app/frontend/src/utils/providerMatching.ts`) against every listed provider, and for a target against the names already added. The shown check follows the typing after `CHECK_DELAY_MS` (500 ms, `useDebouncedValue`); Add, Confirm and Start Assessment decide on the live name. A duplicate id shows an error with only Cancel; a similar name shows a warning with Confirm and Cancel, and any edit clears the confirmation of a typed current provider.
  - `TARGET_LIMIT` is a softer UI cap than the backend's maximum (`MAX_TARGET_PROVIDERS` in `app/frontend/src/utils/adapters.ts`).
  - Priorities start at `midPriority` of the configured range.
  - Covered by `app/frontend/src/pages/WorkloadContext.providers.test.tsx`.

#### `app/frontend/src/pages/Assessment.tsx`

- **Language:** TypeScript (React, TSX; React Router, Cloudscape).
- **What it does:** Steps through the questions with `InteractiveQuestionCard` and `ProgressBar`. **Validate & Continue** (`handleNext`) runs the answer check (`validateAnswer`) on any Yes with text: follow-up questions stop the user, a pass stores the tier and evidence on the answer and marks the question `validated`, and a failure shows `FailurePanel` with Retry or "Continue without validation" (marks it `skipped` and drops any earlier check result). An answer the user changes (or types for the first time) is not validated until one of those two happens: Back, a click on the progress bar and Save Scenario are blocked with a warning while it is open (`requestGoTo`, `isLeavingBlocked`). Both continue buttons open the next question, and the first one after the last (`goToNext`). **Get Findings**, in the header beside **Save Scenario**, is enabled only when every question shown is `validated` or `skipped`; one line under it counts the questions not answered while any is, then the `skipped` ones, with the `roc_method` InfoTip. It runs `handleSubmit`, which calls `submitAnalysis`, merges answer-validation metadata, stores `analysisResults` and opens `/review`. It also saves a scenario mid-assessment and runs in an upload mode that shows only the questions an upload flagged.
- **Used by:** `app/frontend/src/App.tsx` (route `/assessment`).
- **Before you change it:**
  - Answers, completion and validation events live in `sessionStorage` (`answers`, `questionCompletion`, `answerValidationMetadata`); `app/frontend/src/utils/scenarioFile.ts` reads them back.
  - The analysis request builds `driver_priorities` from a fixed list of driver ids, the same ids as `DriverPriorities` in `app/frontend/src/types/contracts.ts` and `DriverPrioritiesRequest` in the backend; a new driver needs adding in all of them, or its priority is not sent.
  - It re-validates `workloadInfo` with `strictTargets` and returns to `/workload-context` if it is invalid.
  - A request in flight is aborted when the page unmounts.
  - The question whose answer is not validated is kept in the page state and in the `sessionStorage` key `unvalidatedAnswer` (`UNVALIDATED_ANSWER_KEY` in `app/frontend/src/utils/session.ts`), so a reload reopens that question. It is never written to a scenario or report file, and the stored completion state does not change: the page only draws that question as not answered on the progress bar.
  - Get Findings, its count line and the progress bar all read `shownCompletion`: the stored completion with the not-validated question and every pending clarification drawn as `not_answered`. In upload mode only the flagged questions are in `questions`, so only they count.
  - A question an upload flagged stays in `pendingClarifications` (`PENDING_CLARIFICATIONS_KEY`) until `handleNext` passes it or `handleSkipValidation` skips it (`resolvePendingClarification`). Its uploaded completion may say `validated` with a tier the re-check found insufficient, so it must not count as answered before then. `handleSubmit` removes the key.
  - Back and the progress bar must go through `requestGoTo`, not `goTo`, or they skip the block; `goTo` is for the moves `handleNext` and `handleSkipValidation` make after they clear the mark.
  - The card is locked (`disabled={validating}`) while the answer check runs. `handleNext` stores the check result on the answer as it was sent, so an edit made during the check would be overwritten, or marked validated without being checked.
  - Covered by `app/frontend/src/pages/Assessment.unvalidated.test.tsx`, `app/frontend/src/pages/Assessment.submit.test.tsx`, `app/frontend/src/pages/Assessment.lock.test.tsx` and `app/frontend/src/pages/Assessment.upload.test.tsx`.

#### `app/frontend/src/pages/UploadReview.tsx`

- **Language:** TypeScript (React, TSX; React Router, Cloudscape).
- **What it does:** Handles an uploaded scenario in two loops. Loop 1 checks completeness locally with `computeCompletionSummary`; a complete scenario goes straight on, an incomplete one offers "Return to Assessment" (resume at the first open question) or analysis with every unanswered question defaulted to No. Loop 2 runs answer checks on every Yes with text (`CHECK_CONCURRENCY` at a time), then shows failed checks (Retry failed checks, or continue without them), then clarifications (back to Assessment in upload mode, with the flagged question ids in `pendingClarifications`), else runs `submitAnalysis` and opens `/review`.
- **Used by:** `app/frontend/src/App.tsx` (route `/upload-review`).
- **Before you change it:**
  - Defaulted No answers are added to the analysis request only; `question_completion` is not changed, so those questions stay `not_answered` in a saved file.
  - Continuing without failed checks strips their check results (`withoutCheckResult`) and marks them `skipped`, so the analysis scores them by ROC.
  - Successful checks are kept across Retry so only failed ones re-run.
  - `storeScenarioSession` writes the scenario into the same session keys the Assessment uses.
  - Covered by `app/frontend/src/pages/UploadReview.test.tsx`.

#### `app/frontend/src/pages/ReviewAdjust.tsx`

- **Language:** TypeScript (React, TSX; React Router, Cloudscape).
- **What it does:** The Review and Adjust step. When the session holds an accepted result (the user came back from Results), its default export shows `ReviewReturnGate` first. It reads the review-stage result from `analysisResults` and seeds edit maps for factor contributions, requirement links and gravity scores, then applies any saved `reviewEdits` with `applySavedEdits`. The user changes tiers, scores, links and rationales in the Factors, Requirements and Provider Gravity sections; tiles update in the browser (`app/frontend/src/utils/reviewScores.ts`, `providerTotals`). When all three sections are accepted, "Accept and Continue" calls `postRecompute` once, stores the accepted result and opens `/results`.
- **Used by:** `app/frontend/src/App.tsx` (route `/review`).
- **Before you change it:**
  - Edits are saved to `sessionStorage` `reviewEdits` with `editsToWire` on every change, so Results and saved files see them.
  - The recompute payload sends changed values as `source: 'user'` and untouched AI values as `source: 'ai'` (and `not_linked` for unlinked candidates), because recompute makes no AI calls; untouched ROC and tier-maximum values are left out so the backend reproduces them. Keep this in step with `app/backend/app/services/recompute_service.py`.
  - If recompute fails the page stays put with an error; a review-stage result must never reach Results.
  - Tier and value conversions use the bands from the result's snapshot (`configuredBands`).
  - Severity tier grids are fetched once per opened question and cached in component state.
  - Covered by `app/frontend/src/pages/ReviewAdjust.accept.test.tsx`; its edit model by `app/frontend/src/utils/reviewEdits.test.ts` and `app/frontend/src/utils/reviewScores.test.ts`.

#### `app/frontend/src/pages/Results.tsx`

- **Language:** TypeScript (React, TSX; React Router, Cloudscape).
- **What it does:** Shows an accepted (or uploaded) result from `analysisResults`: the readiness view (`FlowDiagram`), provider gravity tiles with driver gravity, risks and the questions creating gravity, and a Findings Summary whose tiles open `GravitySpreadView`, `LeadSolidity`, `ReadinessPoints` and migration complexity with its leaving-cost working. It offers Save Scenario, Download Full Report (`report_version` `1.0`, with the configuration snapshot), an audit PDF from `downloadAuditPdf`, the chat panel, and "View Report Config" (`/config/report`).
- **Used by:** `app/frontend/src/App.tsx` (route `/results`).
- **Before you change it:**
  - It goes back to `/` when there is no result in session.
  - The saved report must parse with `reportFromWire` in `app/frontend/src/utils/adapters.ts`, which accepts only version `1.x`.
  - It stores the result's snapshot as `reportModelConfig`, which the read-only Config page shows.
  - When `reportIncompleteAck` is set it shows a click-through before the report.
  - Covered by `app/frontend/src/pages/Results.findings.test.tsx`, `app/frontend/src/pages/Results.import.test.tsx`, `app/frontend/src/pages/Results.leavingCost.test.tsx`, `app/frontend/src/pages/Results.auditPdf.test.tsx`, `app/frontend/src/pages/reportFindings.roundtrip.test.tsx`.

#### `app/frontend/src/pages/Config.tsx`

- **Language:** TypeScript (React, TSX; Cloudscape).
- **What it does:** The Configure Model page. It loads the factors, drivers, questions, requirements, model and synergies documents and lets the user edit scoring parameters, factor-driver weights, question-factor links (`app/frontend/src/utils/questionImpact.ts`), requirement and factor tier bands, and synergies. Edits are staged locally; one page-level Save writes each changed document with `putConfigDocument`, and Cancel restores the last-saved copy. On opening (not `readonly`) it calls `pruneConfigOverrides` and lists any saved changes the server removed in a **Saved changes removed** alert, worded by `app/frontend/src/utils/configChanges.ts`. **Reset to Default Configuration** in the header opens a warning `Modal`; **Reset** calls `resetConfigOverrides`, reloads the documents and reports how many saved changes were removed. With `readonly` (route `/config/report`) it shows the snapshot in `reportModelConfig` instead of the live config.
- **Used by:** `app/frontend/src/App.tsx` (routes `/config`, `/config/report`).
- **Before you change it:**
  - Saving is last-write-wins with no concurrency token; the backend validates each document on PUT.
  - Unsaved edits set the guard in `app/frontend/src/utils/unsavedGuard.ts` and a `beforeunload` handler, and clear both when clean or on unmount.
  - Read-only mode never loads the live config, because it may differ from the one the report was made with.
  - The baseline advances per document as each PUT succeeds, so a later failure does not make Cancel revert a saved document.
  - The page does not know whether the user is a model administrator: the prune call returns null on 401, 403 or 503 and the page shows nothing, and any other failure is logged to the console only.
  - Covered by `app/frontend/src/pages/Config.complexityBands.test.tsx`, `app/frontend/src/pages/Config.prune.test.tsx`, `app/frontend/src/pages/Config.reset.test.tsx` and `app/frontend/src/pages/Config.saveCancel.test.tsx`.

---

## Backend API (`app/backend/`)

The backend is a Python 3 FastAPI application that runs on AWS Lambda behind API Gateway (through the Mangum adapter) and locally under uvicorn. `app/main.py` builds the app, installs the CORS and response-envelope middleware, the error handlers and the routers, and holds the Lambda handler. Route modules in `app/routes/` are thin: they validate input with the Pydantic models in `app/models/` and call the business logic in `app/services/`, which in turn calls the scoring engine in `src/engine/` and Amazon Bedrock. Configuration is loaded and validated by `app/config_loader.py` and `app/config_validation.py`, and environment settings come from `app/settings.py`. There is no `app/backend/app/__init__.py`: `app` is imported as a namespace package.

### `app/backend/app/`

#### `app/backend/app/main.py`

- **Language:** Python 3 (FastAPI, Mangum).
- **What it does:** Creates the FastAPI `app` (with `root_path="/dev"`), adds `CORSMiddleware` from `CORS_ORIGINS` and `ResponseEnvelopeMiddleware`, and registers exception handlers that return `{error: {code, message, ...}, meta}`: 400 for request validation, a status-to-code map for `HTTPException`, 503 `AI_FAILED` for `AnalysisFailed` (with `failure` carrying its causes) and a 500 catch-all that hides internals. At import it puts the engine on `sys.path` and loads one config snapshot (`_load_configuration`, which logs the question, requirement, factor and driver counts). It serves `GET /` and `GET /api/v1/health`, calls `register_routes`, and exposes `handler(event, context)`: an event carrying `_analysis_job` goes to the async worker (`job_service._run_analysis_job`), anything else to Mangum.
- **Used by:** Entry point (Lambda handler `app.main.handler`; local `uvicorn app.main:app`). No route or service imports it.
- **Before you change it:**
  - Routes call the service modules directly: `routes/analysis.py` calls `job_service` and `analysis_service`, and `routes/config.py` calls `config_loader.save_config`. Tests patch those modules, not `app.main`.
  - Importing this module loads and validates configuration (the config bucket, or `data/` without one). Code that only needs config should use `app.services._config` instead of importing `app.main`.
  - Error bodies are not enveloped; the frontend's unwrapping in `app/frontend/src/api/client.ts` expects success bodies as `{data, meta}` and errors as `{error, meta}`.
  - Covered by `tests/backend/test_envelope.py` (handlers and envelope) and the many backend tests that use `TestClient(main.app)`.

#### `app/backend/app/settings.py`

- **Language:** Python 3 (pydantic-settings).
- **What it does:** Defines `Settings`, a `BaseSettings` class that types every environment variable the backend reads: `CORS_ORIGINS`, `CONFIG_BUCKET`, `JOBS_TABLE`, `JOB_TTL_SECONDS`, `RESULTS_BUCKET`, `BEDROCK_GUARDRAIL_ID`, `BEDROCK_GUARDRAIL_VERSION`, `AWS_LAMBDA_FUNCTION_NAME`, `LOG_RAW_MODEL_OUTPUT`, `AUTH_ENABLED` and `ALLOW_PUBLIC_CONFIG_WRITES`. It also reads a `.env` file and ignores unknown variables. `get_settings()` returns one cached instance for the process.
- **Used by:** `app/main.py`, `app/config_loader.py`, `app/security.py`, `app/services/job_service.py`, `app/services/job_payload_store.py`, `app/services/validation_service.py`.
- **Before you change it:**
  - `get_settings()` is `lru_cache`d, and several modules copy values at import (`config_loader.CONFIG_BUCKET`, `job_service.JOBS_TABLE`, `main.CORS_ORIGINS`). A changed environment variable is not seen until the process restarts or the cache and module are reloaded.
  - Some environment variables are read directly with `os.getenv`, not through `Settings`: `ANALYSIS_PARALLEL` (`services/analysis_stages.py`), `APP_VERSION` (`services/run_record.py`), and the guardrail variables inside `src/engine/converse_transport.py`.
  - The Lambda environment is set in `app/infrastructure/cloudformation.yaml`; add new variables there too.
  - Covered by `tests/backend/test_settings.py`.

#### `app/backend/app/security.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** Reads identity claims only from the API Gateway event Mangum puts in the request scope (`aws.event` → `requestContext.authorizer`, JWT claims or plain claims). `principal_from_request` returns the `sub` claim. `require_caller` is the FastAPI dependency every router under `/api/v1` declares: with `AUTH_ENABLED` on it answers 401 for a request without a principal, and it returns the principal (None with auth off). `require_config_write_access` allows config writes only to members of the `model-admins` Cognito group when `AUTH_ENABLED` is on, and otherwise refuses remote writes unless `ALLOW_PUBLIC_CONFIG_WRITES` is set. `enforce_job_owner` checks that the caller owns an analysis job (`owner_sub`).
- **Used by:** every module in `app/routes/` (`analysis`, `chat`, `config`, `recompute`, `reports`, `validation`).
- **Before you change it:**
  - Claims are never read from request headers or the body; keep it that way, since only the gateway authorizer is trusted.
  - `is_remote_request` treats any request with an API Gateway event, or any process with `AWS_LAMBDA_FUNCTION_NAME` set, as remote. Local ASGI requests are local, so local config writes work without auth.
  - With auth on, a job owned by someone else returns 404 (not 403) so the API does not reveal that the job exists.
  - Only `/` and `/api/v1/health` (in `main.py`) run without `require_caller`. A new route module's router must declare `dependencies=[Depends(require_caller)]`; `tests/backend/test_route_auth.py` fails for any `/api/v1` route without it.
  - Covered by `tests/backend/test_jobs_and_auth.py`, `tests/backend/test_route_auth.py`.

#### `app/backend/app/config_loader.py`

- **Language:** Python 3 (boto3).
- **What it does:** Loads the model configuration as one validated `ConfigSnapshot` (the documents in `CONFIG_FILES`, a SHA-256 of their canonical JSON, a generation id, its source, and how many saved changes it includes and leaves out). The configuration has two layers: the deployed files (`BASE_FILES`), read from `CONFIG_BUCKET` under `BASE_PREFIX` (`base/`), or from `DATA_DIR` when the bucket is unset; and the saved changes, the object `OVERRIDES_KEY` (`config-overrides.json`) in the same bucket, applied with `config_overrides.apply`. `get_config_snapshot()` caches the result in the process and returns a deep copy. A cached read first checks the overrides object's ETag with one `HeadObject` and reads everything again when it differs from the cached one, so a save, prune or reset made by another process is seen; `force_refresh=True` always reads again. `save_config(filename, data, changed_by)` puts one document into the current configuration, validates the whole candidate and writes `config_overrides.diff(base, candidate)` as the new saved changes (last write wins), stamping each new change with `changed_at` and `changed_by`. `prune_overrides()` rewrites the saved changes without the ones that no longer apply and returns those. `reset_overrides()` writes an empty list of saved changes (the bucket keeps the earlier version) and returns how many it removed. `read_providers()` reads and validates `providers.json` from the same place on every call; it has no saved changes.
- **Used by:** `app/main.py`, `app/services/_config.py`, `app/routes/config.py`, `app/services/analysis_service.py`, `app/services/analysis_stages.py`, `app/services/validation_service.py`, `app/knowledge_loader.py` (`DATA_DIR`), `scripts/check_config.py`, `tests/backend/conftest.py`, `tests/lifecycle/test_deploy.py` (`BASE_FILES`, `BASE_PREFIX`).
- **Before you change it:**
  - `scripts/deploy.py` `CONFIG_UPLOAD_FILES` must equal `BASE_FILES`; `tests/lifecycle/test_deploy.py` checks it. A base file missing from the bucket raises `ConfigPersistenceError`; there is no fallback to `data/` when the bucket is set.
  - An unreadable bucket, an invalid base or an invalid overrides file (`schema_version` other than `OVERRIDES_SCHEMA_VERSION`, or larger than `MAX_OVERRIDES_BYTES`) raises (`ConfigPersistenceError` or `ConfigValidationError`). A saved change that does not apply is not an error: it is left out and logged as `config_override_orphaned`.
  - The canonical JSON of the configuration is capped at `MAX_CONFIG_BYTES`; `save_config` returns `False`, and `prune_overrides` and `reset_overrides` return None, when no bucket is configured.
  - Adding a configuration document means changing `CONFIG_FILES`, `config_validation.DOCUMENT_MODELS`, `deploy.CONFIG_UPLOAD_FILES` and the file in `data/`.
  - The cache check assumes only the overrides change while the app runs; the base changes with a deploy. When the check itself fails it is logged as `config_cache_check_failed` and the cached copy is served: the analysis, the recompute, the answer check and the provenance route read the configuration in full every time.
  - The IAM policy in `app/infrastructure/cloudformation.yaml` grants `GetObject` on `base/*.json` and `config-overrides.json` and `PutObject` on `config-overrides.json` only. `HeadObject` needs the same `GetObject` permission, and `ListBucket` on the bucket makes a missing overrides object a 404 rather than a 403. Covered by `tests/backend/test_config_validation.py`, `tests/lifecycle/test_deploy.py` and `tests/infrastructure/test_template.py`.

#### `app/backend/app/config_overrides.py`

- **Language:** Python 3.
- **What it does:** Builds and applies the saved changes on the deployed configuration. A change (an override) names a `document`, a `path` (object keys, and `{"id": X}` for an item of a list whose items all have ids), an `op` (`set`, `remove`, or `add` with `after`), the `value`, and the deployed `base` value. `diff(base, target)` returns the changes that turn the base into the target, item by item in id lists; a list whose shared items change order is one whole-list `set`. `apply(base, overrides, validate)` returns `(configs, applied, orphaned)`: it leaves out the changes whose path is gone, then, when the result breaks a rule, the first single change whose removal makes it valid, and as a last resort applies the changes one at a time.
- **Used by:** `app/config_loader.py`.
- **Before you change it:**
  - `diff` then `apply` on the same base must give back the target; changes that are valid only together (two weights with a fixed total) must survive when another change is left out.
  - Covered by `tests/backend/test_config_overrides.py` and the loader tests in `tests/backend/test_config_validation.py`.

#### `app/backend/app/config_validation.py`

- **Language:** Python 3 (Pydantic v2).
- **What it does:** Defines strict Pydantic models (`extra="forbid"`, `strict=True`) for each config document: `DriversDocument`, `FactorsDocument`, `QuestionsDocument`, `RequirementsDocument`, `ModelConfigDocument`, `SynergiesDocument` and `ProvidersDocument`. Validators enforce semantic rules: unique ids, exactly the five `FIXED_DRIVER_IDS`, one shared `priorityRange`, contiguous `TierBands` starting at 1, factor and gravity band tops within the engine's `SCALE_MAX`, requirement `tierBands.Large.max` equal to `difficultyLevel`, readiness bands ordered and ending at 0, migration weights summing to 1, and a "No" answer that never decreases a factor. `validate_config_bundle` validates every document and then checks cross-references (factor, driver and question ids).
- **Used by:** `app/config_loader.py`, `app/routes/config.py` (request bodies for the PUT routes), `scripts/check_config.py`, `tests/engine/test_readiness.py`.
- **Before you change it:**
  - The models use JSON aliases (`factorWeights`, `tierBands` and so on) so the stored shape is unchanged; `routes/config.py` dumps with `by_alias=True`.
  - `FIXED_DRIVER_IDS` must match the fields of `DriverPrioritiesRequest` in `app/models/requests.py`.
  - `explanations.json` is in `config_loader.CONFIG_FILES` but has no model in `DOCUMENT_MODELS`, so it is not schema-validated. `providers.json` is validated by `config_loader.read_providers` on every read and by `scripts/check_config.py`.
  - The engine relies on these guarantees (for example `src/engine/priority_scale.py` reads only the first driver's range). Removing a validator can break scoring at run time.
  - Covered by `tests/backend/test_config_validation.py` and `tests/backend/test_check_config_script.py`.

#### `app/backend/app/knowledge_loader.py`

- **Language:** Python 3.
- **What it does:** Reads the knowledge markdown files packaged under `data/knowledge/` and caches them. `load_knowledge(id)` maps a bare question id to `knowledge/questions/<id>.md` and an id with a slash (such as `factors/F001`) to `knowledge/<id>.md`. Before caching, `for_models` removes the Organisational Knowledge example comment and, when that section is empty, replaces its body with `NO_ORG_KNOWLEDGE` or `NO_ORG_KNOWLEDGE_FACTOR`. `org_is_empty` tells whether the section holds real content.
- **Used by:** `app/routes/config.py`, `app/services/analysis_service.py`, `app/services/analysis_stages.py`, `app/services/recompute_service.py`, `app/services/validation_service.py`, `tests/ai/conftest.py`, `tests/ai/questioning/mechanical.py`.
- **Before you change it:**
  - Knowledge comes only from the packaged files, never from S3, so a knowledge change needs a deploy.
  - Every model prompt receives the `for_models` text. The section heading `## Organisational Knowledge` and the `## ` section boundary are parsed by regex; renaming headings in knowledge files breaks parsing here and in `validation_service.py`.
  - `org_is_empty` treats any text other than the example and a "none" line as content, so real findings are never dropped. A "none" line is exactly `NO_ORG_KNOWLEDGE` or `NO_ORG_KNOWLEDGE_FACTOR` (trailing spaces allowed); any other wording counts as content.
  - The cache lives for the process; tests call `clear_knowledge_cache()`.
  - Covered by `tests/backend/test_knowledge_loader_paths.py`, `tests/backend/test_knowledge_org_template.py`, `tests/backend/test_factor_org_knowledge.py`, `tests/data/test_knowledge.py`.

#### `app/backend/app/questions.py`

- **Language:** Python 3.
- **What it does:** `flatten_questions(data)` returns every question in `questions.json` as one list: the workload context questions as they are, and each decision-point question as a copy carrying `group` (the `decisionPointQuestions` key it sits under).
- **Used by:** `app/main.py`, `app/routes/config.py`, `app/services/analysis_service.py`, `app/services/validation_service.py`.
- **Before you change it:**
  - It is the one place that flattens `questions.json` and adds `group`; `src/engine/provider_scoring.py` batches by that `group`.
  - It imports nothing from the app, so importing it does not load configuration.
  - Covered by `tests/backend/test_config_validation.py` (`test_decision_point_group_is_the_list_a_question_sits_in`).

### `app/backend/app/middleware/`

#### `app/backend/app/middleware/__init__.py`

- **Language:** Python 3.
- **What it does:** Marks `middleware` as a package. It holds only a docstring.
- **Used by:** Python's import system (`app.middleware.envelope`).
- **Before you change it:**
  - Nothing to keep in step; do not add logic here.

#### `app/backend/app/middleware/envelope.py`

- **Language:** Python 3 (Starlette `BaseHTTPMiddleware`).
- **What it does:** `ResponseEnvelopeMiddleware` wraps every 2xx `application/json` response whose path starts with `/api/` as `{"data": <original body>, "meta": {"requestId", "timestamp"}}`. It reads the whole body, re-serialises it and resets `content-length`. A 2xx JSON-typed body that does not parse is sent unwrapped, rebuilt from the bytes already read with its status, headers and media type. Non-JSON responses (such as the audit PDF), error responses and paths outside `/api/` pass through unchanged.
- **Used by:** `app/main.py`.
- **Before you change it:**
  - The module docstring says health endpoints are excluded, but the code only excludes paths outside `/api/`, so `/api/v1/health` is enveloped (and `tests/backend/test_envelope.py` asserts that).
  - The frontend unwraps the envelope in `app/frontend/src/api/client.ts`; change both together.
  - A new `/api/` route returns its plain object and gets the envelope automatically. Do not add one yourself.
  - The whole body is buffered, so streaming responses are not supported on `/api/` paths.

### `app/backend/app/models/`

#### `app/backend/app/models/__init__.py`

- **Language:** Python 3.
- **What it does:** Marks `models` as a package. It holds only a docstring.
- **Used by:** Python's import system.
- **Before you change it:**
  - Nothing to keep in step; do not add logic here.

#### `app/backend/app/models/requests.py`

- **Language:** Python 3 (Pydantic v2).
- **What it does:** Defines every request body, all as strict models that forbid unknown fields: `WorkloadInfoRequest`, `QuestionResponseRequest`, `ProviderTierRequest`, `DriverPrioritiesRequest`, `AnalysisRequest`, `AIFollowUpRequest` and `FollowUpRequest` (answer checks), `ChatRequest`, `RecomputeRequest` with its override models (`FactorContributionOverride`, `RequirementAssessmentOverride`, `GravityScoreOverride`, `RunRecordRequest`), and `AuditReportRequest`. Validators turn provider names into provider ids by the id rule (`_normalize_target_provider`), refuse a target id given more than once, require at least two targets, require one `provider_labels` entry for each selected provider, keep answer text in either `provider_answers` or `workload_answer` (never both, none for a No), and bound JSON sizes. It also holds the size constants for each path.
- **Used by:** All route modules, `app/main.py`, `app/services/analysis_service.py`, `app/services/recompute_service.py`, `app/services/accept_service.py`, `app/services/job_service.py`, `app/services/validation_service.py`, `src/engine/provider_names.py`, and the AI eval harness under `tests/ai/`.
- **Before you change it:**
  - The size limits are tied to AWS limits explained in the comments: `TOTAL_ANSWER_MAX_CHARS` to the async Lambda invoke payload, `MAX_DELIVERABLE_RESULT_BYTES` to the synchronous Lambda response used by the poll, `MAX_CHAT_CONTEXT_BYTES` to the chat path.
  - `DriverPrioritiesRequest` lists the five fixed driver ids by name; they must match `FIXED_DRIVER_IDS` in `app/config_validation.py`. Its bounds are outer limits only: the configured `priorityRange` is checked in `services/analysis_service._validate_analysis_request`.
  - The field names are the wire contract with `app/frontend/src/types/contracts.ts` and the frontend API client; rename on both sides together.
  - `RecomputeRequest.run_record` is required, with all three `RunRecordRequest` fields; `analysis_at` must be a `YYYY-MM-DDTHH:MM:SSZ` timestamp. `ProviderTierRequest` has no `score` field: Pass 1 gives a tier per provider, not a score.
  - Covered by `tests/backend/test_request_validation.py`, `tests/backend/test_target_platforms.py`, `tests/backend/test_provider_labels.py`.

#### `app/backend/app/models/responses.py`

- **Language:** Python 3 (Pydantic v2).
- **What it does:** Defines the response models: `HealthResponse`, `AnalysisSubmitResponse`, `AnalysisPollResponse`, `AnalysisResponse`, `AIFollowUpResponse`, `ChatResponse` and `ConfigWriteResponse`. `AnalysisResponse` carries `stage`: `"review"` holds only what Review and Adjust needs (factor contributions, requirements, `review_gravity`) and `"accepted"` holds the full calculation (drivers, readiness, provider gravity). Most sections are typed as `dict[str, Any]`, so their inner shape comes from the services and the engine.
- **Used by:** All route modules, `app/main.py`, `app/services/analysis_service.py`, `app/services/recompute_service.py`, `app/services/accept_service.py`, `app/services/validation_service.py`, `app/services/chat_service.py`.
- **Before you change it:**
  - `stage` is required: `"review"` from `analysis_service._build_review_response`, `"accepted"` from `_build_response`.
  - Because the sections are untyped dicts, the real contract lives in `services/analysis_service.py` (`_build_response`, `_build_review_response`) and in `app/frontend/src/types/contracts.ts`.
  - FastAPI filters route output through these models: a field added to a service result but not to the model is dropped from the response.

### `app/backend/app/routes/`

#### `app/backend/app/routes/__init__.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** `register_routes(app)` includes the routers from `config`, `analysis`, `validation`, `chat`, `recompute` and `reports`.
- **Used by:** `app/main.py`.
- **Before you change it:**
  - A new route module must be added here or its routes do not exist.

#### `app/backend/app/routes/analysis.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** `POST /api/v1/analyses` requires a principal when auth is on (`require_caller`), validates the request, writes a pending job with a deadline and the owner's `sub`, dispatches the worker and returns 202 `{job_id, status}`. Without a jobs table (local development) it runs the analysis in the request and returns 200 with the result. `GET /api/v1/analyses/{job_id}` checks the id format and ownership, enforces the job `ttl`, fetches a done result from the results bucket, returns errors with their `failure` causes, and for a pending job returns `stage` and `deadline_in_s` or fails an overdue job.
- **Used by:** Registered by `app/routes/__init__.py`; called by `app/frontend/src/api/client.ts`.
- **Before you change it:**
  - It calls `job_service` (`JOBS_TABLE`, `_put_job`, `_dispatch_analysis_job`, `_get_job`, `_json_safe`) and `analysis_service` (`run_analysis`, `_validate_analysis_request`) through the module, so tests patch those modules.
  - Job ids are 32 lowercase hex characters (`uuid4().hex`); the poll rejects anything else with 422.
  - DynamoDB deletes expired items lazily, so the route enforces `ttl` itself and deletes the expired result object.
  - The server decides when a pending job is overdue (`job_service.overdue_reason`); the browser does not time out on its own.
  - Covered by `tests/backend/test_jobs_and_auth.py`, `tests/backend/test_job_deadline.py`, `tests/backend/test_job_payloads.py`.

#### `app/backend/app/routes/chat.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** `POST /api/v1/chat-messages` takes a `ChatRequest` and returns the `ChatResponse` from `services/chat_service.chat_about_analysis`.
- **Used by:** Registered by `app/routes/__init__.py`; called by `app/frontend/src/api/client.ts`.
- **Before you change it:**
  - The router requires a caller (`security.require_caller`): 401 without a principal when auth is on.
  - The handler is `async` and the service makes a blocking Bedrock call, so the call runs on the event loop thread.
  - Covered by `tests/backend/test_chat_service.py` (through the service).

#### `app/backend/app/routes/config.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** Serves the config documents: `GET /api/v1/config/{questions,drivers,factors,requirements,explanations,synergies,model,providers}`. `GET /api/v1/config/provenance` returns the live configuration's fingerprint (`hash`, `generation`), read fresh, which Review & Adjust compares with a result's. The seven configuration documents are read from `get_config_snapshot()`; `providers.json` is read with `config_loader.read_providers()` on every request (503 when it cannot be read or breaks a rule). `PUT` routes for drivers, questions, model, requirements, factors and synergies validate the body with the `config_validation` models, check write access and save through `config_loader.save_config`, passing the caller's Cognito username (else `sub`) as `changed_by`. `POST /api/v1/config/overrides/prune` checks write access, calls `config_loader.prune_overrides()` and returns `{"removed": [...]}` (503 with no bucket, 500 when the bucket fails). `DELETE /api/v1/config/overrides` checks write access, calls `config_loader.reset_overrides()` and returns `{"removed": <count>}`, with the same errors. `GET /api/v1/config/questions/{question_id}/severity-tiers` parses the `## Severity Test` table in the question's knowledge file into Large, Medium and Small rows.
- **Used by:** Registered by `app/routes/__init__.py`; called by `app/frontend/src/api/client.ts` (Configure Model screens and Review and Adjust).
- **Before you change it:**
  - Every route, reads included, requires a caller (`security.require_caller`); saves also pass `require_config_write_access`.
  - Writes are last-write-wins and send no ETag; `ConfigValidationError` maps to 422, persistence failure to 500, no bucket to 503.
  - There is no PUT for `explanations.json` or `providers.json`.
  - `_parse_severity_tiers` expects table rows whose first cell is the tier name (optionally bold) and reads the second and third cells; changing the knowledge files' table layout changes what this returns.
  - The question id is checked against a safe pattern and against the configured questions before it names a file.
  - Covered by `tests/backend/test_question_severity_tiers.py`, `tests/backend/test_config_validation.py`, `tests/backend/test_jobs_and_auth.py` (write access), `tests/backend/test_route_auth.py` (caller required).

#### `app/backend/app/routes/recompute.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** `POST /api/v1/recompute` requires a principal when auth is on (`require_caller`) and returns `services/recompute_service.recompute(request)` synchronously. It is the AI-free calculation that Review and Adjust calls while the user edits and on Accept.
- **Used by:** Registered by `app/routes/__init__.py`; called by `app/frontend/src/api/client.ts`.
- **Before you change it:**
  - The response model is `AnalysisResponse`; `analysis_service._build_response` sets `stage="accepted"`.
  - Covered by `tests/backend/test_recompute_service.py`.

#### `app/backend/app/routes/reports.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** `POST /api/v1/reports/audit-pdf` takes a saved, accepted report (`AuditReportRequest`), builds `ReportInputs` from it, renders the PDF through `services/audit_pdf.render_pdf` with the report's canonical JSON attached, and returns it as a `application/pdf` download named from the workload. Nothing is stored.
- **Used by:** Registered by `app/routes/__init__.py`; called by `app/frontend/src/api/client.ts`.
- **Before you change it:**
  - It is a plain `def` handler on purpose: WeasyPrint is CPU-bound, so FastAPI runs it in its thread pool.
  - `MAX_AUDIT_PDF_BYTES` keeps the base64-encoded body inside Lambda's synchronous response limit; a larger PDF returns 413. A missing renderer returns 503.
  - The attached JSON is `body.model_dump(mode="json", exclude_unset=True)`, so the attachment matches what the client sent, not a filled-in version.
  - Covered by `tests/backend/test_audit_report_route.py`.

#### `app/backend/app/routes/validation.py`

- **Language:** Python 3 (FastAPI).
- **What it does:** `POST /api/v1/answer-validations` runs Pass 1 of the answer check (`validation_service.validate_answer`) and `POST /api/v1/answer-validations/follow-ups` runs Pass 2 (`validation_service.generate_followups`). Both return `AIFollowUpResponse`.
- **Used by:** Registered by `app/routes/__init__.py`; called by `app/frontend/src/api/client.ts`.
- **Before you change it:**
  - The router requires a caller (`security.require_caller`): 401 without a principal when auth is on.
  - The handlers are `async` and the services make blocking Bedrock calls. API Gateway's request limit bounds how many attempts the services can make (see `PASS1_MAX_ATTEMPTS`).
  - Covered by `tests/backend/test_validation_service.py`.

### `app/backend/app/services/`

#### `app/backend/app/services/__init__.py`

- **Language:** Python 3.
- **What it does:** Marks `services` as a package. It holds only a docstring.
- **Used by:** Python's import system.
- **Before you change it:**
  - Nothing to keep in step; do not add logic here.

#### `app/backend/app/services/_config.py`

- **Language:** Python 3.
- **What it does:** Re-exports `get_config_snapshot`, `AIRequirementAnalyzer` and `BedrockToolCaller` so services look them up through one module at call time. Tests monkeypatch these three names here to swap in fake config or fake AI.
- **Used by:** `app/services/analysis_service.py`, `app/services/validation_service.py`; patched in `tests/backend/conftest.py` and many backend tests.
- **Before you change it:**
  - Services must call `_config.<name>` inside a function, not import the name at module level, or patches stop working.
  - It avoids importing `app.main`, whose import loads config.

#### `app/backend/app/services/accept_service.py`

- **Language:** Python 3.
- **What it does:** Builds the accepted result of a review-stage analysis when the user makes no edits. `accept_unchanged(request, review)` turns the review result into a `RecomputeRequest` (AI factor contributions with their rationale and link rationale, not-linked entries, every requirement assessment, AI gravity scores, the run record) and calls `recompute`. `tier_for_value` maps a value to its tier with the factor's configured bands.
- **Used by:** The AI eval harness (`tests/ai/analysis/runner.py`) and backend tests.
- **Before you change it:**
  - It mirrors the browser's Accept payload in `app/frontend/src/pages/ReviewAdjust.tsx` (`buildFactorContribs`, `buildRequirements`, `buildGravityScores`); change both together.
  - ROC-sized and tier-maximum contributions, and ROC-scored gravity links, are left out on purpose so recompute derives them again.
  - `AI_GRAVITY_SOURCE` (`"ai_provider_score"`) and `NOT_LINKED_SOURCE` must match the values the engine writes (`src/engine/calculator.py`, `src/engine/gravity_extractor.py`).
  - Covered by `tests/backend/test_accept_service.py` and `tests/backend/test_factor_not_linked_roundtrip.py`.

#### `app/backend/app/services/analysis_service.py`

- **Language:** Python 3 (FastAPI exceptions, scoring engine in `src/engine/`).
- **What it does:** Runs the review-stage analysis. `run_analysis(request, run)` loads a fresh config snapshot, validates the request (`_validate_analysis_request`: distinct targets, priorities within the configured range, known and unique question ids, answer shape, total size), converts it to engine models (`_prepare_analysis_inputs`), runs the parallel AI stages, and returns a `stage="review"` `AnalysisResponse` with factor assessments, every requirement (including not-activated ones, with link assessments), per-provider `review_gravity`, question impacts, the configuration snapshot and a new run record. It also holds `_build_response`, which assembles the full accepted result (driver details with worked formulas, factor-to-driver weights, provider gravity, readiness band) that `recompute_service` calls.
- **Used by:** `app/routes/analysis.py`, `app/services/job_service.py`, `app/services/recompute_service.py`, the AI eval harness under `tests/ai/analysis/`.
- **Before you change it:**
  - There are no fallback numbers: when any AI stage fails, `run_analysis` raises `AnalysisFailed` with the causes, and `main.py` turns it into a 503 `AI_FAILED` response.
  - Config and the AI classes are looked up through `services/_config.py` for test patching; keep `_get_config_snapshot`, `_get_ai_requirement_analyzer_class` and `_get_stage_caller`.
  - The review result calculates nothing beyond what Review and Adjust shows; the driver, readiness and provider calculation runs only in recompute.
  - `driver_details[...].formula` is a readable string built from the engine's numbers; it must stay in step with the formulas in `src/engine/calculator.py`.
  - Covered by `tests/backend/test_analysis_service.py`, `tests/backend/test_request_validation.py`, `tests/backend/test_ai_metadata.py`.

#### `app/backend/app/services/analysis_stages.py`

- **Language:** Python 3 (`concurrent.futures` threads).
- **What it does:** `run_stages(StageInputs)` runs the three AI stages of one analysis at the same time in a thread pool: requirement analysis (one unit), factor tiering (one call per factor batch, `src/engine/factor_tiering.py`) and provider scoring (one call per category batch, `src/engine/provider_scoring.py`). It waits up to the stage budget, then shuts the pool down without waiting, so unfinished calls count as timed out. It returns a `StagesOutcome` whose `failures()` lists every cause and whose `ai_metadata()` combines the stage metadata.
- **Used by:** `app/services/analysis_service.py`.
- **Before you change it:**
  - Do not wrap the pool in a `with` block: leaving it waits for every thread, so a hung call could outlast the Lambda.
  - A raised exception or timeout becomes a `Cause` (`src/engine/ai_failure.py`); there are no fallback values.
  - Concurrency is `ANALYSIS_PARALLEL` or `DEFAULT_PARALLEL_AI_CALLS`; the budget comes from the caller or `src/utils/analysis_budget.py`.
  - `StageInputs.run_requirements` and `caller_factory` are injected so tests can replace the AI.
  - Covered by `tests/backend/test_analysis_stages.py` and `tests/backend/test_job_deadline.py`.

#### `app/backend/app/services/audit_pdf.py`

- **Language:** Python 3 (WeasyPrint, Jinja2).
- **What it does:** `render_pdf(inputs, report_json)` builds the view values from `audit_report.build_view`, renders `templates/audit_report.html.j2` with the stylesheet, lays the document out once to find the page each section starts on, renders the cover again with the real page ranges, swaps it in, and writes a PDF/A-3b file with `report.json` attached. It returns the PDF bytes and facts (pages, bytes, fingerprint, seconds).
- **Used by:** `app/routes/reports.py`.
- **Before you change it:**
  - WeasyPrint is imported lazily and a missing library raises `RendererUnavailable` (503 in the route).
  - The URL fetcher allows only `data:` URIs; any other resource fails the render, so a URL in a user's answer is never fetched.
  - Jinja2 autoescape is on because answers and AI text are untrusted. Only the package's own CSS is marked safe, and the one value put into it (the fingerprint) is checked to be hex.
  - `SECTIONS` anchors must match the `id`s in the template, and the cover must lay out to exactly one page or rendering raises.
  - Covered by `tests/backend/test_audit_report.py` (render tests run only where WeasyPrint's native libraries are installed).

#### `app/backend/app/services/audit_report.py`

- **Language:** Python 3.
- **What it does:** The audit PDF's view model. `build_view(inputs, fingerprint)` turns a saved report into plain, pre-formatted values for each section: cover, executive summary (findings, deciding answers), readiness considerations (points lost per driver, split into factors and difficulty), provider gravity (totals, rank acceptability, leave-one-out, per-answer rows, leaving cost), the answers appendix and the configuration and record appendix (parameters, weights, bands, file hashes, user changes). It also provides `canonical_json`, `sha256` and the `METHODS` table. It makes no AWS calls.
- **Used by:** `app/services/audit_pdf.py`, `app/routes/reports.py`.
- **Before you change it:**
  - `points_lost` uses the same formula as `pointsLostByDriver` in `app/frontend/src/components/ReadinessPoints.tsx`; change both together so the PDF matches the Results page.
  - Configuration values come from the result's own `model_configuration` snapshot, not live config, so a report describes the configuration it ran with.
  - Provider names come from the workload's `provider_labels` only.
  - Numbers are formatted here (`num`, `pct`); the template must not do arithmetic or formatting of its own.
  - Covered by `tests/backend/test_audit_report.py`.

#### `app/backend/app/services/chat_service.py`

- **Language:** Python 3 (boto3, Bedrock Converse through `src/engine/converse_transport.py`).
- **What it does:** `chat_about_analysis(request)` answers questions about an analysis result. A message that asks for a recommendation (matched by `_RECOMMENDATION_REQUEST_PATTERN`) gets `RECOMMENDATION_REFUSAL` without a model call. Otherwise it builds the system prompt from `prompts/chat_system.txt` with the analysis JSON plus worked calculations (overall weighted mean, gravity totals, difficulty penalties), a summary of the user's Review and Adjust overrides and the engine-sized contributions, and calls the model with the conversation history. The reply is then sanitised: sentences with decision words or numbers not found in the analysis data are removed, and a deterministic gravity sentence is the fallback.
- **Used by:** `app/routes/chat.py`.
- **Before you change it:**
  - The placeholders `{gravity_score_top}`, `{priority_max}`, `{recommendation_refusal}` and `{analysis_summary}` are filled with `str.replace`, with `{analysis_summary}` last so text inside the data is never treated as a placeholder. Keep them in step with `prompts/chat_system.txt`.
  - The system prompt is prompt-cached with `CHAT_SYSTEM_CACHE_TTL`; anything that varies per message must go in the messages, not the system prompt.
  - `_ungrounded_reason` has two rules: no decision words, and every number must be in `_allowed_numeric_representations` (every number in the analysis context, with 0 to 4 decimal places); percentages always pass.
  - The worked calculations read `model_config` and `drivers` from the analysis context's configuration snapshot (`model_configuration`); a file the context does not carry is read from the configuration the server runs (`_configuration_file`).
  - Bedrock errors map to 429 (throttling), 504 (timeout) and 502 (other); this service raises `HTTPException`, not `AnalysisFailed`.
  - Covered by `tests/backend/test_chat_service.py`.

#### `app/backend/app/services/job_payload_store.py`

- **Language:** Python 3 (boto3, S3).
- **What it does:** Stores each analysis job's request and result in the `RESULTS_BUCKET` under `requests/<job_id>.json` and `results/<job_id>.json`, so the DynamoDB job item and the async invoke carry only the job id. It offers `put_request`, `take_request` (read, then delete), `put_result`, `get_result`, `delete_result` and `delete_request`. A missing object raises `PayloadMissing`; no bucket or an S3 error raises `PayloadStoreUnavailable`.
- **Used by:** `app/services/job_service.py`, `app/routes/analysis.py`, `tests/backend/conftest.py`.
- **Before you change it:**
  - Keys are always derived from the job id, never read from an event.
  - Deletes never raise; the bucket's lifecycle rule in `app/infrastructure/cloudformation.yaml` removes anything left.
  - The S3 client is created once per process.
  - Covered by `tests/backend/test_job_payloads.py`.

#### `app/backend/app/services/job_service.py`

- **Language:** Python 3 (boto3, DynamoDB, Lambda).
- **What it does:** Manages async analysis jobs. The DynamoDB item in `JOBS_TABLE` holds status, stage, deadline, heartbeat time, owner and `ttl`. `_dispatch_analysis_job` stores the request in S3 and then invokes the same Lambda asynchronously with `{"_analysis_job": {"job_id"}}`, or starts a local thread when there is no function name. `_run_analysis_job` (the worker) claims the pending job, runs `run_analysis` inside a `_Heartbeat` that writes the stage, stores the result in S3 before marking the job done, and records `AnalysisFailed` causes as `failure_json`. `overdue_reason` and `fail_if_pending` let the poll route fail a job that missed its deadline or stopped sending heartbeats.
- **Used by:** `app/main.py` (handler), `app/routes/analysis.py`.
- **Before you change it:**
  - All state changes after creation go through `_update_if_pending`, a conditional update on `status = pending`, so a late worker or a heartbeat never overwrites an outcome already recorded.
  - The result is written to S3 first and the job marked done second, so a done job always has a result to fetch.
  - `_json_safe` replaces NaN and infinite floats with `None`; results are capped at `MAX_DELIVERABLE_RESULT_BYTES`.
  - `JOBS_TABLE` and `JOB_TTL_SECONDS` are read at import. With no table, `_put_job` and `_update_job` do nothing and `_get_job` returns `None`.
  - Covered by `tests/backend/test_job_service.py`, `tests/backend/test_job_deadline.py`, `tests/backend/test_job_payloads.py`, `tests/backend/test_jobs_and_auth.py`.

#### `app/backend/app/services/provider_gate.py`

- **Language:** Python 3.
- **What it does:** Enforces the per-provider rule for decision answers in Pass 1. `provider_tiers_schema` is the tool-schema property for per-provider judgements. `normalise_provider_tiers` keeps one entry per answered provider and marks it sufficient only when the model said so, gave a real tier and stated every required fact. `tiers_malformed` tells a broken output from a real "insufficient" judgement, `gate_outcome` makes the answer sufficient only when every provider is, with the highest tier, and `provider_gap_lines` writes `PROVIDER: gap` lines for Pass 2.
- **Used by:** `app/services/validation_service.py`.
- **Before you change it:**
  - Sufficiency is decided in code, so a model cannot pass an answer that leaves a provider unresolved.
  - `SEVERITY_TIERS` lists the tier names a provider's entry can resolve; `TIER_RANK` orders them for the highest tier.
  - The schema's field names must match what `_PASS1_TASKS` in `validation_service.py` tells the model to return.
  - Covered by `tests/backend/test_provider_gate.py`.

#### `app/backend/app/services/recompute_service.py`

- **Language:** Python 3 (scoring engine in `src/engine/`).
- **What it does:** `recompute(request)` runs the full deterministic calculation with no AI calls, from the reviewed numbers in a `RecomputeRequest`. It validates the base request like an analysis, turns the factor contribution list into the engine's map (with `override` true for user values), carries requirement assessments through unchanged, splits gravity scores into user overrides and AI scores, and runs factor, driver difficulty, driver, overall alignment and provider fit calculations. It returns the accepted `AnalysisResponse` from `analysis_service._build_response` with the request's run record.
- **Used by:** `app/routes/recompute.py`, `app/services/accept_service.py`.
- **Before you change it:**
  - It calls `analysis_service` functions through the module (`_svc._get_config_snapshot` and others) so test patches apply.
  - The Python engine is the single source of the scoring math; the frontend never recalculates scores and posts here instead.
  - `AnalysisFailed` passes through (a validated gravity link with no AI score); other errors become 500 "Recompute failed".
  - Covered by `tests/backend/test_recompute_service.py`, `tests/backend/test_factor_not_linked_roundtrip.py`, `tests/backend/test_run_record.py`.

#### `app/backend/app/services/run_record.py`

- **Language:** Python 3.
- **What it does:** `new_run_record()` returns when an analysis ran (ISO 8601 UTC to the second), the Bedrock model id the AI stages use and the app version from `APP_VERSION`. An unknown value is left as an empty string.
- **Used by:** `app/services/analysis_service.py`.
- **Before you change it:**
  - The record is created once per analysis and carried unchanged through Review and Adjust and Accept, then printed on the audit PDF cover.
  - `RunRecordRequest` in `app/models/requests.py` validates the `analysis_at` format; keep the two in step.
  - `APP_VERSION` is set on the Lambda by `app/infrastructure/cloudformation.yaml`.
  - Covered by `tests/backend/test_run_record.py`.

#### `app/backend/app/services/validation_service.py`

- **Language:** Python 3 (boto3, Bedrock Converse through `src/engine/converse_transport.py`).
- **What it does:** Runs the two-pass answer check. `validate_answer` (Pass 1) loads the question's knowledge, keeps the Severity Test, any organisational knowledge and finding synopses, builds the prompt (`_PASS1_ROLE`, `_PASS1_BACKGROUND`, `_PASS1_TASKS`, `_PASS1_GOOD`) and asks the model for a `validation_result` tool call with a tier and evidence. Code then checks each sufficient claim (verbatim quote, criterion named) and retries once with the errors; claims still failing are demoted to insufficient, and decision answers go through `provider_gate`. `generate_followups` (Pass 2) sends the Pass 1 gap and the full knowledge and returns follow-up questions with knowledge attributions, after mechanical checks on gaps, finding ids and quotes.
- **Used by:** `app/routes/validation.py`, the AI eval harness under `tests/ai/questioning/`.
- **Before you change it:**
  - Prompt text is split into trusted instructions and guarded data; only the guarded part (question, platform, answer, knowledge) is scanned by the Bedrock guardrail, which the transport configures from the environment.
  - The numbered rules in `_PASS1_TASKS` and `_PASS2_TASKS` are referenced by number from their VERIFY steps; `tests/backend/test_prompt_rule_numbering.py` checks numbering and every `STEP x.y` pointer.
  - `PASS1_RULES` and `PASS2_RULES` are read by the eval judge (`tests/ai/questioning/judge.py`), and the tool-schema field names must match the tasks text.
  - An unusable output on every attempt raises `AnalysisFailed`; the check is never accepted unchecked. The raw model output is logged only when `LOG_RAW_MODEL_OUTPUT` is on, because it quotes the user's answer.
  - Knowledge sections are found by their headings (`## Severity Test`, `## Organisational Knowledge`, `## External Knowledge`, `#### ` plus `**Synopsis**:`). Covered by `tests/backend/test_validation_service.py`, `tests/backend/test_provider_gate.py`, `tests/backend/test_ai_metadata.py`, `tests/backend/test_pass1_request.py`.

### `app/backend/app/templates/`

#### `app/backend/app/templates/audit_report.css`

- **Language:** CSS (WeasyPrint paged media).
- **What it does:** The audit PDF's print stylesheet: A4 pages with a footer showing the report fingerprint and "Page n of N", the Liberation Sans and Mono fonts, and table, chart and section-break styles.
- **Used by:** Loaded by `app/services/audit_pdf.py`, which inlines it into the HTML.
- **Before you change it:**
  - `audit_pdf._html` replaces the literal text `FINGERPRINT` and, when rendering the cover again, `counter(pages)`; keep both tokens.
  - The fonts are expected from the Lambda layer (`/opt/fonts`) so they can be embedded, as PDF/A requires.
  - The file is marked safe in the template, so only put static CSS here.

#### `app/backend/app/templates/audit_report.html.j2`

- **Language:** Jinja2 HTML template.
- **What it does:** Lays out the audit PDF: the cover with its contents table, then the executive summary, readiness considerations, provider gravity and appendices A to C. It defines a `table` macro and an SVG `bars` chart macro, and prints only the cover when `cover_only` is set.
- **Used by:** Rendered by `app/services/audit_pdf.py` with values from `app/services/audit_report.py`.
- **Before you change it:**
  - Values arrive pre-formatted; keep calculations in `audit_report.py`.
  - Section `id`s (`executive`, `readiness`, `gravity`, `appendix-a`, `appendix-b`, `appendix-c`) must match `audit_pdf.SECTIONS`, or the contents page numbers are wrong.
  - Autoescape is on; do not mark user or AI text as safe.
  - The executive summary's priorities sentence states its own low and high labels as fixed text instead of reading `priority_max`; check it if the configured priority range changes.
  - Covered by `tests/backend/test_audit_report.py`.

### `app/backend/prompts/`

#### `app/backend/prompts/chat_system.txt`

- **Language:** Plain-text prompt template.
- **What it does:** The chat assistant's system prompt. It sets the role (explain this analysis only), hard rules against recommending a provider or migration, boundaries for off-topic requests with fixed redirect text, the scoring mechanics to use when explaining calculations, formatting rules for a chat bubble and few-shot examples.
- **Used by:** Read by `app/services/chat_service.py` on every chat request.
- **Before you change it:**
  - It must keep the placeholders `{analysis_summary}`, `{recommendation_refusal}`, `{gravity_score_top}` and `{priority_max}`, which `chat_service.py` fills.
  - The scoring mechanics text describes the engine formulas in `src/engine/`; update it when a formula changes.
  - The recommendation refusal text itself lives in `chat_service.RECOMMENDATION_REFUSAL`, and a reply equal to it skips the sanitiser.

### `app/backend/`

#### `app/backend/requirements.in`

- **Language:** pip requirements file.
- **What it does:** Lists, by name only, the ten packages the Lambda uses directly: FastAPI, Starlette, Mangum, Pydantic, pydantic-settings, boto3, typing-extensions, NumPy, WeasyPrint and Jinja2.
- **Used by:** `scripts/lock_requirements.py`, which resolves it into `requirements.txt`.
- **Before you change it:**
  - Edit this file, then run `python3 scripts/lock_requirements.py` and commit both files. Do not put versions here; the lock holds them.

#### `app/backend/requirements.txt`

- **Language:** pip requirements file (generated).
- **What it does:** The lock file: every package a deploy installs into the Lambda package, with its exact version. It lists the ten packages in `requirements.in` and the packages they need (36 in all).
- **Used by:** `scripts/deploy.py` (pip install into the package) and `requirements-dev.txt`. `scripts/lock_requirements.py --check` and `pip-audit` read it in the **Dependency checks** job.
- **Before you change it:**
  - Do not edit it by hand: change `requirements.in` and run `python3 scripts/lock_requirements.py` (`--upgrade-package <name>` moves one package). The script resolves for Python 3.13 and the Lambda's wheel platforms, so it lists what a deploy installs.
  - `licences.md` must list exactly these packages; `tests/data/test_licences_match_lock.py` checks it. WeasyPrint also needs native libraries and fonts from the Lambda layer.

#### `app/backend/requirements-dev.txt`

- **Language:** pip requirements file.
- **What it does:** Includes `requirements.txt` and adds the test and local-development tools: pytest, httpx, uvicorn, hypothesis, pytest-cov, pypdf and PyYAML, each pinned exactly.
- **Used by:** Developers and CI to run the whole test suite and the local server.
- **Before you change it:**
  - Installing this file alone must be enough to run every test suite, as its header comment states.

---

## Scoring engine (`src/`)

The scoring engine is a plain Python 3 package with no web framework. It turns assessment answers and the JSON configuration in `data/` into factor, driver, readiness and provider gravity results, and it holds the AI analysis stages that call Amazon Bedrock through one shared Converse transport. The FastAPI backend (`app/backend/app/services/`) imports it as `src.engine`, `src.models` and `src.utils`; tests import the same modules both as `src.engine.<module>` and as `engine.<module>`. Deterministic modules (`calculator.py`, `gravity_extractor.py`, `provider_*`) never call AI; the stage modules (`ai_requirement_analyzer.py`, `requirement_*`, `factor_tiering.py`, `provider_scoring.py`) build prompts, call the model through `bedrock_tool.py` and check every answer in code before the deterministic modules use it.

### `src/`

#### `src/__init__.py`

- **Language:** Python 3.
- **What it does:** Marks `src` as a package so the backend and tests can import `src.engine`, `src.models` and `src.utils`. It holds only a docstring naming the product.
- **Used by:** Every `from src...` import in `app/backend/` and `tests/`.
- **Before you change it:**
  - Keep it free of imports and side effects: every engine import runs it.

### `src/engine/`

#### `src/engine/__init__.py`

- **Language:** Python 3.
- **What it does:** Marks `src/engine` as a package. It holds only a docstring and exports nothing.
- **Used by:** Every `src.engine.<module>` import.
- **Before you change it:**
  - Do not add re-exports here: modules such as `ai_failure.py` and `ai_requirement_analyzer.py` use local imports to avoid circular imports, and a package-level import could create one.

#### `src/engine/ai_failure.py`

- **Language:** Python 3 (standard library `dataclasses`).
- **What it does:** Represents an AI stage failure as data. `Cause` records the stage, a code (a key of `MESSAGES`), a kind (`transport`, `content` or `config`) and the item ids involved. `classify(exc)` maps an exception (botocore error codes, `OutputTruncated`, `ContentFiltered`, `ValueError`) to a code and kind, and `cause_from` builds a `Cause` from it. `AnalysisFailed` carries a list of causes, a one-line `summary()`, an overall `kind` (config beats transport beats content) and `as_dict()` for the API and job record. `content_attempts()` reads `AI_CONTENT_ATTEMPTS`.
- **Used by:** `calculator.py`, `gravity_extractor.py`, `factor_tiering.py`, `provider_scoring.py`, `requirement_critique.py`, `ai_requirement_analyzer.py`; `app/backend/app/main.py`, `services/analysis_service.py`, `services/analysis_stages.py`, `services/job_service.py`, `services/recompute_service.py`, `services/validation_service.py`.
- **Before you change it:**
  - Causes carry ids and codes only, never answer text, because answers can hold customer data. Keep `detail` and `items` that way.
  - `MESSAGES` is the user-facing text shown by the UI and the eval report; a new code needs an entry here.
  - Retriers act on `kind`: changing how a code is classified changes whether the user or the eval retries.
  - `classify` imports `bedrock_tool` and `converse_transport` inside the function to avoid a circular import.
  - Covered by `tests/backend/test_ai_metadata.py`, `tests/backend/test_analysis_stages.py`, `tests/engine/test_converse_transport.py` and others that assert on `AnalysisFailed`.

#### `src/engine/ai_requirement_analyzer.py`

- **Language:** Python 3 (prompt text for Amazon Bedrock).
- **What it does:** Holds Pass 2 of the requirement analysis: the `REQUIREMENT_RULES` prompt, `build_prompt`, `tool_schema` and `validate`. `validate` checks each returned row: the cited question must be a Yes answer, its `activation_quote` must be verbatim in that answer (`answers.quote_problem_in`), the condition must be stated, and the score is clamped into the requirement's `tierBands` band and placed with `placement.place`. An answer Pass 1 did not validate gets its tier and score from `unvalidated.question_roc` instead of the AI. `AIRequirementAnalyzer.analyze_requirements` runs both passes through `requirement_critique.run` and returns an `AIRequirementAnalysisResult` with assessments, outcome, quality counters, failures and per-link assessments.
- **Used by:** `app/backend/app/services/_config.py` (the seam tests monkeypatch), `services/analysis_service.py`; `tests/ai/analysis/judge.py` reads `REQUIREMENT_RULES` as the judge rubric.
- **Before you change it:**
  - `REQUIREMENT_RULES` must stay in step with `requirement_linking.LINK_RULES`: the scope and anti-fabrication checks appear in both on purpose.
  - Rule numbering is checked by `tests/backend/test_prompt_rule_numbering.py`; prompts are also checked by `tests/engine/test_stage_prompts.py`.
  - `requirement_critique.py` calls back into this module through `sys.modules[__name__]` and uses its private helpers (`_get`, `_Quality`, `_retry_fits`, `_better`, `_failures`, `_with_feedback`); renaming them breaks Pass 2.
  - `STAGE_BUDGET_S` is read from `src/utils/analysis_budget.py` at import time, so changing `ANALYSIS_TIMEOUT_S` after import does not move it.
  - The output shape (`informing_question_scores`, `informing_question_tiers` and the other `informing_question_*` maps) is read by `calculator.resolve_requirement_assessment` and the backend request models. Covered by `tests/engine/test_requirement_validation.py` and `tests/engine/test_requirement_critique.py`.

#### `src/engine/answers.py`

- **Language:** Python 3.
- **What it does:** The single reader and renderer of a question response. A response carries a boolean `answer` and, for a Yes, either `provider_answers` (decision questions) or `workload_answer` (workload context questions). It offers `is_yes`, `answer_texts`, `provider_answers`, `workload_answer`, `answer_shape_error` (text in the wrong object for the question's `category`), `render_answer` / `render_texts` (JSON for prompts) and `quote_problem_in`, which checks each passage of a quote is verbatim inside one entry. Field access works on objects and dicts.
- **Used by:** `ai_requirement_analyzer.py`, `calculator.py`, `factor_tiering.py`, `gravity_extractor.py`, `provider_scoring.py`, `requirement_critique.py`, `requirement_linking.py`, `statements.py`; `app/backend/app/services/analysis_service.py`, `services/validation_service.py`.
- **Before you change it:**
  - Never read a provider from answer text. Prompts receive answers as JSON so the provider is always a field value.
  - `answer` is a boolean; `is_yes` is true only for `answer is True`.
  - `is_decision_question` depends on `DECISION_CATEGORY` matching the `category` in `data/questions.json`.
  - `quote_problem_in` uses the rules and messages of `evidence_check.py`; change the two together.
  - Covered by `tests/engine/test_answers.py`.

#### `src/engine/bedrock_tool.py`

- **Language:** Python 3 (boto3, botocore).
- **What it does:** `BedrockToolCaller` builds a `bedrock-runtime` client (region and model from `src/utils/aws_runtime_config.py`, adaptive botocore retries, a read timeout) and calls one forced tool through `ConverseTransport.call_tool`, passing user data separately as `guarded`. It counts Converse throttling responses process-wide through a botocore `needs-retry` hook (`throttle_count`). `chunk_by_question` and `halves` split batches without separating one question's items.
- **Used by:** `ai_requirement_analyzer.py`, `factor_tiering.py`, `provider_scoring.py`, `ai_failure.py` (for `OutputTruncated`); `app/backend/app/services/_config.py`, `services/analysis_stages.py`.
- **Before you change it:**
  - Every analysis stage AI call goes through this class; keep stage modules owning only their prompt, schema and validation.
  - `OutputTruncated` and `StructuredOutputError` are re-exported from `converse_transport.py` for callers that import them from here.
  - Throttle counting is registered only when the class creates its own client, so a test client is not counted.
  - `MAX_ITEMS_PER_CALL` keeps each call far below the output token ceiling; a cut-off is treated as a fault.
  - Covered by `tests/backend/test_analysis_stages.py` and `tests/backend/test_ai_metadata.py`.

#### `src/engine/calculator.py`

- **Language:** Python 3.
- **What it does:** The deterministic score pipeline. `calculate_factor_assessments` sums signed contributions per factor: the sign comes from `affectedFactors` in `questions.json`, and the magnitude from a user override, the factor's tier maximum for a positive No (`tier_max_no`), the factor ROC for an unvalidated Yes (`roc_unvalidated`), or the AI value, with `not_linked` contributing 0 (`_resolve_factor_impact`). `calculate_driver_difficulty` turns requirement assessments into a difficulty per driver, `calculate_driver_assessments` maps factor adjustments plus synergy bonuses onto a 0 to 100 base score using bounds from `compute_driver_bounds` and applies the difficulty penalty, and `calculate_overall_alignment` weights driver scores by priority into the readiness score and band. `driver_bound_breakdown` and `factor_effect` expose the working for the UI.
- **Used by:** `app/backend/app/services/analysis_service.py` (factor assessments, bound breakdown, `factor_effect`, `resolve_requirement_assessment`) and `services/recompute_service.py` (the full pipeline).
- **Before you change it:**
  - A contribution with no magnitude source raises `AnalysisFailed` (`no_magnitude`, `roc_unavailable`); there is no authored number to fall back on.
  - `resolve_requirement_assessment` reads a requirement's difficulty and tier only from `informing_question_scores` and `informing_question_tiers`: the highest score above 0 wins, and with no such score the requirement is not activated. The assessment's own `difficulty_level` is not read.
  - `factor_effect` is mirrored in `app/frontend/src/utils/factorEffect.ts`, `OP_MAP` in `app/frontend/src/utils/synergyConditions.ts`, and `MAX_SCORE` in `app/frontend/src/utils/readiness.ts`. `NOT_LINKED_SOURCE` is duplicated in `app/backend/app/services/accept_service.py`.
  - `compute_driver_bounds` and `driver_bound_breakdown` must stay identical in arithmetic: the UI shows the second as the working of the first.
  - Settings come from `data/model_config.json` `driver_assessment` (`difficulty_divisor`, `priority_exponent`, both required: a configuration without them raises `ValueError`; `compounding_difficulty_k` is passed in by `recompute_service.py`) and from `tierBands` in `factors.json` and `requirements.json`, which every factor and requirement passed in must carry. In `_resolve_factor_impact` the parameter named `roc_magnitude` carries the tier maximum.
  - Covered by `tests/engine/test_calculator.py`, `test_configured_scale_caps.py`, `test_factor_not_linked.py`, `test_readiness.py`, `test_static_pipeline.py`, `tests/property/test_invariants.py` and `tests/e2e/test_scenario_scores.py`.

#### `src/engine/constants.py`

- **Language:** Python 3.
- **What it does:** Holds shared constants. `DEFAULT_GUARDRAIL_VERSION` is the Bedrock guardrail version used when `BEDROCK_GUARDRAIL_VERSION` is unset. `output_token_limit()` returns the `max_tokens` for every AI call: `BEDROCK_MAX_OUTPUT_TOKENS` when it is an integer above `MIN_OUTPUT_TOKEN_LIMIT`, otherwise the minimum.
- **Used by:** `bedrock_tool.py`, `converse_transport.py`; `app/backend/app/services/validation_service.py`, `app/backend/app/settings.py`.
- **Before you change it:**
  - The configured Bedrock model must accept at least `MIN_OUTPUT_TOKEN_LIMIT` output tokens, or every call fails validation; the README states this constraint.
  - `BEDROCK_MAX_OUTPUT_TOKENS` can only raise the limit, never lower it.
  - `output_token_limit` is covered by `test_output_token_limit_can_only_be_raised` in `tests/engine/test_evidence_check.py`.

#### `src/engine/converse_transport.py`

- **Language:** Python 3 (Amazon Bedrock Converse API through a boto3 client).
- **What it does:** `ConverseTransport` is the one way the app calls a model. `call_tool` forces a tool, finds the `toolUse` block among the content blocks, checks the JSON against the schema's `required` keys and re-prompts up to `REPAIR_ATTEMPTS` times before raising `StructuredOutputError`. `call_text` returns text for chat. On first use of a model id it probes, and caches per process, which `toolChoice` mode works (tool, any, auto) and whether `temperature` is accepted. When `BEDROCK_GUARDRAIL_ID` is set, the untrusted `guarded` text goes in a `guardContent` block so only user data is scanned.
- **Used by:** `bedrock_tool.py` (analysis stages), `app/backend/app/services/validation_service.py` (answer validation, with `repair_attempts=0` and `validate=False`), `services/chat_service.py` (text mode with `system_cache_ttl`), `ai_failure.py`.
- **Before you change it:**
  - It never returns a silent default: `max_tokens` raises `OutputTruncated`, a `content_filtered` stop raises `ContentFiltered`, empty text raises `ValueError`.
  - The probe caches only real capability results; `_is_tool_choice_unsupported` and `_is_temperature_unsupported` must not match auth, throttle or network errors, or the cache is poisoned.
  - Text salvage from a plain text reply (`_extract_json`) happens only in auto mode.
  - Never log message bodies; failure logs carry model, error type and a short detail.
  - Covered by `tests/engine/test_converse_transport.py`; `tests/backend/conftest.py` stubs it.

#### `src/engine/driver_weights.py`

- **Language:** Python 3.
- **What it does:** `factor_weights(driver)` reads a driver's `factorWeights` from `drivers.json` and returns `{factor_id: weight}` as floats. The keys are the factors that feed the driver.
- **Used by:** `calculator.py`, `app/backend/app/services/analysis_service.py`.
- **Before you change it:**
  - The frontend mirrors it in `app/frontend/src/utils/driverWeights.ts`; change both together.
  - The shape of `factorWeights` (`{weight, rationale}`) is validated in `app/backend/app/config_validation.py`.
  - Covered by `tests/engine/test_driver_weights.py`.

#### `src/engine/evidence_check.py`

- **Language:** Python 3 (`re`).
- **What it does:** Checks in code that a quote an AI returns is really in the user's answer. `normalise` reduces text to lower-case words; `quote_in_text` accepts a quote when every passage (split at `...` or the ellipsis character) is a contiguous run of at least `MIN_QUOTE_WORDS` words in the answer, and also accepts whole sentences stitched together. `quote_problem` returns one of the `QUOTE_*` messages explaining a failure, worded so a retry can fix it. `split_passages` returns a quote's passages.
- **Used by:** `answers.py`, `factor_tiering.py` (a single passage may be any length), `provider_scoring.py`; `app/backend/app/services/validation_service.py`.
- **Before you change it:**
  - The `QUOTE_*` texts reach logs and retry prompts, so they must never contain answer text.
  - `answers.quote_problem_in` imports the private `_ELLIPSIS` pattern; keep its name.
  - Loosening the match lets fabricated evidence through every stage at once.
  - Covered by `tests/engine/test_evidence_check.py`.

#### `src/engine/factor_criteria.py`

- **Language:** Python 3 (Markdown parsing with `re`).
- **What it does:** Splits a factor knowledge file (`data/knowledge/factors/<F>.md`) into numbered linking criteria (`C1`, `C2`, ...). Sources are the Magnitude Test tier rows, each `;` item of their resolve cell, the Example Responses and the Organisational Knowledge examples. Each criterion is split at the uppercase word `AND` into a primary fact and secondary facts. `example_bullets` returns the shipped and organisational examples per tier with HTML comments removed; `render` formats criteria for the prompt.
- **Used by:** `factor_tiering.py`, `factor_no_magnitude.py`.
- **Before you change it:**
  - Only uppercase `AND` splits a criterion; a lower-case "and" stays inside a fact. Knowledge authors rely on this.
  - The parser depends on the headings `## Magnitude Test`, `## Example Responses`, `## Organisational Knowledge` and `### Large` / `### Medium` / `### Small`, and on table rows starting `| **Large** |`. Changing the knowledge file layout needs a change here.
  - `example_bullets` also drives the ROC count, so a parsing change moves unvalidated factor magnitudes.
  - Covered by `tests/backend/test_factor_secondary.py` and `tests/backend/test_factor_org_knowledge.py`.

#### `src/engine/factor_impact.py`

- **Language:** Python 3.
- **What it does:** Reads a question's `affectedFactors` from `questions.json`. `linked_factor_ids` lists the factors a question links to, `answer_signs(question, "yes" | "no")` returns `+1` or `-1` per factor (neutral links omitted), and `tier_for(magnitude, tier_bands)` names the tier whose band holds a magnitude.
- **Used by:** `calculator.py`, `factor_tiering.py`, `app/backend/app/services/analysis_service.py`.
- **Before you change it:**
  - Config supplies only the direction (`increase`, `decrease`, `neutral`); the magnitude always comes from the analysis or the user.
  - An unknown impact word and a magnitude outside every band raise `ValueError` on purpose.
  - No test file imports it directly; it is exercised through `tests/engine/test_calculator.py`.

#### `src/engine/factor_no_magnitude.py`

- **Language:** Python 3.
- **What it does:** Computes the Rank-Order-Centroid (ROC) magnitude for an unvalidated Yes on a factor. It counts the factor's example bullets per tier (`factor_criteria.example_bullets`), ranks the tiers by count (ties go to the stronger tier), applies `ROC_WEIGHTS` to each tier's band midpoint from `tierBands`, and rounds half to even into 0 to 10. `roc_magnitude_breakdown` returns the full working and equation for the UI.
- **Used by:** `calculator.py`, `unvalidated.py` (which imports `ROC_WEIGHTS`, `_round_half_even` and `tier_midpoints_from_bands`).
- **Before you change it:**
  - Despite the module name, a positive No uses the factor's tier maximum in `calculator.py`; this module sizes only the unvalidated Yes.
  - It runs at request time against the live knowledge markdown, so editing examples changes the magnitude.
  - The result is unsigned; the caller applies the authored sign.
  - Covered by `tests/engine/test_factor_no_magnitude.py` and `tests/backend/test_factor_org_knowledge.py`.

#### `src/engine/factor_tiering.py`

- **Language:** Python 3 (prompt text for Amazon Bedrock).
- **What it does:** The factor tiering analysis stage. `collect_pairs` makes a candidate (question, factor) pair for each validated Yes with detail and each factor with a non-neutral yes impact; `batch_by_factor` groups them into one call per factor. The model judges `link_valid`, ranks and selects numbered statements, names a criterion and quotes the words each fact rests on. `validate` checks the statement numbers, that the criterion belongs to the factor and its tier matches, that quotes are verbatim (`evidence_check`, passages joined with "..."), and refuses links whose own relation labels are not `SUPPORTS`; values are clamped into `tierBands` and placed. `run_batch` retries failed checks up to `content_attempts()`, each retry listing what the previous attempt failed (or why it could not be used), splits on a cut-off and returns a `StageResult`; `metadata` builds the stage's `ai_metadata` entry.
- **Used by:** `app/backend/app/services/analysis_stages.py` (runs the batches in parallel); `tests/ai/analysis/judge.py` reads `FACTOR_RULES` and `FACTOR_BALANCE_RULES`.
- **Before you change it:**
  - `FACTOR_RULES` and `FACTOR_BALANCE_RULES` must stay word for word identical except for the rules listed in `tests/backend/test_factor_prompts.py`; both use `LINK_TEST` verbatim.
  - Factors with `assessmentType` `cross_provider_balance` in `factors.json` use the balance prompt and see every target provider.
  - The value shape (`tier`, `value`, `rationale`, `link_rationale`, `not_linked`) is read by `calculator._resolve_factor_impact` and Review and Adjust.
  - Retry feedback is appended to the trusted prompt only; user data stays in `guarded`.
  - Covered by `tests/backend/test_analysis_stages.py`, `test_factor_secondary.py`, `test_prompt_rule_numbering.py`, `tests/engine/test_stage_prompts.py`.

#### `src/engine/gravity_extractor.py`

- **Language:** Python 3.
- **What it does:** Turns gravity question answers into weighted gravity per provider and driver. For each Yes on a question with `providerGravity.extracts_provider`, it reads the providers from `provider_answers`, scores each (question, provider) link with `resolve_link_score` (user override, then AI score clamped to its tier band, then ROC for an unvalidated link), and adds `score x (driver priority / total priority) x gravity.scale` to every driver in `affected_drivers`. Inverted (concentration-risk) questions send the named provider's score to every other target. Each point is added by `_add_gravity_point`, which takes the provider, driver id, driver list, weighted gravity, question id, question, rationale and priority as separate arguments, plus optional formula, sources, requirement ids and `score_info`. `extract_comprehensive_gravity` takes no requirement assessments; requirement difficulty is not part of gravity. It also validates target platform ids (`_require_target_platforms`), defines `SCALE_MAX`, reads the configured gravity section (`gravity_config`, `tier_bands`), and computes `max_possible_gravity`.
- **Used by:** `provider_analyzer.py`, `provider_gravity_summary.py`, `provider_scorer.py`, `provider_scoring.py`; `app/backend/app/services/analysis_service.py`, `services/analysis_stages.py`, `services/chat_service.py`, `app/backend/app/config_validation.py` and `app/backend/app/models/requests.py` (both read `SCALE_MAX`).
- **Before you change it:**
  - A validated link without an AI score raises `AnalysisFailed` (`no_ai_score`); a question with no tiered constraints for ROC raises `roc_unavailable`.
  - The current provider creates gravity even when it is not a target (`recognised_providers`), for migration complexity.
  - `provider_answers` keys and the current provider become provider ids by the id rule (`_normalize_provider_reference`), the same rule as `providerIdFromName` in `app/frontend/src/utils/providerMatching.ts`.
  - Settings: `data/model_config.json` `gravity.scale` and `gravity.tier_bands`. `gravity_config` raises `ValueError` when the configuration passed has no gravity scale or tier bands.
  - The source record fields (`score`, `tier`, `score_source`, `scored_provider`, `inverted`) are read by `lead_robustness.py`, `provider_scorer.py`, `provider_gravity_summary.py` and the UI.
  - Covered by `tests/engine/test_provider_analyzer.py`, `test_current_provider_gravity.py`, `test_configured_scale_caps.py`, `tests/backend/test_target_platforms.py`.

#### `src/engine/lead_robustness.py`

- **Language:** Python 3 (NumPy).
- **What it does:** Measures how solid the highest-gravity provider's lead is. `analyse_lead` regroups gravity sources into links, then runs rank acceptability analysis (SMAA-2): every AI score is drawn uniformly within its tier band `DRAW_COUNT` times, seeded by `draw_seed` from the workload's name, and the share of draws each provider leads is its acceptability. It also runs leave-one-out on each answer to find the answers the lead depends on, and classifies ties (`move_together`, `within_margin`, `lean`, `no_cause`). `gravity_spread` reports each provider's share of total gravity against an equal share.
- **Used by:** `provider_gravity_summary.py`.
- **Before you change it:**
  - Only `ai_provider_score` links inside a known band vary; user and ROC scores stay fixed.
  - `draw_seed` is the first `SEED_BYTES` (4) of the SHA-256 of the trimmed workload name, so the same workload always draws the same scores and the seed is an exact JavaScript number in the result. The name is set once, on Workload Context, and reaches `analyse_lead` through `analyze_provider_fit` and `summarise_provider_gravity` (`workload_name`). The result is stored with the analysis so a saved report never changes.
  - The firm-lead threshold is `gravity.firm_lead_threshold` in `data/model_config.json`.
  - Covered by `tests/engine/test_lead_robustness.py` and `tests/e2e/test_scenarios.py`.

#### `src/engine/placement.py`

- **Language:** Python 3.
- **What it does:** Keeps an AI score inside the part of a tier band the model stated. `placement_range(band, placement)` splits a band into overlapping low, middle and high parts, and `place(score, band, placement)` clamps a score into that part and reports whether it moved. An invalid placement clamps to the whole band.
- **Used by:** `ai_requirement_analyzer.py`, `factor_tiering.py`, `provider_scoring.py`.
- **Before you change it:**
  - `PLACEMENTS` is also the enum in each stage's tool schema; keep them the same.
  - Narrow bands (under 3 wide) pin low and high to the ends; the docstring examples describe the split.
  - Covered by `tests/engine/test_placement.py`.

#### `src/engine/priority_scale.py`

- **Language:** Python 3.
- **What it does:** Reads the driver priority scale from `drivers.json` `priorityRange`. `priority_range(drivers)` returns the `(min, max)` of the first driver that sets one and raises `ValueError` when none does, and `priority_max(drivers)` returns its top. The readiness weight divides a driver's priority by that top.
- **Used by:** `calculator.py`, `app/backend/app/services/analysis_service.py`, `services/chat_service.py`, `services/audit_report.py`.
- **Before you change it:**
  - The frontend mirrors it in `app/frontend/src/utils/priorityScale.ts`; change both together.
  - Config validation (`app/backend/app/config_validation.py`) requires every driver to have the same range with `min` at least 1, so the code reads only the first driver.
  - Covered by `tests/engine/test_priority_scale.py`.

#### `src/engine/provider_analyzer.py`

- **Language:** Python 3.
- **What it does:** The entry point for provider analysis. It defines only `analyze_provider_fit`, which validates targets, extracts gravity (`gravity_extractor.extract_comprehensive_gravity`), ranks providers (`provider_scorer.calculate_provider_fit`), builds the summary (`provider_gravity_summary.summarise_provider_gravity`) and sets `gravity_max_possible`. It takes no requirement definitions or assessments: requirement difficulty reaches readiness, not gravity.
- **Used by:** `app/backend/app/services/recompute_service.py`.
- **Before you change it:**
  - Import the models and helpers from the modules that define them (`provider_models.py`, `gravity_extractor.py`, `provider_scorer.py`, `provider_gravity_summary.py`); this module does not re-export them.
  - It returns a `ProviderGravitySummary`; the response models read its fields.
  - Covered by `tests/backend/test_target_platforms.py`, `tests/engine/test_current_provider_gravity.py`, `tests/engine/test_lead_robustness.py`.

#### `src/engine/provider_gravity_summary.py`

- **Language:** Python 3.
- **What it does:** Builds what the Findings Summary shows about gravity. `summarise_provider_gravity` runs `lead_robustness.analyse_lead` and `gravity_spread`, names the single leader (or lists tied providers in `equivalent_candidates`), and, when there is a current provider, computes migration complexity. `_calculate_migration_complexity` combines `(100 - readiness)` with the current provider's leaving-cost gravity from questions flagged `influencesMigrationComplexity`, normalised against the fixed maximum from `leaving_cost_maximum_breakdown`, and bands the result as low, medium or high.
- **Used by:** `provider_analyzer.py`.
- **Before you change it:**
  - Settings: `data/model_config.json` `migration_complexity` (`portability_weight`, `gravity_weight`, `bands`) and `gravity`. A configuration without them raises `ValueError`.
  - The `complexity_details` dict (formula, sources, maximum rows) feeds the "How are leaving costs calculated?" panel; keep its keys.
  - `leaving_cost_maximum_breakdown` reads each driver's priority from the request, as `gravity_extractor._add_link` does; request validation gives every configured driver one.
  - Covered by `tests/engine/test_provider_analyzer.py` and `tests/engine/test_static_pipeline.py`.

#### `src/engine/provider_models.py`

- **Language:** Python 3 (`dataclasses`).
- **What it does:** Defines the provider analysis dataclasses: `ProviderGravity`, `ProviderFitScore` (scores, strengths, considerations, `gravity_details`, `risk_sources`) and `ProviderGravitySummary` (leader, current provider, migration complexity, rankings, tied candidates, lead robustness, gravity spread, `gravity_max_possible`). They hold data only and have no methods.
- **Used by:** `provider_analyzer.py`, `provider_gravity_summary.py`, `provider_scorer.py`.
- **Before you change it:**
  - `highest_gravity_provider` is `None` both when no provider has gravity and when providers tie; callers must check `equivalent_candidates`.
  - Field changes reach the backend response models and the frontend; check `app/backend/app/models/responses.py`.
  - Covered by `tests/engine/test_provider_analyzer.py`.

#### `src/engine/provider_names.py`

- **Language:** Python 3.
- **What it does:** `provider_display_name(provider, labels)` returns the workload's name for a provider from `provider_labels` (set on Workload Context). It returns the provider id when no name is given, which happens when the engine is called directly outside a request.
- **Used by:** `provider_scorer.py`, `app/backend/app/services/chat_service.py`, `services/audit_report.py`.
- **Before you change it:**
  - It does not read the provider list in config; display names come only from the workload.
  - No test file imports it directly.

#### `src/engine/provider_scorer.py`

- **Language:** Python 3.
- **What it does:** `calculate_provider_fit` takes the provider gravity (no requirement definitions or assessments) and ranks the target providers by total gravity and builds each provider's benefit lines and risk records. Risks are of three kinds: `own` (Lock-in Avoidance, `is_risk` or negative sources), `concentration` (an inverted answer named this provider) and `missing_gravity` (another provider has gravity on a driver where this one has none). `_risk_lines` turns the records into the plain summary lines.
- **Used by:** `provider_analyzer.py`.
- **Before you change it:**
  - A driver whose `gravityIsRisk` is true in `data/drivers.json` (Vendor Lock-in Avoidance in the shipped configuration) has all its gravity reported as a risk, and is left out of the missing-gravity lines.
  - Sorting uses `(-total_score, provider)` so equal scores do not depend on request order.
  - Missing-gravity summaries come from keyword matching on the configured rationale (`_MISSING_GRAVITY_SUMMARIES`).
  - `app/frontend/src/utils/driverRisks.ts` reads the `risk_sources` records; keep their keys.
  - Covered by `tests/engine/test_provider_analyzer.py` and `tests/backend/test_target_platforms.py`.

#### `src/engine/provider_scoring.py`

- **Language:** Python 3 (prompt text for Amazon Bedrock).
- **What it does:** The AI gravity scoring stage. `collect_items` builds a `ProviderItem` for each gravity answer and named provider whose tier Pass 1 validated; unvalidated links are left for ROC. `batch_by_category` groups items by the question's configured group. The model returns an `evidence_quote`, tier, placement and score per link; `validate` checks the quote is in that provider's own text, keeps the Pass 1 tier and clamps and places the score in the band from `gravity.tier_bands`. `run_batch` retries failed checks up to `content_attempts()`, each retry listing what the previous attempt failed (or why it could not be used), splits on a cut-off, and returns a `ScoringResult`; `metadata` builds the `ai_metadata` entry.
- **Used by:** `app/backend/app/services/analysis_stages.py`; `tests/ai/analysis/judge.py` reads `GRAVITY_RULES`.
- **Before you change it:**
  - The tool schema's score range and the prompt's stated band both come from the configured `gravity.tier_bands`; keep them aligned with `gravity_extractor.tier_bands`.
  - Results are keyed `(question_id, provider)`, the same keys `gravity_extractor.resolve_link_score` reads as `ai_scores`.
  - `QUOTE_MAX_CHARS` and `RATIONALE_MAX_CHARS` are stated in the prompt and never enforced by truncation.
  - Covered by `tests/backend/test_analysis_stages.py`, `test_prompt_rule_numbering.py`, `tests/engine/test_stage_prompts.py`, `test_configured_scale_caps.py`.

#### `src/engine/raw_output_log.py`

- **Language:** Python 3.
- **What it does:** Debug-only logging of the raw AI output behind a failed check. `log_raw_output(stage, attempt, raw, failures)` writes one `ai_raw_output` line (stage, attempt, the failed checks, the output capped at `RAW_OUTPUT_LOG_CHARS`) when `raw_output_logging_on()` reads `LOG_RAW_MODEL_OUTPUT` as true.
- **Used by:** `factor_tiering.py` and `provider_scoring.py` (every attempt that leaves an item failing), `requirement_critique.py` (link proposals that fail verification, and pass 2 outputs that fail a check or break the contract).
- **Before you change it:**
  - The output quotes the user's answers: nothing is logged unless the switch is on, and the stack keeps it off unless `deploy.py --log-raw-model-output` is passed.
  - `TRUE_VALUES` matches what the backend's `Settings` reads as true for the same variable.
  - Covered by `tests/engine/test_raw_output_log.py`.

#### `src/engine/readiness.py`

- **Language:** Python 3.
- **What it does:** Reads the Workload Readiness bands from the `readiness` section of the model configuration it is given (`model_config.json` in the analysis's configuration). `band_for(score, model_config)` returns the first band whose `min` the rounded score reaches, `interpretation` returns its name, and `readiness_summary` returns the score's band plus every band for the API. `shown` rounds the score to `SCORE_DECIMALS` before any band is chosen.
- **Used by:** `calculator.py`, `app/backend/app/services/analysis_service.py`.
- **Before you change it:**
  - Bands are listed highest `min` first; `band_for` depends on that order.
  - Rounding before banding keeps the shown number and its band in agreement; the UI (`app/frontend/src/utils/readiness.ts`) reads bands from the result and holds no thresholds.
  - Every function takes the model configuration and reads no file: a configuration without `readiness.bands` raises `ValueError` (configuration validation requires the section, so a loaded configuration always has it). Tests and the AI evals pass the `data/model_config.json` they test with.
  - Covered by `tests/engine/test_readiness.py`.

#### `src/engine/requirement_critique.py`

- **Language:** Python 3 (`concurrent.futures`).
- **What it does:** Runs the two-pass requirement analysis. Pass 1 (`CritiqueRunner.propose`) makes one link call per requirement in a thread pool and keeps links whose quote is verbatim; `_propose_one` retries a link whose quote fails (up to `content_attempts()`, the failures listed) and keeps a link verified on any attempt. Pass 2 sends one call with the proposed links; `keep_valid` drops links that are not proposed, have no critique or are judged invalid, and the analyzer's `validate` then applies every evidence check. `run` retries Pass 2 up to `content_attempts()` while the retry fits the stage budget, and `merge_link_assessments` records why each Yes answer is or is not linked to each requirement.
- **Used by:** `ai_requirement_analyzer.py` (it receives that module as `ra`).
- **Before you change it:**
  - It depends on private helpers of `ai_requirement_analyzer.py`; keep the two in step.
  - A failed Pass 1 link call fails the stage: an unchecked requirement must never read as "does not apply".
  - The parallel cap is `REQUIREMENT_PARALLEL` (`requirement_linking.parallel_cap`).
  - Covered by `tests/engine/test_requirement_critique.py`.

#### `src/engine/requirement_linking.py`

- **Language:** Python 3 (prompt text for Amazon Bedrock).
- **What it does:** Holds Pass 1 of the requirement analysis for one requirement: the `LINK_RULES` prompt, `link_schema`, `link_prompt` (instructions plus guarded requirement and answers), `linked_answers` (links that apply and whose quote passes `answers.quote_problem_in`), `call_link` and `parallel_cap`. Each answer gets one entry with `activation_quote`, `condition_met`, `applies` and `justification`.
- **Used by:** `requirement_critique.py`.
- **Before you change it:**
  - `LINK_RULES` must stay in step with `ai_requirement_analyzer.REQUIREMENT_RULES`; Pass 2 re-checks the same scope and fabrication rules blind.
  - `call_link` does not retry: botocore has already retried, and only the exception type is logged because errors can carry answer text.
  - Covered by `tests/engine/test_requirement_critique.py`, `tests/engine/test_stage_prompts.py`, `tests/backend/test_prompt_rule_numbering.py`.

#### `src/engine/statements.py`

- **Language:** Python 3 (`re`, `json`).
- **What it does:** Splits a response into numbered statements (whole sentences, with line breaks also ending one) so the factor stage cites statement numbers and code builds the evidence text. `number_statements` numbers across all entries of a pair, `render_numbered` renders them as JSON (listing every target provider for cross-provider factors), `evidence_text` joins the selected statements, and `selection_problem` checks the model's ranked and selected numbers.
- **Used by:** `factor_tiering.py`.
- **Before you change it:**
  - Changing `_SENTENCE_BREAK` changes statement numbers, so stored citations and retry feedback refer to different text.
  - `selection_is_top_of_ranking` is a warning only and must not fail a pair.
  - Problem messages carry no answer words.
  - Covered by `tests/engine/test_statements.py`.

#### `src/engine/unvalidated.py`

- **Language:** Python 3.
- **What it does:** Handles answers Pass 1 did not validate. `is_validated` and `provider_tier` say whether an answer, or one provider entry, has a resolved tier. `count_constraint_tiers` counts `**Synopsis**` entries under each `### <Tier> Constraints` heading of a question knowledge file, and `roc_on_bands` / `question_roc` turn those counts into an ROC score and tier on given bands, returned as a `RocResult` with its equation and rationale.
- **Used by:** `ai_requirement_analyzer.py`, `calculator.py`, `factor_tiering.py`, `gravity_extractor.py`.
- **Before you change it:**
  - ROC does not read the answer, so every unvalidated answer to a question gets the same tier and score.
  - The parsing depends on the question knowledge file headings and the `**Synopsis**` marker.
  - It reuses `ROC_WEIGHTS` and the rounding from `factor_no_magnitude.py`; change the method in one place.
  - Covered by `tests/engine/test_requirement_validation.py`, `tests/engine/test_provider_analyzer.py`, `tests/backend/test_target_platforms.py`.

### `src/models/`

#### `src/models/__init__.py`

- **Language:** Python 3.
- **What it does:** Marks `src/models` as a package. It holds only a docstring.
- **Used by:** `src.models.schema` imports.
- **Before you change it:**
  - Keep it free of imports.

#### `src/models/schema.py`

- **Language:** Python 3 (`dataclasses`, `enum`).
- **What it does:** Defines the engine's core data types: `OperatingModel`, `QuestionResponse` (boolean `answer`, `provider_answers`, `workload_answer`, `severity_tier`, `provider_tiers`), `FactorAssessment`, `DriverAssessment` (score plus every scoring intermediate), `ExistingCloudFootprint`, `WorkloadContext`, `DriverContribution` and `AlignmentCalculationResult`. `calculator.py` returns its factor, driver and overall results as `FactorAssessment`, `DriverAssessment` and `AlignmentCalculationResult`.
- **Used by:** `calculator.py`, `app/backend/app/services/analysis_service.py` (builds `QuestionResponse` and `WorkloadContext` from the request).
- **Before you change it:**
  - `OperatingModel` values match `OperatingModel` in `app/frontend/src/types/contracts.ts`.
  - `DriverAssessment` intermediate fields (`base_score`, `difficulty_impact`, `difficulty_divisor`, `driver_min`, `driver_max`, `synergy_bonus`) have no defaults; every constructor passes the scoring working that Results shows.
  - Covered by `tests/engine/test_calculator.py`, `test_priority_scale.py`, `test_readiness.py`, `test_static_pipeline.py`.

### `src/utils/`

#### `src/utils/__init__.py`

- **Language:** Python 3.
- **What it does:** Marks `src/utils` as a package. It holds only a docstring.
- **Used by:** `src.utils.*` imports.
- **Before you change it:**
  - Keep it free of imports.

#### `src/utils/analysis_budget.py`

- **Language:** Python 3.
- **What it does:** Derives every analysis time limit from `ANALYSIS_TIMEOUT_S`, the worker Lambda timeout. `default_stage_budget_s` is the timeout minus `FINISH_RESERVE_S`, `job_deadline_s` adds `DISPATCH_GRACE_S`, and `AnalysisRun.starting_now(remaining_s, progress)` fixes a monotonic deadline for the AI stages from the Lambda's remaining time and carries a progress callback.
- **Used by:** `ai_requirement_analyzer.py`, `app/backend/app/services/analysis_service.py`, `services/analysis_stages.py`, `services/job_service.py`; `bedrock_tool.py` refers to it for its read timeout.
- **Before you change it:**
  - `ANALYSIS_TIMEOUT_S` is set by `app/infrastructure/cloudformation.yaml` from the same parameter as the Lambda timeout; keep them one setting.
  - Per-call read timeouts (`bedrock_tool.STAGE_READ_TIMEOUT_S`, `ai_requirement_analyzer.READ_TIMEOUT_S`) must stay inside the stage budget.
  - The finish reserve lets the worker record its own outcome before it is killed.
  - Covered by `tests/backend/test_job_deadline.py`.

#### `src/utils/aws_runtime_config.py`

- **Language:** Python 3 (boto3).
- **What it does:** `resolve_aws_region` returns the explicit region, else `AWS_REGION`, `AWS_DEFAULT_REGION` or the boto3 session region. `resolve_bedrock_model_id` returns the explicit model id or `BEDROCK_MODEL_ID`. Both raise `RuntimeError` when nothing is set.
- **Used by:** `bedrock_tool.py`; `app/backend/app/services/chat_service.py`, `services/validation_service.py`, `services/job_service.py`, `services/job_payload_store.py`, `services/run_record.py`; the AI eval tools under `tests/ai/`.
- **Before you change it:**
  - There is deliberately no default region or model: a missing setting fails loudly rather than calling an unintended region or model.

---

## Deployment, infrastructure and tools

These files deploy the app to an AWS account, remove it, run it on a developer machine, and check its configuration. Every script is in `scripts/` and is Python 3; the lifecycle scripts use only the standard library and call the AWS CLI, pip, npm and git as subprocesses, so they run the same on Windows, macOS and Linux. The AWS resources are defined in one CloudFormation template in `app/infrastructure/`. `scripts/mpa_lifecycle.py` holds the pieces shared by `deploy.py`, `cleanup.py`, `build_layer.py` and `run_local.py`.

### `app/infrastructure/`

#### `app/infrastructure/cloudformation.yaml`

- **Language:** AWS CloudFormation template (YAML).
- **What it does:** Defines every AWS resource of one stack: a KMS key, four S3 buckets (logs, config, results, frontend) with TLS-only bucket policies, a CloudFront distribution with an origin access control and a security-headers policy (including the CSP), a Bedrock guardrail, the Lambda execution role, the WeasyPrint layer, the API Lambda (`app.main.handler`, Python 3.13), a DynamoDB table for analysis jobs, log groups, an API Gateway HTTP API with a `$default` route and an unauthenticated `OPTIONS /{proxy+}` preflight route, and, when `EnableAuth` is `'true'`, a Cognito user pool, domain, app client, `model-admins` group and JWT authorizer. The `BedrockModel` parameter (a Claude Sonnet, Claude Opus or GPT model id, default `anthropic.claude-sonnet-4-6`) is the model; the `RegionConfiguration` mapping gives each region its inference-profile prefix and bucket-name suffix, and the Lambda's `BEDROCK_MODEL_ID` is `<prefix>.<model>`, or `global.<model>` in global mode. The Bedrock IAM policy allows the three model families. A `Rules` assertion blocks `InferenceMode=global` unless `GlobalInferenceAcknowledged` is `'true'`. `Outputs` publish the URLs, bucket names, distribution id and Cognito values.
- **Used by:** `scripts/deploy.py` (package and deploy); outputs read by `scripts/deploy.py` and `scripts/cleanup.py`; checked by `tests/infrastructure/test_template.py`, `tests/lifecycle/test_deploy.py` (`test_the_template_attaches_the_layer_by_its_object_version`) and `tests/backend/test_knowledge_org_template.py` (`test_the_lambda_cannot_read_knowledge_from_the_config_bucket`).
- **Before you change it:**
  - `tests/infrastructure/test_template.py` asserts exact text in this file (for example `AUTH_ENABLED: !Ref EnableAuth`, the `RegionConfiguration` rows, the `BedrockModel` allowed pattern and the Bedrock policy's model families, `UserPoolTier: ESSENTIALS`, the CSP endpoints built from `${AWS::Region}`). Restructuring those blocks fails those tests even when the template is valid.
  - The Lambda environment variables (`CONFIG_BUCKET`, `JOBS_TABLE`, `RESULTS_BUCKET`, `JOB_TTL_SECONDS`, `BEDROCK_GUARDRAIL_ID`, `ANALYSIS_TIMEOUT_S`, `APP_VERSION`, `FONTCONFIG_PATH` and others) are read by `app/backend/app/settings.py`, `src/utils/analysis_budget.py` and `app/backend/app/services/run_record.py`. Rename them on both sides together.
  - IAM is scoped to exact keys and actions: the config bucket allows `GetObject` only on `base/*.json` and `config-overrides.json` and `PutObject` only on `config-overrides.json`, the results bucket only under `requests/` and `results/`. A new S3 key used by the backend needs a policy change here.
  - `AnalysisTimeoutSeconds` sets both the Lambda `Timeout` and `ANALYSIS_TIMEOUT_S`; the app derives its AI budget and job deadline from it in `src/utils/analysis_budget.py`.
  - The config and frontend buckets require `AccessControl: Private`, and the results bucket has none on purpose: the comments explain that adding or removing it on a deployed bucket makes CloudFormation call `PutBucketAcl`, which an ACL-disabled bucket rejects.

### `app/layers/weasyprint/`

#### `app/layers/weasyprint/buildspec.yml`

- **Language:** AWS CodeBuild buildspec (YAML with Bash commands), run on Amazon Linux 2023.
- **What it does:** Installs Pango, fontconfig and the Liberation fonts with `dnf`, copies each library WeasyPrint opens and everything they link to (except the C runtime) into `layer/lib`, copies the Liberation Sans and Liberation Mono fonts into `layer/fonts` with a `fonts.conf`, writes `VERSIONS.txt`, `LICENSES.txt` and each package's licence files, zips the layer and uploads it to `$LAYER_S3_URI`. Lambda mounts the layer at `/opt`, and the template sets `FONTCONFIG_PATH=/opt/fonts`.
- **Used by:** Loaded by `scripts/build_layer.py`, which sends its text as the CodeBuild project's buildspec and sets `LAYER_S3_URI`.
- **Before you change it:**
  - Any edit changes the hash in `layer_key`, so the next deploy builds a new layer (a CodeBuild run of several minutes).
  - The Python packages (`weasyprint`, `jinja2`) are not here; they come from `app/backend/requirements.txt` as manylinux wheels.
  - The build fails on purpose if a library is missing, the font count is not the expected number, or a file has no package or licence. Adding a font family means updating the `find` pattern and the font-count check together.
  - Only the font families the audit PDF stylesheet uses are included; a new font in the stylesheet needs to be added here.

### `scripts/`

#### `scripts/mpa_lifecycle.py`

- **Language:** Python 3 (standard library only).
- **What it does:** Defines what the lifecycle scripts share: the supported-region table `REGIONS` (geography, Bedrock inference-profile prefix and bucket-name suffix per region), the supported model families `MODEL_FAMILIES` and `MODEL_PATTERN`, the models proven with the evals `TESTED_MODELS` with the default `DEFAULT_MODEL`, `inference_profile` (the profile id for a model in a region, regional or global), `validate_model` (rejects a model outside the families) and `model_tested_note` (marks a model the evals have not proven), argument helpers (`split_positionals`, `option_value`, `validate_target`), and the `AwsCli` wrapper that adds `--region`, `--no-cli-pager` and `--profile` to every `aws` call. It also names the deployment artifact bucket (`deployment_bucket_name`), reads and writes its tags, versioning and lifecycle rule (`bucket_tags`, `ensure_bucket_versioning`, `object_version`, `bucket_region`), asks for typed confirmations (`confirm_exact`) and turns a `LifecycleError` into `ERROR: <message>` with exit code 1 (`run_main`). It also holds the Lambda's Python version and wheel platforms (`LAMBDA_PYTHON_VERSION`, `LAMBDA_WHEEL_PLATFORMS`), which `deploy.py` installs with and `lock_requirements.py` resolves with.
- **Used by:** `scripts/deploy.py`, `scripts/cleanup.py`, `scripts/build_layer.py`, `scripts/run_local.py`, `scripts/lock_requirements.py`; `tests/lifecycle/conftest.py` imports it directly.
- **Before you change it:**
  - `REGIONS` must match the `RegionConfiguration` mapping in `app/infrastructure/cloudformation.yaml` and `EXPECTED_REGIONS` in `tests/infrastructure/test_template.py`. Adding a region means changing all three.
  - `MODEL_PATTERN` must be the same text as the `BedrockModel` `AllowedPattern`, and `MODEL_FAMILIES` the same families as the Bedrock IAM policy, in `app/infrastructure/cloudformation.yaml`; `TESTED_MODELS` must match the README's Models tested table, and every tested model must be in a family. `tests/infrastructure/test_template.py` checks all of these. A new version in a family needs no change; a model proven by the evals is added to `TESTED_MODELS` and the README table together.
  - Commands run through a `Runner` callable (`subprocess_runner` in normal use). Tests replace it with `FakeRunner` from `tests/lifecycle/conftest.py`, so keep every AWS call going through `AwsCli` and the injected runner.
  - Subprocesses get argument lists, never a shell string. Keep it that way: it is what makes the scripts work the same on Windows, macOS and Linux.
  - `DEPLOYMENT_BUCKET_TAG` (`mpa:stack`) is how `cleanup.py` decides the artifact bucket belongs to a stack. If you change it, `cleanup.py` does not recognise buckets tagged with the current key and keeps them.
  - `validate_target` accepts only the `dev` environment and checks the stack prefix against `STACK_PREFIX_PATTERN`; bucket names are built from that prefix, so loosening the pattern can produce invalid S3 names.

#### `scripts/deploy.py`

- **Language:** Python 3 (standard library only), driving the AWS CLI v2, pip, npm and git.
- **What it does:** Deploys one stack in seven steps. Before any AWS change it parses and checks the flags, finds `aws`, `node` and `npm` (Node.js 24.15 or newer), resolves the caller identity, prints a summary, asks for a typed confirmation when public (unauthenticated) mode is requested, and checks that the Bedrock inference profile exists (`prepare`). It then packages the Lambda with Linux wheels for Python 3.13 (`LAMBDA_WHEEL_PLATFORMS`: `manylinux2014_x86_64`, then `manylinux_2_28_x86_64` for a package with no such wheel) plus `app/backend/app`, `app/backend/prompts`, `src` and `data`; creates or reuses the private, encrypted, tagged and versioned artifact bucket (a new bucket is waited for with `s3api wait bucket-exists` before it is configured); makes sure the WeasyPrint layer zip exists (`build_layer.ensure_layer`); runs `cloudformation package` and `cloudformation deploy` with the stack parameters; uploads the configuration files; reads the stack outputs; creates or re-invites the Cognito login user; builds the frontend against the stack's API and Cognito outputs and uploads it; and invalidates CloudFront. The upload right after `cloudformation deploy` sends `CONFIG_UPLOAD_FILES` from `data/` to the config bucket under `CONFIG_BASE_PREFIX` (`base/`); it never writes `config-overrides.json`.
- **Used by:** Entry point (`python scripts/deploy.py ...`). Tested by `tests/lifecycle/test_deploy.py`.
- **Before you change it:**
  - No AWS mutation may happen before `prepare` returns. `tests/lifecycle/test_deploy.py` asserts this (`test_no_mutation_before_identity_and_bedrock_preflight`).
  - The `--parameter-overrides` in `deploy_stack` must match the `Parameters` block of `app/infrastructure/cloudformation.yaml`. `WeasyPrintLayerObjectVersion` has no default and is always passed, so a rebuilt layer zip (new S3 version id) becomes a new layer version; `mpa_lifecycle.object_version` stops the deploy with a `LifecycleError` when the zip has no version id.
  - `read_outputs` and `stack_output` read output keys by name (`ApiGatewayURL`, `FrontendBucketName`, `CloudFrontDistributionId`, `CognitoClientId` and others). Renaming an output in the template breaks deployment.
  - `CONFIG_UPLOAD_FILES` must equal `BASE_FILES` and `CONFIG_BASE_PREFIX` must equal `BASE_PREFIX` in `app/backend/app/config_loader.py`, and every `data/*.json` must be in the list; `test_config_upload_list_is_the_base_the_api_reads` checks this.
  - `app_version` passes the short git commit (with `-dirty` for local changes) as `AppVersion`; `app/backend/app/services/run_record.py` reads it from the `APP_VERSION` environment variable.

#### `scripts/cleanup.py`

- **Language:** Python 3 (standard library only), driving the AWS CLI v2.
- **What it does:** Deletes one stack and what `deploy.py` created for it. Read-only discovery (`discover`) resolves the caller, checks that the stack name and ARN match the requested region, account and exact name, reads the bucket names from the stack outputs, finds the artifact bucket (only if it is in the region and tagged `mpa:stack=<stack name>`) and finds the layer build's CodeBuild project, IAM role and log group by the names `build_layer.py` gives them. After a summary and an exact typed confirmation, it empties each output bucket (objects, then versions and delete markers, in batches), deletes the stack and waits, then deletes the layer build and the artifact bucket.
- **Used by:** Entry point (`python scripts/cleanup.py ...`). Tested by `tests/lifecycle/test_cleanup.py`.
- **Before you change it:**
  - Every call before `confirm` must stay read-only, and the confirmation must refuse when stdin is not a terminal.
  - `OUTPUT_BUCKETS` names the four required bucket outputs (frontend, config, logs, results) in `app/infrastructure/cloudformation.yaml`. A new stack bucket needs an output there and an entry here, or the stack delete fails on a non-empty bucket.
  - The layer build names come from `layer_build_names` and `LAYER_POLICY_NAME` in `scripts/build_layer.py`; do not hard-code them here.
  - If the stack delete fails, the artifact bucket and layer build are kept on purpose (`delete_stack` raises before they are touched).
  - Delete batches go through a temporary JSON file (`_delete_batch`) to stay under Windows command-line length limits.

#### `scripts/build_layer.py`

- **Language:** Python 3 (standard library only), driving the AWS CLI v2 and AWS CodeBuild.
- **What it does:** Builds the Lambda layer holding the native libraries and fonts WeasyPrint needs for the audit PDF. `layer_key` names the zip `layers/weasyprint-<first 12 hex of the SHA-256 of buildspec.yml>.zip`, so it changes only when the buildspec changes. `ensure_layer` returns the zip's bucket and key, and when the zip is missing (or `--force` is given) it creates or updates the CodeBuild service role and project, starts a build with `LAYER_S3_URI` set, and polls until it finishes. Run on its own, `main` needs the artifact bucket to exist and turns on its versioning first.
- **Used by:** `scripts/deploy.py` (`ensure_layer`), `scripts/cleanup.py` (`layer_build_names`, `LAYER_POLICY_NAME`); also an entry point (`python scripts/build_layer.py ... --force`).
- **Before you change it:**
  - The key format must match the `AllowedPattern` of `WeasyPrintLayerKey` in `app/infrastructure/cloudformation.yaml`.
  - `layer_build_names` and `LAYER_POLICY_NAME` are how `cleanup.py` finds what to delete; change them and existing builds are left behind.
  - The CodeBuild role may only write its own log group and `layers/*` in the artifact bucket. Keep it that narrow.
  - `CODEBUILD_IMAGE` is Amazon Linux 2023 x86_64 to match the Lambda's `python3.13` x86_64 runtime; changing either side means changing both.
  - A failed step is tried again after `RETRY_WAITS_S` (15, 30 and 60 seconds, plus up to 10% jitter, through `_wait_to_retry`): creating or updating the project, whatever the error, and the build, unless its failed phase's status code is one no retry can fix (`UNRETRYABLE_BUILD_CODES`: `YAML_FILE_ERROR`, an invalid buildspec). Most failures here are short-lived: IAM is eventually consistent, so CodeBuild can reject a new role it cannot assume yet, and CloudWatch Logs can refuse the build's log stream before a new policy reaches it; a package mirror or the network can also fail once. When the retries are spent, the error quotes the failed phase and its message (`_failed_phase`). Do not replace these with fixed sleeps or an IAM read-back: IAM returns the new policy before CodeBuild and CloudWatch Logs can use it. Add a status code to `UNRETRYABLE_BUILD_CODES` only when you are sure a retry cannot fix it.
  - `_ensure_role` writes the inline policy only when it differs from the role's current one (`get-role-policy`), so a redeploy does not start a new propagation.
  - The build is covered through `tests/lifecycle/test_deploy.py` (`test_a_missing_layer_is_built_before_the_stack_is_deployed`, `test_a_forced_layer_rebuild_versions_the_bucket_first`) and `tests/lifecycle/test_build_layer.py` (the retries, the failure that is not retried, and the policy write).

#### `scripts/run_local.py`

- **Language:** Python 3 (standard library only), starting uvicorn (FastAPI) and the Vite dev server.
- **What it does:** Runs the app on the developer's machine. It checks Python 3.13 or newer, Node.js 24.15 or newer and npm, installs Python dev requirements (only inside a virtual environment) and npm packages when missing or with `--install`, and makes sure the WeasyPrint system library Pango loads (installing it with Homebrew on macOS, otherwise stopping with the install command). It then starts the API with uvicorn on `127.0.0.1`, waits for `/api/v1/health` to answer 200, starts the web interface with `npm run dev --strictPort`, and stops both process groups on Ctrl+C or termination.
- **Used by:** Entry point (`python scripts/run_local.py`). Tested by `tests/lifecycle/test_run_local.py`.
- **Before you change it:**
  - Both servers bind to loopback only (`LOOPBACK`); `test_both_servers_bind_loopback_only` checks this. Do not change it to `0.0.0.0`.
  - `backend_env` removes `CLEARED_BACKEND_VARS` (`JOBS_TABLE`, `CONFIG_BUCKET` and others) and sets `AUTH_ENABLED=false`, so the local API never uses AWS resources from the caller's shell. `frontend_env` removes the Cognito `VITE_` variables in the same way. A new backend setting that points at AWS resources belongs in that list.
  - The Bedrock model is `--model` (default `DEFAULT_MODEL`), checked by `validate_model`, marked tested or untested by `model_tested_note` and turned into the region's profile by `inference_profile` in `scripts/mpa_lifecycle.py`.
  - `PYTHON_MODULES` lists the imports checked before start; keep it in step with `app/backend/requirements-dev.txt`.
  - The health URL `/api/v1/health` is defined in `app/backend/app/main.py`.

#### `scripts/check_config.py`

- **Language:** Python 3, using the backend's Pydantic models.
- **What it does:** Validates the configuration files in `data/` with the rules the app applies when it loads them. It loads every file in `CONFIG_FILES` from `app/backend/app/config_loader.py`, passes them to `validate_config_bundle`, and checks `data/providers.json` against `ProvidersDocument` (both from `app/backend/app/config_validation.py`). It prints `Configuration is valid` and exits 0, or prints the failing file and rule and exits 1.
- **Used by:** Run by hand from the repository root (`python3 scripts/check_config.py`). Tested by `tests/backend/test_check_config_script.py`.
- **Before you change it:**
  - It adds the repository root, `src` and `app/backend` to `sys.path` to import the backend. Keep the validation rules in `app/backend/app/config_validation.py`, not here, so the script and the app cannot disagree.

#### `scripts/lock_requirements.py`

- **Language:** Python 3 (standard library only), driving pip.
- **What it does:** Generates `app/backend/requirements.txt` from `app/backend/requirements.in`. `resolve` runs `pip install --dry-run --report` with the platforms and Python version the deploy installs with, so it reports what a deploy would install without installing it. `main` writes the pinned list (`render_lock`), keeping the versions already in the lock unless `--upgrade` (everything) or `--upgrade-package` (named packages) frees them. `--check` changes nothing and exits 1, naming each difference (`describe_differences`), when the file is not what the requirements resolve to.
- **Used by:** Run by hand from the repository root (`python3 scripts/lock_requirements.py`), and by `--check` in `.github/workflows/tests.yml`. Tested by `tests/lifecycle/test_lock_requirements.py`.
- **Before you change it:**
  - It must resolve with the same platforms and Python version as `deploy.py`; both import them from `scripts/mpa_lifecycle.py`.
  - The runner is injected, as in the other scripts, so the tests run it with no pip or network.
  - It writes `requirements.txt` with LF line endings on every system.

### Pull request description check (`.github/`)

#### `.github/scripts/check_pr_description.py`

- **Language:** Python 3 (standard library only).
- **What it does:** Checks that a pull request's description fills in `.github/pull_request_template.md`. `problems` returns one message for each gap: no summary, no type of change ticked, an empty part of "Every pull request" (`EVERY_PR_PARTS`), or a ticked type whose section is missing or has an empty `- **Field:**` line. HTML comments do not count as content, and the section of a type that is not ticked is ignored. `main` reads the body from the GitHub Actions event payload (`GITHUB_EVENT_PATH`), prints an `::error::` line per problem and exits 1 when there is any. A pull request whose author is in `EXEMPT_AUTHORS` (`dependabot[bot]`) passes without the check, because it writes its own description.
- **Used by:** `.github/workflows/pr-description.yml`. Tested by `tests/github/test_check_pr_description.py`.
- **Before you change it:**
  - `TYPE_SECTIONS` maps the start of each type-of-change label in the template to the heading of its section. When you add, rename or remove a type or section in the template, change `TYPE_SECTIONS` too; the tests read the real template and fail when the two disagree.

#### `.github/workflows/pr-description.yml`

- **Language:** GitHub Actions workflow (YAML).
- **What it does:** Runs `check_pr_description.py` on every pull request when it is opened, edited, reopened or updated, as the **Pull request description** check. It checks out the base branch, so a pull request is judged by the check already on `main`, not by its own copy. It has read-only access to the repository contents.
- **Used by:** GitHub, on every pull request.
- **Before you change it:**
  - A branch rule that requires the check names it by its job name, `Pull request description`. Renaming the job means updating that rule.
  - `actions/checkout` is pinned to a commit. Update the pin and its version comment together.

#### `.github/workflows/tests.yml`

- **Language:** GitHub Actions workflow (YAML).
- **What it does:** The **Tests** workflow. On every pull request and every push to `main`, the `python` job runs `python -m pytest` and the `frontend` job runs `npm ci`, `tsc`, `vitest` and `npm run build`, each on `ubuntu-latest` and `windows-latest` (Python 3.13, Node.js 24, `fail-fast` off, `AWS_DEFAULT_REGION` set). The Linux Python job installs Pango so the PDF render tests run. The `dependencies` job runs on Linux for pull requests, pushes and every Monday: `lock_requirements.py --check`, `pip-audit` on the lock and `npm audit` on the production packages.
- **Used by:** GitHub.
- **Before you change it:**
  - Every action is pinned to a commit with its version in a comment. Update the pin and the comment together.
  - Keep the commands in step with [Running the Tests](../testing/running-the-tests.md); that guide lists what a pull request runs.

#### `.github/dependabot.yml`

- **Language:** Dependabot configuration (YAML).
- **What it does:** Opens a weekly pull request for each of pip (`/app/backend`), npm (`/app/frontend`) and GitHub Actions, grouping minor and patch updates into one pull request each.
- **Used by:** GitHub.
- **Before you change it:**
  - The pip entry edits the pins in `requirements.txt`; the **Dependency checks** job then shows whether the result still resolves for the Lambda.
  - The pull request description check lets Dependabot's pull requests through (`EXEMPT_AUTHORS`).

### AI eval sweep drivers (`tests/ai/`)

These files run the live AI evals as a sweep: many scenarios, several at a time, in one run folder. They are the only files under `tests/` this page lists, because they are tools you run, not tests. They use only the Python standard library, the AWS CLI and the current Python interpreter, so they run the same on Windows, macOS and Linux. How to run them: [Running the Tests](../testing/running-the-tests.md#running-the-live-ai-evals).

#### `tests/ai/shared/sweep.py`

- **Language:** Python 3 (standard library only), driving the AWS CLI v2 and pytest.
- **What it does:** Holds what both drivers share. `freeze_for_run` reads `AWS_PROFILE` (required) and `REQUIRED_SECONDS` (default 10800), resolves the profile's credentials once with `aws configure export-credentials`, refuses to start when the token would expire first (`check_token_life`), and returns a worker environment with static `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` / `AWS_SESSION_TOKEN` and `AWS_PROFILE` removed. `choose_scenarios` gives the `full` scope with no arguments and `subset` with named scenarios, and rejects unknown names. `run_sweep` runs one pytest worker per scenario, `concurrency` at a time, each writing to its own log, and starts no further scenario once the stop marker (`<run folder>/STOP`, passed to workers as `EVAL_STOP_FILE`) exists. `write_run_meta` writes `run_meta.json`; `run_report` generates the consolidated report at the end.
- **Used by:** `tests/ai/analysis/tools/run_all.py`, `tests/ai/questioning/tools/run_full41.py`. Tested offline by `tests/ai/shared/test_sweep.py`.
- **Before you change it:**
  - Workers must never get `AWS_PROFILE`. With it, every worker re-invokes the profile's `credential_process`, which under concurrency intermittently returns a 401 even when the credential is valid.
  - The tool never authenticates. When credentials cannot be resolved or are about to expire, it stops and tells the user to refresh their session.
  - The stop-marker variable name comes from `STOP_FILE_ENV` in `tests/ai/shared/eval_retry.py`, which is where workers write it.
  - Commands are argument lists run with `sys.executable` (`python_command`), never a shell string, so they work on every platform.

#### `tests/ai/analysis/tools/run_all.py`

- **Language:** Python 3.
- **What it does:** Runs the live analysis eval on every scenario, or on the scenarios named (`python -m tests.ai.analysis.tools.run_all [scenario ...]` from the repository root; name one scenario to run only that one). It sets the analysis defaults (`ANALYSIS_EVAL_N` 5, `ANALYSIS_EVAL_CONCURRENCY` 5, gate model `us.anthropic.claude-sonnet-4-6`), builds the run id with `tests/ai/shared/run_id.py`, freezes the credentials through `sweep.py`, runs one `pytest -m live_eval tests/ai/analysis -k <scenario>` per scenario, and generates the reports with `tests/ai/analysis/tools/gen_report.py`. Output goes to `tests/ai/analysis/reports/<run-id>/`, with per-scenario logs in `logs/`. Exit codes: 0 done; 1 the run could not start, or a worker stopped it; 2 an unknown scenario or a bad tag.
- **Used by:** Run by hand. Started by `test_the_drivers_start_and_reject_an_unknown_scenario_without_touching_aws` in `tests/ai/shared/test_sweep.py`.
- **Before you change it:**
  - The full list of environment variables is in the module docstring; keep it and the settings tables in `docs/testing/ai-eval-settings.md` in step.
  - It passes `ANALYSIS_EVAL_RUN_ID` to every worker so all workers and the report write into one run folder.

#### `tests/ai/questioning/tools/run_full41.py`

- **Language:** Python 3.
- **What it does:** Runs the live questioning eval on every question (41), or on the questions named (`python -m tests.ai.questioning.tools.run_full41 [QID ...]` from the repository root). It sets the questioning defaults (`QUESTIONING_EVAL_N` 10, `QUESTIONING_EVAL_CONCURRENCY` 5, the gate model, the three-judge panel, 4 retries starting at 60 seconds), freezes the credentials through `sweep.py`, runs one `pytest -m live_eval tests/ai/questioning/test_questioning_reliability.py -k <QID>` per question, and generates the report with `tests/ai/questioning/tools/gen_report.py`. `run_meta.json`, `progress/` and `consolidated_report.md` go to `tests/ai/questioning/reports/<run-id>/`; the per-question logs and the run log `sweep.log` go to `keep-local/eval-logs/<run-id>/`. Exit codes: 0 done; 1 the run could not start, or a worker stopped it; 2 an unknown question or a bad tag.
- **Used by:** Run by hand. Started by `test_the_drivers_start_and_reject_an_unknown_scenario_without_touching_aws` in `tests/ai/shared/test_sweep.py`.
- **Before you change it:**
  - The question list is the folder names under `tests/ai/questioning/scenarios/`.
  - It passes `QUESTIONING_EVAL_RUN_ID` and `QUESTIONING_EVAL_LOGDIR` to every worker so all workers and the report share one run folder and one log folder.
