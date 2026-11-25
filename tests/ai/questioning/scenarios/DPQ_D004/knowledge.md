# DPQ_D004: Solution Accelerators

## Question
Does a provider offer solution accelerators such as reference patterns, reusable code, tooling, or best practices frameworks which would be costly or time consuming to recreate in another provider?

## Question Goal
Identifies pre-built solutions from a provider that accelerate delivery but increase coupling. Determines whether one provider offers reference architectures, frameworks, or reusable assets that would require significant effort to replicate on another platform.

## Scope
**Covers**: Provider-published Well-Architected Frameworks and review tools, landing zone accelerators and cloud foundation toolkits, provider-specific reference architectures with reusable IaC, pre-built solution templates and quickstart deployments, provider-managed migration tools and assessment frameworks, best practices frameworks with automated compliance checking, cost and effort to recreate these accelerators on an alternative provider.
**Does not cover**: BU-internal accelerators built by the organisation (DPQ_O003 — that covers internal investment), industry expertise without specific tooling (DPQ_D003), unique technology solutions (DPQ_D006), marketplace third-party solutions (DPQ_D007), technology domain specialisation (DPQ_D005), strategic ISV and vendor alliances and co-sell programmes with a provider (DPQ_C005), deployment tooling portability (WCQ008).

## Severity Test

**This question measures**: How exclusively a provider's solution accelerators (landing zones, reference architectures, compliance frameworks, review tools) lock the workload into that provider's ecosystem, and how costly recreation on another provider would be.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload depends on provider-exclusive accelerators with no cross-provider translation — e.g. a customised landing zone with dozens of provider-specific governance policies, automated compliance frameworks chained to provider-native security services, or Well-Architected review tooling used as the system of record for audit history. Recreating these requires re-architecting governance, rewriting policy engines, and rebuilding compliance audit trails from scratch. | ANY ONE of: (1) the answer names specific provider-exclusive accelerators in active use (a landing zone accelerator, compliance automation, a review tool); (2) describes accumulated state that cannot be exported with its continuity (governance rules, compliance history, milestone tracking); (3) quantifies the customisation depth (number of custom policies, accounts governed, review cycles completed). | hundreds of custom rules; many governed accounts; auditors rely on the tool's history. | rule intent is documented independently of the policy language. |
| **Medium** | The workload was deployed from provider reference architectures or solution templates that wire together multiple provider-specific services, but the underlying patterns (three-tier apps, API backends, data pipelines) are well-understood and reproducible. Recreation means rewriting IaC and remapping services, not inventing new architecture. | ALL of: (1) the answer identifies provider solution templates or reference architectures used for initial deployment (or a provider migration assessment that shaped the plan); AND (2) names the provider-specific services integrated; AND (3) the architectural patterns are standard and the team understands them independently of the provider's implementation. | many templates or heavy customisation; some service combinations have no mapping. | one template followed closely. |
| **Small** | The workload benefits from provider best-practices guidance (Well-Architected Framework pillars, design principles) but has not embedded provider-specific tooling or stored state. The conceptual knowledge transfers directly; only service-name mappings in implementation guidance need updating. | The answer references provider frameworks or best-practice documentation used for guidance only, AND no provider-hosted assessment data, no custom governance rules, and no IaC templates that would need rewriting. Writing a landing zone in a cross-provider IaC tool does not on its own make it portable: every resource definition is provider-specific. | reviews are used as provider-specific checklists. | reviews are architectural reasoning only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D004-ORG-L1. Globex Regulated Platform Foundation: customised AWS landing zone and compliance system of record
**Synopsis**: Globex's Regulated Platform Foundation sits in a customised "AWS" landing zone (80+ accounts, 200+ custom rules) with AWS compliance as system of record.

