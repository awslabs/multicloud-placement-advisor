# DPQ_C003: Exclusive Support Offerings

## Question
Do the resources required for the workload align with support offerings which are available on a provider?

## Question Goal
Identifies specialised support requirements that favour a specific provider. Determines whether the workload requires support capabilities (response times, technical depth, dedicated resources, architecture reviews) that only one provider can deliver.

## Scope
**Covers**: Enterprise support tier differences across providers, dedicated technical account manager availability, premium support response time commitments for critical issues, architecture review and well-architected assessment services, 24/7 critical support availability and escalation paths, specialised support for specific services or technology domains, support for compliance and regulatory workloads, training and enablement services included in support agreements.
**Does not cover**: Commercial SLA guarantees (DPQ_C006 — that covers SLA terms, this covers support services), discount programs (DPQ_C004), spend commitments (DPQ_C007), strategic ISV and vendor alliances and co-sell programmes with a provider (DPQ_C005), team skills and internal expertise (DPQ_O001), solution accelerators (DPQ_D004), industry expertise (DPQ_D003).

## Severity Test

**This question measures**: How restrictive the support dependency on one provider is — whether the workload's support needs are contractually, operationally, or compliance-bound to a single provider's exclusive offerings.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The support arrangement is structurally inseparable — cross-product bundled contracts, compliance-gated support tiers with personnel clearance requirements, or embedded managed operations where the provider actively runs monitoring/patching/incident response for the workload. Unwinding requires contract renegotiation, re-certification, or rebuilding an entire operational layer. | ANY ONE of: (1) bundled support contracts tied to non-cloud spend with hard, non-renegotiable minimum-spend floors; (2) compliance frameworks that mandate specific support personnel attributes (clearance, jurisdiction); (3) provider-managed operations services embedded in the workload's daily operations (monitoring, patching, incident response). | the support tier is written into security plans or audit artefacts; there is no in-house operations capability. | a single-product support path exists and only standard renegotiation is needed. |
| **Medium** | The support dependency is operationally significant but replaceable — a mature TAM relationship with accumulated architecture knowledge, reliance on support-gated tooling (expanded advisory checks, proactive monitoring, event management), or percentage-of-spend pricing that makes consolidated placement cheaper. Switching requires rebuilding relationships and restructuring operational processes. | ANY ONE of: (1) a long-standing TAM relationship; (2) specific support-tier features built into operational runbooks; (3) support pricing structures where splitting providers would increase effective costs; (4) bundled support contracts without hard spend floors (renegotiable); (5) enterprise support features unavailable in the region the workload must use. | runbooks depend on support-gated features; the region lacks full support elsewhere. | features are nice-to-have. |
| **Small** | The support dependency is administrative — overlapping contract terms during migration, training credits or certification prep tied to the current support plan, or standard premium response-time SLAs available at equivalent tiers from other providers. Switching follows standard procurement and retraining procedures. | ANY ONE of: (1) contract minimum terms; (2) training entitlements; (3) response-time commitments that are broadly matched across providers at comparable tiers. A matching support tier name or headline response time does not on its own establish this tier: what is included behind the tier must be compared. | long minimum terms with auto-renewal. | no minimum term. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C003-ORG-L1. Contoso Claims Processing platform: AWS managed operations with compliance-gated support
**Synopsis**: Contoso's Claims Processing platform is operated day to day by "AWS" managed operations under a clearance-gated support tier.

