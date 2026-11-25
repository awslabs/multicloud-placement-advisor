# DPQ_D002: Concentration

## Question
Are there concentration-based drivers to place this workload away from a provider?

## Question Goal
Identifies regulatory or resilience requirements for distributing workloads across providers to reduce concentration risk. Determines whether this workload must be placed away from a named provider, to satisfy diversity or continuity mandates. The strongest case is a workload that gives customers an alternative way to use a service already hosted on that provider; the pressure can also come from the organisation's critical services being concentrated there.

## Scope
**Covers**: Regulatory or supervisory requirements, in any industry, for multi-provider distribution or a credible provider exit, critical infrastructure resilience mandates requiring provider diversity, business continuity requirements for alternative service channels, disaster recovery strategies requiring cross-provider redundancy, operational resilience frameworks mandating provider independence, identification of existing workloads delivering the same business service on a specific provider, concentration of the organisation's critical services on a specific provider, inverted gravity — this question creates pressure AWAY from the named provider, whether the workload depends on a workload or data hosted in the same provider as the already hosted workload.
**Does not cover**: General resilience and uptime requirements (DPQ_D010), regulatory certifications (DPQ_D001, DPQ_D009), data residency (DPQ_G002), architectural portability (WCQ001-WCQ010), commercial commitments (DPQ_C007), open standards support (DPQ_D011), team skills and operational readiness (DPQ_O001).

## Severity Test

**This question measures**: How strong the regulatory or resilience pressure is to place this workload on a DIFFERENT provider from the named one — this is anti-gravity (pressure AWAY from the named provider).

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | An external obligation requires this workload to run on a different provider from the named one: a regulator directive to this organisation; a regulator-mandated concentration or exit assessment whose outcome, as accepted by the regulator, is that this business service cannot remain dependent on the named provider; or a binding customer or public-sector contract that requires provider diversification for this service. A regulation that requires concentration assessment and credible exit plans does not on its own require multicloud, so naming the regulation alone does not make this Large. No tested exit strategy or alternative deployment target exists today. | ALL of: (1) the answer names the specific regulator directive, regulation-mandated assessment outcome, or binding contract; AND (2) states that it requires an alternative provider for this service; AND (3) identifies the provider to place the workload away from; AND (4) indicates that no credible exit strategy or alternative target environment is in place. | the workload is the alternative channel to a service already on the named provider; it depends on nothing hosted there. | a partial cross-provider capability already exists. |
| **Medium** | The organisation has decided internally to distribute this workload away from the named provider: a board or executive mandate, an internal risk policy, a risk appetite threshold, or an internally commissioned risk assessment, without an external regulatory obligation requiring it. Some cross-provider capability may exist (e.g., DR patterns, network interconnects, operational familiarity with a second provider) but has not been tested or operationalised for this workload. | EITHER (1) the answer identifies the provider to place the workload away from AND describes a board or internal mandate, internal risk policy, risk appetite threshold or business continuity requirement driving diversification, AND makes clear that no external regulation requires it; OR (2) it describes partial cross-provider readiness that needs adaptation. | adding the workload would cross a stated concentration threshold. | cross-provider DR is already partly in place. |
| **Small** | Concentration risk is acknowledged as a general best practice consideration. The organisation may have documented provider dependencies and reviewed exit provisions, but there is no specific regulatory pressure, board directive, or risk threshold breach pushing this workload away from the named provider. Existing provider exit support mechanisms and documented procedures would cover the scenario if needed. | EITHER (1) the answer names the provider to place the workload away from but describes concentration risk as a general awareness item or future consideration rather than an active constraint; OR (2) indicates that exit strategies and provider contractual provisions are already in place and tested. Multi-region resilience within one provider does not on its own address provider concentration. | dependencies are documented but untested. | exit provisions are tested. |

The answer is **sufficient** when it meets one tier's resolution criterion AND states:
- **Source of the mandate** (WHEN the answer describes a mandate, policy or assessment): WHETHER it comes from an external regulation, regulator or binding contract, OR it is an internal decision. "Required under <a named law, regulation, regulator or contract>" is a complete answer.
- **Alternative channel:** WHETHER the workload gives customers an alternative way to use a service already hosted on the provider to place it away from. "It is not an alternative to a service on that provider" is a complete answer.
- **Shared dependency:** WHETHER the workload depends on a workload or data hosted on the provider to place it away from, and if so, on what. "No such dependency" is a complete answer.

## Organisational Knowledge

### Large Constraints
#### DPQ_D002-ORG-L1. Northwind Bank Payments Resilience programme: alternative channel must be away from AWS
**Synopsis**: Northwind Bank's Payments Resilience programme is the alternative channel to a payments service on "AWS", mandated to run elsewhere.

