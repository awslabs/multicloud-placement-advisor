# DPQ_O002: BU Scope Single Provider

## Question
Does the workload sit within a business unit whose workloads are scoped to a provider?

## Question Goal
Identifies organisational boundaries that constrain provider choice. Determines whether the workload's business unit has standardised on a single provider for all workloads, creating operational, governance, and cost efficiencies that would be disrupted by placing this workload elsewhere.

## Scope
**Covers**: BU-wide provider standardisation policies, shared operational practices and runbooks built for one provider, centralised cloud platform teams supporting only one provider, cost management and chargeback models assuming single-provider scope, security and compliance posture built for one provider environment, impact on BU operations of introducing a second provider, organisational change management requirements for multi-provider adoption.
**Does not cover**: Team skills depth (DPQ_O001 — that covers individual expertise, this covers organisational scope), BU-built accelerators (DPQ_O003), BU governance controls (DPQ_O004), cloud foundation infrastructure (DPQ_O005), concentration risk requirements (DPQ_D002), commercial spend commitments (DPQ_C007), licensing restrictions (DPQ_C001).

## Severity Test

**This question measures**: how deeply the business unit's operational model, governance, and institutional processes are anchored to a single provider — creating organisational gravity that resists placing workloads elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The BU has built its platform team capability, operational runbooks, security/compliance posture, and governance framework entirely around one provider. Introducing a second provider requires building parallel organisational infrastructure (landing zones, IaC modules, incident response procedures, compliance evidence) that does not exist today. | The answer names the provider AND ANY ONE of: (1) a dedicated platform team or CCoE built for that provider; (2) provider-specific runbooks and incident response procedures; (3) a compliance posture (e.g. SOC 2, ISO 27001, PCI DSS) evidenced against that provider's controls. | several of these hold together; the platform team has never supported another provider; certifications must be re-evidenced. | a provider-neutral abstraction layer or external identity provider already exists. |
| **Medium** | The BU has standardised on one provider with approved service catalogues, cost management models, or architectural standards, but these are governed through adaptable processes. Extending to a second provider requires reworking existing governance and FinOps practices, not building them from scratch. | The answer names the provider AND ANY ONE of: (1) an approved service catalogue; (2) a chargeback or cost allocation model; (3) architectural standards — AND no deep platform-team coupling, provider-specific runbooks or compliance certification tied to the provider. | policy enforcement is automated as policy-as-code; FinOps is wired to one provider's billing export. | standards are documented in provider-agnostic terms. |
| **Small** | The BU predominantly uses one provider but the coupling is limited to procurement relationships, support agreements, or informal preference rather than embedded operational processes. Adding a second provider follows established procurement and onboarding paths. | The answer names the provider AND describes the scope as primarily commercial relationships (support agreements, account management) or informal BU preference, AND mentions no provider-specific operational processes, governance frameworks or compliance dependencies. Using Terraform or Kubernetes does not on its own establish this tier: the operational layer above them stays provider-specific. | day-to-day decisions rely on the provider's account team. | preference only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_O002-ORG-L1. Contoso Payments business unit: standardised entirely on AWS
**Synopsis**: Contoso's Payments business unit runs all production on "AWS", with an AWS-only platform team, PCI DSS evidence and runbooks.

**Matches when the answer shows**:
- the answer names the Payments business unit (Payments BU) or its Payments Platform Engineering (PPE) team.

**What the organisation knows**:
- A dedicated Payments Platform Engineering team (internally "the PPE team") owns all landing zones, Terraform modules, and deployment pipelines for the BU. These are built exclusively against AWS's account hierarchy and policy engine. The PPE team has never provisioned a workload on any other provider.
- The BU holds PCI DSS attestation evidenced against AWS's control implementations, and its SOC 2 Type II report references AWS-native logging and key-management services as control evidence.
- Incident response runbooks are automated through AWS's native automation service; the on-call rota has no documented procedures for any other provider.
- Cost allocation and chargeback to Payments product teams is driven from AWS's billing export and a BU-specific tagging taxonomy. Finance consumes a monthly showback report generated from that export.

**Not a match**:
- a business unit the answer does not name as the Payments BU — it is not unequivocally this BU.

**Why this tier**: a second provider would require the PPE team to build parallel landing zones and pipelines, re-evidence PCI DSS and SOC 2, and rebuild on-call runbooks — none of which exist today (Large row).

## External Knowledge

### Large Constraints
#### DPQ_O002-L1. Centralised platform team capability built for a single provider
**Synopsis**: The BU's platform team (CCoE) built its landing zones, IaC modules, pipelines and golden paths for one provider only.

**Matches when the answer shows**:
- the BU has a dedicated platform team, CCoE or cloud enablement team, AND its landing zones, IaC modules, pipelines, service catalogue or golden paths are built around one provider.

**Not a match**:
- the team's individual skills — DPQ_O001.
- BU-built reusable tooling outside the platform — DPQ_O003.
- a provider-neutral platform layer (e.g. Kubernetes-based) that workloads consume — weaker; ask what stays provider-specific.

**Why this tier**: a second provider needs a new landing zone, rewritten modules, rebuilt pipelines and guardrails — net-new platform capability, even where patterns carry over.

**The agent should ask:**
- Does the BU have a centralised cloud platform team or CCoE? What provider is it built around?
- Has the platform team built landing zones, service catalogues, or golden paths? How provider-specific are they?
- What percentage of workloads consume platform-team-provided services (deployment pipelines, monitoring dashboards, environment provisioning)?
- Has the platform team ever supported a workload on a different provider? What was required?
- Is there any abstraction layer (e.g. a Kubernetes-based platform) that decouples workloads from provider-specific services?

