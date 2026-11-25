# DPQ_C006: Stronger SLA

## Question
Does a provider offer a stronger SLA or other commercial guarantee for critical components of the workload?

## Question Goal
Identifies SLA differences that impact business risk for this workload. Determines whether one provider offers stronger availability commitments, financial penalties, performance guarantees, or durability guarantees for the specific services this workload depends on.

## Scope
**Covers**: Availability SLA differences for relevant services (99.9% vs 99.95% vs 99.99%), financial penalties and service credit structures for SLA breaches, performance guarantees (latency, throughput) in SLA terms, data durability guarantees and their contractual backing, composite SLA calculation differences for multi-service architectures, SLA scope and exclusion differences, support response time commitments as part of commercial guarantees.
**Does not cover**: Historical uptime performance (DPQ_D010 — that covers actual track record, this covers the commercial guarantee), support offerings beyond SLA (DPQ_C003), discount programs (DPQ_C004), spend commitments (DPQ_C007), regulatory requirements (DPQ_D001, DPQ_D009), concentration risk (DPQ_D002), pricing model alignment (DPQ_C008).

## Severity Test

**This question measures**: How strongly a provider's SLA or commercial guarantee creates a binding commercial advantage that ties this workload to that provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The provider offers contractual guarantees (performance SLAs, latency/throughput commitments, multi-dimensional SLAs) that no other provider offers for equivalent services — losing them requires re-architecting the workload's risk model. | EITHER (1) the answer names a contractual guarantee beyond availability (e.g. a latency, throughput, consistency or manageability SLA, or contractual recovery-time/recovery-point terms) AND states the workload depends on it AND states other providers do not contractually back an equivalent; OR (2) the answer states the workload's customer-facing SLA chains to such a provider-exclusive guarantee. A design target (e.g. "designed for" durability) is not a contractual guarantee. | customer-facing or regulatory commitments chain to the guarantee; several critical services depend on it. | the guarantee covers one non-critical component. |
| **Medium** | The provider offers stronger availability tiers, higher credit caps, or more favourable measurement methodology for the workload's critical services — switching requires recalculating risk exposure and potentially renegotiating internal SLAs. | ANY ONE of: (1) a concrete SLA difference for services the workload uses (e.g. 99.99% vs 99.95% availability, 100% vs a lower credit cap, per-minute vs per-hour measurement, scheduled-maintenance exclusions, single-instance or single-zone tiers); (2) internal SLAs that depend on the provider's specific availability tier. | the gap is large; internal SLAs were written against the provider's tier; several critical services are affected. | one service and a small gap. |
| **Small** | The provider's SLA is nominally stronger but the difference is procedural (claim deadlines, regional tier variations) or the workload does not critically depend on the SLA gap. | The answer mentions an SLA preference AND ANY ONE of: (1) the differences are in claim processes or deadlines; (2) the differences are in regional coverage tiers; (3) the workload could tolerate the lower guarantee without business impact. | claim windows could be missed or the workload runs in lower-tier regions. | the workload tolerates the gap with no business impact. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_C006-ORG-L1. Contoso Payments Authorisation: provider-exclusive contractual latency SLA on AWS
**Synopsis**: Contoso's Payments Authorisation service on "AWS" relies on AWS's contractual latency SLA, and its customer SLA to card schemes chains to it.