**Matches when the answer shows**:
- the answer names the Payments Resilience programme (Northwind Bank's) or its alternative payments channel together with that programme.

**What the organisation knows**:
- The bank already runs the primary retail payments service — the equivalent business function to this workload — on AWS, and this workload is the alternative channel customers would fall back to.
- A binding operational-resilience obligation and a board risk mandate require that the alternative channel for a critical business service does not share a single provider with the primary channel; a completed concentration-risk assessment formally required an independently hosted alternative to AWS.
- No tested exit strategy or alternative deployment target exists today — the bank has never operationalised a second provider for this service, so placing the alternative channel on AWS alongside the primary is not defensible.

**Not a match**:
- a programme or channel the answer does not name as the Payments Resilience programme — it is not unequivocally this workload.

**Why this tier**: anti-gravity — a binding mandate pushes the workload away from AWS, which already hosts the equivalent service, with no credible exit (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D002-L1. Financial Services Regulatory Exit Strategy Obligations Create Mandatory Provider-Independence Capability
**Synopsis**: A financial-services resilience regulation requires a tested exit strategy for this critical function, and none exists today.

**Matches when the answer shows**:
- the workload is a critical or important function under a financial-services resilience regulation that requires a documented, tested exit strategy, AND no tested exit strategy or alternative target environment exists for it.

**Not a match**:
- a tested exit plan already in place (to another provider, on-premises or a reduced-scope service) — Small gate item 2.
- the regulation named on its own — it requires assessment and exit planning, not multicloud; ask what it requires of this service.
- an exit-plan duty with no directive, assessment outcome or contract requiring an alternative provider — the Large gate needs that requirement; ask whether one exists.

**Why this tier**: building a tested exit — an alternative target, data portability pipelines, runbooks and retraining — creates capability that does not exist today.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- Is this workload classified as a critical or important function under any financial services regulation?
- Does the organisation have a documented and tested exit strategy for this workload's current provider?
- Has the exit strategy been validated through tabletop exercises or live testing?
- What is the target environment specified in the exit plan — on-premises, alternative provider, or undefined?
- How much provider-proprietary service integration exists in this workload that would require refactoring during an exit?
- Are contractual termination rights and transition support provisions in place with the current provider?

#### DPQ_D002-L2. Mandatory Concentration Risk Assessment Reveals Unacceptable Single-Provider Dependency for Critical Business Services
**Synopsis**: A completed, regulator-mandated concentration assessment formally requires an independently hosted alternative to the named provider.

**Matches when the answer shows**:
- a regulator-mandated concentration risk assessment has been completed, AND its outcome formally requires this service to have an independently hosted alternative (not another remediation).

**Not a match**:
- an assessment underway, or one concluding with enhanced exit planning, contract changes or documented risk acceptance.
- an internally commissioned assessment with no regulatory mandate — Medium.

**Why this tier**: remediation means re-architecting the workload for cross-provider deployment — regulatory discovery forcing capability that does not exist.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- How many distinct critical or important business functions does the organisation run on the named provider?
- Has a formal concentration risk assessment been completed for these workloads? What did it conclude?
- Did the completed assessment formally require this service to have an independently hosted alternative, rather than another remediation such as enhanced exit planning or risk acceptance?
- Can the organisation demonstrate substitutability — that the workload could be migrated to an alternative provider within an acceptable timeframe?
- Are there subcontracting chains (fourth parties) that create hidden concentration on the same underlying infrastructure?
- Does the organisation's risk appetite framework include explicit thresholds for cloud provider concentration?

### Medium Constraints
#### DPQ_D002-M1. Cross-Provider Disaster Recovery Architecture Requires Adapting Within-Provider Resilience Patterns to a Multi-Provider Model
**Synopsis**: The workload's continuity requirement calls for recovery on a different provider, which is not yet built or tested.

**Matches when the answer shows**:
- a business continuity or recovery requirement (RTO/RPO, resilience policy) needs recovery capability on a different provider, AND that cross-provider DR is not yet built or tested.

**Not a match**:
- multi-region or multi-zone recovery within one provider — resilience, not diversification (DPQ_D010).

**Why this tier**: replication, failover and interconnect components exist; combining and operating them across providers is substantial adaptation.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- What is the workload's current RTO and RPO, and can these be met through the current provider's multi-region capabilities alone?
- Is there a specific business continuity or regulatory requirement that mandates recovery capability on a different provider — or is within-provider multi-region sufficient?
- Has the organisation established private network connectivity between providers, or would this need to be built?
- What data replication latency and consistency requirements exist, and how do they affect cross-provider DR feasibility?
- Does the organisation have operational capability (skills, tooling, runbooks) to manage infrastructure on a second provider?

#### DPQ_D002-M2. Sector-Specific Supply Chain Resilience Mandates Require Provider Dependency Mapping and Substitutability Analysis
**Synopsis**: As a critical-infrastructure entity, the organisation must map cloud dependencies and show substitutability under supply-chain security rules.

**Matches when the answer shows**:
- the organisation is an essential or important entity under critical-infrastructure legislation, AND supply-chain risk management must cover cloud-provider dependency and substitutability for this workload.

**Not a match**:
- a regulator directive or assessment outcome requiring an alternative provider — Large.

**Why this tier**: existing risk methods are extended to provider-dependency mapping — adaptation, not a new capability.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- Is the organisation classified as an essential or important entity under critical infrastructure legislation?
- Has the organisation mapped its cloud provider dependencies as part of supply chain risk management?
- Are there sector-specific regulators that have issued guidance on cloud concentration for this organisation's industry?
- Has a substitutability assessment been performed for the workload's cloud services — i.e., are alternative providers technically capable of hosting this workload?
- Does the organisation's supply chain risk management process currently include cloud providers, or are they treated separately?

#### DPQ_D002-M3. Inverted Gravity — Existing Workloads on the Named Provider Push This Workload Away
**Synopsis**: Many of the organisation's critical services already run on the named provider, so adding this workload raises concentration past tolerance.

**Matches when the answer shows**:
- several critical business services already run on the named provider, AND placing this workload there would add to that concentration (or cross a stated threshold).

**Not a match**:
- a single provider used for non-critical services only.

**Why this tier**: a portfolio-level concentration view is added to existing risk assessment — known practices with new thresholds.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- How many critical or important business functions does the organisation currently run on the named provider?
- What is the total revenue, customer base, or operational dependency exposed to this single provider?
- Has the organisation defined a concentration risk threshold or tolerance level for any single provider?
- If the named provider experienced a prolonged multi-region outage, what percentage of the organisation's critical business services would be affected?
- Does adding this workload to the named provider cross any internal risk appetite thresholds or trigger regulatory reporting obligations?

#### DPQ_D002-M4. A Critical Third Party Provider Leaves the Firm's Own Duty to Plan Stressed and Non-Stressed Exits, and the Stressed Exit Must Work Without That Provider
**Synopsis**: The provider is a designated UK Critical Third Party, and the firm still needs stressed and non-stressed exit plans that work without it.

**Matches when the answer shows**:
- the workload relies on a material arrangement with a provider designated as a Critical Third Party, AND the firm must hold stressed and non-stressed exit plans for it.

**Not a match**:
- designation treated as reducing the firm's own obligations — it does not.
- a requirement to run on another provider — Large.

**Why this tier**: the duty is credible, tested exit plans (to any target), not running elsewhere; the stressed plan only works if the workload does not depend on what is hosted on the failed provider.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- Is the workload's provider a designated UK Critical Third Party, and does this workload rely on a material arrangement with it?
- Does the firm hold both a stressed and a non-stressed exit plan for this workload, and what is the target of each?
- Has the stressed exit plan been tested (tabletop exercise, gameday or partial-scope test)?
- Is this arrangement in scope of the FCA's material third party reporting from March 2027?

### Small Constraints
#### DPQ_D002-S1. Provider-Published Exit Support Mechanisms Reduce Friction but Require Procedural Execution
**Synopsis**: The provider's published exit frameworks, contract exit terms and free planned-exit egress would cover an exit through documented procedures.

**Matches when the answer shows**:
- the answer relies on the provider's exit planning guidance, contractual termination and transition support, or free egress for planned exits.

**Not a match**:
- a stressed exit where the provider is unavailable — DPQ_D002-M4.

**Why this tier**: following established procedures, not building new capability.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- Has the organisation reviewed the current provider's published exit planning guidance and contractual provisions?
- Does the existing contract include explicit termination rights, transition support obligations, and data portability commitments?
- Is the organisation aware of any free data transfer provisions for planned exits offered by the current provider?
- Has the organisation engaged the provider's account team to discuss exit planning as part of ongoing relationship management?

#### DPQ_D002-S2. Operational Resilience Framework Compliance Requires Standard Risk Documentation and Reporting
**Synopsis**: Concentration is handled as standard supplier-dependency documentation and review under general resilience frameworks.

**Matches when the answer shows**:
- cloud-provider dependencies are documented in business continuity or supplier-risk processes, with no active pressure to move.

**Not a match**:
- a board mandate or risk threshold breach — Medium.

**Why this tier**: standard documentation and reporting procedures.

**The agent should ask:**
- Does the workload give customers an alternative way to use a service already hosted on that provider?
- Does the workload depend on a workload or data hosted on that provider?
- Does the organisation's business continuity programme currently document cloud provider dependencies?
- Are cloud providers included in the organisation's supplier risk assessment and monitoring processes?
- Is there a periodic review cycle for cloud provider risk that covers changes in service, ownership, or security posture?
- Are cloud provider dependencies reflected in the business impact analysis for this workload?
