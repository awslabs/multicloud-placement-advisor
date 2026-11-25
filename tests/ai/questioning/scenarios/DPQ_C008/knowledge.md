# DPQ_C008: Pricing Model Alignment

## Question
Does a provider have a pricing model which better aligns to the funding strategy you have for the workload?

## Question Goal
Identifies pricing model alignment with organisational funding approaches. Determines whether one provider's billing structure (consumption-based, subscription, reserved, spot) better matches how the organisation funds and accounts for this workload's infrastructure costs.

## Scope
**Covers**: Consumption-based vs subscription pricing alignment with budgeting, pay-as-you-go vs reserved capacity and whether the funding model favours upfront, fixed payments or variable pay-as-you-go spend, budget predictability requirements and pricing model suitability, cost allocation and chargeback model compatibility, multi-cloud cost comparison and arbitrage strategies, cost optimisation targets and provider pricing flexibility, billing granularity (per-second vs per-hour vs per-day) relevance, showback and financial governance tooling integration.
**Does not cover**: Specific discount programs (DPQ_C004), existing spend commitments as a historical/inventory concern (DPQ_C007) — this file addresses the structural billing-model lock created by active commitments, not the inventory of existing spend commitments itself, licence restrictions (DPQ_C001, DPQ_C002), SLA guarantees (DPQ_C006), support offerings (DPQ_C003), strategic ISV and vendor alliances and co-sell programmes with a provider (DPQ_C005), data gravity cost implications (DPQ_G001).

## Severity Test

**This question measures**: How strongly a provider's pricing model creates a commercial force binding the workload to that provider — through funding structure alignment, commitment mechanics, or chargeback dependencies that would be costly or disruptive to replicate elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The organisation's funding model, commitment contracts, or chargeback systems are structurally coupled to one provider's pricing mechanics — active multi-year commitments cover this workload, or chargeback/cost-allocation pipelines are deeply embedded in that provider's billing hierarchy and tagging taxonomy. Moving would strand committed spend or require rebuilding financial governance infrastructure. | The answer names the provider AND ANY ONE of: (1) active commitment contracts covering this workload, with remaining term or spend exposure; (2) chargeback or showback systems built around that provider's billing structure that feed downstream financial systems. | both commitments and embedded chargeback apply; many cost centres depend on the reports. | exchange or refund covers most of the commitment, or billing data is already in a cross-provider standard format. |
| **Medium** | One provider's pricing model is a better operational fit (e.g., automatic sustained-use discounts suit the workload's usage pattern, or billing granularity matters for bursty workloads), but there are no structural lock-ins like multi-year commitments or deeply embedded chargeback pipelines. Switching would require re-tuning budget forecasts and cost models, not rebuilding financial infrastructure. | The answer names the provider AND explains which pricing mechanic aligns better (discount model, billing granularity or metering units, interruptible-compute model, a preference for upfront or fixed payments over variable pay-as-you-go spend, or the reverse) with enough detail to see it is an operational preference rather than a contractual or structural dependency. | the architecture depends on a provider's interruption model; forecasts assume stacked discounts. | steady-state usage any commitment model fits. |
| **Small** | The pricing model preference is minor or cosmetic — differences in native cost tooling, rate-card presentation, or billing export formats that can be addressed with standard retraining or pipeline reconfiguration. No meaningful cost penalty or financial governance disruption from switching. Config-only or standardised-schema export migrations remain Small; pipelines that require code-level parser rewrites, reconciliation-control changes, or financial-integration rework route to Medium (DPQ_C008-M3) or Large (DPQ_C008-L2) instead. | ANY ONE of: (1) the answer describes a preference based on tooling familiarity, dashboard features or billing-format convenience; (2) states that pricing models are roughly equivalent for this workload. A cheaper published rate card does not on its own establish a tier: effective cost depends on discounts, granularity and usage pattern. | a large FinOps team relies on native tools. | a third-party multi-cloud cost tool is already in use. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C008-ORG-L1. Contoso Enterprise FinOps chargeback system: built on AWS billing, plus active AWS commitments
**Synopsis**: Contoso's Enterprise FinOps chargeback system runs on "AWS" billing hierarchy and tags, and the workload draws down active AWS commitments.