---

#### DPQ_O002-L2. Provider-specific runbooks, incident response procedures, and operational playbooks
**Synopsis**: The BU's runbooks and incident-response procedures reference one provider's monitoring, automation and console workflows.

**Matches when the answer shows**:
- operational runbooks, playbooks or incident-response procedures reference or automate through the provider's native services, OR the on-call team has no procedures for another provider.

**Not a match**:
- runbooks written in provider-agnostic form on cross-platform tooling.

**Why this tier**: every procedure must be rewritten, tested and validated, and on-call proficiency rebuilt — capability that does not exist today for the new provider.

**The agent should ask:**
- How many operational runbooks and playbooks does the BU maintain? What percentage reference provider-specific services or tools?
- Are runbooks automated using provider-native automation services, or are they documented in provider-agnostic formats?
- How would incident response capability be affected if a workload ran on a provider the on-call team has no experience with?
- Has the BU documented its incident response procedures against a compliance standard (SOC 2, ISO 27001, PCI DSS)? Would a provider change trigger re-assessment?
- What is the current mean-time-to-resolve for incidents? What degradation would the BU accept during a transition period?

---

#### DPQ_O002-L3. Security and compliance posture anchored to one provider's control model
**Synopsis**: The BU's IAM model, security controls and compliance evidence (e.g. SOC 2, PCI DSS) are implemented against one provider's controls.

**Matches when the answer shows**:
- the BU holds certifications or attestations whose evidence references the provider's control implementations, OR its identity, key management or security tooling is built on the provider's native model.

**Not a match**:
- the regulatory mandate itself — DPQ_D001.
- the BU's governance automation and policy rules — DPQ_O004.
- the answer states that controls are inherited from an external, federated identity provider — those carry over to another provider.

**Why this tier**: IAM models differ structurally, and re-evidencing compliance needs an audit cycle for affected controls.

**The agent should ask:**
- What compliance certifications does the BU hold? Do they reference provider-specific control implementations in their evidence packages?
- How deeply integrated is the BU's identity model with the provider's native IAM? Is there a provider-agnostic identity layer (e.g. an external IdP federated into the provider)?
- Are encryption keys managed through the provider's native key management service? Are keys exportable?
- What security tooling (CSPM, SIEM integrations, vulnerability scanning) is provider-specific versus third-party?
- Would placing a workload on a different provider create a gap in the BU's compliance posture? How long would re-certification take?

---

### Medium Constraints
#### DPQ_O002-M1. Cost management and chargeback models built around one provider's billing structure
**Synopsis**: The BU's FinOps, cost allocation and chargeback are built on one provider's billing export, tagging and cost tools.

**Matches when the answer shows**:
- cost allocation, chargeback or showback runs from one provider's billing data, tagging schema or native cost tools.

**Not a match**:
- stranded commitments — DPQ_C007.
- FinOps on a third-party tool that normalises several providers — weaker.

**Why this tier**: FinOps concepts transfer; the implementation is adapted to a new billing source.

**The agent should ask:**
- How mature is the BU's FinOps practice? Is cost allocation automated or manual?
- Are cost allocation tags/labels standardised at the BU level? How provider-specific is the taxonomy?
- Does the BU use provider-native cost management tools exclusively, or a third-party tool that supports multiple providers?
- How are chargeback/showback reports consumed by finance? What would break if the billing data format changed?
- How would the BU maintain cost visibility during a transition period where workloads span two providers?
- Could the BU's FinOps process operate across both providers without standing up a new, parallel finance process?

---

#### DPQ_O002-M2. BU-wide approved service catalogues and architectural standards tied to one provider
**Synopsis**: The BU's approved service catalogue and architectural standards enumerate one provider's services.

**Matches when the answer shows**:
- the BU maintains an approved service catalogue, technology standards or reference architectures naming one provider's services, with a governance approval process.

**Not a match**:
- standards documented in provider-agnostic terms.

**Why this tier**: governance and review processes exist and are extended to a second provider — adaptation, not a build.

**The agent should ask:**
- Does the BU maintain an approved service catalogue or technology standards document? How provider-specific is it?
- What is the governance process for approving new services or technologies? How long does approval take?
- Are architectural reference patterns documented in provider-agnostic terms, or do they reference specific provider services?
- Would a workload on a different provider fall outside the BU's existing governance framework entirely, or could the framework be extended?
- Who owns the service catalogue and standards? What organisational authority would be needed to add a second provider?
- Is policy enforcement automated (policy-as-code) or manual review-based? Automated enforcement is harder to extend to a second provider than manual review.

---

### Small Constraints
#### DPQ_O002-S1. Provider-specific procurement relationships and support structures
**Synopsis**: The BU's tie to the provider is commercial — support agreements, account team, escalation paths.

**Matches when the answer shows**:
- the BU's coupling to the provider is an enterprise support agreement, technical account management or escalation path, or an informal preference.

**Not a match**:
- reliance on the provider's account team for architecture or incident decisions — a deeper operational dependency (Medium or Large).

**Why this tier**: a second support agreement follows standard procurement.

**The agent should ask:**
- Does the BU have an enterprise support agreement with its current provider? What tier?
- How dependent is the BU on its technical account manager or solutions architect relationship for day-to-day operations?
- Does the BU's procurement team have experience establishing agreements with cloud providers, or would this be a first?
- Are escalation paths for critical incidents documented in a way that assumes a single provider's support channel?
- Does the support/procurement relationship mask a deeper operational dependency (e.g. reliance on the provider's TAM for architectural decisions or incident escalation) that would otherwise be scored as a Medium or Large constraint elsewhere?