**Matches when the answer shows**:
- the answer names the Payments Authorisation service (Contoso's real-time card authorisation service).

**What the organisation knows**:
- The service relies on AWS's contractual latency SLA for its real-time authorisation path — a per-request p99 latency guarantee that is financially backed in AWS's service terms.
- Neither of the two target providers contractually backs an equivalent latency guarantee for the comparable service; they publish availability SLAs only, with latency as best-effort.
- Contoso's own customer-facing authorisation SLA to card schemes chains directly to AWS's latency guarantee — the external commitment was written assuming that backing exists underneath.
- A past risk review concluded that losing the provider-exclusive latency SLA would force re-architecting the service's risk model and renegotiating the downstream customer SLA, treated organisationally as a binding commercial advantage held only by AWS.

**Not a match**:
- a service the answer does not name as the Payments Authorisation service, even if it describes a similar SLA dependency — it is not unequivocally this service.
- other Contoso services, or availability-only SLAs.

**Why this tier**: a provider-exclusive contractual latency guarantee that a customer-facing SLA chains to (Large row).

## External Knowledge

### Large Constraints
#### DPQ_C006-L1. Contractual performance guarantees (latency, throughput, consistency) are exclusive to specific provider-service combinations and have no equivalent elsewhere
**Synopsis**: The workload's risk model relies on a contractual, credit-backed performance or recovery guarantee (latency, throughput, consistency, RPO/RTO) other providers do not offer.

**Matches when the answer shows**:
- the workload depends on a guarantee beyond availability — latency, throughput, consistency, or contractual recovery-time/recovery-point terms — AND
- that guarantee is contractual (credit-backed in the provider's service terms), not a design target or the organisation's own SLO.

**Not a match**:
- availability percentages, credit caps or measurement methods only — Medium (DPQ_C006-M1, -M2, -M4).
- "designed for" durability or performance figures with no service credit behind them.
- a composite SLA the organisation calculated by multiplying service SLAs — no provider offers a contractual composite SLA.
- the provider's actual uptime record — DPQ_D010.

**Why this tier**: a contractual performance guarantee cannot be obtained from providers that do not offer it, so the workload's risk model and its performance monitoring must be rebuilt (Large row).

**The agent should ask:**
- Does the workload currently depend on contractual latency or throughput guarantees from its provider? Are there internal SLOs that rely on provider performance SLAs as a backstop?
- Has the organisation ever filed (or considered filing) a performance-related SLA claim? What services were involved?
- Does the workload's compliance or customer-facing SLA chain include provider performance guarantees as a dependency?
- If the workload moved to a provider offering only availability SLAs, how would the organisation manage latency and throughput risk contractually?

---

#### DPQ_C006-L2. Multi-dimensional SLA structures (availability + manageability + performance) create contractual dependencies that have no portable equivalent
**Synopsis**: The workload's operations rely on a contractual guarantee that the management plane (ability to manage, monitor and modify resources) stays available.

**Matches when the answer shows**:
- the workload's operating model relies on a contractual manageability guarantee — that the management API used to scale, monitor or modify resources is covered by an SLA — as distinct from the data plane's availability, AND
- the other providers do not contractually back an equivalent management-plane guarantee.

**Not a match**:
- availability SLAs for the data plane only.
- a general wish for reliable management tooling with no contractual guarantee behind it.

**Why this tier**: where the organisation relies on the provider's manageability SLA as its control, replacing it means building independent management-plane monitoring and fallback operating procedures that do not exist today. Losing the credit remedy alone does not by itself mandate new tooling.

**The agent should ask:**
- Does the workload's operational model depend on guaranteed management plane availability? Are there automated scaling, monitoring, or resource modification workflows that would be impacted if the management API were unavailable?
- Has the organisation's risk assessment explicitly factored in management plane SLAs from the current provider?
- Would loss of management plane SLA coverage require building redundant operational tooling?

---

### Medium Constraints
#### DPQ_C006-M1. Service credit structures differ in maximum compensation, creating asymmetric financial risk
**Synopsis**: Service credit caps for the workload's services differ by provider (e.g. 50% vs 100% of the monthly bill), so breach exposure differs.

**Matches when the answer shows**:
- the maximum service credit for a service the workload uses differs between providers, or the organisation's breach exposure or internal SLAs depend on the credit cap.

**Not a match**:
- expecting credits to cover business losses — credits are capped at the affected service's bill on every provider (ask about the concrete cap instead).

**Why this tier**: a different credit structure means recalculating financial risk and possibly renegotiating internal SLAs — recombining existing capabilities.

**The agent should ask:**
- What is the maximum service credit the workload's current provider would pay for a total outage of the services in use? Is it 25%, 50%, or 100%?
- Has the organisation ever benchmarked the financial exposure of an SLA breach against actual monthly spend on the affected services?
- Do internal SLAs with business units or customers reference provider credit caps as part of risk mitigation? Would a lower cap on a new provider require renegotiating those internal agreements?

---

#### DPQ_C006-M2. SLA measurement methodologies differ, making headline availability percentages non-comparable
**Synopsis**: The workload's SLAs are measured differently by provider (per-minute vs per-hour windows, retry requirements), so equal headline percentages are not equal guarantees.

**Matches when the answer shows**:
- the downtime measurement behind an SLA the workload relies on differs between providers (e.g. per-minute connectivity vs per-hour error-rate windows), OR
- an SLA counts failures only if the client retried with backoff, and that affects the workload.

**Not a match**:
- comparing headline percentages only — that is a concrete availability difference (Medium gate item 1), not a measurement difference.

**Why this tier**: comparing SLAs needs the organisation's evaluation method adapted to the measurement differences — restructuring an assessment, not building something new.

**The agent should ask:**
- Has the organisation compared the measurement methodology (not just the percentage) of the SLAs it relies on? For example, is the current SLA based on per-minute connectivity loss or per-hour error rates?
- Does the workload's application implement retry with exponential backoff? If not, would a provider requiring it for SLA eligibility effectively void the SLA for the workload?
- What monitoring does the organisation currently use to independently verify SLA compliance? Would that monitoring need to be adapted for a different measurement methodology?

---

#### DPQ_C006-M3. Scheduled maintenance exclusions create hidden availability gaps in some provider SLAs
**Synopsis**: An SLA the workload relies on may exclude scheduled maintenance downtime, hiding an availability gap.

**Matches when the answer shows**:
- providers treat scheduled maintenance differently for an SLA the workload relies on (one excludes maintenance downtime, another counts it), AND that difference affects the workload's effective availability.

**Not a match**:
- unplanned outages and historical uptime — DPQ_D010.
- concern about maintenance windows with no stated difference between providers' SLA terms — ask how each target SLA treats scheduled maintenance.

**Why this tier**: assessing it means reviewing maintenance windows and recalculating effective availability — adapting existing analysis.

**The agent should ask:**
- Does the workload's current provider exclude scheduled maintenance from SLA calculations? Has the organisation quantified how much downtime falls into maintenance windows?
- Is the workload configured with customer-managed maintenance windows? How do maintenance events occur and how long do they last?
- Would moving to a provider that counts maintenance downtime against the SLA improve or worsen the workload's effective availability guarantee?

---

#### DPQ_C006-M4. SLA availability tiers diverge for single-instance and managed database deployments
**Synopsis**: The workload runs single-instance or single-zone components whose SLA tier differs by provider and configuration.

**Matches when the answer shows**:
- the workload has single-instance VMs, single-zone databases or other non-redundant components, AND their SLA tier depends on the provider or configuration (e.g. storage type, deployment option).

**Not a match**:
- multi-zone deployments compared only by headline percentage — Medium gate item 1.
- services in preview or beta — they carry no SLA on any provider, so there is no guarantee to compare.

**Why this tier**: keeping equivalent coverage may need the architecture reconfigured (storage tier, added redundancy) — adapting existing capabilities.

**The agent should ask:**
- Does the workload run any single-instance VMs or single-zone databases? What SLA tier do these currently receive?
- Would the workload's SLA coverage change if it moved to a provider with different single-instance tiers? For example, would a premium-storage single VM drop from 99.9% to 99.5%?
- Are there workload components that cannot be deployed in multi-zone configurations? What drives that constraint (latency, cost, legacy architecture)?

---

### Small Constraints
#### DPQ_C006-S1. SLA claim deadlines and processes differ between providers
**Synopsis**: SLA claim deadlines and filing processes differ by provider; adapting runbooks is a procedural change.

**Matches when the answer shows**:
- the SLA difference that matters is in how and when credits are claimed (deadlines, evidence, filing process, automatic vs manual credit).

**Not a match**:
- a difference in the guarantee itself (percentage, cap, measurement) — Medium.

**Why this tier**: adapting to different claim processes is an update to operational runbooks using documented processes.

**The agent should ask:**
- Does the organisation have a process for filing SLA credit claims with its current provider? How has it been used?
- Is the claims process documented in operational runbooks? Would a change in deadline (e.g., from 60 days to 30 days) risk missing claim windows?
- Does the organisation rely on automatic credit application from any provider, or does it always file manually?

---

#### DPQ_C006-S2. SLA scope varies by region, with some regions receiving lower guarantees
**Synopsis**: Some regions receive lower SLA tiers within the same provider, which matters for where the workload is or will be deployed.

**Matches when the answer shows**:
- the workload runs, or would run, in regions whose SLA tier is lower than the provider's usual tier, including regions forced by data-residency needs.

**Not a match**:
- the residency requirement itself — DPQ_D001 / DPQ_D009.

**Why this tier**: choosing regions with the needed tier is a configuration-level decision using published documentation.

**The agent should ask:**
- In which regions is the workload deployed today? Are any of those regions subject to lower SLA tiers?
- If the workload were to migrate, which target regions are under consideration? Have the SLA tiers for those specific regions been verified?
- Does the workload have data residency requirements that constrain it to regions with lower SLA tiers?
