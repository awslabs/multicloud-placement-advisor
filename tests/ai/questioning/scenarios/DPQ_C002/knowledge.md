# DPQ_C002: BYOL Restrictions

## Question
Does the workload include licenses which are only supported for BYOL (Bring Your Own License) on a provider?

## Question Goal
Identifies BYOL support variations that affect cost-effective placement options. Determines whether existing licence investments can only be brought to one provider's infrastructure, making placement elsewhere require re-purchasing licences at significant cost.

## Scope
**Covers**: Enterprise software with limited BYOL support across providers, legacy licensing agreements that predate cloud deployment models, vendor-specific dedicated host or tenancy requirements for BYOL compliance, licence mobility programs and their provider restrictions, BYOL cost impact analysis (bringing licences vs re-purchasing), vendor certification requirements for BYOL on specific platforms, audit and compliance implications of BYOL across providers.
**Does not cover**: Licences that explicitly restrict deployment to one provider (DPQ_C001 — that covers hard restrictions, this covers BYOL portability), usage rights restrictions (WCQ010), source code access (WCQ009), discount programs (DPQ_C004), spend commitments (DPQ_C007), pricing model alignment (DPQ_C008), marketplace licensing (DPQ_D007).

## Severity Test

**This question measures**: How restrictively BYOL licence terms bind the workload to a single cloud provider, limiting cost-effective placement elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | BYOL licences can only be used on one provider due to vendor certification restrictions, dedicated-host requirements with no cross-provider equivalent, or legacy agreements lacking cloud-use-rights that would require renegotiation or repurchase to deploy elsewhere. | The answer names the provider AND ANY ONE of these hard constraints: (1) the vendor only certifies that provider for BYOL; (2) dedicated tenancy is required and the target provider lacks an equivalent host type; (3) the licence agreement has no cloud-use-rights clause and must be renegotiated. A perpetual licence is not on its own a portable licence. | several products are bound; certification is a contractual condition of the grant; audit exposure exists. | the vendor has a certification roadmap for the target. |
| **Medium** | BYOL licences can technically move to another provider, but doing so requires completing licence mobility programme steps, adapting to different metric conversion tables that change the required licence count, or switching from a managed service to self-managed infrastructure to maintain BYOL eligibility. | The answer names the provider AND ANY ONE of these portability frictions: (1) licence mobility exists but the target provider's programme eligibility differs; (2) processor- or core-based metric conversion on the target changes the licence count; (3) BYOL is only eligible on self-managed deployments on the target versus managed services on the current provider. | the count increase needs new procurement; the operating model must change. | entitlement headroom absorbs the conversion. |
| **Small** | BYOL licences are portable across providers with only administrative effort — completing transfer paperwork, reconfiguring licence tracking tools for the new provider's APIs, or observing minimum redeployment periods. | The answer names the provider AND describes the constraint as procedural (standard vendor notification forms, licence inventory reconciliation, tool reconfiguration, minimum redeployment periods) AND no change to licence counts, host requirements or deployment model. Running the software in the cloud today does not on its own show BYOL compliance. | several vendors' timelines must be sequenced. | one vendor, one form. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C002-ORG-L1. Contoso Actuarial Modelling grid: SAP tier BYOL certified only on AWS dedicated hosts
**Synopsis**: Contoso's Actuarial Modelling grid runs a pre-cloud perpetual SAP licence certified for BYOL only on "AWS" dedicated hosts.

