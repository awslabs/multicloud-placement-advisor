# DPQ_D012: Service Limits

## Question
Does the workload architecture require service limits which can only be met by a provider?

## Question Goal
Identifies scale requirements that exceed certain providers' capabilities. Determines whether the workload requires specific service limits (throughput, storage capacity, API rate limits, instance sizes, connection counts) that only one provider can deliver.

## Scope
**Covers**: Storage capacity limits and maximum object sizes, network throughput and bandwidth ceilings, API rate limits and request quotas, maximum compute instance sizes and configurations, database connection limits and concurrent query capacity, serverless concurrency and execution time limits, message queue throughput and retention limits, custom limit increases and provider flexibility for exceptions.
**Does not cover**: Technology specialisation depth (DPQ_D005), unique solutions (DPQ_D006), uptime and reliability (DPQ_D010), compute lock-in for architectural reasons (WCQ001), database feature lock-in (WCQ002), storage protocol portability (WCQ003), pricing implications of scale (DPQ_C004, DPQ_C008), innovation velocity (DPQ_D008).

## Severity Test

**This question measures**: How strongly the workload is tied to THIS provider's service limits, judged by how hard it would be to move the workload off them.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload depends on a hard service limit THIS provider delivers (e.g., instance memory >8 TB, custom negotiated quotas, a specific serverless concurrency model) and moving off it is INFEASIBLE — the workload consumes the limit at or near maximum and cannot be partitioned, sharded or re-architected to run within lower limits. | ALL of: (1) the answer names a specific limit ceiling (memory size, IOPS, payload size, concurrency model) the workload consumes at or near maximum on THIS provider; AND (2) states or implies the workload cannot be partitioned, sharded or re-architected to fit a lower limit. | the target provider cannot supply the ceiling at all; several limits are at maximum. | one limit is near maximum and the gap to the target is small. |
| **Medium** | The workload operates near THIS provider's specific limits (e.g., high IOPS tiers, read-replica counts, message-queue semantics) and moving off them is possible but requires significant RE-ARCHITECTURE — storage re-layout, queue redesign, caching tiers, application-level ordering, or performance re-benchmarking. | ALL of: (1) the answer names specific limit requirements (IOPS, replica count, object size, ordering guarantees, concurrency model, custom quotas) that are high; AND (2) they are achievable with architectural adaptation such as volume striping, caching tiers, application-level ordering, chunking or renegotiation. | several limits need redesign; performance must be re-benchmarked end to end. | one limit with an established workaround (e.g. volume striping). |
| **Small** | The workload's limit needs are modest and tie it only loosely to THIS provider: moving is PROCEDURAL — within default or easily adjustable soft quotas, resolved by a self-service quota-increase request or minor configuration change. | ANY ONE of: (1) the answer describes limit needs that are moderate; (2) mentions no custom quota negotiations; (3) states the workload operates well within standard defaults with only procedural quota adjustments needed to move. A soft limit on one provider can be a hard ceiling on another, so "we can ask for an increase" does not on its own establish this tier. | many services need quota requests; migration tooling will hit control-plane rate limits. | the workload sits well within defaults. |

The answer is **sufficient** when it meets one tier's resolution criterion AND states:
- **Effort to move off this provider's limit:** WHETHER moving is infeasible (cannot be re-architected to a lower limit), OR requires significant re-architecture, OR is procedural (quota request or minor configuration). Naming the specific limit and how the workload would adapt is a complete answer.

## Organisational Knowledge

### Large Constraints
#### DPQ_D012-ORG-L1. Contoso In-Memory Analytics BU risk engine: >24 TB single instance and custom quota on AWS
**Synopsis**: Contoso's In-Memory Analytics BU risk engine needs a >24 TB single "AWS" instance and a custom API quota no other provider matches.

**Matches when the answer shows**:
- the answer names the In-Memory Analytics BU, or its real-time risk engine together with that BU.

**What the organisation knows**:
- The engine runs on a single AWS instance type with more than 24 TB of memory, holding the entire position graph in RAM. The workload consumes that capacity at near-maximum, and the graph cannot be partitioned or sharded without breaking its single-address-space consistency model.
- The BU also relies on a custom negotiated API-rate quota on AWS far above the published default, which no alternative provider has agreed to match.
- A prior review concluded that the alternative target providers cap their largest instances well below the required memory ceiling, so moving provider would mean the workload physically cannot run as architected and re-architecting to fit lower limits is infeasible.

**Not a match**:
- "our risk engine" or another engine the answer does not tie to the In-Memory Analytics BU — it is not unequivocally this workload.

