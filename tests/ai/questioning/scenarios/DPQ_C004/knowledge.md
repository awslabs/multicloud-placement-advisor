# DPQ_C004: Discount Programs

## Question
Does the workload include components which qualify for discount programs which a provider offers?

## Question Goal
Identifies provider-specific discount programs that create cost advantages for this workload. Determines whether one provider offers reservation, commitment, or usage-based discount programs that apply to this workload's specific resource consumption patterns and create material savings.

## Scope
**Covers**: Reserved instance and savings plan programs and their provider-specific terms, committed use discounts and sustained use discounts, volume-based pricing tiers and tiered discount structures, spot/preemptible instance pricing for fault-tolerant workload components, free tier and credit programs applicable to this workload, provider-specific cost optimisation tools and recommendations, discount program terms and flexibility (cancellation, exchange, scope).
**Does not cover**: Existing spend commitments already in place (DPQ_C007 — that covers sunk commitments), licence restrictions or BYOL (DPQ_C001, DPQ_C002), pricing model alignment with funding strategy (DPQ_C008), SLA guarantees (DPQ_C006), strategic ISV and vendor alliances and co-sell programmes with a provider (DPQ_C005), support offerings (DPQ_C003), marketplace pricing (DPQ_D007).

## Severity Test

**This question measures**: How restrictive the provider-specific discount programs are — the financial penalty for migrating away from the provider whose discounts apply to this workload.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Non-cancellable multi-year commitments, enterprise minimum-spend agreements, or service-specific reservations with no exit path — migration means absorbing stranded costs or waiting years for expiry. | ANY ONE of: (1) active commitments with more than 12 months still to run (time remaining, not time already elapsed); (2) a stated dollar value or spend percentage locked in; (3) enterprise-level agreements with shortfall penalties. | multi-year term and large value left; managed-service reservations with no exchange; auto-renewals locked into non-exchangeable terms. | other workloads would absorb most of the commitment. |
| **Medium** | Discount programs that complicate migration economics but have partial mitigation — commitment specificity trade-offs, limited marketplace resale, overlapping commitment timing that complicates a clean cutover, or structurally asymmetric discount mechanisms that distort cross-provider cost comparisons. | ANY ONE of: (1) commitments with some flexibility (convertible, resaleable, or <12 months remaining); (2) the cost case depends on automatic usage-based discounts that another provider gives only through commitments; (3) staggered or overlapping commitment tranches without a single clean expiry point; (4) the organisation follows provider cost-optimisation recommendations that deepen commitment coverage. | commitments are locked to instance family and region; purchases follow the provider's optimisation recommendations. | most commitments are convertible or near expiry. |
| **Small** | Discount programs that create negligible financial constraint — spot/preemptible pricing with no contract, free-tier usage, recently purchased commitments still within return windows, or short-term credits. | ANY ONE of: (1) discounts with no contractual obligation (pay-as-you-go, automatic usage-based discounts, spot/preemptible pricing); (2) free-tier or credit programs; (3) commitments still within cancellation or return windows. A headline discount percentage does not on its own set a tier: the term, flexibility and exit cost attached to it do. | the return window closes soon. | no commitments at all. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C004-ORG-L1. Contoso Media Transcoding farm: non-cancellable AWS compute commitment, ~30 months and USD 4.2M left
**Synopsis**: Contoso's Media Transcoding farm is covered by a non-cancellable three-year "AWS" compute commitment with about USD 4.2M remaining.

