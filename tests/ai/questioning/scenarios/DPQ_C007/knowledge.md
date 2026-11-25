# DPQ_C007: Spend Commitment

## Question
Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?

## Question Goal
Identifies existing financial commitments that create incentives to maximise utilisation with one provider. Determines whether the organisation has contractual minimum spend agreements, enterprise discount programs, or reserved capacity purchases that would go underutilised if this workload is placed elsewhere.

## Scope
**Covers**: Enterprise discount agreements with minimum spend thresholds, committed use contracts with remaining term and value, reserved capacity purchases (compute, database, storage) already in effect, volume-based pricing tiers that depend on aggregate spend, financial waste implications of placing workload outside committed provider, contract flexibility and renegotiation options, remaining commitment duration and total remaining obligation.
**Does not cover**: Future discount program eligibility (DPQ_C004 — that covers potential savings, this covers existing commitments), licence restrictions (DPQ_C001, DPQ_C002), pricing model alignment (DPQ_C008), SLA guarantees (DPQ_C006), strategic ISV and vendor alliances and co-sell programmes with a provider (DPQ_C005), support offerings (DPQ_C003), data gravity (DPQ_G001).

## Severity Test

**This question measures**: How restrictive an existing spend commitment is — the financial obligation binding the workload to one provider and the cost of placing the workload elsewhere while the commitment remains active.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The commitment is non-cancellable with a long remaining term (12+ months) and the workload represents a significant share of the committed spend, meaning migration creates a material dual-payment period with no exit mechanism (no exchange, refund, or resale). | ALL of: (1) the answer names the provider; AND (2) states the remaining obligation (its value and remaining term); AND (3) indicates the commitment is irrevocable (e.g. a spend-based savings commitment, non-convertible reserved capacity, an enterprise minimum spend with shortfall penalties). | the commitment is large relative to the organisation's spend on this provider; a long term is left; the commitment was sized around this workload; shortfall penalties apply. | the commitment is small; other workloads would absorb most of it. |
| **Medium** | The commitment has a moderate remaining term or value, OR flexibility mechanisms exist (convertible reservations, exchange windows, marketplace resale, cross-service credit fungibility) that partially offset the financial waste of migration. | The answer names the provider AND ANY ONE of: (1) a shorter remaining term (6–12 months); (2) a moderate dollar value; (3) exchange, refund or resale options available for some or all of the committed capacity. | flexibility recovers only part of a large position; annual credit forfeiture windows fall inside the migration. | reliable exchange or resale covers most of it. |
| **Small** | The commitment is near expiry (under 6 months remaining), covers a small dollar value, applies to volume-based pricing tiers rather than contractual minimums, or the workload represents a negligible share of the total committed spend so migration would not push the organisation below its threshold. | The answer names the provider AND ANY ONE of: (1) a short remaining term; (2) low financial exposure (judged on the total remaining obligation, not the hourly rate); (3) tier-based discounts rather than contractual obligations; (4) other workloads on the provider would consume the commitment regardless of this workload's placement. | the workload's volume sits near a pricing-tier boundary. | no contractual minimum at all. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C007-ORG-L1. Contoso Analytics Data Lake: irrevocable AWS savings plan, ~36 months and USD 6M left
**Synopsis**: Contoso's Analytics Data Lake is covered by a non-cancellable "AWS" savings plan with about 36 months and USD 6M remaining.

