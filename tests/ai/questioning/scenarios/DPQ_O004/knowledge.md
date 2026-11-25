# DPQ_O004: BU Governance Controls

## Question
Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?

## Question Goal
Identifies mature governance framework investment that favours the existing provider. Determines whether the business unit has built compliance automation, security baselines, policy enforcement, and audit processes tied to one provider that would need to be recreated.

## Scope
**Covers**: Provider-specific security controls and policy enforcement automation, compliance automation using provider-native tools (Config Rules, Azure Policy, SCC), established audit processes and evidence generation on one provider, security baseline and hardening standards for one provider, cost and time to recreate governance controls on an alternative provider, regulatory compliance posture that depends on provider-specific evidence, governance tooling integration with provider-specific services.
**Does not cover**: Compliance certifications as provider differentiators (DPQ_D009 — that covers provider capabilities, this covers BU investment), regulatory mandates (DPQ_D001), workload-level security implementation (WCQ006), team skills (DPQ_O001), BU organisational scope (DPQ_O002), BU accelerators for non-governance tooling (DPQ_O003), cloud foundation infrastructure (DPQ_O005).

## Severity Test

**This question measures**: how deep the BU's governance and compliance investment is in one provider's native tooling, and how much must be rebuilt to achieve equivalent governance on another provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The BU has built custom compliance rules, auto-remediation pipelines, landing zone governance hierarchies, or compliance evidence archives deeply coupled to one provider's native tools — recreation requires months of development and re-validation. | ANY ONE of: (1) custom-written policy rules (e.g. serverless-function, guard-DSL, JSON or CEL policy definitions); (2) automated remediation runbooks; (3) a governance-as-code landing zone; (4) regulatory evidence locked in provider-native formats — AND the answer names or implies the provider. | hundreds of custom rules; remediation with approvals and rollback; a regulatory retention period on the evidence. | rule intent and test cases are documented independently of the code. |
| **Medium** | The BU uses provider-managed compliance baselines, pre-built framework mappings (NIST/CIS/PCI), or event-driven compliance workflows that have equivalents on other providers but need re-implementation and re-validation. | ANY ONE of: (1) adoption of the provider's managed security baseline; (2) built-in regulatory compliance packs or framework mappings; (3) compliance event routing — capabilities that exist on other providers but require mapping, gap analysis and reconfiguration. Using a standard framework (NIST/CIS/PCI) or writing governance as infrastructure-as-code does not on its own make governance portable. | baselines are customised; auditors cite the provider's check identifiers. | baselines are used as shipped. |
| **Small** | The BU's governance is largely implemented in cross-provider tools (OPA, Cloud Custodian, Crossplane) or is minimal/nascent, so provider-native governance switching cost is low. | ANY ONE of: (1) governance implemented primarily through portable policy engines; (2) governance controls are early-stage, manual, or not yet provider-specific. | a large share still sits in native controls. | most rules are in the portable layer. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_O004-ORG-L1. Contoso Regulated Lending BU: custom AWS rules, auto-remediation, landing zone and evidence
**Synopsis**: Contoso's Regulated Lending BU has hundreds of custom "AWS" policy rules, auto-remediation, a governance-as-code landing zone and AWS-native evidence.

**Matches when the answer shows**:
- the answer names the Regulated Lending BU.

**What the organisation knows**:
- The BU has written hundreds of custom compliance rules in AWS's native policy engine (serverless-function and guard-DSL rules) that encode business-specific tagging, naming, and environment-separation controls against AWS resource schemas.
- Policy violations are corrected by automated remediation runbooks chained end-to-end through AWS-native automation, event routing, and IAM trust relationships.
- The BU runs a governance-as-code landing zone on AWS and keeps its regulatory audit evidence in AWS-native formats, re-generated automatically for examiners.
- A past internal review concluded that recreating these controls on another provider would take months of development and re-validation, since every rule, remediation action, and evidence chain is coupled to AWS.

**Not a match**:
- a BU the answer does not name as the Regulated Lending BU — it is not unequivocally this BU.

**Why this tier**: custom AWS policy rules, AWS auto-remediation pipelines, an AWS governance-as-code landing zone, and AWS-native compliance evidence (Large row).

