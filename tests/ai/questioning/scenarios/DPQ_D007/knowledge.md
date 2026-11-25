# DPQ_D007: Marketplace Capabilities

## Question
Does a provider offer unique marketplace capabilities that align with the workload's goals?

## Question Goal
Identifies marketplace ecosystem strategic value for the workload. Determines whether one provider's marketplace offers pre-integrated solutions, third-party ISV software, or procurement advantages that are unavailable or weaker on other platforms.

## Scope
**Covers**: Provider marketplace breadth and depth of relevant third-party solutions, pre-integrated ISV solutions available only through one marketplace, marketplace procurement and billing simplification, co-selling and go-to-market advantages for ISVs selling through that marketplace, pre-configured software bundles and AMI/container image ecosystems, marketplace-exclusive pricing or licensing models, SaaS and data exchange offerings unique to one marketplace.
**Does not cover**: Strategic ISV and vendor alliances and co-sell programmes with a provider, as commercial arrangements (DPQ_C005), unique provider-built solutions (DPQ_D006), solution accelerators (DPQ_D004), discount programs (DPQ_C004), licensing restrictions (DPQ_C001, DPQ_C002), industry expertise (DPQ_D003), technology specialisation (DPQ_D005).

## Severity Test

**This question measures**: How exclusive and irreplaceable a provider's marketplace ecosystem is for this workload — the depth of procurement, integration, and commercial coupling through marketplace channels.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload depends on marketplace-procured products with deep platform coupling: committed-spend drawdown through marketplace purchases, cloud-native data exchange subscriptions for critical data feeds, or SaaS products with three-way identity/billing/network integration through the marketplace. Replacing these requires contract renegotiation, alternative data delivery, or ISV re-integration on another platform. | The answer names specific marketplace-procured products AND ANY ONE of: (1) committed spend counting toward marketplace purchases; (2) data exchange subscriptions for operational data; (3) SaaS products using the provider's identity, metering or private connectivity. | several of these couplings apply to the same product; a large commitment with much term left; data publishers list only on this provider. | one coupling on one product, with an alternative delivery path. |
| **Medium** | The workload uses marketplace products with moderate coupling: private marketplace governance catalogs that would need rebuilding, negotiated private offers with non-transferable terms, or VM/container images with embedded provider-specific licensing enforcement. These are rebuildable but require significant procurement, compliance, or ISV coordination effort. | ANY ONE of: (1) curated or approved product catalogs; (2) custom-priced private offers with specific ISVs; (3) marketplace-distributed VM or container images with embedded metering — AND none of the deeper committed-spend or data exchange dependencies. | many catalog products or private offers; regulated procurement governance. | a few products with equivalent listings on the target. |
| **Small** | The workload uses marketplace primarily for billing consolidation or pay-as-you-go licensing convenience. The same ISV products are available through direct contracts or on other marketplaces, and the dependency is a procurement workflow preference rather than a technical or commercial lock-in. | The answer mentions marketplace purchases AND ANY ONE of: (1) describes them as billing convenience; (2) identifies that ISVs offer BYOL or direct licensing alternatives; (3) states that few products are involved with no committed-spend or integration coupling. An ISV being multi-cloud does not on its own establish this tier: the marketplace channel's coupling is a separate question. | marketplace billing is wired into ERP or cost-allocation systems. | few products, BYOL available. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D007-ORG-L1. Contoso Treasury Risk BU market-data pipeline: exchange feeds and integrated SaaS on AWS
**Synopsis**: Contoso's Treasury Risk BU market-data pipeline depends on "AWS" data-exchange feeds and a three-way-integrated marketplace SaaS.

**Matches when the answer shows**:
- the answer names the Treasury Risk BU, or its market-data pipeline together with that BU.

**What the organisation knows**:
- The workload consumes two critical third-party financial data feeds through AWS's native data exchange, delivered directly into AWS's storage and query services under AWS-specific IAM entitlements. Neither publisher lists the feeds on any other provider's exchange.
- The BU's ISV analytics product is a marketplace SaaS listing procured through AWS that authenticates via AWS's identity platform, meters and bills through AWS's entitlement/metering APIs, and receives traffic over AWS private connectivity — a three-way identity/billing/network coupling.
- Every one of these marketplace purchases counts toward Contoso's multi-year AWS committed-spend agreement; a prior review concluded that migrating would strand the remaining commitment and force the BU to renegotiate both the commitment and each ISV relationship.

