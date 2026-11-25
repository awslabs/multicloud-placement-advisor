# DPQ_D010: Superior Uptime

## Question
Does a provider demonstrate superior historical uptime for the services which support the critical workload components?

## Question Goal
Identifies historical reliability evidence for mission-critical placement decisions. Determines whether one provider has a demonstrably better uptime track record for the specific services this workload depends on, as evidenced by published SLA performance, incident history, and MTTR data.

## Scope
**Covers**: Published SLA performance history for relevant services, service availability track records across regions, incident frequency and duration for critical service dependencies, mean time to recovery (MTTR) comparisons, regional reliability differences affecting the workload's deployment regions, availability tier requirements (99.9%, 99.99%, 99.999%) and provider track records, RPO and RTO targets and provider capability to meet them, multi-region and multi-zone failover maturity.
**Does not cover**: Commercial SLA guarantees and financial remedies (DPQ_C006 — that covers the commercial guarantee, this covers actual historical performance), innovation velocity (DPQ_D008), compliance requirements (DPQ_D001, DPQ_D009), concentration risk and provider diversity (DPQ_D002), networking reliability (WCQ005), observability for monitoring uptime (WCQ007), service limits (DPQ_D012).

## Severity Test

**This question measures**: How exclusively and demonstrably one provider's historical uptime record outperforms alternatives for the specific services this workload depends on.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | One provider has a superior uptime track record that the workload's architecture is built to depend on — e.g., the workload uses a service with a 99.999% SLA that has no equivalent tier elsewhere, or recovery automation is built on provider-native resilience tooling (chaos engineering, fault injection) that encodes months of institutional knowledge about failure modes. | ALL of: (1) the answer names a provider; AND (2) identifies specific services or availability tiers (e.g. a multi-region SQL database with a 99.999% SLA, or dozens of experiments on the provider's native fault-injection service); AND (3) they have no equivalent managed offering, or would require re-architecting recovery procedures to replicate elsewhere. | application code depends on the service's consistency guarantees; many resilience experiments are automated in CI/CD. | the same engine can run self-managed with equivalent replication. |
| **Medium** | One provider shows a measurably better uptime history for relevant services, but the advantage is in degree rather than kind — e.g., fewer incidents in the workload's region, faster MTTR, or better SLA tiers for standard services (99.99% vs 99.95%). The workload benefits from this but is not architecturally dependent on it. | ALL of: (1) the answer names a provider; AND (2) cites comparative evidence (incident frequency, MTTR data, SLA tier differences, or regional reliability observations) showing one provider is better; AND (3) the services involved have functional equivalents on other providers. | internal SLAs reference the provider's measurement definitions; the required regions lack zone support elsewhere. | one service and a small gap. |
| **Small** | The uptime difference is based on published SLA numbers or general reputation rather than workload-specific evidence — e.g., "one provider seems more reliable" or "we checked SLA pages and one provider quotes higher numbers." No architectural dependency on the uptime advantage exists. | The answer references general SLA comparisons, reputation, or status-page reviews AND does not tie the advantage to specific services the workload uses or to measured reliability data from the workload's own experience. A region with no past incidents is not on its own evidence of superior uptime. | database SLA tiers matter to customer contracts. | reputation only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D010-ORG-L1. Contoso Payments Platform BU transaction ledger: 99.999% multi-region database and 40+ fault experiments on AWS
**Synopsis**: Contoso's Payments Platform BU ledger depends on an "AWS" 99.999% multi-region SQL database and 40+ AWS-native fault-injection experiments.

**Matches when the answer shows**:
- the answer names the Payments Platform BU, or its transaction ledger together with that BU.

**What the organisation knows**:
- The ledger is built on AWS's globally-distributed SQL database with synchronous multi-region replication and a 99.999% availability SLA — an availability tier the BU's architecture depends on and for which no equivalent managed offering exists on the alternative providers for the required consistency guarantees.
- Recovery is validated through 40+ fault-injection experiments built on AWS's native resilience-testing framework, encoding years of institutional knowledge about the workload's specific failure modes and automated recovery paths.
- A prior review concluded that moving provider would mean rebuilding the replication topology and failover automation around a lower availability tier and re-authoring every resilience experiment on a different platform from scratch.

**Not a match**:
- a ledger or BU the answer does not name as the Payments Platform BU's — it is not unequivocally this workload.

**Why this tier**: a 99.999% multi-region database tier and a provider-native resilience-testing suite that are non-portable (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D010-L1. Recovery procedures that depend on control plane operations during incidents
**Synopsis**: The workload's failover or recovery needs management-plane operations (launching instances, scaling, changing routing) during an incident.

**Matches when the answer shows**:
- the recovery runbook or failover depends on creating or modifying resources during an incident (launching instances, creating load balancers, auto-scaling to absorb a zone loss, changing DNS or routing).

**Not a match**:
- capacity pre-provisioned across failure domains that keeps serving without management operations (static stability).

**Why this tier**: management planes fail more often than data planes during incidents; the recovery automation must be rebuilt around pre-provisioned, statically stable patterns, which configuration alone cannot achieve.

**The agent should ask:**
- What happens to your workload during a provider incident if you cannot launch new instances, create new load balancers, or modify DNS records? Does your recovery runbook depend on any of these operations?
- Are your compute resources pre-provisioned across availability zones, or does your architecture rely on auto-scaling to absorb the loss of a zone?
- If your metrics collection, auto-scaling, or event routing service becomes unavailable, does your application continue serving traffic at its current scale?
- Have you tested your failover procedure with the provider's management APIs disabled? What steps in the runbook would fail?

#### DPQ_D010-L2. Deep dependency on provider-specific multi-region database replication
**Synopsis**: The workload relies on a provider-proprietary database's multi-region replication, consistency levels or availability tier (up to 99.999%).

**Matches when the answer shows**:
- multi-region replication, RPO/RTO or the availability tier is delivered by a provider-proprietary managed database (e.g. a globally distributed SQL database, a multi-model database with tunable consistency), OR
- application code depends on that service's specific consistency guarantees (read-your-writes, bounded staleness).

**Not a match**:
- replication run by a database engine the organisation controls (self-managed) — portable topology.
- database engine features in general — WCQ002.

**Why this tier**: moving means rebuilding the replication topology, consistency model and failover; the same RPO/RTO may not be achievable with the same pattern elsewhere.

**The agent should ask:**
- Which managed database service handles your multi-region replication today? Is the replication synchronous or asynchronous?
- What consistency model does your application depend on? Does it assume read-after-write consistency globally, or does it tolerate eventual consistency?
- What are your current measured RPO and RTO, and are these achieved through the managed service's built-in replication or through application-level mechanisms?
- If you migrated to a different provider's database, would you need to re-architect your replication topology, or could you use a database engine you control (e.g., self-managed replication)?

#### DPQ_D010-L3. Provider-specific resilience testing and validation frameworks
**Synopsis**: The workload's resilience is validated by experiments built on the provider's native chaos-engineering or fault-injection service.

**Matches when the answer shows**:
- the team maintains experiment definitions on a provider-native fault-injection or chaos-engineering service, possibly integrated into CI/CD.

**Not a match**:
- resilience tests on cross-platform or open-source chaos tools — portable.
- observability tooling — WCQ007.

**Why this tier**: test suites encode institutional failure-mode knowledge; re-creating and re-validating them takes months.

**The agent should ask:**
- Do you use a provider-native chaos engineering or fault injection service today? How many experiment definitions do you maintain?
- Are resilience tests integrated into your CI/CD pipeline, and would a testing gap during migration be acceptable?
- Could your resilience testing be rebuilt on cross-platform/open-source chaos-testing tools that work across providers, or are the experiments tightly coupled to provider-specific fault types?

### Medium Constraints
#### DPQ_D010-M1. SLA measurement methodology differences that affect availability accounting
**Synopsis**: The workload's availability reporting or internal SLAs follow one provider's definition of downtime, which differs elsewhere.

**Matches when the answer shows**:
- internal SLAs, customer contracts or availability reporting reference a provider's downtime definition or measurement method.

**Not a match**:
- the commercial guarantee and credits themselves — DPQ_C006.

**Why this tier**: monitoring, alerting and internal SLAs are adapted to the target's definitions — adapting existing capability.

**The agent should ask:**
- Do your internal SLAs or customer contracts reference specific provider SLA measurement definitions (e.g., "region-level availability as defined by [provider]")?
- How do you currently measure and report availability — using the provider's status page, your own synthetic monitoring, or both?
- If a single availability zone failed and affected half your instances, would your internal reporting treat that as a partial or full outage? Does that match your provider's SLA definition?

#### DPQ_D010-M2. Composite availability degradation across multi-service architectures
**Synopsis**: A user request crosses a serial chain of managed services, so composite availability is below every individual SLA.

**Matches when the answer shows**:
- the workload's availability depends on a chain of several managed services, OR the answer reasons from composite availability or shared hidden dependencies (identity, DNS, metrics).

**Not a match**:
- a single service's SLA on its own — DPQ_D010-S1.

**Why this tier**: mapping the chain and reducing serial depth uses known patterns, in proportion to the workload's complexity.

**The agent should ask:**
- How many provider-managed services does a single user request traverse from entry to response? Have you mapped the full dependency chain?
- Do you know which provider services share underlying infrastructure (e.g., which services depend on the same identity system, the same metrics pipeline, or the same event bus)?
- Have you calculated your workload's composite availability based on the actual SLAs of each service in the chain?
- Would decomposing a long serial chain (e.g., by caching, async processing, or circuit breakers) be architecturally feasible for your workload?

#### DPQ_D010-M3. Global services that bypass regional isolation
**Synopsis**: The workload's traffic or management path includes global services (edge routing, global DNS, identity) that can fail in every region at once.

**Matches when the answer shows**:
- the traffic path or recovery depends on a global service or on management APIs run from a single primary region.

**Not a match**:
- regional services only, behind multi-region failover.

**Why this tier**: mitigation adapts existing architecture with documented patterns (cached credentials, pre-resolved DNS, alternative entry points) after a systematic dependency review.

**The agent should ask:**
- Does your workload's traffic path include any global services (global load balancers, global DNS, global edge networks, global identity services)?
- If a global edge service failed, would your workload have an alternative traffic entry point, or would all regions become simultaneously unreachable?
- Do your recovery procedures depend on any management APIs that operate from a single primary region? What happens if that region is impaired?

#### DPQ_D010-M4. Region-to-region availability tier differences
**Synopsis**: The regions the workload must use offer lower availability tiers or lack availability zones.

**Matches when the answer shows**:
- the workload must run in specific regions AND those regions have lower SLA tiers or limited availability-zone support on a provider.

**Not a match**:
- the residency requirement itself — DPQ_G002.

**Why this tier**: accept lower availability, redesign for multi-region, or choose other regions — reconfiguration within known frameworks.

**The agent should ask:**
- Which specific regions does your workload deploy to today, and which regions would it need on a target provider?
- Are you aware of whether your target deployment regions support availability zones and at what SLA tier?
- Does your workload require a specific availability tier (e.g., 99.99%) that may not be available in all regions?

### Small Constraints
#### DPQ_D010-S1. Database SLA tier differences across providers
**Synopsis**: The workload's managed database availability tier differs across providers (e.g. 99.95% vs 99.995% vs 99.999%).

**Matches when the answer shows**:
- the answer compares managed-database SLA tiers or states a required database availability tier.

**Not a match**:
- architecture built on a database's multi-region replication — DPQ_D010-L2.

**Why this tier**: comparing tiers is an evaluation exercise with no architectural change.

**The agent should ask:**
- What availability tier does your database workload require (99.9%, 99.95%, 99.99%, 99.999%)?
- Have you compared the published SLA for your current managed database service against equivalent offerings on other providers?
- Is the SLA itself a contractual requirement (referenced in customer agreements), or is it a proxy for the reliability characteristics you actually need?

#### DPQ_D010-S2. Provider status page and incident transparency differences
**Synopsis**: The workload's incident process relies on provider status pages or post-incident reports, whose depth differs by provider.

**Matches when the answer shows**:
- incident detection or compliance reporting relies on the provider's status page or post-incident analysis.

**Not a match**:
- independent synthetic monitoring already in place.

**Why this tier**: configuring independent monitoring is standard practice.

**The agent should ask:**
- Does your incident response process depend on the provider's status page for initial detection, or do you use independent health monitoring?
- For post-incident analysis and compliance reporting, do you require detailed root cause analysis from the provider, and have you verified that your target provider publishes equivalent detail?