**Matches when the answer shows**:
- the answer names the Actuarial Modelling grid (Contoso's actuarial grid) or its SAP application tier together with that grid.

**What the organisation knows**:
- The grid runs a licensed SAP application tier under a legacy perpetual agreement signed before the organisation adopted cloud, whose use-rights grant deployment only on "hardware the licensee owns or controls".
- SAP certifies this workload for BYOL only on AWS's dedicated-host offering; the two target providers are not certified for this product, and deploying there would void SAP support.
- The perpetual agreement has no cloud-use-rights clause for the target providers, so moving would require renegotiating the master agreement or repurchasing cloud-eligible licences.
- A procurement review concluded the licence investment is effectively locked to AWS until the agreement is renegotiated, treated organisationally as a hard placement constraint.

**Not a match**:
- a workload the answer does not name as the Actuarial Modelling grid — it is not unequivocally this workload.

**Why this tier**: vendor certification only on AWS plus no cloud-use-rights for the targets (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C002-L1. Legacy perpetual licence agreements that predate cloud deployment models lack cloud-use-rights provisions, requiring renegotiation or repurchase before any cloud placement.
**Synopsis**: The workload's licences are pre-cloud perpetual agreements with no cloud-use-rights, so they must be renegotiated or repurchased before cloud placement.

**Matches when the answer shows**:
- a licence the workload uses is a perpetual agreement that grants use only on hardware the licensee "owns or controls" or otherwise has no cloud-use-rights clause, AND no cloud amendment has been adopted.

**Not a match**:
- an agreement that has a cloud amendment or cloud licensing policy formally adopted.
- a licence that names or excludes specific providers — DPQ_C001.

**Why this tier**: cloud use needs a renegotiated agreement (often with metric conversion that changes counts) or new licences; deploying without it carries audit exposure. The exclusion is agreement-specific.

**The agent should ask:**
- When were your enterprise software licence agreements last renewed or amended? Do they contain explicit cloud-use-rights or cloud deployment clauses?
- Have you reviewed whether your perpetual licence terms define "hardware you own or control" in a way that includes cloud provider infrastructure?
- Has your software vendor provided a cloud licensing policy or amendment that you've formally adopted into your agreement?
- Have you mapped the metric conversion impact — for example, if your licences are processor-based, do you know how many cloud vCPUs that translates to under the vendor's cloud licensing rules?

---

#### DPQ_C002-L2. BYOL compliance requiring dedicated tenancy or dedicated hosts creates provider-specific infrastructure constraints and significant cost asymmetry across providers when the target lacks a compliant equivalent host model.
**Synopsis**: The vendor requires BYOL on dedicated hosts or sole-tenant nodes, and the target provider has no compliant equivalent host model.

**Matches when the answer shows**:
- a BYOL vendor requires dedicated hosts or sole-tenant infrastructure for compliance, AND the target provider offers no compliant dedicated-host or sole-tenant equivalent for that product.

**Not a match**:
- a compliant equivalent host exists on the target but changes the licence count — DPQ_C002-M2 (Medium).

**Why this tier**: with no compliant host model on the target, a new infrastructure posture must be designed and validated from scratch.

**The agent should ask:**
- Which of your BYOL software vendors require dedicated host or sole-tenant deployments for licence compliance?
- Does the target provider offer a compliant dedicated-host or sole-tenant option for this product — and if not, what replacement architecture would be required?
- Does your current provider participate in a vendor-endorsed programme that provides preferential BYOL counting rules on their dedicated hosts? If so, does the target provider have an equivalent programme?
- What is the cost premium you currently pay for dedicated tenancy, and have you modelled what that premium would be on alternative providers given their available dedicated host types?

---

#### DPQ_C002-L3. Vendor certification or authorisation requirements restrict BYOL to specifically approved cloud providers or infrastructure configurations, creating hard placement asymmetry.
**Synopsis**: The software vendor certifies BYOL only on approved providers or deployment models, and the target is not certified.

**Matches when the answer shows**:
- a BYOL vendor keeps a certified or authorised provider list (possibly per deployment model), AND the target provider is not on it for this product.

**Not a match**:
- technical compatibility alone — it is not licence compliance.

**Why this tier**: certification is vendor-driven and outside the licensee's control; operating without it means repurchase or support and audit risk. It breaches the licence itself only where the agreement makes certification a condition of the grant.

**The agent should ask:**
- Which of your BYOL software vendors maintain certified or authorised cloud provider lists? Is your current provider on those lists? Is the target provider?
- Does the vendor's certification distinguish between deployment models — for example, is BYOL permitted on managed services versus self-managed installations?
- Does your licence agreement (or a policy formally incorporated into it) make vendor certification a condition of the licence grant, or does non-certification only affect support eligibility?
- If the target provider is not currently certified, have you engaged the software vendor on their certification roadmap, and what is the expected timeline?

---

### Medium Constraints
#### DPQ_C002-M1. Licence mobility programmes impose provider-eligibility requirements and procedural steps that vary across target providers and across products/benefits.
**Synopsis**: The workload's licences move under a vendor mobility programme whose provider eligibility and steps differ for the target.

**Matches when the answer shows**:
- licences are deployed under a formal licence mobility programme or benefit, AND the target provider's participation, classification or the licences' eligibility differs from the current provider's.

**Not a match**:
- a programme the target participates in on the same terms — Small.

**Why this tier**: the mechanisms exist; eligibility, post-deployment verification and covered licence types must be adapted per provider and per product.

**The agent should ask:**
- Which of your BYOL licences are currently deployed under a formal licence mobility programme? Which specific programme or benefit (e.g., License Mobility through Software Assurance, Flexible Virtualization Benefit)?
- Does your target provider participate in the same licence mobility programme as your current provider, and are they classified the same way (e.g., as a Listed Provider) under that programme?
- Are all the licence types you intend to move classified as "eligible" under the mobility programme, or are some excluded?
- Is your maintenance or subscription coverage current on all licences you plan to move? What happens to mobility rights if coverage lapses during migration?

---

#### DPQ_C002-M2. Licence metric conversions between providers create entitlement gaps that require additional licence procurement.
**Synopsis**: The vendor's processor or core-factor tables give a different licence count on the target provider's hardware.

**Matches when the answer shows**:
- licences are counted per processor, core, vCPU or processor value unit, AND the target's processors or vCPU model change the required count (core factors, processor-efficiency conversions).

**Not a match**:
- hardware-independent metrics (named users, transactions) — unaffected.

**Why this tier**: the conversion is documented and can be modelled; the inventory is adapted and extra entitlements may be bought.

**The agent should ask:**
- Have you identified the physical processor families used by your current dedicated hosts and mapped them against your software vendor's processor-value or core-factor tables?
- Have you performed the same mapping for the target provider's dedicated host processor families? What is the difference in required licence count?
- Does your current licence entitlement include headroom to absorb a metric conversion increase, or would you need to procure additional licences?
- Are any of your BYOL licences measured in metrics (e.g., named users, transactions) that are hardware-independent and therefore unaffected by provider changes?

---

#### DPQ_C002-M3. BYOL on managed or platform services has different eligibility rules than BYOL on infrastructure services, and these rules diverge across providers.
**Synopsis**: The workload uses BYOL on a managed service, but on the target BYOL is allowed only on self-managed installations.

**Matches when the answer shows**:
- BYOL licences run on a managed or platform service (e.g. a managed database), AND the target provider allows BYOL for that product only on self-managed infrastructure (or vice versa).

**Not a match**:
- self-managed installations on both providers.

**Why this tier**: the path exists but changes the operating model or licensing approach (self-manage, or buy cloud-native licences).

**The agent should ask:**
- Are any of your BYOL licences currently deployed on managed or platform services rather than self-managed installations on compute instances?
- If you moved to a different provider, would your BYOL entitlement cover that provider's equivalent managed service, or only self-managed deployments?
- If you had to shift from a managed service to a self-managed installation to maintain BYOL compliance, do you have the operational capability and staffing to manage that infrastructure?
- Have you evaluated the total cost of ownership difference between BYOL on self-managed infrastructure versus purchasing cloud-native licences for the managed service on the target provider?

---

### Small Constraints
#### DPQ_C002-S1. BYOL licence tracking and inventory management must be adapted to each provider's tooling and reporting capabilities.
**Synopsis**: BYOL tracking and compliance reporting must be reconfigured for the target provider's tooling.

**Matches when the answer shows**:
- the BYOL concern is how licence deployments are tracked and reported (provider tools, third-party licence management, inventory during transition), AND licence counts, host model and metric stay the same on the target.

**Not a match**:
- a change in licence count or host requirement — Medium.

**Why this tier**: configuring tracking for a new provider follows documented procedures.

**The agent should ask:**
- How do you currently track BYOL licence deployments and compliance — through the cloud provider's native tooling, a third-party licence management tool, or manual processes?
- If you moved to a new provider, how would you maintain an accurate licence inventory during the transition period when workloads may exist on both providers?
- Does your current licence management approach rely on provider-specific APIs or metadata that would need reconfiguration for the target provider?

---

#### DPQ_C002-S2. BYOL agreement transfer procedures require administrative steps that must be completed within vendor-specified timelines.
**Synopsis**: Moving BYOL licences needs vendor notification forms and minimum redeployment periods (e.g. a 90-day reassignment rule), adding calendar time.

**Matches when the answer shows**:
- the BYOL concern is vendor notification, transfer forms or minimum redeployment or reassignment periods, AND licence counts, host model and metric stay the same on the target.

**Not a match**:
- missing cloud-use-rights or certification — Large.

**Why this tier**: established administrative steps that must be sequenced in the migration plan.

**The agent should ask:**
- Are you aware of any minimum deployment periods in your licence mobility or BYOL agreements — such as Microsoft's 90-day licence-reassignment rule — that would constrain migration timing?
- Have you identified the vendor notification and paperwork requirements for redeploying BYOL licences to a new cloud provider?
- Does your migration timeline account for the administrative lead time required by each software vendor?