**Matches when the answer shows**:
- the answer names the Analytics Data Lake (Contoso's data lake).

**What the organisation knows**:
- The data lake's compute and query capacity is covered by a non-cancellable savings plan on AWS, with approximately 36 months and USD 6M of obligation remaining.
- The commitment is irrevocable — there is no exchange, refund, or resale mechanism, and the plan was sized specifically around the data lake's sustained consumption.
- The data lake represents a significant share of the spend the commitment was sized against, so placing it elsewhere would push the organisation below the covered baseline and strand committed spend with no exit.
- A finance review concluded that migration during the remaining term would create a material dual-payment obligation with no mitigation, treated organisationally as a hard commercial constraint binding the workload to AWS.

**Not a match**:
- a data platform the answer does not name as the Analytics Data Lake — it is not unequivocally this workload.

**Why this tier**: an irrevocable, long-term commitment sized around this workload with no exit (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C007-L1. Irrevocable spend-based commitment contracts create sunk-cost obligations that cannot be unwound
**Synopsis**: The workload is covered by a non-cancellable spend-based commitment that keeps billing for its full term after migration — no return, exchange or transfer path.

**Matches when the answer shows**:
- an active contractual spend commitment with this provider would be drawn down by running this workload there, AND it has no documented return, exchange or transfer path.

**Not a match**:
- convertible or exchangeable reservations — DPQ_C007-M1 / -M5.
- the answer states that other workloads on the provider would consume the whole commitment whatever happens to this one — Small row; where the answer is silent on this, ask whether they would.

**Why this tier**: the committed amount keeps billing whatever moves, so migrating creates a dual-payment period with no standard remediation; the size of the commitment, the term left and this workload's share of it set how strong the pull is.

**The agent should ask:**
- What spend-based commitment instruments are currently active?
- What is the hourly commitment rate and remaining term?
- What percentage of the committed spend does this workload represent?
- If this workload were migrated, would the remaining workloads on the committed provider still consume the full commitment amount?

#### DPQ_C007-L2. Enterprise-level minimum spend agreements impose shortfall penalties or credit forfeiture
**Synopsis**: An enterprise minimum-spend agreement could fall below its threshold if this workload moves, triggering contract-specific shortfall charges or forfeiture.

**Matches when the answer shows**:
- the organisation has an enterprise agreement with a contractual minimum spend, AND moving this workload could take aggregate spend below the threshold, with shortfall charges or credit forfeiture in the contract.

**Not a match**:
- volume-based pricing tiers with no contractual minimum — DPQ_C007-S1.

**Why this tier**: dropping below the threshold — even slightly — can trigger contract-specific penalties not proportional to the shortfall; the exact remedy is privately negotiated.

**The agent should ask:**
- Does the organisation have an enterprise-level discount agreement or minimum annual consumption commitment with any cloud provider?
- What is the minimum spend threshold, and how close is actual spend to that threshold?
- What happens contractually if spend falls below the minimum?
- Has the contract been reviewed to understand shortfall provisions?
- What portion of the minimum commitment does this workload's spend represent?

### Medium Constraints
#### DPQ_C007-M1. Flexibility mechanisms for reservations are narrowing, reducing the ability to restructure commitment portfolios
**Synopsis**: The workload's reservations rely on exchange, refund or resale policies that providers are narrowing or capping.

**Matches when the answer shows**:
- the organisation plans to restructure reservations through exchange, refund or resale, OR those policies have changed or been used up since purchase.

**Not a match**:
- commitments with no flexibility mechanism at all — DPQ_C007-L1.

**Why this tier**: flexibility partially offsets migration waste, but whether it is still available when needed must be checked per commitment.

**The agent should ask:**
- For each active reservation or committed use discount, what is the specific exchange, refund, or resale policy?
- Have any of these policies been changed since the commitments were purchased?
- Has the organisation already used any exchange or refund allowance?
- What is the remaining refund capacity within rolling annual limits?

#### DPQ_C007-M2. Savings from commitments can mask the true cost gap between providers, distorting migration cost-benefit analysis
**Synopsis**: Comparing the current provider's commitment-discounted rate with a target's list price distorts the migration cost comparison.

**Matches when the answer shows**:
- the workload's cost comparison sets layered commitment discounts on the current provider against on-demand rates on the target, AND an active commitment's remaining obligation is part of that comparison.

**Not a match**:
- a cost comparison with no active commitment on either side — nothing to separate.

**Why this tier**: a fair comparison separates sunk non-cancellable cost from avoidable marginal cost and models equivalent commitments on both sides; it modifies how DPQ_C007-L1 is read rather than adding its own exposure.

**The agent should ask:**
- What is the effective blended rate for this workload after all commitment discounts are applied?
- What portion of the current cost is a sunk cost under an active non-cancellable commitment versus an avoidable marginal cost?
- Has a like-for-like comparison been done between the avoidable cost on the current provider and equivalent rates (on-demand or committed) on the target provider?

#### DPQ_C007-M3. Prepaid credit pools with annual forfeiture windows create time-pressure constraints on migration timing
**Synopsis**: The commitment is an annual prepaid credit pool that forfeits unspent credits at each contract year-end, constraining migration timing.

**Matches when the answer shows**:
- prepaid commitment credits expire at an annual date, AND the migration timeline would leave credits unspent.

**Not a match**:
- credits that roll over or can be consumed by other workloads on the provider.

**Why this tier**: migrations must be planned around expiry windows to limit waste — a timing adaptation.

**The agent should ask:**
- Are there prepaid credit pools with annual expiry dates?
- When is the next expiry window?
- What is the expected credit balance at that point if the workload remains vs. migrates?
- Can unused credits be applied to other services or workloads on the same provider?

#### DPQ_C007-M4. No cross-provider portability mechanism exists for commitment discounts
**Synopsis**: Commitment discounts on one provider cannot be applied to another, so a commitment left behind is unused unless other workloads consume it.

**Matches when the answer shows**:
- active commitment discounts on the current provider would go unused if this workload moved.

**Not a match**:
- a bilateral cross-cloud credit arrangement the organisation has negotiated.

**Why this tier**: non-portability is what makes commitments irrecoverable — a contributing factor to DPQ_C007-L1 rather than its own exposure; the tier comes from the remaining obligation and term.

**The agent should ask:**
- Are there active commitment discounts on the current provider that would go unutilised if this workload moved?
- What is the total remaining financial obligation and remaining term of those commitments?
- Is there any existing bilateral or cross-cloud agreement that allows spend credits to be applied across providers?

#### DPQ_C007-M5. Resource-based commitments lock capacity to specific configurations that cannot follow workloads across providers
**Synopsis**: The workload's compute, database or storage is covered by resource-based reservations fixed to a region, service and configuration.

**Matches when the answer shows**:
- reserved instances or reserved capacity for this workload's resources are active, AND they are convertible or exchangeable within the provider but cannot move to another provider.

**Not a match**:
- non-convertible reservations with no exchange or resale path — irrevocable (Large gate item 3).

**Why this tier**: reservations cannot become provider-agnostic credits, so heavily reserved workloads strand obligations on migration.

**The agent should ask:**
- What resource-based commitments (reserved instances, reserved capacity) are currently active for this workload's compute, database, or storage resources?
- What are the specific instance types, regions, and remaining terms?
- Are these standard (non-exchangeable) or convertible/exchangeable?
- What is the total remaining financial value of these commitments?
- Can any of these be sold on a secondary marketplace, exchanged, or refunded?

#### DPQ_C007-M6. One provider offers a secondary marketplace for reselling certain types of reserved capacity
**Synopsis**: Some of the workload's reservations may be resold on a provider's secondary marketplace for partial, market-priced recovery.

**Matches when the answer shows**:
- reservations eligible for resale on a secondary marketplace are part of the commitment, OR the organisation has listed or plans to list them.

**Not a match**:
- a small remaining position with a reliable, timely resale path — Small.

**Why this tier**: resale recovers only partial value for specific commitment subtypes, so a large position stays a residual exposure.

**The agent should ask:**
- Are any of the active reservations eligible for resale on a secondary marketplace?
- What is the remaining obligation (value and term) covered by those reservations?
- Has the organisation explored listing unused reservations, and what is the estimated market recovery rate and typical time-to-sale relative to the original purchase price?

#### DPQ_C007-M7. One provider offers cross-service credit fungibility within its commitment framework, but this does not mitigate cross-provider migration
**Synopsis**: The commitment is a universal credit pool usable across services on one provider, which helps only if other in-provider usage remains.

**Matches when the answer shows**:
- the commitment is a universal or cross-service credit pool, AND moving this workload would leave a balance that other in-provider workloads may or may not consume.

**Not a match**:
- in-provider fungibility as a mitigation for leaving the provider entirely — it does not reduce that cost.

**Why this tier**: a large balance with no other in-provider consumer is stranded on migration, however flexible it is within the provider.

**The agent should ask:**
- What commitment structure does the current provider use — service-specific or universal credits?
- What is the remaining balance and expiry date of the credit pool?
- If this workload migrates, does the organisation have other in-provider workloads or services that would consume the remaining balance, or are there eligible-service exclusions that would leave it stranded?
- What is the forecast in-provider consumption if this workload is removed?

### Small Constraints
#### DPQ_C007-S1. Volume-based storage and data transfer pricing tiers reset when aggregate usage decreases
**Synopsis**: Moving this workload could drop remaining usage into a higher per-unit storage pricing tier — a modest, calculable effect.

**Matches when the answer shows**:
- the provider prices storage or transfer in volume tiers, AND moving this workload would change the tier that the remaining usage falls into.

**Not a match**:
- a contractual minimum spend — DPQ_C007-L2.

**Why this tier**: tier differences are calculable from published pricing; for very large estates model it explicitly (the data-transfer tier effect is not source-verified).

**The agent should ask:**
- What is the current aggregate monthly storage volume and data transfer volume on the current provider?
- What pricing tier is the organisation currently in, and how close is usage to the tier boundary?
- If this workload's volume were removed, which tier would the remaining usage fall into?
- What is the per-unit cost difference between the current and resulting tier?