**Matches when the answer shows**:
- the answer names the Enterprise FinOps chargeback system (Contoso's chargeback/showback system).

**What the organisation knows**:
- The organisation's chargeback and showback pipelines are built directly around AWS's billing hierarchy, account structure, and tagging taxonomy, feeding downstream financial systems that allocate cost to business units.
- The workload's funding model is additionally coupled to active multi-year commitment contracts on AWS whose coverage this workload's spend draws down.
- The cost-allocation logic encodes AWS-specific billing-export schemas and account-tree assumptions throughout the reconciliation and chargeback controls, not just at the ingestion edge.
- A past FinOps review concluded that moving provider would strand committed spend and require rebuilding the financial-governance infrastructure from the billing schema up, treated organisationally as a structural coupling to AWS.

**Not a match**:
- a cost or finance system the answer does not name as the Enterprise FinOps chargeback system — it is not unequivocally this system.

**Why this tier**: embedded chargeback on AWS billing structures plus active commitments covering the workload (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C008-L1. Non-cancellable multi-year commitment contracts that lock workloads to a provider's billing model
**Synopsis**: The workload's funding rests on multi-year commitment contracts with one provider; moving strands committed spend unless exchange or refund applies.

**Matches when the answer shows**:
- active commitment contracts (reservations, spend-based plans, committed-use contracts, universal credit agreements) cover this workload, with remaining term or spend exposure.

**Not a match**:
- the inventory of the organisation's commitments as such — DPQ_C007 (this finding is the billing-model lock they create for this workload).

**Why this tier**: commitment models are structurally incompatible across providers and cannot transfer; without exchange or refund, migration means paying twice during the overlap.

**The agent should ask:**
- How much of the current workload's cloud spend is covered by active commitment contracts (reserved instances, savings plans, committed use contracts, or universal credit agreements)?
- What are the remaining terms on those commitments, and what is the financial exposure if the workload moves before expiry?
- Are the commitments resource-based (locked to specific instance types/regions) or spend-based (flexible across services)? Could remaining commitments cover other workloads if this one moves?
- Does the organisation have a contractual refund cap, exchange mechanism, or early termination fee structure that limits or enables exit options?
- Has the finance team modelled the cost of running dual commitments during a migration overlap period?

---

#### DPQ_C008-L2. Chargeback and cost allocation models deeply embedded in provider-specific billing hierarchies
**Synopsis**: The organisation's chargeback and cost allocation run on one provider's billing hierarchy, tagging and data exports, feeding downstream finance systems.

**Matches when the answer shows**:
- chargeback or showback is built on the provider's billing hierarchy, tagging taxonomy or billing export, AND it feeds downstream financial systems (ERP, internal billing, BI) or cost-centre reporting.

**Not a match**:
- reading costs in the provider's console only — Small.

**Why this tier**: the hierarchy, taxonomy, tag propagation and financial pipelines must be reconstructed for a different billing model.

**The agent should ask:**
- How mature is the organisation's chargeback/showback model? Is it tag-based, account/subscription-based, or a combination?
- How many cost allocation tags are actively used, and are there automated enforcement and inheritance policies?
- Are billing data exports feeding downstream financial systems (ERP, internal billing platforms, BI dashboards)? How tightly coupled are these integrations to the current provider's billing schema?
- How many business units or cost centres rely on the current chargeback reports for budgeting and accountability?
- Has the organisation adopted FOCUS or another cross-provider billing data standard, or is it entirely dependent on the current provider's native billing format?

### Medium Constraints
#### DPQ_C008-M1. Budget predictability models tuned to a specific provider's discount mechanics
**Synopsis**: The workload's budget forecasts assume one provider's automatic usage discounts or discount-stacking rules.

**Matches when the answer shows**:
- budgets or forecasts rely on automatic sustained-usage discounts, or on how that provider stacks commitment, usage and interruptible discounts.

**Not a match**:
- active commitments covering the workload — DPQ_C008-L1.

**Why this tier**: forecasts are recalibrated and a commitment discipline adopted where the target has no automatic discount — re-tuning, not rebuilding.

**The agent should ask:**
- Does the organisation's current budgeting process assume automatic discounts based on sustained usage, or does it actively manage commitment purchases?
- How does the finance team forecast cloud costs — is the forecasting model built around a specific provider's discount tiers and stacking rules?
- What is the organisation's tolerance for budget variance during a transition period when discount mechanics may differ?
- Does the workload have variable usage patterns that benefit from automatic discounts, or is it steady-state usage that would benefit equally from any commitment model?

---

#### DPQ_C008-M2. Interruptible compute pricing dependencies embedded in workload architecture
**Synopsis**: The workload is architected around one provider's interruptible-compute model (notice period, runtime limits, pricing behaviour).

**Matches when the answer shows**:
- a share of compute runs on interruptible instances AND the architecture depends on that provider's interruption notice, runtime limits or price signals (checkpointing, fallback, price-reactive scaling).

**Not a match**:
- interruptible instances used opportunistically with generic retry — little dependency.

**Why this tier**: interruption handling and price-reactive logic must be adapted to the target's model.

**The agent should ask:**
- Does the workload use interruptible compute instances, and if so, what percentage of total compute is interruptible?
- Has the workload's architecture been specifically designed around a particular provider's interruption model (e.g., checkpoint intervals, fallback logic, interruption notification handling)?
- Does the workload use price-reactive scaling logic that depends on a specific provider's spot pricing API or market dynamics?
- How tolerant is the workload of different interruption behaviours (different notice periods, different maximum runtime limits)?

---

#### DPQ_C008-M3. Cost comparison distorted by incompatible metering units across providers
**Synopsis**: The workload's cost case depends on billing granularity or metering units (per-second vs per-hour, serverless dimensions, egress) that differ by provider.

**Matches when the answer shows**:
- the workload is bursty, event-driven, serverless or transfer-heavy, AND billing granularity or metering units drive the preference or cost case.

**Not a match**:
- a comparison of published rate cards only — ask for workload-specific modelling.

**Why this tier**: an accurate comparison needs workload profiling against each provider's metering — combining known components, not new capability.

**The agent should ask:**
- What is the workload's usage pattern — steady-state, bursty, or event-driven? How do instances start and stop?
- Has anyone performed a normalised cost comparison using actual workload metrics rather than published rate cards?
- What percentage of total cost comes from compute vs storage vs data transfer vs managed services? Different metering differences affect each category differently.
- What is the expected data transfer volume and direction (ingress vs egress), and has the team compared provider-specific egress pricing directly?
- For serverless components, has the team modelled costs under different billing dimensions (invocation-based vs duration-based vs request-based)?

### Small Constraints
#### DPQ_C008-S1. Native cost management tooling differences requiring operational retraining
**Synopsis**: The FinOps team works in one provider's native cost tools, which must be relearned on another provider.

**Matches when the answer shows**:
- the preference rests on the provider's native cost dashboards, budgets, anomaly alerts or recommendations.

**Not a match**:
- automated financial pipelines built on billing exports — DPQ_C008-L2 / -S2.

**Why this tier**: documented tools with established training paths — friction, not a blocker.

**The agent should ask:**
- How large is the FinOps or cloud financial management team, and how deeply embedded are they in the current provider's native cost tools?
- Are there third-party multi-cloud cost management tools already in place that would ease the transition?
- How much of the cost management workflow is automated (e.g., automated budget alerts, programmatic anomaly detection) vs manual console-based?

---

#### DPQ_C008-S2. Billing data export format differences requiring pipeline reconfiguration
**Synopsis**: Billing exports feed the organisation's pipelines, and moving needs only configuration or a mapping to a standard schema.

**Matches when the answer shows**:
- billing data is consumed programmatically AND the change is config-only or a mapping to a standard schema (e.g. FOCUS).

**Not a match**:
- parser rewrites, allocation or reconciliation changes, or financial-integration rework — DPQ_C008-M3 / -L2.

**Why this tier**: an established engineering task with documented schemas.

**The agent should ask:**
- Does the organisation consume raw billing data exports programmatically, or primarily use the provider's native console for cost analysis?
- If billing data feeds downstream systems, how standardised are the data pipelines? Could they adapt to a different billing schema with configuration changes, or would they require rewriting parsers, reconciliation logic, or financial-integration code (in which case, see DPQ_C008-M3/L2)?
- Has the organisation adopted FOCUS-compliant billing exports, which would reduce cross-provider data format differences?