**Matches when the answer shows**:
- the answer names the Claims Processing platform (Contoso's claims platform).

**What the organisation knows**:
- AWS runs an embedded managed-operations service for the platform — the provider actively performs monitoring, OS and middleware patching, and first-line incident response as part of the platform's daily operations.
- The support tier is compliance-gated: the regulated nature of claims data requires support personnel with specific security clearance and jurisdiction attributes that only AWS's accredited support chain currently satisfies.
- The runbooks, escalation paths, and on-call rotations are built entirely around AWS's managed-operations tooling, with no equivalent operational layer run in-house.
- A past internal review concluded that unwinding this would require re-certifying a new provider's support chain and rebuilding the entire managed-operations layer, treated organisationally as a structural dependency on AWS.

**Not a match**:
- a platform the answer does not name as the Claims Processing platform — it is not unequivocally this workload.

**Why this tier**: embedded managed operations plus a compliance-gated support chain (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C003-L1. Cross-Product Support Bundling Creates Inseparable Dependencies
**Synopsis**: The support contract is bundled across cloud and non-cloud products with hard spend floors, so moving one workload barely reduces its cost.

**Matches when the answer shows**:
- enterprise support is one contract spanning cloud and non-cloud products (productivity, enterprise applications, on-premises licences) with fees as a percentage of total vendor spend, AND the contract carries hard, non-renegotiable minimum-spend floors or lock-in terms.

**Not a match**:
- a bundle that can be unwound through standard renegotiation, with no hard floor — Medium gate item 4.
- a single-product cloud-only support contract.

**Why this tier**: unwinding needs contract renegotiation, re-procurement and new support relationships for the migrated workload — none of which exist today.

**The agent should ask:**
- Is your enterprise support contract bundled with non-cloud products from the same vendor (e.g., productivity suites, enterprise applications, on-premises licences)?
- What percentage of your total support contract cost is attributable to cloud infrastructure versus other product lines?
- Does your contract calculate support fees as a percentage of total vendor spend, or is cloud support priced independently?
- If you migrated this workload to another provider, would your existing support contract cost decrease, stay the same, or require formal renegotiation?
- Are there minimum spend thresholds or contractual floors that would persist even if cloud consumption dropped?
- Does your contract include a hard, non-renegotiable minimum-spend floor, or could the bundle be unwound through standard contract renegotiation?

---

#### DPQ_C003-L2. Compliance-Gated Support Tied to Regulatory Authorisations
**Synopsis**: A compliance framework requires the workload's support personnel to be cleared or jurisdiction-restricted, which the current support tier satisfies.

**Matches when the answer shows**:
- the workload's compliance framework mandates support personnel attributes (citizenship, security clearance, location), AND the current support tier meets it or is referenced in security plans or audits.

**Not a match**:
- the provider's certifications alone — DPQ_D001 / DPQ_D009.

**Why this tier**: proving the new provider's support chain meets the same requirements can take months of audit and re-certification.

**The agent should ask:**
- Does this workload operate under a compliance framework that mandates specific attributes for support personnel (e.g., citizenship, security clearance, geographic location)?
- Is your current support tier explicitly referenced in your security plan, system security plan, or audit documentation?
- Have you undergone compliance audits that validated your provider's support arrangement as meeting regulatory requirements?
- If you migrated this workload, would your compliance authority (ATO, certification body, auditor) require re-validation of the new provider's support model?
- Does your incident response plan reference specific support SLAs or escalation paths from your current provider?

---

#### DPQ_C003-L3. Deeply Embedded Managed Operations Services
**Synopsis**: The provider actively runs the workload's monitoring, patching, backup, compliance enforcement or incident response as a managed-operations service.

**Matches when the answer shows**:
- a provider-managed operations service, bought beyond the standard support plan, performs monitoring, patching, backup, compliance-rule enforcement or incident response for the workload, often with designated operations engineers.

**Not a match**:
- advisory support or a TAM relationship only — DPQ_C003-M1.
- a managed platform service whose operations are part of the service itself (not a support add-on) — WCQ001–WCQ008.

**Why this tier**: the operational layer is largely provider-native and must be redesigned, rebuilt or procured from a third party.

**The agent should ask:**
- Does this workload use a provider-managed operations service that handles monitoring, patching, compliance enforcement, or incident response on your behalf?
- Are compliance rules (e.g., for specific regulatory frameworks) enforced automatically through the managed operations service?
- Does the provider's operations team have designated engineers who understand your specific workload and environment?
- If this managed operations service were removed, does your organisation have the internal capability and tooling to replicate these operational functions?
- How long did it take to onboard this workload into the managed operations service, and how much of that configuration is provider-specific?

---

### Medium Constraints
#### DPQ_C003-M1. Technical Account Manager Relationship and Institutional Knowledge
**Synopsis**: A technical account manager holds accumulated knowledge of the workload's architecture, which is lost on migration.

**Matches when the answer shows**:
- a designated TAM or named support contact holds accumulated knowledge of this workload's architecture and history, AND the workload relies on them for health reviews, escalations or strategic decisions.

**Not a match**:
- the team's own skills — DPQ_O001.

**Why this tier**: every major provider offers TAM-equivalent roles; the cost is the ramp-up and knowledge loss.

**The agent should ask:**
- Does this workload benefit from a designated Technical Account Manager or equivalent named support contact?
- How long has the current TAM relationship been active, and how much architecture-specific context has the TAM accumulated?
- Does the TAM coordinate support across multiple workloads or business units, such that migrating one workload would disrupt support coordination for others?
- Does the TAM play a role in escalation management for critical incidents affecting this workload?
- Has the TAM developed customised support plans, operational runbooks, or strategic reviews that are specific to this workload?

---

#### DPQ_C003-M2. Support-Gated Operational Features and Tooling
**Synopsis**: The workload's runbooks use operational features gated behind the current support tier (expanded advisory checks, proactive monitoring, event management).

**Matches when the answer shows**:
- operational procedures or incident response are built around features available only at the current support tier.

**Not a match**:
- standard features available at every tier.

**Why this tier**: capability categories exist across providers; processes are restructured around different features.

**The agent should ask:**
- Which operational features does this workload depend on that are only available at your current support tier (e.g., expanded advisory checks, proactive monitoring, event management, architecture-aware support)?
- Are your incident response runbooks or operational procedures built around specific support-tier features?
- Does your team use provider-specific automated recommendation or optimisation tools that are gated behind the support plan?
- If you moved to a different provider's equivalent support tier, which specific features would be missing or would need to be sourced separately?
- Has the provider built pre-loaded knowledge of your architecture that accelerates support interactions?
- Is the feature a must-have that would block migration if unavailable, or a nice-to-have convenience that would simply require adjustment?

---

#### DPQ_C003-M3. Percentage-of-Spend Support Pricing Creates Scale-Dependent Economics
**Synopsis**: Support is priced as a graduated percentage of spend, so splitting workloads raises effective support cost.

**Matches when the answer shows**:
- support fees depend on total spend with declining marginal rates, OR the contract includes migration assistance, reviews or training that would be bought separately elsewhere.

**Not a match**:
- flat-fee support.

**Why this tier**: the support procurement and financial model must be restructured — established frameworks with meaningful effort.

**The agent should ask:**
- How is your current support contract priced — flat fee, percentage of consumption, or tiered?
- What is your current effective support rate, and at what spend level does the next pricing tier activate?
- If this workload migrated, would your remaining spend on the current provider push you into a higher support rate tier?
- Would you need to establish a new enterprise support contract on the destination provider, and if so, what is the minimum monthly commitment?
- Does your current support contract include migration assistance, architecture reviews, or training that would need to be separately procured on the destination provider?

---

#### DPQ_C003-M4. Regional Support Availability Gaps
**Synopsis**: The workload must run in a region where some enterprise support services are not delivered.

**Matches when the answer shows**:
- the workload is bound to a region (residency or sovereignty) AND proactive support services (TAM advisory, reviews, monitoring) are excluded there on a provider.

**Not a match**:
- the residency requirement itself — DPQ_G002.

**Why this tier**: the support model is assessed and adapted for regional gaps, which may limit provider options.

**The agent should ask:**
- Does this workload have data residency or sovereignty requirements that constrain it to a specific geographic region?
- Have you verified that your required support tier's full feature set is available in the region where this workload must operate?
- Are there proactive support services (TAM advisory, architecture reviews, operational monitoring) that are excluded from your workload's region?
- If you needed to change provider, have you confirmed that the destination provider offers equivalent enterprise support in the required region?
- If the regional support gap exists, what specifically is lost, and would support delivered remotely from another region, or by a provider-authorised supplier on the provider's behalf, be permissible under this workload's regulatory or operational constraints?

---

### Small Constraints
#### DPQ_C003-S1. Support Contract Minimum Terms and Early Termination
**Synopsis**: The support contract has a minimum term or renewal cycle, creating overlapping costs during migration.

**Matches when the answer shows**:
- the concern is minimum term, auto-renewal, early termination or dual support during a transition.

**Not a match**:
- regulatory switching-charge rules — a separate matter.

**Why this tier**: managed through standard procurement and contract planning.

**The agent should ask:**
- What is the minimum term and renewal cycle of your current enterprise support contract?
- If you began migrating this workload, would you need to maintain the current support contract during the transition period?
- Does your support contract include early termination provisions, or would you need to serve the full term?
- Have you estimated the cost of maintaining dual support contracts during a migration window?

---

#### DPQ_C003-S2. Provider-Specific Training and Skills Investment in Support-Delivered Enablement
**Synopsis**: Training credits, workshops or certification prep come with the current support plan and would need replacing.

**Matches when the answer shows**:
- the team's enablement (training credits, expert workshops, learning portals) is delivered through the support agreement.

**Not a match**:
- deep production expertise in one provider's tooling — DPQ_O001.

**Why this tier**: retraining follows established paths every provider offers.

**The agent should ask:**
- Has your team received provider-specific training through your support agreement (e.g., training credits, expert workshops, certification preparation)?
- How many team members would require retraining on the destination provider's platform?
- Does your current support agreement include training credits or a learning portal that would be lost on migration?
- Are the operational skills your team uses for this workload (monitoring, troubleshooting, optimisation) deeply tied to provider-specific tooling delivered through the support relationship?