**Why this tier**: the >24 TB single-instance memory requirement and the custom negotiated quota are hard service-limit dependencies that only AWS can physically deliver (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D012-L1. Extreme-memory compute instances have multi-terabyte ceilings that vary across providers, restricting placement of in-memory database workloads.
**Synopsis**: The workload needs a single instance with multi-terabyte memory near a provider's ceiling (e.g. a single-node in-memory database) that only a few providers offer.

**Matches when the answer shows**:
- a single compute instance uses multiple terabytes of RAM at or near the provider's largest instance size (e.g. a single-node in-memory database engine), AND
- the engine cannot be sharded across nodes, so it needs contiguous memory on one instance.

**Not a match**:
- large memory needs that the database can spread across several nodes — Medium (re-architecture).
- high-memory instances well below any provider's ceiling — Small.

**Why this tier**: memory ceilings differ across providers (largest ceilings roughly 15–32 TB); a workload at the ceiling can only run where that ceiling exists, and sharding is not possible for every in-memory engine.

**The agent should ask:**
- What is the maximum RAM consumed by any single compute instance in your workload today?
- Are you running in-memory databases (e.g., single-node in-memory database engines) that require contiguous memory on a single node?
- Is horizontal sharding a viable alternative for your database engine, or does the workload require vertical scaling?
- Have you obtained custom capacity reservations or instance allocations from your current provider for these extreme instance sizes?

### Medium Constraints
#### DPQ_D012-M1. Block storage IOPS and throughput ceilings vary, and workloads tuned to high-performance storage tiers may face performance regression on migration.
**Synopsis**: The workload is tuned to the IOPS or throughput of a provider's highest-performance block storage tier, which may cap lower elsewhere.

**Matches when the answer shows**:
- the workload consumes high IOPS or throughput on the provider's premium block storage tier, near that tier's ceiling.

**Not a match**:
- storage performance well within standard tiers — Small.

**Why this tier**: volume striping, changed I/O patterns and re-benchmarking can close the gap — adaptation with existing tools.

**The agent should ask:**
- What are the peak IOPS and throughput requirements for your workload's block storage?
- Are you using your current provider's highest-performance storage tier? What specific IOPS levels are you consuming?
- Could your workload tolerate a reduction in maximum achievable storage IOPS if the target provider's ceiling is lower?
- Have you benchmarked your actual I/O patterns, or are you relying on the provisioned capacity?
- Would volume striping across multiple volumes be feasible for your workload if a single-volume ceiling is insufficient?

#### DPQ_D012-M2. Message queue ordering semantics are not interchangeable across providers, requiring queue integration rewrites.
**Synopsis**: The workload depends on a queue's ordering scope, message size or retention, which differ across providers' queue services.

**Matches when the answer shows**:
- the workload depends on a specific message ordering guarantee (across the whole queue, per group/session, or per partition key), OR
- it sends messages larger than the smallest common maximum (e.g. above 256 KB) or needs a specific retention period.

**Not a match**:
- ordering implemented in the application on top of an unordered queue — little dependency.
- message schemas and integration patterns themselves — WCQ004.

**Why this tier**: ordering is a semantic difference, not a setting; the queue topology and processing logic must be redesigned, possibly with application-level ordering.

**The agent should ask:**
- Do your workloads depend on strict ordering across all messages in a queue, or only within a subset (e.g., per customer, per session, per partition key)?
- What is the maximum message size your application sends through queues?
- What is your required message retention period, and does it fit within your current provider's maximum (e.g., up to 14 days for some queue services)?
- How is ordering enforced today — by the queue service natively, or does your application implement ordering logic on top of a non-ordered queue?

#### DPQ_D012-M3. Maximum object sizes in object storage vary across providers, forcing data segmentation redesign for large-object workloads.
**Synopsis**: The workload stores individual objects larger than some providers' maximum object size, so data must be chunked to move.

**Matches when the answer shows**:
- individual objects (e.g. media files, scientific datasets, backups, training data) exceed or approach the smallest maximum object size among the candidate providers.

**Not a match**:
- the storage API or protocol itself — WCQ003.

**Why this tier**: application-level chunking and reassembly is an established pattern, but it changes how data is written, read and referenced.

**The agent should ask:**
- What is the largest individual object your workload stores in object storage?
- Do any of your data pipelines produce objects exceeding the target provider's maximum object size?
- If large objects need to be split, does your application layer already handle multi-part assembly, or would this be new logic?

#### DPQ_D012-M4. Database read replica limits and managed database instance ceilings differ across providers, affecting read-heavy workload scaling strategies.
**Synopsis**: The workload's read scaling uses read replicas or managed database instance sizes near the provider's maximum, which differs elsewhere.

**Matches when the answer shows**:
- the workload runs a read-replica count at or near the provider's maximum, OR its managed database instance is near the largest size offered.

**Not a match**:
- database engine features — WCQ002.

**Why this tier**: fewer replicas or smaller instances need caching tiers, load balancing or query optimisation — architectural adaptation.

**The agent should ask:**
- How many read replicas does your workload use today? Is this at or near your current provider's limit?
- What are the compute and memory specifications of your largest managed database instance?
- Would reducing the replica count require introducing a caching tier or query optimisation changes?

#### DPQ_D012-M5. Custom negotiated service limit increases are non-transferable between providers and require renegotiation from scratch.
**Synopsis**: The workload runs above default quotas on custom-negotiated limits, which do not transfer and must be renegotiated with the target provider.

**Matches when the answer shows**:
- the workload operates above default quotas through custom limit increases, capacity agreements, dedicated hosts or reserved capacity on the current provider.

**Not a match**:
- the target provider cannot supply the required ceiling at all (established, not assumed) — that is a hard limit the Large gate covers.
- defaults or routine self-service increases only — DPQ_D012-S1.

**Why this tier**: for most workloads renegotiation is a planning and approval task; it becomes a capability gap only if the target cannot supply the ceiling.

**The agent should ask:**
- Are you operating above default quotas for any service on your current provider? Which services and by how much?
- Do you have formal capacity agreements, dedicated hosts, or reserved capacity arrangements with your current provider?
- Has the target provider confirmed whether it can supply the required ceiling at all, or only that a request process exists?
- Would your workload function within default quotas on a new provider while custom limits are being negotiated, or is there a gap that would block operations?

#### DPQ_D012-M6. Serverless function concurrency models differ architecturally between providers, and migration may require code and scaling logic rewrites where the target model cannot be configured to match.
**Synopsis**: The workload's serverless functions rely on a concurrency model (one request per instance vs many) the target may not be configurable to match.

**Matches when the answer shows**:
- serverless functions depend on single-request isolation or on shared state across concurrent requests in one instance, AND the target's concurrency model cannot be configured to match.

**Not a match**:
- a target that can be configured to the same per-instance concurrency — a configuration change (Small).
- functions needing execution time, payload size or memory beyond the target's caps that cannot be split — Large gate.

**Why this tier**: where the model cannot be matched, function code and scaling logic must be rewritten around new state assumptions.

**The agent should ask:**
- Does your serverless workload depend on a single-request-per-instance isolation model, or does it assume shared state across concurrent requests on the same instance?
- Can the target platform's concurrency model be configured to match your current isolation model (e.g., setting per-instance concurrency to one), or is that behaviour not configurable?
- What is the maximum execution duration your functions require? Some providers cap at 5 minutes while others allow unbounded execution.
- What synchronous payload sizes do your functions handle, and what per-function memory ceiling does your workload need?

### Small Constraints
#### DPQ_D012-S1. Default service quotas differ across providers but are adjustable through documented self-service processes.
**Synopsis**: The workload's needs sit within default or self-service-adjustable quotas, so moving needs only quota requests.

**Matches when the answer shows**:
- the workload operates within default quotas, or needs only self-service quota increases (instances, API rates, network interfaces) on a new provider.

**Not a match**:
- a limit that is soft on the current provider but a hard ceiling on the target — Medium or Large.

**Why this tier**: quota requests follow documented processes; larger requests can take longer or need exceptions, but the path is established.

**The agent should ask:**
- Are you currently operating within default quotas on your current provider, or have you requested any increases?
- How many distinct services would need quota adjustments on a new provider?
- Do you have an automated process for monitoring quota utilisation, and would that need to be rebuilt?

#### DPQ_D012-S2. Object storage request rate performance characteristics require gradual ramp-up on some providers.
**Synopsis**: The workload drives high request rates against specific object-storage key prefixes, which some providers throttle until they scale.

**Matches when the answer shows**:
- high read or write request rates are concentrated on particular object-storage prefixes, or the workload has seen storage throttling.

**Not a match**:
- request load already distributed across prefixes by design.

**Why this tier**: handled with key distribution and documented ramp-up guidance.

**The agent should ask:**
- What are your peak read and write request rates against object storage?
- Have you designed your key/prefix structure to distribute load, or do you rely on the provider's automatic scaling?
- Have you experienced throttling on your current provider's object storage?

#### DPQ_D012-S3. Control-plane API rate limits and request throttling can be encountered during migration even when steady-state operations run.
**Synopsis**: The migration itself (bulk provisioning, scripted discovery) may hit the target's control-plane API rate limits.

**Matches when the answer shows**:
- the migration plan involves bulk or scripted provisioning or discovery that generates high control-plane API call volumes.

**Not a match**:
- data-plane throughput limits of the running workload — Medium findings.

**Why this tier**: control-plane limits are adjustable defaults; retry-with-backoff and planning avoid them.

**The agent should ask:**
- Does your migration plan involve bulk or scripted resource provisioning that could generate high API call volumes?
- Have you reviewed the target provider's control-plane API rate limits for the services you will provision most heavily?
- Do you have retry-with-backoff logic in your migration tooling to handle throttling gracefully?