**Not a match**:
- a pipeline or BU the answer does not name as the Treasury Risk BU's — it is not unequivocally this workload.

**Why this tier**: the data-exchange feeds and the three-way-integrated marketplace SaaS are non-portable marketplace dependencies locked to AWS (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D007-L1. Committed-spend drawdown through marketplace purchases creates financial lock-in that requires contract renegotiation to unwind
**Synopsis**: The workload's marketplace ISV purchases count toward a committed-spend agreement with one provider, so moving strands the commitment.

**Matches when the answer shows**:
- the organisation has a committed-spend or consumption commitment with the provider, AND marketplace ISV purchases for this workload count toward it.

**Not a match**:
- the commitment mechanism itself with no marketplace purchases involved — DPQ_C007.
- ISV commitment drawdown as an ISV programme eligibility question — DPQ_C005-M1 (do not double-count).

**Why this tier**: moving means absorbing the unfilled commitment or renegotiating it — commercial negotiation that can take months; drawdown terms depend on the specific agreement.

**The agent should ask:**
- Does your organisation have a cloud committed spend agreement (multi-year commitment or consumption commitment) with any provider?
- What is the total value and remaining term of that commitment?
- What percentage of your marketplace ISV purchases currently counts toward that committed spend drawdown?
- If you migrated this workload, how much of the committed spend would remain unfilled, and what are the contractual consequences of under-spending?

#### DPQ_D007-L2. Cloud-native data exchange subscriptions lock data access to one provider's platform
**Synopsis**: Critical third-party data feeds arrive through one provider's data exchange, under its access control and query interfaces.

**Matches when the answer shows**:
- the workload consumes operational third-party data (e.g. financial, geospatial, weather, demographic feeds) through a provider's data exchange or data marketplace, AND
- the feed is not available through an alternative delivery path (another provider's exchange, a direct API, an open protocol).

**Not a match**:
- peer-to-peer data sharing into stores the consumer chooses — the delivery is not tied to one provider's services.
- data the organisation owns and stores on the provider — DPQ_G001.

**Why this tier**: moving needs the publisher on the target's exchange, a renegotiated direct delivery, or a footprint kept on the original provider — none straightforward.

**The agent should ask:**
- Does this workload consume third-party data obtained through a cloud-specific data exchange or data marketplace?
- Are those data feeds available through alternative delivery mechanisms (direct API, another provider's exchange, open protocols)?
- How many distinct data providers are you subscribed to through the marketplace, and what are the contract terms?
- Is the data provider a single-cloud or multi-cloud publisher?

#### DPQ_D007-L3. Pre-integrated SaaS products create three-way coupling through identity, billing, and network integration
**Synopsis**: A marketplace SaaS product authenticates through the provider's identity platform, bills through its metering APIs and arrives over its private connectivity.

**Matches when the answer shows**:
- a SaaS product bought through the provider's marketplace uses the provider's identity platform for sign-on, its metering or entitlement APIs, OR its private connectivity.

**Not a match**:
- a marketplace SaaS listing with billing only, and no identity, metering or private-connectivity integration — a procurement channel (Medium row); ask which integrations it uses.

**Why this tier**: the ISV must build equivalent identity, metering and network integration on the target, or the organisation re-procures or replaces the product; all three legs together are the strongest case.

**The agent should ask:**
- Which SaaS products does this workload depend on that were procured through a cloud marketplace?
- Do those SaaS products use the provider's identity platform for SSO, and would moving to another provider require reconfiguring identity federation?
- Do those SaaS products use the provider's private connectivity to deliver traffic to your workload?
- Are those same SaaS products available with equivalent integration on other providers' marketplaces?

---

### Medium Constraints
#### DPQ_D007-M1. Private marketplace governance catalogs must be recreated and adapted to the target governance model
**Synopsis**: The organisation runs a curated private marketplace catalog of approved products, built on the provider's governance model.

**Matches when the answer shows**:
- the organisation maintains a private or curated marketplace catalog of approved ISV products on the provider, with its own approval and governance processes.

**Not a match**:
- governance and compliance controls beyond the marketplace — DPQ_O004.

**Why this tier**: the policy definitions are rebuilt on the target's model, but security reviews and approval records carry over — rebuildable with significant effort.

**The agent should ask:**
- Has your organisation established a private marketplace or curated catalog of approved ISV products on your current provider?
- Approximately how many products are in that curated catalog, and what governance processes surround additions?
- Are the same ISV products available on other providers' marketplaces, or would you need to identify alternatives?
- How much effort did the initial catalog curation require (security reviews, compliance checks, architectural assessments), and which of those artefacts (approval records, security reviews) could carry over to a rebuilt catalog?

#### DPQ_D007-M2. Marketplace private offers contain negotiated commercial terms that are non-transferable across providers
**Synopsis**: The workload's ISV software is bought through marketplace private offers whose negotiated terms exist only in that marketplace.

**Matches when the answer shows**:
- ISV products are procured through marketplace private offers with custom pricing, payment schedules or contract terms.

**Not a match**:
- public listings at list price — Small.

**Why this tier**: each ISV must extend a new private offer on the target or move to a direct contract — ISV-by-ISV renegotiation.

**The agent should ask:**
- How many ISV products do you procure through marketplace private offers (custom pricing not publicly listed)?
- What is the combined annual spend through these private offers?
- Do those ISVs have equivalent marketplace listings on alternative providers where they could extend comparable private offers?
- Does your negotiated agreement include volume- or spend-based pricing tiers, and does the agreement specify whether these are transferable or would reset if you moved?

#### DPQ_D007-M3. Marketplace container and VM image deployments embed provider-specific licensing enforcement
**Synopsis**: The workload runs ISV software from marketplace VM images (or container images with embedded metering) whose licensing enforcement is provider-specific.

**Matches when the answer shows**:
- ISV software is deployed from marketplace VM images, OR from marketplace container images that call provider metering or entitlement APIs (confirmed per product).

**Not a match**:
- ISV software installed from the vendor's own installer under a portable licence.

**Why this tier**: VM image formats, metadata services and boot configuration differ, so the ISV must offer equivalent images on the target or the workload rebuilds from the installer.

**The agent should ask:**
- Does this workload use ISV software deployed as marketplace VM images (pre-configured machine images from the marketplace)?
- Does this workload use ISV software deployed as marketplace container images with embedded metering, and if so, has the ISV confirmed how licensing enforcement is implemented?
- For each such product, does the ISV offer equivalent images on the target provider's marketplace?
- Are there BYOL (bring your own license) alternatives for these products that would decouple licensing from the marketplace?

---

### Small Constraints
#### DPQ_D007-S1. Marketplace billing consolidation creates procurement workflow inertia
**Synopsis**: The workload's ISV software is billed through the cloud bill for convenience, and procurement workflows are built around that.

**Matches when the answer shows**:
- ISV products are billed through the provider's marketplace for consolidated invoicing, possibly wired into ERP or cost-allocation systems.

**Not a match**:
- marketplace purchases that count toward committed spend — DPQ_D007-L1.

**Why this tier**: a process and tooling change — splitting invoices or setting up target-marketplace procurement.

**The agent should ask:**
- How many ISV products related to this workload are currently billed through the cloud marketplace?
- Has your finance team integrated marketplace billing into ERP or cost-allocation systems?
- Would your procurement process allow direct ISV contracts alongside marketplace billing, or is marketplace consolidation a policy requirement?
- Do these marketplace purchases count toward any committed-spend commitment, and are the same ISV products available via a direct contract outside the marketplace?

---

#### DPQ_D007-S2. Marketplace-native licensing (pay-as-you-go) ties the license lifecycle to the marketplace subscription
**Synopsis**: The workload's ISV licences are marketplace pay-as-you-go and end with the subscription, unless converted to portable licensing.

**Matches when the answer shows**:
- ISV products are licensed pay-as-you-go through the marketplace, AND the ISV confirms a low-effort conversion to bring-your-own or direct licensing.

**Not a match**:
- conversion that needs renegotiation, a new pricing structure or a replacement product — comparable to DPQ_D007-M2 (Medium).

**Why this tier**: Small only with a confirmed, established conversion path; otherwise the effort is a renegotiation.

**The agent should ask:**
- For ISV products associated with this workload, are they procured as marketplace-native pay-as-you-go or as BYOL?
- If marketplace-native, has the ISV confirmed they support license portability or conversion to BYOL, and what is the conversion lead time?
- Would the ISV's pricing change if you moved from marketplace-procured to direct licensing, and by how much?
- Does the ISV offer continued support and equivalent entitlements post-conversion, or would this require adopting a different product/tier?
