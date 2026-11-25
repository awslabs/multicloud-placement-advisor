# DPQ_C005: Strategic Partner Lock-in

## Question
Does the workload include third party solutions which are strategic partners with a provider?

## Question Goal
Identifies strategic partnerships between third-party solution vendors and cloud providers that create commercial advantages. Determines whether third-party solutions used by this workload have preferential relationships with one provider that deliver better pricing, tighter integration, or co-supported deployments.

## Scope
**Covers**: ISV partnership programs and co-selling arrangements with specific providers, integrated marketplace listings with preferential pricing, joint go-to-market initiatives between ISVs and cloud providers, preferred partner status providing early access or enhanced support, co-innovation and joint engineering programs, provider-exclusive distribution or deployment models for third-party solutions, impact of strategic partnerships on support escalation and issue resolution.
**Does not cover**: Marketplace capabilities as a platform feature (DPQ_D007), licence restrictions on provider deployment (DPQ_C001), discount programs (DPQ_C004), spend commitments (DPQ_C007), support offerings from the provider itself (DPQ_C003), industry expertise of the provider (DPQ_D003), solution accelerators built by the provider (DPQ_D004).

## Severity Test

**This question measures**: How restrictive the commercial binding is between the workload's third-party ISV solutions and a single cloud provider's partnership ecosystem.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | An ISV solution the workload depends on is co-engineered with one provider (provisioned from the provider's console, co-managed support, unified billing) or the ISV's primary revenue channel runs exclusively through one provider's co-sell program — the partnership creates a deployment model that does not exist on other providers. A harder variant of this lock-in exists where the ISV is contractually bound to exclusive distribution, OEM, or provider-branded-only arrangements, foreclosing multi-provider distribution entirely regardless of technical feasibility. | ANY ONE of: (1) the answer names an ISV whose solution is natively integrated into the provider's platform (provisioned from the provider's console, co-managed); (2) states the ISV only co-sells or distributes through one provider's marketplace with no equivalent presence elsewhere; (3) states the ISV is contractually restricted from distributing through other providers. | the ISV is contractually exclusive; several critical ISVs are bound this way. | the ISV offers a self-managed deployment on the target with acceptable operations. |
| **Medium** | ISV marketplace purchases draw down the organisation's existing spend commitment with one provider, or the ISV receives significant financial incentives (cloud credits, MDF, cash incentives) from one provider that influence their investment priority — creating financial preference but not hard technical lock-in. | ANY ONE of: (1) ISV purchases count toward a spend commitment; (2) ISV partner program benefits are concentrated on one provider; (3) ISV solutions are procured exclusively through one provider's marketplace private offers or channel offers. | a large share of the commitment is retired through ISV purchases; much commitment term remains. | a small share, near the end of the term. |
| **Small** | ISV co-sell pipeline tooling, partner tier credentials, or marketplace listing mechanics are provider-specific but can be re-established on a target provider through documented onboarding processes. | The answer mentions ANY ONE of: (1) co-sell opportunity management on one provider's platform; (2) non-transferable partner certifications; (3) marketplace listing differences — AND no deeper financial or integration dependency. An ISV being listed on several marketplaces does not on its own establish this tier: co-sell depth and commitment drawdown can still differ by provider. | active co-sell deals would be disrupted. | listing or tooling only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C005-ORG-L1. Contoso Customer Data Platform: ISV product co-engineered with, and exclusive to, AWS
**Synopsis**: Contoso's Customer Data Platform depends on an ISV product co-engineered with "AWS" and contractually distributed only through AWS.

**Matches when the answer shows**:
- the answer names the Customer Data Platform (Contoso's CDP) or its third-party ISV customer-data product together with that platform.

**What the organisation knows**:
- The platform depends on a third-party ISV customer-data product that is co-engineered with AWS — it is provisioned directly from the AWS console, billed through AWS unified billing, and jointly supported under a co-managed arrangement.
- The ISV distributes this product exclusively through AWS's co-sell programme and is contractually bound to AWS-only distribution, with no marketplace presence or deployment model on the two target providers.
- The native console integration and co-managed support chain create a deployment model that simply does not exist elsewhere, so the dependency cannot be reproduced by re-procuring on another provider.
- A past vendor review concluded the ISV relationship forecloses multi-provider distribution regardless of technical feasibility, treated organisationally as a hard commercial lock to AWS.

**Not a match**:
- a platform or ISV product the answer does not name as the Customer Data Platform's — it is not unequivocally this dependency.

**Why this tier**: a co-engineered, contractually exclusive ISV deployment model that does not exist on other providers (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C005-L1. Deep native integration programs between ISV and cloud provider create provider-specific deployment surfaces
**Synopsis**: The workload uses an ISV solution co-engineered with one provider — provisioned from its console, co-managed and co-supported — a deployment model absent elsewhere.

**Matches when the answer shows**:
- an ISV solution is provisioned from the provider's management console, uses the provider's identity and access management, and is co-developed or co-managed with the provider (support flows through the provider), AND
- that integrated deployment model is not available on the target providers.

**Not a match**:
- a standard marketplace listing the ISV deploys independently — DPQ_D007 for marketplace features; Small here if only listing mechanics differ.
- the ISV product available on the target with the same integration.

**Why this tier**: the dependency is on the co-engineered deployment model, not the product; moving needs an equivalent ISV integration on the target or a re-architected way of consuming the product.

**The agent should ask:**
- Does the workload consume any third-party ISV solutions that are provisioned directly from the cloud provider's management console rather than deployed independently by the ISV?
- Are any ISV integrations co-developed or co-managed with the cloud provider, such that support tickets flow through the provider rather than the ISV directly?
- If the ISV solution is available on other providers, is it available with the same level of integration (native provisioning, unified billing, shared telemetry), or only as a standard marketplace listing or self-managed deployment?
- What would the operational impact be of moving from a natively integrated deployment to a self-managed deployment of the same ISV product?

#### DPQ_C005-L2. Co-sell eligibility tied to platform-specific deployment requirements creates structural lock-in for ISV revenue channels
**Synopsis**: A critical ISV's revenue channel runs through one provider's co-sell programme, so it has little incentive or ability to support other providers.

**Matches when the answer shows**:
- a critical ISV co-sells or distributes primarily or only through one provider's co-sell programme or marketplace, with no equivalent partner status elsewhere, OR
- the ISV is contractually bound to exclusive, OEM or provider-branded-only distribution.

**Not a match**:
- an ISV with equivalent co-sell arrangements on several providers.
- co-sell pipeline tooling alone — DPQ_C005-S1.

**Why this tier**: rebuilding co-sell status means re-earning a trailing revenue history from zero on the new platform — a multi-quarter-to-multi-year undertaking.

**The agent should ask:**
- Do any critical ISV vendors in the workload's stack participate in a cloud provider's co-sell program (e.g., the provider's sales team actively sells the ISV's solution)?
- Is the ISV's solution listed and transactable on multiple provider marketplaces, or only on one?
- If the ISV is co-selling with one provider, do they have equivalent partner status and co-sell arrangements with other providers?
- Has the ISV indicated whether they would support deployment on an alternative provider if the workload migrated?
- What percentage of the ISV's revenue flows through a single provider's marketplace or co-sell channel?

---

### Medium Constraints
#### DPQ_C005-M1. Customer spend commitment drawdown eligibility for ISV solutions creates financial preference for the current provider
**Synopsis**: The workload's ISV marketplace purchases draw down the organisation's spend commitment with one provider, which would stop on another provider.

**Matches when the answer shows**:
- the organisation has a cloud spend commitment AND ISV purchases through that provider's marketplace count toward it.

**Not a match**:
- the spend commitment mechanism itself — DPQ_C007 (do not double-count).
- direct ISV contracts with no marketplace drawdown.

**Why this tier**: nothing is rebuilt, but procurement must adapt and ISV costs become incremental rather than offset against the commitment.

**The agent should ask:**
- Does the organisation have a multi-year cloud spend commitment (enterprise agreement, committed-use contract, or similar)?
- Are ISV marketplace purchases currently counting toward that commitment drawdown?
- What percentage of the total commitment is being retired through third-party ISV marketplace purchases?
- If the workload moved to a different provider, would the same ISV solutions be eligible for commitment drawdown on the target provider's marketplace?
- Is the organisation approaching the end of its current commitment period, or is there significant remaining term?

#### DPQ_C005-M2. ISV partner programs provide escalating financial incentives that deepen platform dependency over time
**Synopsis**: A critical ISV receives significant credits, marketing funds or cash incentives from one provider, so its investment favours that provider.

**Matches when the answer shows**:
- a critical ISV receives financial incentives (cloud credits, marketing development funds, cash incentives) from one provider, OR has stated a provider preference driven by that programme.

**Not a match**:
- an ISV investing equally across provider partnerships.

**Why this tier**: incentives do not prevent multi-provider operation but make the ISV's support and investment favour one provider.

**The agent should ask:**
- Are any of the workload's critical ISV vendors receiving significant financial incentives (cloud credits, marketing funds, cash incentives) from the current cloud provider?
- Has the ISV communicated any provider preference driven by their partner program economics?
- Does the ISV invest equally in multiple cloud provider partnerships, or is there a clear primary provider?
- If the workload migrated, would the ISV's support and investment level change because of different partner program benefits on the target provider?

#### DPQ_C005-M3. Provider-specific channel and private-offer distribution structures create friction for ISV multi-provider distribution
**Synopsis**: Critical ISV solutions are bought only through one provider's marketplace private offers or channel partners, whose workflows differ elsewhere.

**Matches when the answer shows**:
- critical ISV solutions are procured through the current provider's marketplace private offers or channel-partner offers (not a standard public listing).

**Not a match**:
- basic listing-format re-onboarding only — Small.

**Why this tier**: billing integrations, private-offer workflows and channel authorisations must be reconfigured on the target — adapting existing capability.

**The agent should ask:**
- Are any critical ISV solutions procured exclusively through the current provider's marketplace private offers or channel partner offers, rather than a standard public listing?
- If the workload moved, are those ISV solutions available for purchase through the target provider's equivalent channel/private-offer mechanism, or would they need to be procured through a direct contract?
- Would switching from marketplace billing to direct ISV billing affect the organisation's procurement processes, approval workflows, or financial reporting?
- Are there channel partners involved in the current ISV procurement that are specific to the current provider's marketplace channel program?

---

### Small Constraints
#### DPQ_C005-S1. Co-sell pipeline and opportunity management tooling is provider-specific
**Synopsis**: The workload's ISV relationship relies on one provider's co-sell pipeline tooling and CRM connectors, which can be reconfigured.

**Matches when the answer shows**:
- co-sell opportunities with an ISV are managed through a specific provider's pipeline tool or CRM connector.

**Not a match**:
- a change that also alters the ISV's co-sell status, funding, support or incentives — DPQ_C005-M2 / -L2.

**Why this tier**: new CRM integrations follow documented onboarding — no custom systems.

**The agent should ask:**
- Does the organisation's relationship with any ISV depend on co-sell opportunities managed through a specific provider's pipeline management tools?
- Are there active co-sell deals in progress that would be disrupted by a provider change?
- Is this purely a pipeline-tool and CRM-connector change, or would the ISV's co-sell status, funding, support level, or eligibility also change if it moved to a different provider's tooling?

---

#### DPQ_C005-S2. Partner tier status and competency credentials are non-transferable between providers
**Synopsis**: A critical ISV's partner tier and competency credentials on one provider do not transfer and must be re-earned on the target.

**Matches when the answer shows**:
- an ISV's provider-specific partner tier, specialisation or certification affects how it delivers or supports the solution.

**Not a match**:
- high-tier co-sell status that needs platforming, validation and a revenue threshold to re-earn — DPQ_C005-L2 / -M1 (do not score twice).

**Why this tier**: re-certifying follows documented programmes; it adds lead time, not new capability.

**The agent should ask:**
- Do any critical ISVs hold provider-specific specialisations or certifications that influence how they deliver or support their solution?
- Would the ISV's partner tier on the current provider affect the level of support or engagement they can provide if the workload moved?
- Does re-establishing this credential on the target provider require only certification/recertification, or does it also require new platforming work, technical validation, or a trailing revenue threshold?
- Is there a material time or capability gap before the ISV reaches equivalent tier status on the target provider?