## External Knowledge

### Large Constraints
#### DPQ_O004-L1. Custom compliance rule libraries require complete rewrite across providers
**Synopsis**: The BU has written custom compliance rules in the provider's native policy language, which must be rewritten from scratch elsewhere.

**Matches when the answer shows**:
- the BU has developed its own compliance rules in the provider's native policy engine (serverless functions, guard DSL, JSON definitions or YAML/CEL), especially encoding business-specific logic (naming, tagging, environment controls).

**Not a match**:
- only provider-managed or built-in rules — DPQ_O004-M1 / -M2 (the tuning and exceptions around them still carry cost).
- rules in a cross-provider policy engine — DPQ_O004-S1.

**Why this tier**: each rule encodes provider-specific resource types and property paths with no common representation, so every rule is rewritten and re-validated (documented control intent can speed this up).

**The agent should ask:**
- How many custom compliance rules has the BU written on its current provider? Distinguish between rules using the provider's built-in managed rules versus custom-developed rules.
- What languages and formats are those rules written in (serverless functions, DSL, JSON definitions, YAML/CEL)?
- Do the rules encode business-specific logic (e.g., naming conventions, tagging standards, environment-specific controls) or do they primarily check standard benchmarks that are already available as managed rules on other providers?
- Has the BU attempted to quantify the effort to recreate these rules? Is there a rule inventory with complexity ratings?

---

#### DPQ_O004-L2. Auto-remediation pipelines are deeply coupled to provider-specific service chains
**Synopsis**: Policy violations are fixed automatically by remediation pipelines chained through the provider's automation, events and IAM trust.

**Matches when the answer shows**:
- non-compliant resources are corrected automatically, without human intervention, through the provider's own automation (automation runbooks, policy effects that modify resources, event-triggered functions chained by its events and IAM trust).

**Not a match**:
- manual or ticket-driven remediation.
- remediation scripts as generic automation outside governance — DPQ_O003.

**Why this tier**: remediation encodes business-specific risk responses on provider-specific APIs and trust chains; each action must be rebuilt and re-validated on production resources.

**The agent should ask:**
- Has the BU implemented auto-remediation for compliance violations, or is remediation manual/ticket-driven?
- How many remediation runbooks or automation documents exist? How complex are they (simple property changes vs. multi-step orchestrations)?
- Do remediation actions have exception handling, approval workflows, or rollback logic built in?
- Are remediation actions tested in non-production environments, and does that test infrastructure also need to be recreated?

---

#### DPQ_O004-L3. Landing zone governance structures encode organisational decisions in provider-specific constructs
**Synopsis**: The BU's governance-as-code landing zone encodes its hierarchy, guardrails and detective controls in provider-specific constructs.

**Matches when the answer shows**:
- a landing zone or cloud foundation with governance-as-code: an account/management-group/folder hierarchy with inherited preventive guardrails and detective controls.

**Not a match**:
- network segmentation and foundational infrastructure of the landing zone — DPQ_O005.

**Why this tier**: the hierarchy, inheritance and enforcement models are non-portable, so governance is re-architected from the ground up.

**The agent should ask:**
- Has the BU implemented a formal landing zone or cloud foundation with governance-as-code?
- How many preventive controls (service control policies, deny policies, organisation constraints) are in place? How many are custom versus provider-managed?
- Is governance inherited through a hierarchy (account tree, management group tree, folder tree), and how deep is that hierarchy?
- Were these governance decisions documented in a provider-neutral governance framework, or only in the provider-specific implementation?

---

#### DPQ_O004-L4. Compliance evidence archives are locked in provider-specific schemas and storage
**Synopsis**: The BU's continuous-compliance evidence history is held in the provider's own schemas and stores, with regulatory weight.

**Matches when the answer shows**:
- audit evidence (configuration snapshots, compliance evaluation history, findings, remediation trails) exists in the provider's native tools or formats, AND it is relied on for regulatory or audit purposes.

**Not a match**:
- evidence already exported to a provider-independent store (SIEM, GRC platform) with documented provenance — weaker; the generation process still must be rebuilt.

**Why this tier**: no evidence interchange format exists, so the historical compliance narrative must be kept on the old provider or rebuilt, possibly with re-certification.