**Matches when the answer shows**:
- the answer names the Regulated Platform Foundation (Globex's platform).

**What the organisation knows**:
- The workload sits inside a heavily customised AWS landing zone governing more than eighty accounts, with over two hundred custom governance rules authored in AWS's provider-exclusive policy engine (preventive, detective, and proactive controls) that have no cross-provider translation path.
- AWS's native automated compliance framework is the system of record for the platform's audit history: findings, remediation workflows, control-to-regulation mappings, and multi-year milestone tracking all live in AWS-exclusive security services and cannot be exported with their native continuity.
- A past internal review concluded that recreating this on another provider would mean re-architecting the account hierarchy, rewriting every policy by hand into a different language, and rebuilding the compliance audit trail from scratch, with no automated tooling to assist.

**Not a match**:
- a platform the answer does not name as the Regulated Platform Foundation — it is not unequivocally this workload.

**Why this tier**: provider-exclusive AWS accelerators and accumulated non-exportable governance and compliance state (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D004-L1. Landing zone accelerators embed provider-exclusive governance engines that have no cross-provider translation path
**Synopsis**: The workload sits in a provider-supplied landing zone accelerator whose governance rules use a provider-exclusive policy engine with no translation path.

**Matches when the answer shows**:
- the organisation deployed a provider's landing zone accelerator, AND customised it with governance rules (preventive, detective or proactive) in the provider's policy engine, or governs its account, subscription or project estate with it.

**Not a match**:
- a landing zone the organisation built itself as internal tooling — DPQ_O003 / DPQ_O005.
- the BU's governance controls as an organisational investment — DPQ_O004.

**Why this tier**: no conversion exists between policy engines, so the hierarchy, every rule, identity federation, logging and networking are re-architected.

**The agent should ask:**
- Has the organisation deployed a provider-supplied landing zone accelerator? Which one, and how extensively customised is it?
- How many custom governance rules (preventive, detective, proactive) have been created beyond the accelerator's defaults?
- How many accounts/subscriptions/projects are governed by this landing zone?
- Has the organisation documented what each governance rule enforces, independent of the provider's policy language?
- Is there a dedicated platform/cloud engineering team that maintains the landing zone? How much of their expertise is provider-specific?
- Would the workload under assessment need to carry its landing zone governance with it, or could it operate under a different governance structure?

#### DPQ_D004-L2. Automated compliance frameworks chain assessment data, remediation workflows, and audit history to provider-exclusive services
**Synopsis**: The workload's compliance is checked and remediated by provider-native compliance services whose controls and audit history do not carry over.

**Matches when the answer shows**:
- provider-native automated compliance checking is enabled for the workload (baselines or standards mapped to provider controls), AND auditors, remediation workflows or accumulated finding history rely on it.

**Not a match**:
- the compliance requirement itself (CIS, NIST, PCI DSS) — it is provider-neutral; ask how it is implemented.

**Why this tier**: each control is a provider-specific configuration check, and the history loses its continuity and mappings when moved.

**The agent should ask:**
- Has the organisation enabled provider-native automated compliance checking for this workload?
- How many compliance standards or benchmarks are mapped to provider-specific controls?
- Are automated remediation workflows in place that use provider-specific event routing and compute services?
- Do auditors or regulators rely on compliance reports generated from these provider-specific tools?
- How much accumulated compliance history (findings, remediation records, trend data) exists in these tools?
- Is the compliance requirement itself provider-neutral (e.g. CIS, NIST, PCI-DSS), even if the implementation is provider-specific?

#### DPQ_D004-L3. Well-Architected review tools store workload assessment data, improvement tracking, and milestone history in non-portable provider platforms
**Synopsis**: The workload's Well-Architected reviews, improvement plans and milestones live in a provider-hosted review tool used as the system of record.

**Matches when the answer shows**:
- the workload has been reviewed in a provider-hosted review tool with milestones, improvement tracking, custom lenses or integrations, AND that tool is the record of the review history.

**Not a match**:
- reviews kept in ordinary documentation — DPQ_D004-S1.
- the answer states the review history is kept outside the provider tool (documents or exports) — DPQ_D004-S1; an exported report alone does not carry live tracking or official lens definitions.

**Why this tier**: native continuity (milestones, provider-scoped identifiers) cannot move to another provider's tooling.

**The agent should ask:**
- Has the workload been assessed using a provider's Well-Architected review tool? How many review cycles have been completed?
- Are improvement plans being actively tracked through the provider's tool? How many milestones have been recorded?
- Has the organisation built custom review frameworks (lenses/assessments) within the tool?
- Is the review data integrated into governance or reporting workflows?
- Could the organisation reconstruct its assessment history from other documentation, or is the provider's tool the system of record?
- Does the organisation treat the framework's patterns as transferable knowledge, or as provider-specific implementation checklists?
- Are review results stored only in ordinary documentation, or in a provider-hosted assessment tool with milestones, integrations, or retained history that would need to be recreated on another provider's platform?

### Medium Constraints
#### DPQ_D004-M1. Reference architectures and solution templates hard-wire multiple provider services into pre-built IaC that must be fully rewritten for alternative providers
**Synopsis**: The workload was deployed from a provider reference architecture or solution template that wires several provider services together in IaC.

**Matches when the answer shows**:
- the workload was deployed from a provider's reference architecture, quickstart or solution template integrating several provider-specific services.

**Not a match**:
- the deployment tool's own portability — WCQ008.

**Why this tier**: the patterns are well understood; the IaC is rewritten and services remapped — adaptation, scaling with templates and customisation.

**The agent should ask:**
- Was this workload initially deployed from a provider's reference architecture or solution template?
- How many provider-specific services does the current architecture integrate?
- Has the organisation customised the template, or does it closely follow the original?
- Which template components would require design changes for the target provider?
- Does the organisation's team understand the architectural patterns independently of the provider-specific implementation?

#### DPQ_D004-M2. Provider migration assessment tools generate provider-targeted analysis that shapes migration planning around a single destination
**Synopsis**: The organisation's migration plan rests on a provider-targeted assessment (sizing, costs, service recommendations) from that provider's tools.

**Matches when the answer shows**:
- a migration assessment was run with one provider's tools, AND planning decisions rest on its provider-specific recommendations or cost estimates.

**Not a match**:
- migration tools and agents used only during the move — they are removed afterwards and create no ongoing lock-in.

**Why this tier**: discovery data is reusable; the provider-specific analysis is regenerated for another target — re-execution of known processes.

**The agent should ask:**
- Has the organisation already conducted a migration assessment using a specific provider's tools?
- How much planning and decision-making was based on that assessment's provider-specific recommendations?
- Was the raw discovery data exported in a portable format?
- Can exported discovery data be re-ingested by the alternative provider's tool without re-running discovery?
- Would the organisation need to re-run discovery, or only regenerate the analysis for an alternative target?
- Are migration decisions (which workloads to rehost vs. replatform vs. refactor) dependent on provider-specific service availability, or are they architecture-neutral?

### Small Constraints
#### DPQ_D004-S1. Well-Architected Framework pillar knowledge is conceptually portable but implementation guidance is provider-specific
**Synopsis**: The team uses provider best-practice frameworks as guidance only; the principles transfer and only service names change.

**Matches when the answer shows**:
- provider Well-Architected or best-practice guidance informs design, with no provider-hosted assessment data or embedded tooling.

**Not a match**:
- reviews held in a provider-hosted tool with milestones or integrations — DPQ_D004-L3.

**Why this tier**: design principles are provider-neutral; mapping service names is a standard learning exercise.

**The agent should ask:**
- Does the team's understanding of Well-Architected principles extend beyond provider-specific service names to the underlying patterns?
- Has the organisation created internal documentation that maps Well-Architected principles to provider-neutral patterns?
- Are Well-Architected reviews used as compliance checkboxes tied to specific provider services, or as architectural reasoning frameworks?
- Are review results stored only in ordinary documentation and guidance, or in a provider-hosted assessment tool with milestones, integrations, or retained history (see DPQ_D004-L3)?