**Matches when the answer shows**:
- the answer names the Media Transcoding farm (Contoso's transcoding farm).

**What the organisation knows**:
- The farm's compute capacity is covered by a non-cancellable three-year compute commitment purchased on AWS, with approximately 30 months and USD 4.2M of obligation remaining.
- The commitment is a non-convertible plan locked to a specific instance family and region, with no exchange, refund, or marketplace-resale path available.
- The transcoding farm represents the large majority of the spend the commitment was sized against, so migrating it would leave the committed capacity stranded and create a dual-payment period for the remaining term.
- A finance review concluded the write-off cost of abandoning the commitment exceeds any near-term migration saving, treated organisationally as a hard commercial constraint to AWS until expiry.

**Not a match**:
- a workload the answer does not name as the Media Transcoding farm — it is not unequivocally this workload.

**Why this tier**: a non-cancellable, multi-year commitment sized around this workload with no exit path (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C004-L1. Non-cancellable multi-year compute commitment contracts strand capital on migration
**Synopsis**: The workload's compute is covered by a non-cancellable multi-year commitment, which keeps billing after migration.

**Matches when the answer shows**:
- an active compute commitment (spend- or capacity-based) covers the workload, AND it cannot be cancelled, exchanged or resold.

**Not a match**:
- convertible or resaleable commitments, or under 12 months left — Medium.
- the organisation's sunk-commitment inventory as such — DPQ_C007.

**Why this tier**: exposure equals the hourly commitment times remaining hours; waiting, absorbing or renegotiating are none of them established procedures.

**The agent should ask:**
- What is the total remaining value of active compute commitments on the current provider? (dollar value and months remaining)
- Are the commitments one-year or three-year terms, and when do they expire?
- What percentage of current compute spend is covered by commitments versus on-demand?
- Were commitments purchased with all-upfront, partial-upfront, or no-upfront payment? (This affects the refund exposure profile)
- Has the organisation modelled the write-off cost of abandoning remaining commitments against the projected savings from migration?

#### DPQ_C004-L2. Enterprise-level minimum spend agreements impose contractual migration penalties
**Synopsis**: The organisation has an enterprise minimum-spend discount agreement that migrating this workload could breach.

**Matches when the answer shows**:
- an enterprise discount or consumption commitment with a contractual minimum spend exists, AND moving this workload reduces spend toward that minimum, AND the contract imposes a shortfall payment, retroactive rate loss or credit forfeiture.

**Not a match**:
- volume pricing tiers with no contractual minimum.

**Why this tier**: shortfall payment, retroactive rate loss or renegotiation — the mechanism is contract-specific, and exiting needs legal and executive renegotiation.

**The agent should ask:**
- Does the organisation have an enterprise discount agreement or consumption commitment with the current provider?
- What is the minimum annual spend commitment and how many years remain?
- Does the agreement include ramp schedules (increasing commitments year over year)?
- What does the organisation's specific contract say about undercommitment — is there a defined shortfall payment, a retroactive rate adjustment, loss of discount, or is it handled case-by-case with the account team?
- Has the organisation engaged legal or procurement to review early termination provisions?

#### DPQ_C004-L4. Service-specific reservations for managed databases, caches, and analytics have limited or no exit paths
**Synopsis**: The workload's managed databases, caches, warehouses or search services carry reservations with little or no cancellation, exchange or resale.

**Matches when the answer shows**:
- active reservations cover managed databases, in-memory caches, data warehouses or search services used by the workload, AND they have no cancellation, exchange or resale path.

**Not a match**:
- compute reservations with an exchange or resale path — DPQ_C004-M3.

**Why this tier**: the reservation payment continues after the instance is deleted, so migration turns the remaining term into a write-off.

**The agent should ask:**
- Does the workload use managed databases, caches, data warehouses, or search services with active reservations?
- What is the remaining term and total value of each service-specific reservation?
- Are any of these reservations set to auto-renew, and if so, when is the next renewal date?
- Has the organisation checked whether upcoming policy changes affect exchange or cancellation rights on renewed reservations?
- For the current provider, is there any secondary marketplace or exchange path for selling or converting these specific reservations? (Most providers do not offer one for non-compute services.)

### Medium Constraints
#### DPQ_C004-M1. Commitment specificity creates a discount-portability trade-off within the current provider
**Synopsis**: The workload's commitments are locked to an instance family and region for deeper discounts, penalising pre-migration restructuring.

**Matches when the answer shows**:
- commitments are specific to instance family, region or service (not flexible spend-based), AND rightsizing or restructuring before migration would conflict with them.

**Not a match**:
- flexible spend-based commitments covering many compute types.

**Why this tier**: commitment and architecture planning must be coordinated — combining known processes in a new context.

**The agent should ask:**
- Are the workload's commitments locked to specific instance families and regions, or are they flexible spend-based commitments?
- Has the organisation chosen higher-discount specific commitments over lower-discount flexible ones?
- Would the workload need to be rightsized or restructured before migration, and would doing so conflict with current commitment coverage?
- Is there a process for coordinating commitment purchasing decisions with architectural roadmap decisions?

#### DPQ_C004-M2. Provider-specific cost optimisation tooling creates advisory lock-in toward deeper commitment
**Synopsis**: The team buys commitments on the provider's own optimisation recommendations, which deepen commitment to it.

**Matches when the answer shows**:
- commitment purchases follow the provider's built-in cost-optimisation recommendations without weighing migration optionality.

**Not a match**:
- a governance process that caps commitment coverage to preserve flexibility — weaker.

**Why this tier**: existing FinOps workflows are adapted to include migration optionality.

**The agent should ask:**
- Does the team currently follow the provider's built-in cost optimisation recommendations for commitment purchases?
- Is there a governance process that evaluates commitment recommendations against the organisation's cloud strategy (including potential migration)?
- Who approves commitment purchases, and are they aware of the migration optionality trade-off?
- What commitment coverage ceiling, if any, has the organisation set to preserve migration flexibility, and how was that threshold chosen?

#### DPQ_C004-M3. Secondary marketplace limitations restrict commitment recovery for some providers
**Synopsis**: Some of the workload's commitments may be resold on a provider marketplace, but only for narrow types, with fees and eligibility rules.

**Matches when the answer shows**:
- the organisation relies on, or plans, reselling commitments on a provider's secondary marketplace.

**Not a match**:
- service-specific reservations or savings plans — usually not resaleable (DPQ_C004-L1 / -L4).

**Why this tier**: a documented but restricted path that recovers only part of the value.

**The agent should ask:**
- Does the current provider offer a secondary marketplace for selling commitments?
- What types of commitments does the workload hold — are they eligible for resale?
- Has the organisation explored the practical requirements for selling commitments (registration, jurisdiction, fees)?
- What discount from face value would the organisation need to accept to sell commitments in the secondary market?
- For providers without a marketplace, has this been confirmed directly rather than assumed?

#### DPQ_C004-M4. Automatic usage-based discounts on one provider may distort cost comparisons with providers that require explicit commitments
**Synopsis**: The workload benefits from one provider's automatic sustained-usage discounts, which other providers deliver only through commitments.

**Matches when the answer shows**:
- the workload receives automatic usage-based discounts, AND the cost comparison relies on them without accounting for the commitment the other side needs — in either direction (moving away loses the automatic discount; moving to it can overstate savings against on-demand).

**Not a match**:
- machine families not eligible for automatic discounts — ask which families the workload uses.

**Why this tier**: TCO comparisons are normalised to like-for-like discount mechanisms — adapting existing frameworks.

**The agent should ask:**
- Is the workload currently benefiting from automatic usage-based discounts on the current provider?
- If migrating away from a provider with automatic discounts, has the cost comparison accounted for the commitment required to achieve equivalent pricing on the target provider?
- If migrating to a provider with automatic discounts, which machine families does the workload require — are they eligible for automatic discounts or do they require explicit commitments?
- Has the TCO comparison been normalised to compare like-for-like discount mechanisms rather than comparing on-demand prices?
- Have the specific discount rate and eligibility thresholds been confirmed against current provider documentation?

### Small Constraints
#### DPQ_C004-S1. Commitment return windows and annual limits create narrow exit opportunities
**Synopsis**: Recently bought commitments may still be inside a return or cancellation window, within annual caps.

**Matches when the answer shows**:
- commitments were purchased recently enough to be inside a return or cancellation window (within its annual caps).

**Not a match**:
- commitments past any window — Large or Medium.

**Why this tier**: an established procedure that needs only timely action.

**The agent should ask:**
- Were any commitments purchased recently enough to fall within a return or cancellation window?
- Is the team aware of the specific return limits and deadlines for the current provider?
- Has the organisation used any of its annual return allowance already?
- Are there upcoming auto-renewal dates where the organisation should decide whether to renew or let commitments expire?

#### DPQ_C004-S2. Spot and preemptible pricing creates no migration constraint but requires workload architecture awareness
**Synopsis**: The workload's discounts come from spot or preemptible capacity with no contract, so stopping usage stops cost.

**Matches when the answer shows**:
- the workload uses spot or preemptible instances with no minimum duration or contract.

**Not a match**:
- architecture built around a provider's interruption model — a workload-architecture question (DPQ_C008-M2), not a discount constraint.

**Why this tier**: no contract, no penalty, no residual obligation.

**The agent should ask:**
- Does the workload use spot or preemptible instances, and what percentage of total compute do they represent?
- Is the discount usage genuinely uncommitted (no minimum duration, no contract), confirming Small severity?

#### DPQ_C004-S3. Free tier and credit programs create negligible financial constraint but may mask true operating costs
**Synopsis**: The workload runs on free-tier allowances or credits, which create no lock-in but may hide true running costs.

**Matches when the answer shows**:
- components run within free-tier allowances or on trial or programme credits.

**Not a match**:
- production pricing already baselined.

**Why this tier**: re-baselining costs is a standard financial exercise.

**The agent should ask:**
- Was the workload initially developed using free-tier services, and has it been re-baselined at production pricing?
- Are any components of the workload still operating within free-tier allowances that would incur charges on a different provider?