**The agent should ask:**
- How long has the BU been accumulating compliance evidence on the current provider? Is there a regulatory requirement to maintain historical compliance records for a specific retention period?
- Are compliance evaluation results exported to a provider-independent store (e.g., a SIEM, GRC platform, or data warehouse), or do they exist only in the provider's native format?
- Would auditors accept compliance evidence from a different provider's tooling without re-validation, or would the compliance posture need to be re-established from scratch?
- Has the BU adopted any open standards for security event normalisation (such as OCSF) that could reduce evidence portability friction?

---

### Medium Constraints
#### DPQ_O004-M1. Provider-specific security baselines require re-implementation on the target provider
**Synopsis**: The BU has adopted the provider's curated security baseline, which must be re-implemented against the target's equivalent baseline.

**Matches when the answer shows**:
- the BU uses the provider's own security baseline standard or benchmark, possibly customised with exceptions or added checks.

**Not a match**:
- custom rules written by the BU — DPQ_O004-L1.

**Why this tier**: the target already offers an equivalent baseline; the work is mapping customisations and validating coverage.

**The agent should ask:**
- Which provider security baseline has the BU adopted? Have they customised it (added exceptions, tightened thresholds, added custom checks)?
- Does the BU track compliance against the baseline as a KPI or report it to leadership/regulators?
- Are any regulatory requirements met specifically through the current provider's baseline (e.g., a regulator accepted the provider's specific compliance standard as evidence)?

---

#### DPQ_O004-M2. Compliance framework mappings are provider-specific implementations of common standards
**Synopsis**: The BU relies on the provider's pre-built mappings of standards (NIST, PCI, HIPAA, FedRAMP) to automated checks.

**Matches when the answer shows**:
- compliance against a standard is checked through the provider's pre-built conformance packs or regulatory initiatives.

**Not a match**:
- the framework named without how it is implemented — ask whether provider-native mappings or portable tools check it.

**Why this tier**: the standard is portable; the target's mapping must be validated for gaps and audit references updated.

**The agent should ask:**
- Which compliance frameworks has the BU implemented using provider-native mappings?
- Has the BU customised the framework mapping (added controls, modified thresholds, excluded specific checks)?
- Do auditors reference the provider's specific check identifiers in audit reports, or do they reference the underlying standard's control IDs?
- Has the BU mapped the delta between its current provider's framework coverage and the target provider's coverage for the same standard?

---

#### DPQ_O004-M3. Event-driven compliance monitoring uses provider-specific event schemas and routing
**Synopsis**: The BU's compliance state changes drive tickets, escalations or dashboards through the provider's event bus and schemas.

**Matches when the answer shows**:
- compliance events trigger downstream workflows (ticket creation, escalation, dashboards) through provider-specific event routing.

**Not a match**:
- event-driven application architecture outside governance — WCQ004 / DPQ_D008.

**Why this tier**: the event pattern is well understood; schemas, filters and consumers are remapped.

**The agent should ask:**
- Has the BU built event-driven compliance workflows beyond basic notification (e.g., automated ticket creation, escalation chains, compliance dashboards fed by event streams)?
- How many event routing rules and consumers exist in the current compliance event architecture?
- Are downstream systems (ticketing, SIEM, dashboards) configured to parse the current provider's event schema, and would they need reconfiguration?

---

### Small Constraints
#### DPQ_O004-S1. Adoption of cross-provider policy tooling reduces but does not eliminate switching costs
**Synopsis**: Much of the BU's governance runs in cross-provider policy engines or policy-as-code frameworks, a portable layer.

**Matches when the answer shows**:
- governance rules are implemented in a cross-provider policy engine or policy-as-code framework for its controls.

**Not a match**:
- portable tools that reference provider-specific resource types throughout — ask how provider-agnostic the policies are.

**Why this tier**: the portable layer carries over; native controls still need adapting in proportion to what remains.

**The agent should ask:**
- Does the BU use any cross-provider policy engines or policy-as-code frameworks (or equivalent tooling)?
- What percentage of governance rules are implemented in the portable layer versus the provider-native layer?
- For the portable layer, are policies written in a truly provider-agnostic way, or do they reference provider-specific resource types through the tool's abstraction?
