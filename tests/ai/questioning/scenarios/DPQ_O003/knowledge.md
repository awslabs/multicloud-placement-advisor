# DPQ_O003: BU Accelerators

## Question
Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?

## Question Goal
Identifies provider-specific tooling investment within the BU that creates switching costs. Determines whether the business unit has built reusable IaC modules, deployment pipelines, service templates, or automation that is tied to one provider and would need to be recreated.

## Scope
**Covers**: Provider-specific IaC modules and templates built internally, custom deployment pipelines and automation scripts for one provider, reusable service templates and microservice scaffolding, internal libraries wrapping provider-specific APIs, automated testing and validation tooling for provider resources, cost and time estimate to recreate accelerators on alternative provider, whether accelerators use portable tooling (Terraform) vs provider-native (CloudFormation).
**Does not cover**: Provider-offered solution accelerators (DPQ_D004 — that covers provider-built tools, this covers BU-built tools), team skills (DPQ_O001), BU organisational scope (DPQ_O002), BU governance controls (DPQ_O004), cloud foundation infrastructure (DPQ_O005), deployment tooling portability at the workload level (WCQ008), marketplace capabilities (DPQ_D007).

## Severity Test

**This question measures**: How deep the BU's investment in provider-specific reusable tooling (IaC modules, deployment pipelines, internal libraries, templates) is, and how much would need to be rebuilt from scratch on another provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The BU has built extensive provider-native IaC module libraries, custom deployment pipelines on the provider's CI/CD service, or internal SDK wrapper libraries — assets that encode domain knowledge and would require ground-up recreation on another provider. | ANY ONE of: (1) the answer names provider-native tooling (e.g. a provider's native template language, provider-native CI/CD) with significant scale (many modules, deep hierarchies, org-wide adoption); (2) describes internal libraries wrapping a single provider's SDK. | hundreds of modules in deep hierarchies; every team depends on the wrapper. | a narrow, deliberately bounded adapter rather than a broad wrapper. |
| **Medium** | The BU has provider-specific governance policies, golden path templates, or IaC testing tooling that would need to be re-expressed for another provider — the patterns and standards are understood but the tooling implementation is non-portable. | ANY ONE of: (1) compliance rules encoded in provider-native policy engines; (2) service catalog or golden-path templates tied to one provider; (3) IaC linting or testing tooling specific to one provider's resource schemas. | most new workloads go through the golden paths; many custom policy rules. | policies use an open-standard policy language. |
| **Small** | The BU uses a multi-provider IaC tool (e.g. Terraform) or provider-independent deployment orchestration (e.g. GitOps) — the workflow and skills are portable, but individual resource definitions or configuration references still target one provider. | The answer names a multi-provider tool or provider-independent orchestration pattern, indicating that only resource-level definitions (not the workflow, structure, or team skills) would need rewriting. Pipelines written in "standard YAML" do not on their own establish this tier: each provider's pipeline schema differs. | many modules with provider-specific resources. | modules have clean interfaces to re-implement behind. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_O003-ORG-L1. Contoso Payments platform team: 200+ AWS-native IaC modules, native pipelines and SDK wrapper
**Synopsis**: Contoso's Payments platform team runs 200+ "AWS"-native IaC modules, AWS-native CI/CD pipelines and an internal AWS SDK wrapper.

**Matches when the answer shows**:
- the answer names the Payments platform team (Contoso's Payments team).

**What the organisation knows**:
- The team maintains a library of over 200 reusable IaC modules written in AWS's native declarative template language, composed into deep nested hierarchies that encode security baselines, tagging policies, and compliance constraints refined over years.
- All deployment runs through custom CI/CD pipelines built on AWS's native pipeline service, with pipeline steps that embed direct AWS CLI/API calls for traffic shifting and health validation.
- The team also ships an internal SDK wrapper library over AWS's SDK that every product team depends on; new AWS features must be added to the wrapper before teams can use them.
- A past spike concluded the module library, native pipelines, and wrapper would all require ground-up recreation on any other provider.

**Not a match**:
- a team the answer does not name as the Payments platform team — it is not unequivocally this team.

**Why this tier**: extensive AWS-native IaC modules at scale, AWS-native CI/CD pipelines, and an internal AWS SDK wrapper (Large row).

## External Knowledge

### Large Constraints
#### DPQ_O003-L1. Internal IaC module libraries built with provider-native tooling require substantial recreation on an alternative provider.
**Synopsis**: The BU maintains a large internal IaC module library in a provider's native template language, encoding years of standards.

**Matches when the answer shows**:
- the BU has built reusable IaC modules in a provider-native IaC language (nested module hierarchies, cross-stack references, hooks or macros), encoding security baselines, compliance rules, naming or tagging standards.

**Not a match**:
- modules written in a multi-provider IaC tool — DPQ_O003-S1.
- provider-published templates — DPQ_D004; the BU's landing zone — DPQ_O005.

**Why this tier**: provider-native modules have minimal portability; the library is re-authored, validated and re-released on the target.

**The agent should ask:**
- How many internally-built IaC modules does the BU maintain, and in what language/format are they written (e.g., provider-native declarative format vs. a multi-provider tool)?
- What domain knowledge is encoded in these modules — security baselines, compliance rules, naming conventions, tagging policies, network topologies?
- Are modules composed into deep hierarchies (nested stacks, module-of-modules), and how many cross-module references exist?
- Has the BU estimated the effort to recreate the module library for a different provider, or is the scope unknown?
- Are any modules generated from or maintained by a higher-level imperative framework (such as a construct-based infrastructure SDK), and if so, at what abstraction level do custom constructs operate?

#### DPQ_O003-L2. Custom deployment pipelines embedding provider-specific service orchestration and deployment logic require end-to-end rebuilding.
**Synopsis**: The BU's deployment pipelines run on a provider's native CI/CD service and embed provider CLI/API deployment logic.

**Matches when the answer shows**:
- custom pipelines are built on the provider's native pipeline service, OR pipeline steps call provider-specific CLIs or APIs to deploy, shift traffic or validate health, OR deployment strategies run through provider-native deployment services.

**Not a match**:
- provider-independent orchestration (e.g. GitOps) — DPQ_O003-S2.
- the workload's own deployment tooling portability — WCQ008.

**Why this tier**: pipeline schemas, build specs and deployment logic are proprietary; pipelines are rebuilt end to end.

**The agent should ask:**
- Are deployment pipelines built on the cloud provider's native CI/CD services, or on provider-independent tooling?
- How much provider-specific CLI/API logic is embedded in pipeline steps (e.g., direct invocations of a provider's deployment or container management commands)?
- Do pipelines reference provider-specific artifact registries, secret stores, or identity mechanisms?
- How many distinct pipelines exist across the BU's workloads, and do they follow a standardised template or are they individually crafted?
- Are deployment strategies (blue/green, canary, rolling) implemented through provider-native deployment services or through provider-independent orchestration?

#### DPQ_O003-L3. Internal libraries wrapping provider-specific SDKs and APIs create a dual lock-in — to both the provider and the internal abstraction.
**Synopsis**: The BU's internal library wraps one provider's SDK and is broadly adopted, locking teams to both the provider and the wrapper.

**Matches when the answer shows**:
- the BU has built an internal library over a single provider's SDK or API that teams use as their access path, especially where provider concepts leak through or new provider features must be added to the wrapper first.

**Not a match**:
- a narrow, deliberately bounded adapter (ports and adapters) for a component that genuinely needs several targets — it localises rather than compounds dependency.

**Why this tier**: a broad, deeply integrated wrapper encodes provider-specific contracts and behaviours, so it needs substantial replacement.

**The agent should ask:**
- Has the BU built internal libraries that wrap a specific provider's SDK or API to present a simplified or standardised interface to developers?
- How many development teams consume these internal libraries, and how deeply are they integrated into application code?
- Does the internal library expose provider-specific concepts (resource types, error codes, pagination patterns) that leak through the abstraction?
- Who maintains the wrapper library, and what is the lag between a provider releasing new features and the wrapper supporting them?
- Has the wrapper library become the de facto standard that teams cannot easily bypass, even if they wanted to use the underlying provider SDK directly?

### Medium Constraints
#### DPQ_O003-M1. Provider-specific compliance and governance tooling encoded in IaC validation requires policy recreation on alternative providers.
**Synopsis**: The BU's IaC validation enforces compliance rules in a provider's native policy engine, which must be re-expressed elsewhere.

**Matches when the answer shows**:
- compliance or governance rules are enforced on IaC through provider-native policy tooling (hooks, guard rules, policy definitions, admission constraints on provider schemas).

**Not a match**:
- the BU's governance controls as an organisational investment (auto-remediation, landing zone, evidence) — DPQ_O004.
- policies in an open-standard policy language — still partly rewritten, but the framework is portable.

**Why this tier**: compliance requirements are provider-agnostic; the rules are re-expressed, not redesigned.

**The agent should ask:**
- What compliance and governance rules has the BU encoded in provider-specific policy tooling (e.g., provider-native policy engines, guard rules, admission controllers)?
- Are policies written using a portable, open-standard policy language (e.g., an open-source policy engine), or in the provider's proprietary format?
- How many custom policy rules exist, and do they encode organisation-specific logic beyond standard compliance frameworks?
- Is there a centralised policy library, and does a dedicated team maintain it?
- Has the BU evaluated portable, open-standard policy frameworks as an alternative to provider-native validation?

#### DPQ_O003-M2. Golden path templates and internal developer platform scaffolding built for a single provider create organisation-wide switching costs.
**Synopsis**: The BU's internal developer platform offers golden-path templates built on one provider's service catalogue.

**Matches when the answer shows**:
- the BU runs an internal developer platform or golden paths for provisioning or deploying, built on a provider's service catalogue or template tooling.

**Not a match**:
- the platform team itself — DPQ_O002; landing zones — DPQ_O005.

**Why this tier**: the patterns are understood; they are adapted to the target's catalogue and tooling.

**The agent should ask:**
- Does the BU operate an internal developer platform with golden path templates for provisioning infrastructure or deploying services?
- What provider-specific service catalog or template mechanism underpins the golden paths?
- How many workloads or teams currently use the golden paths, and what percentage of new workload deployments go through them?
- Do the golden paths encode business logic (approval workflows, cost controls, security reviews) beyond the infrastructure templates themselves?
- Is there a dedicated platform engineering team, and how much of their work is tied to a specific provider's tooling?

#### DPQ_O003-M3. Provider-specific testing and validation tooling for IaC creates non-transferable quality assurance investment.
**Synopsis**: The BU's IaC linting, integration tests and pre-commit hooks validate only one provider's resource schemas.

**Matches when the answer shows**:
- IaC testing or validation uses provider-specific linters, integration-test frameworks or custom rules against one provider's resource types.

**Not a match**:
- the testing strategy and quality gates themselves — they carry over.

**Why this tier**: provider-specific assertions, parsers and CI integrations are reimplemented — adapting known practices.

**The agent should ask:**
- What IaC testing and validation tooling does the BU use, and is it specific to one provider's template format?
- Are there custom linting rules or validation scripts beyond the default tool configuration?
- Does the BU run integration tests that deploy real infrastructure on the provider to validate templates?
- How deeply is IaC validation integrated into CI/CD pipelines and pre-commit hooks?
- What is the coverage — does every module have associated tests, or is testing ad hoc?
- How much of the existing test suite could be run against a shared/rewritten harness for the target provider versus needing entirely new rewrite effort?

### Small Constraints
#### DPQ_O003-S1. Module libraries built with a multi-provider IaC tool but using provider-specific resources require provider-specific rewrites, though the workflow and structure are portable.
**Synopsis**: The BU's modules use a multi-provider IaC tool; only provider-specific resource definitions need rewriting.

**Matches when the answer shows**:
- IaC modules are written in a multi-provider tool, with provider-specific resources inside a reusable module structure.

**Not a match**:
- modules in a provider-native template language — DPQ_O003-L1.

**Why this tier**: the workflow, state approach, structure and skills carry over; resource definitions are re-authored.

**The agent should ask:**
- If the BU uses a multi-provider IaC tool, are modules written with provider-specific resources, and has the team considered the rewrite scope for alternative providers?
- Are modules structured with clear interfaces (inputs/outputs) that could be re-implemented for a different provider without changing consuming code?
- Does the BU use a private module registry, and how many modules would require provider-specific rewrites?

#### DPQ_O003-S2. Deployment automation using provider-independent orchestration patterns (GitOps, container-based pipelines) reduces but does not eliminate switching friction.
**Synopsis**: The BU deploys through provider-independent orchestration (e.g. GitOps), with some provider-specific references in manifests.

**Matches when the answer shows**:
- deployment automation uses provider-independent orchestration (GitOps tools, container-based pipelines), possibly with provider-specific annotations, identity bindings or managed-service references in manifests.

**Not a match**:
- pipelines on a provider's native CI/CD service — DPQ_O003-L2.

**Why this tier**: the orchestration layer and practices are portable; provider references are updated by playbook.

**The agent should ask:**
- Does the BU use provider-independent deployment orchestration (GitOps tools, container-based pipelines), and if so, how much provider-specific configuration is embedded in the manifests they reconcile?
- Are deployment targets abstracted through container orchestration, or do pipelines deploy directly to provider-specific compute services?
- Has the BU measured what percentage of deployment configuration is truly provider-independent vs. contains provider-specific references?
- What provider-specific state backends, secret stores, or identity bindings (e.g., workload identity federation, ingress annotations) does the orchestration layer depend on, and how tightly coupled are they to the current provider?
