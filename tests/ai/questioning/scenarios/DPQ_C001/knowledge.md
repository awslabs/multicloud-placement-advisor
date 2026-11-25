# DPQ_C001: Licence Restrictions

## Question
Does the workload include licenses which restrict their use to a provider?

## Question Goal
Identifies licensing constraints that mandate specific provider placement. Determines whether software licences used by the workload explicitly restrict deployment to one cloud provider, creating a hard commercial barrier to placement elsewhere.

## Scope
**Covers**: Software licences explicitly restricting deployment to specific cloud providers, vendor licensing changes that penalise deployment on non-preferred providers, per-core or per-vCPU licensing models that differ by provider, database licensing with provider-specific deployment restrictions, enterprise software agreements with cloud deployment clauses, operating system licensing tied to specific hypervisors or platforms, licence compliance auditing differences across providers.
**Does not cover**: BYOL support variations (DPQ_C002 — that covers bring-your-own-licence portability), usage rights and modification restrictions (WCQ010), source code access (WCQ009), discount programs (DPQ_C004), spend commitments (DPQ_C007), strategic ISV and vendor alliances and co-sell programmes with a provider (DPQ_C005), SLA guarantees (DPQ_C006).

## Severity Test

**This question measures**: How restrictive the workload's software licences are in mandating placement on a specific cloud provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | A licence explicitly prohibits deployment on the target provider, or deploying there would void vendor support, multiply licence costs by 4x+, or require re-platforming to a different software product entirely. The licence is a hard placement constraint. | ALL of: (1) the answer names the software product; AND (2) states that the vendor's terms block, penalise or de-support deployment on one or more providers (e.g. a database edition authorised only on a short list of providers; an enterprise application not certified on this provider; desktop-virtualisation rights available only on the vendor's own cloud). | a feature the workload needs is unsupported off the vendor's own cloud; several products are bound. | only a cost differential with no prohibition. |
| **Medium** | The licence is portable in principle but migration requires re-procuring through a different channel, renegotiating terms, absorbing a material cost increase, or adapting metering/compliance tooling to the new provider. The licence constrains but does not prohibit placement. | ALL of: (1) the answer names the software product; AND (2) describes a commercial friction that applies on migration (e.g. marketplace-purchased licences cannot transfer; virtualisation subscriptions bought through a provider need re-procurement; GPU software EULAs are per-provider; middleware licence counting differs on the target provider). | a large marketplace-bought portfolio; the target is not on the vendor's approved list. | direct-purchase subscriptions that already travel. |
| **Small** | The licence works on both current and target providers with minor operational adjustments — different vCPU counting, instance-type optimisation for licence cost, or validating certification status using published documentation. | ALL of: (1) the answer names the software product; AND (2) describes a difference addressable through configuration or instance selection without renegotiation or re-procurement (e.g. per-vCPU count differs — right-size instances; an OS subscription is portable but target certification must be verified). Owning perpetual licences does not on its own establish this tier: deployment rights can still depend on the provider. | per-core licences on many instances. | a single subscription to re-validate. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C001-ORG-L1. Contoso Treasury Risk Platform: Oracle EE with RAC authorised favourably only on AWS
**Synopsis**: Contoso's Treasury Risk Platform runs Oracle EE with RAC, favourably licensed and supported only on "AWS" among its candidate providers.

**Matches when the answer shows**:
- the answer names the Treasury Risk Platform (Contoso's risk platform) or its risk engine together with that platform.

**What the organisation knows**:
- The platform's risk engine runs on Oracle Database Enterprise Edition with Real Application Clusters (RAC) for high availability, deployed on AWS.
- Oracle's cloud licensing terms authorise this edition under favourable per-vCPU counting only on AWS; the two target providers are non-authorised, where the full physical core of each host must be licensed — modelled internally at roughly 4x the current licence cost.
- RAC clustering is explicitly unsupported on any third-party cloud other than AWS, so moving provider would also forfeit the HA topology the platform's recovery objectives depend on.
- A past internal spike concluded that migration would mean either re-platforming off Oracle entirely or absorbing an economically unviable licence bill, treated organisationally as a hard placement constraint to AWS.

**Not a match**:
- a platform the answer does not name as the Treasury Risk Platform — it is not unequivocally this workload.

**Why this tier**: a 4x licence penalty plus an unsupported HA feature on the targets (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C001-L1. Database vendor licensing creates a tiered provider hierarchy through "authorised environment" designations
**Synopsis**: The workload's database is licensed under a vendor's "authorised environment" list, so non-listed providers must license every physical core.

**Matches when the answer shows**:
- the workload runs a database whose vendor authorises favourable licensing only on listed providers, AND the target provider is not listed (licensing per physical host core there), OR
- it uses a high-availability clustering feature the vendor supports only on its own cloud.

**Not a match**:
- a database engine with no provider-specific licensing terms.
- BYOL mechanics such as mobility programmes or dedicated hosts — DPQ_C002.

**Why this tier**: moving to a non-authorised provider means re-platforming to another engine or an economically unviable licence cost.

**The agent should ask:**
- Which database engine does this workload use, and what edition/version?
- Is the workload's current cloud provider on the database vendor's authorised environment list?
- Does the workload use high-availability clustering features that are restricted to the vendor's own cloud?
- How many processor licences does the workload currently consume, and what counting methodology applies?
- Has the organisation mapped which target providers are authorised vs non-authorised for their database licences?

---

#### DPQ_C001-L2. Operating system and productivity software vendors impose asymmetric licensing across a "Listed Provider" classification
**Synopsis**: The workload depends on desktop virtualisation under an OS vendor's licensing, which competitor "Listed Provider" clouds cannot run under standard rights.

**Matches when the answer shows**:
- the workload uses virtual desktop infrastructure under an OS vendor whose standard licences give desktop-virtualisation rights only on its own cloud (and named exceptions), AND the target is a provider without those rights.

**Not a match**:
- server OS and productivity software only, with no desktop component — a cost differential (Medium), not a prohibition.
- moving toward the vendor's own cloud — the asymmetry runs the other way.

**Why this tier**: losing desktop-virtualisation rights is a de facto prohibition; the arrangement is under regulatory investigation in several jurisdictions, which may change it.

**The agent should ask:**
- What server operating systems does this workload run, and how are they currently licensed (own licence vs provider-included)?
- Does the workload use virtual desktop infrastructure, and if so, how are user access licences provisioned?
- Does the organisation have active maintenance agreements (Software Assurance or equivalent) on its server OS and database licences?
- Is the current or target provider classified as a "Listed Provider" by the software vendor?
- What is the total licensing cost differential between the current and target provider for this vendor's software stack? Has the organisation modelled this?
- Are there any enterprise agreement terms that restrict or incentivise deployment on a specific provider?

---

#### DPQ_C001-L3. Enterprise application certification restricts deployment to a fixed set of cloud providers
**Synopsis**: The workload's enterprise application vendor certifies only specific providers and instance types for production support.

**Matches when the answer shows**:
- the workload runs an enterprise application whose vendor keeps a certified provider and instance list, AND the target provider or instance types are not on it.

**Not a match**:
- a target that is on the certified list for the intended instance types.

**Why this tier**: production systems need vendor support; losing it may affect compliance, and re-platforming the application is a multi-year programme.

**The agent should ask:**
- Does this workload run enterprise applications from a vendor that maintains a certified cloud provider list?
- Is the target cloud provider on the vendor's certified list, and are the intended instance types certified?
- Does the organisation's support contract require running on certified infrastructure?
- Would deploying on a non-certified provider violate any compliance or audit requirements?

---

### Medium Constraints
#### DPQ_C001-M1. Virtualisation platform licensing changes create a directional portability asymmetry between CSP-acquired and direct-purchase licences
**Synopsis**: The workload's virtualisation-platform licences were bought through a cloud provider, so after the move to subscription-only licensing they do not travel.

**Matches when the answer shows**:
- the workload runs on a virtualisation platform whose licensing moved to subscription-only, AND its licences were obtained through a cloud provider's agreement, OR direct subscriptions must be re-procured or renegotiated (with renewal cost increases) to move.

**Not a match**:
- the answer states direct-purchase subscriptions with no re-procurement or renegotiation needed — portable to compatible endpoints.

**Why this tier**: re-procurement and renegotiation adapt existing commercial arrangements; renewal costs have risen materially.

**The agent should ask:**
- Does this workload run on a virtualisation platform whose licensing recently transitioned to subscription-only?
- Were the workload's virtualisation licences acquired directly from the vendor or through a cloud service provider's bundled agreement?
- What is the current licence renewal status, and has the organisation assessed the cost impact of the new pricing model?
- Is the virtualisation platform licence portable to the target cloud provider given its acquisition channel?
- Has the organisation evaluated migrating off the virtualisation layer to native cloud services as an alternative to absorbing the new licensing costs?

---

#### DPQ_C001-M2. Middleware vendor licensing restricts deployment to an explicit list of eligible cloud providers
**Synopsis**: The workload's middleware vendor approves specific providers, counts licences differently per provider, or requires its metering tool.

**Matches when the answer shows**:
- middleware licensing depends on an eligible-provider list, a provider-specific counting method (processor value units, virtual cores), a mandatory metering tool, or a specific container platform.

**Not a match**:
- the target is approved and counting is the same — Small.

**Why this tier**: a non-approved provider needs a special arrangement; metering and counts must be revalidated — adapting existing capability.

**The agent should ask:**
- Does this workload use middleware from a vendor that maintains an eligible cloud provider list?
- Is the target cloud provider on the vendor's approved list?
- What licence metric does the middleware use (processor value units, virtual processor cores, etc.), and how does the counting methodology differ between current and target providers?
- Is the vendor's mandatory licence metering tool deployed, and is it compatible with the target cloud environment?
- Are any middleware components deployed in containers, and if so, on which orchestration platform?

---

#### DPQ_C001-M3. Cloud marketplace-purchased software licences are non-transferable across providers
**Synopsis**: The workload's software licences were bought through one provider's marketplace under the seller's EULA, so they must be re-procured to move.

**Matches when the answer shows**:
- licences for the workload's software were purchased through a cloud provider's marketplace, governed by the seller's licence agreement for that provider.

**Not a match**:
- marketplace capabilities as a platform feature — DPQ_D007.
- the answer states the seller's licence agreement allows transfer to the target — where it is silent, ask what the agreement says.

**Why this tier**: re-procurement through another channel adapts existing processes; a large portfolio makes it material.

**The agent should ask:**
- Were any software licences for this workload purchased through a cloud provider's marketplace?
- What is the total value of marketplace-procured licences, and what are the remaining terms?
- Can the same software be procured directly from the vendor or through the target provider's marketplace at comparable terms?
- What does the specific marketplace seller's EULA say about licence transfer?

---

#### DPQ_C001-M4. GPU and accelerator software licences differ in portability between marketplace on-demand and BYOL models
**Synopsis**: The workload's GPU software is licensed on-demand through a provider marketplace (provider-scoped) or is included in one provider's GPU pricing.

**Matches when the answer shows**:
- GPU or AI software (virtual GPU drivers, AI framework images, enterprise AI platforms) is licensed through a provider's marketplace on-demand EULA or included in that provider's compute pricing.

**Not a match**:
- the GPU vendor's bring-your-own-licence offering, licensed across major providers — less friction.

**Why this tier**: licences are re-procured and validated per provider and GPU model — a different channel, not a rebuild.

**The agent should ask:**
- Does this workload use GPU-accelerated computing, and if so, what GPU software licences are in use?
- Is the GPU software licensed via marketplace on-demand (provider-scoped) or bring-your-own-licence (potentially portable)?
- Does the GPU software vendor have equivalent offerings on the target provider, and what is the licensing model?
- Are there provider-specific EULAs for any AI/ML frameworks or container images in use?

---

### Small Constraints
#### DPQ_C001-S1. Per-vCPU licence counting varies by provider due to instance architecture differences
**Synopsis**: Per-core or per-vCPU licences give different counts by provider because vCPU-to-core mappings differ, fixable by right-sizing.

**Matches when the answer shows**:
- software is licensed per core or per vCPU AND the difference is the provider's vCPU-to-core mapping or instance shape.

**Not a match**:
- counting rules set by the vendor per provider — DPQ_C001-M2.

**Why this tier**: instance selection (including constrained-vCPU types) is an established optimisation.

**The agent should ask:**
- Does any software on this workload use per-core or per-vCPU licensing?
- Has the organisation mapped the vCPU-to-physical-core ratio for the current and target provider's instance types?
- Has the organisation evaluated constrained-vCPU or custom instance types to optimise licence counts on the target provider?

---

#### DPQ_C001-S2. Operating system subscriptions are portable but require re-certification validation
**Synopsis**: The workload's OS subscription is portable to certified providers; only certification and deployment model must be checked.

**Matches when the answer shows**:
- an OS subscription (e.g. a Linux distribution) is brought to cloud under a bring-your-own-subscription programme or marketplace on-demand, and the concern is certification or deployment model.

**Not a match**:
- a server OS without licence mobility to the provider — a cost differential (Medium row; see DPQ_C001-L2).

**Why this tier**: certification and deployment-model choice are standard operational tasks; per-vCPU pricing changes affect cost, not portability.

**The agent should ask:**
- What operating system distribution and subscription model does this workload use?
- Is the target cloud provider certified by the OS vendor for support?
- Has the organisation evaluated whether to use marketplace on-demand licensing or bring-your-own-subscription on the target provider?
