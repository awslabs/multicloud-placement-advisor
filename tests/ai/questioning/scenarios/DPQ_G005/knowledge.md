# DPQ_G005: Low-Latency Dependency

## Question
Does the workload have any interfaces with a workload already hosted in a provider which require low latency?

## Question Goal
Identifies latency-sensitive integrations that strongly favour co-location. Determines whether specific latency thresholds (sub-10ms, sub-50ms, sub-100ms) for inter-workload communication make cross-provider placement technically infeasible or performance-degrading.

## Scope
**Covers**: Real-time data processing pipelines requiring co-located workloads, low-latency API calls with strict SLA thresholds (sub-50ms, sub-100ms), synchronous transaction processing chains across workloads, financial trading or high-frequency systems requiring minimal inter-service latency, interactive user-facing services with tight response time budgets, latency measurement and monitoring across provider boundaries, impact of cross-provider network hops on end-to-end latency.
**Does not cover**: Data volume co-location (DPQ_G001), geographic data residency (DPQ_G002), provider-specific service dependencies (DPQ_G003), tightly coupled interfaces without specific latency requirements (DPQ_G004), downstream data consumption (DPQ_G006), networking architecture choices (WCQ005), compute layer latency requirements unrelated to inter-workload communication (WCQ001).

## Severity Test

**This question measures**: How strongly a low-latency integration with a single-provider workload pulls this workload toward co-location on that same provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The latency requirement is sub-10ms or microsecond-level, the integration is synchronous and in the critical path, and cross-provider placement would violate hard SLAs or cause functional failure (e.g., stateful stream processing, electronic trading, real-time CEP). | ALL of: (1) the answer names a specific sub-10ms or microsecond latency threshold; AND (2) confirms synchronous coupling in the critical path; AND (3) the provider hosting the dependency is known: in a per-provider answer it IS the entry's provider (an AWS entry is about a dependency hosted on AWS). "Low latency" or "milliseconds" without a number does not establish this tier; a dedicated interconnect, same-metro placement or portable application code does not remove a sub-10ms constraint. | microsecond budgets, exchange co-location or multicast feeds; correctness (ordering, exactly-once) breaks, not only speed. | the budget is near 10ms and the path could be partly re-architected. |
| **Medium** | The latency requirement is sub-100ms, the integration is latency-sensitive but has some budget headroom, and cross-provider placement would degrade performance noticeably but could be partially mitigated with caching, read replicas, or async conversion (e.g., database-backed APIs, event-driven chains, real-time ML inference, synchronous API chains that can be converted to asynchronous patterns, payment processing where the constraint is compliance/certification build-out rather than sub-10ms latency, distributed consensus/quorum coordination in the common case). | ALL of: (1) the answer states a latency target in the 10–100ms range; AND (2) describes the integration pattern (API calls, event chains, database queries, quorum coordination); AND (3) the provider hosting the dependency is known: in a per-provider answer it IS the entry's provider (an AWS entry is about a dependency hosted on AWS). | many sequential hops; tail (p99) budgets, not medians; ordering guarantees relied on. | read-heavy and cacheable. |
| **Small** | The latency requirement is 100ms+ or best-effort, the integration tolerates additional network hops with configuration-level mitigations such as connection pooling, DNS tuning, or placement group configuration. | ALL of: (1) the answer describes a latency tolerance above 100ms OR states the dependency is not in the critical path; AND (2) the integration pattern does not require synchronous tight coupling. | many uncached DNS lookups or new TLS connections per request. | background, best-effort calls. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_G005-ORG-L1. Litware Real-Time Risk Engine: sub-10ms stateful stream processing co-located on AWS
**Synopsis**: Litware's Real-Time Risk Engine runs sub-10ms synchronous stateful stream processing co-located with its event source on "AWS".

**Matches when the answer shows**:
- the answer names the Real-Time Risk Engine (Litware's real-time risk engine).

**What the organisation knows**:
- The engine runs stateful stream processing that correlates market and position events against local embedded state at sub-millisecond access, with a hard per-event budget under 10ms on the synchronous critical path.
- The upstream event source and the stateful operators are co-located in a single AWS region; a past internal spike measured that moving the state tier off AWS turned local state reads into 10–100ms cross-provider calls, collapsing throughput and breaking exactly-once checkpoints.
- The team concluded the stateful processing tier cannot be split across providers while meeting the sub-10ms synchronous budget.

**Not a match**:
- a workload the answer does not name as the Real-Time Risk Engine (e.g. "our risk system") — it is not unequivocally this workload.
- other Litware workloads.

**Why this tier**: a sub-10ms, synchronous, critical-path stateful dependency co-located with its event source (Large row).

**The agent should ask:**
- For the risk engine's link to its event source, what latency budget applies and how is it called — under 10ms and synchronous on the critical path, 10–100ms, over 100ms or best-effort, not baselined yet, or something else?

## External Knowledge

### Large Constraints

#### DPQ_G005-L1. Stateful Stream Processing Requires Co-Located State and Computation
**Synopsis**: Stateful stream operators read co-partitioned local state at sub-millisecond latency; splitting state across providers breaks throughput and exactly-once.

**Matches when the answer shows**:
- the workload runs stateful stream processing (joins, aggregations, windows) whose operators read local embedded state, AND
- that state or its event source sits on the provider hosting the dependency, with a sub-10ms synchronous budget or exactly-once checkpoints relied on.

**Not a match**:
- stateless stream transforms — DPQ_G005-M2 for event chains.
- "a faster remote state store would do" — local state is an architectural invariant, not an optimisation.

**Why this tier**: remote state turns sub-millisecond reads into 10–100ms+ calls, collapsing throughput and breaking guarantees (Large row).

**The agent should ask:**
- Does the workload use stateful stream processing (joins, aggregations, windowed computations)?
- Are state stores embedded in the processing framework (e.g., local RocksDB, in-memory state)?
- What is the per-event processing latency requirement?
- Could the stateful processing tier be isolated as a single-provider component while other tiers distribute?

#### DPQ_G005-L2. Complex Event Processing Correlation Budgets Are Physically Incompatible with Cross-Provider Latency
**Synopsis**: CEP correlates events across streams within sub-millisecond to low-millisecond windows that cross-provider latency cannot meet.

**Matches when the answer shows**:
- the workload correlates events across several streams within a temporal window of sub-millisecond to low single-digit milliseconds (e.g. industrial control loops, real-time anomaly detection), AND
- reliable event ordering matters.

**Not a match**:
- correlation windows of seconds or more — Medium or Small row.

**Why this tier**: cross-provider latency exceeds the window by orders of magnitude and breaks ordering (Large row).

**The agent should ask:**
- Does the workload correlate events across multiple streams in real time?
- What is the maximum acceptable event correlation window (sub-millisecond, milliseconds, seconds)?
- Would degraded pattern detection accuracy (missed or delayed detections) have safety, financial, or operational consequences?
- Are all correlated event sources within the same provider today?

#### DPQ_G005-L3. Electronic Trading Systems Require Physical Co-Location with Exchange Infrastructure
**Synopsis**: Trading runs at microsecond budgets on bare metal with kernel bypass and exchange co-location; no cross-provider path meets it.

**Matches when the answer shows**:
- the workload is electronic trading with microsecond-to-nanosecond budgets, AND
- it needs bare-metal compute, kernel-bypass networking, hardware timestamping or FPGAs, exchange co-location, or synchronous pre-trade risk checks in the order path.

**Not a match**:
- back-office or post-trade systems with second-level tolerance.

**Why this tier**: the speed of light and exchange co-location bind; any cross-provider hop adds distance and jitter (Large row).

**The agent should ask:**
- Does the workload involve electronic trading, market making, or algorithmic order execution?
- What is the tick-to-trade latency requirement (nanoseconds, microseconds, milliseconds)?
- Does the system require co-location with a specific exchange or matching engine?
- Are there regulatory clock synchronisation requirements (e.g., MiFID II RTS 25, FINRA Rule 4590)?
- Does the system use kernel bypass, FPGA, or bare-metal infrastructure?

#### DPQ_G005-L4. Market Data Feed Processing Requires Same-Network-Fabric Delivery
**Synopsis**: Feed handlers must receive exchange multicast on the same network segment to meet fair-access delivery rules.

**Matches when the answer shows**:
- the workload consumes exchange market data over IP multicast, AND
- fair-access rules (e.g. MiFID II, Reg NMS) require deterministic, equal-latency delivery on the exchange's network segment.

**Not a match**:
- consolidated or delayed feeds delivered over unicast APIs.

**Why this tier**: multicast does not natively cross provider fabrics and fairness needs exchange-facility presence (Large row).

**The agent should ask:**
- Does the workload consume exchange multicast market data feeds?
- Are there regulatory requirements for fair and equal data access timing?
- Does the system require native L2/L3 multicast support?
- Is PTP (Precision Time Protocol) clock synchronisation required?

### Medium Constraints

#### DPQ_G005-M8. Synchronous API Call Chains with Sub-100ms Budgets Are Difficult to Span Across Providers
**Synopsis**: A synchronous API chain with a sub-100ms budget sums every hop; each cross-provider hop eats budget, but convertible chains can go async.

**Matches when the answer shows**:
- services call each other synchronously in a chain with an end-to-end budget in the 10–100ms range, AND
- one or more hops would cross to the provider hosting the dependency.

**Not a match**:
- a non-convertible chain needing sub-10ms synchronous coupling on the critical path — Large gate.

**Why this tier**: async conversion or co-locating the hot hops is a viable mitigation (Medium row).

**The agent should ask:**
- What is the end-to-end latency SLO for the critical API path (p50, p95, p99)?
- How many synchronous service-to-service hops are in the critical path?
- Is there a latency budget allocation per component, or only an end-to-end target?
- Could any synchronous calls be converted to asynchronous without breaking business requirements?
- Is any segment of the chain sub-10ms and genuinely non-convertible to async?

#### DPQ_G005-M9. Real-Time ML Inference Pipeline Components Must Share a Latency Envelope
**Synopsis**: Online inference needs the feature store and model serving together inside a 10–100ms budget; batch training can live elsewhere.

**Matches when the answer shows**:
- the workload serves real-time ML inference with a 10–100ms budget, AND
- its online feature store or model serving endpoint sits on the provider hosting the dependency.

**Not a match**:
- online feature retrieval with a sub-10ms budget and no co-location mitigation — Large gate.
- batch training only.

**Why this tier**: keep feature store and serving co-located; other parts can move (Medium row).

**The agent should ask:**
- Does the workload serve real-time ML predictions with end-to-end latency requirements under 100ms?
- Is there an online feature store used for real-time feature retrieval during inference?
- What is the feature retrieval latency budget versus the model inference latency budget?
- Could batch training run on a different provider while keeping the feature store and serving co-located?

#### DPQ_G005-M10. Payment Processing Internal Components Require Co-Location Within Timeout Windows
**Synopsis**: Payment authorisation hops have 30–200ms budgets; the bigger pull is PCI DSS scope and certified card-network connectivity.

**Matches when the answer shows**:
- the workload is in a payment authorisation chain (fraud scoring, tokenisation, 3D Secure) with per-hop budgets of tens to hundreds of milliseconds on the provider hosting the dependency.

**Not a match**:
- the compliance dimension alone — DPQ_G004 and DPQ_D001 also assess it; do not count it twice.

**Why this tier**: timeouts risk declines, and certified card-network connectivity and PCI DSS scope on a new provider take months to build, but it is not sub-10ms gravity (Medium row).

**The agent should ask:**
- Does the workload process payment card authorisations or sit in the real-time payment path?
- What are the timeout windows imposed by the card network or payment processor?
- Is real-time fraud scoring in the critical authorisation path, and what is its latency budget?
- Is the infrastructure within PCI DSS scope, and would spanning providers require separate certification?
- Are there card network requirements for regional processing or dedicated connectivity?

#### DPQ_G005-M1. Database-Dependent APIs Require Same-Region Placement
**Synopsis**: An API reads or writes a regional managed database whose single-digit-ms latency holds only in-region; replicas or caches can mitigate reads.

**Matches when the answer shows**:
- an API on one side calls a managed database on the provider hosting the dependency, AND
- it relies on same-region latency within a 10–100ms budget.

**Not a match**:
- a synchronous write path needing sub-10ms with no viable replica or cache — Large gate.

**Why this tier**: read replicas or caches near the API absorb most of the round trip (Medium row).

**The agent should ask:**
- Does the API have sub-10ms database query response requirements?
- Is the database a managed regional service, or self-hosted with control over placement?
- Could a read replica or cache layer on the API server's provider reduce cross-boundary queries?
- Is the database access pattern read-heavy (cacheable) or write-heavy (must hit primary)?
- If write-heavy and sub-10ms, is there any viable mitigation, or does this escalate to Large?

#### DPQ_G005-M2. Event-Driven Processing Chains Accumulate Latency and Lose Ordering Guarantees Across Providers
**Synopsis**: Event chains add latency per hop, and managed ordering and exactly-once guarantees stop at the provider boundary.

**Matches when the answer shows**:
- the workload is part of an event-driven chain (bus → processor → downstream) with a sub-100ms end-to-end target that would cross to the provider hosting the dependency.

**Not a match**:
- "cross-provider delivery keeps ordering" — it does not without outboxes, idempotent consumers and reconciliation; ask what the chain relies on.

**Why this tier**: latency compounds per hop; managed ordering and exactly-once guarantees stop at the provider boundary, so outboxes, idempotent consumers and reconciliation re-establish correctness (Medium row).

**The agent should ask:**
- How many hops are in the event processing chain from ingestion to final consumer?
- What is the end-to-end latency requirement for the event chain?
- Does the workload depend on event ordering guarantees (FIFO, partition-ordered)?
- Are exactly-once or at-least-once delivery guarantees required, and do they need to span the entire chain?
- Could the chain be partitioned into independent segments that process within a single provider?

#### DPQ_G005-M3. Kernel Bypass and Proprietary RDMA Networking Create Deep Provider Lock-In
**Synopsis**: Low-latency communication uses a provider's kernel-bypass or RDMA networking through standard abstractions (MPI, NCCL, Libfabric).

**Matches when the answer shows**:
- the workload uses a provider's kernel-bypass or RDMA networking (OS-bypass adapters, GPU-direct, elastic RDMA, cloud InfiniBand), AND
- it reaches it through a standard abstraction layer.

**Not a match**:
- code written directly against a provider's proprietary transport API with no abstraction — full rewrite and revalidation (Large gate when the threshold and coupling are stated).

**Why this tier**: abstractions let the transport be re-pointed with retuning (Medium row).

**The agent should ask:**
- Does the workload use kernel bypass, RDMA, or OS-bypass networking?
- Is the application coded against a standard abstraction (MPI, NCCL, Libfabric) or directly against a provider-specific network API?
- Would a 2–5x latency increase be acceptable if it enabled provider portability?
- Is InfiniBand specifically required, or would RDMA over Ethernet (RoCEv2) suffice?
- If coded directly against a proprietary transport API, what would a rewrite to a standard abstraction involve?

#### DPQ_G005-M4. Cross-Provider Observability Has No Turnkey Native Solution
**Synopsis**: Latency across providers can only be diagnosed with deliberate vendor-neutral tracing, clock correlation and aggregation.

**Matches when the answer shows**:
- the workload's latency path would span providers, AND
- monitoring, tracing and alerting rely on one provider's native stack, with no cross-provider trace propagation (e.g. W3C Trace Context, OpenTelemetry).

**Not a match**:
- vendor-neutral tracing already spanning both sides.

**Why this tier**: an integration effort, not a hard block (Medium row).

**The agent should ask:**
- Does the workload already use vendor-neutral distributed tracing (OpenTelemetry, W3C Trace Context)?
- Is there an existing cross-provider observability platform, or would one need to be built?
- Are latency SLOs defined at the end-to-end level (requiring cross-provider measurement) or per-component?
- How would the team diagnose a latency regression that occurs in the cross-provider network segment?

#### DPQ_G005-M5. Real-Time Bidding Systems Require Co-Location with Ad Exchange Infrastructure
**Synopsis**: Bid responses must arrive within an exchange deadline (80–1000ms) that includes network transit; one public-internet hop can exhaust it.

**Matches when the answer shows**:
- the workload bids in real-time auctions under protocol response deadlines that include network latency, AND
- its bidders or the exchange path sit near the provider hosting the dependency.

**Not a match**:
- offline campaign analytics.

**Why this tier**: co-location and peering keep the budget; exchanges drop slow bidders (Medium row).

**The agent should ask:**
- Does the workload participate in real-time bidding or programmatic advertising?
- What is the exchange-imposed response deadline (tmax)?
- Is the bidder currently co-located with or peered to the exchange?
- What bid decision logic runs within the response window (database lookups, ML inference, campaign selection)?

#### DPQ_G005-M6. Change Data Capture Is an Inherently Asynchronous Path, Not a Low-Latency One
**Synopsis**: Changes replicate by CDC, which is asynchronous (lag up to minutes) and has no native cross-provider target.

**Matches when the answer shows**:
- changes propagate from a database on the provider hosting the dependency by change data capture, with a seconds-to-minutes freshness need.

**Not a match**:
- a need for genuine sub-second consistency between systems — a downstream-consumption or consistency question (DPQ_G006), not a latency budget.

**Why this tier**: no native cross-provider tooling, but the path is asynchronous by nature (Medium row).

**The agent should ask:**
- Does the workload use CDC for real-time data synchronisation between systems?
- What is the maximum acceptable replication lag (seconds, minutes)?
- Is the actual requirement synchronous low-latency delivery, or eventual consistency within a longer window (in which case, see DPQ_G006)?
- Is transactional ordering of change events required at the target?
- Is third-party CDC tooling already in use, or would it need to be introduced?

#### DPQ_G005-M7. Proprietary Service Mesh Implementations Create Provider Gravity
**Synopsis**: Service-to-service traffic runs on a provider's proprietary sidecar-less service networking, or on an open mesh adding per-hop latency.

**Matches when the answer shows**:
- service-to-service routing, mTLS, retries or discovery run on a provider's proprietary service networking, OR on an open mesh whose per-hop sidecar latency matters to the budget.

**Not a match**:
- no mesh, direct calls.

**Why this tier**: proprietary meshes need discovery, auth and routing re-implemented; open meshes trade latency for portability (Medium row).

**The agent should ask:**
- Does the workload use a service mesh for inter-service communication?
- Is the mesh based on an open standard (portable) or a provider-proprietary implementation?
- What is the per-hop latency budget available for mesh overhead?
- Would migrating the mesh to another provider require re-implementing service discovery and auth?

#### DPQ_G005-M11. Synchronous Distributed Consensus and Quorum Coordination Is Latency-Sensitive to Cross-Provider RTT
**Synopsis**: Leader election, synchronous replication or distributed locks need quorum round-trips; split quorums inflate commit latency and cause spurious elections.

**Matches when the answer shows**:
- the workload relies on quorum coordination (leader election, synchronous multi-node replication, distributed locks), AND
- quorum members would be split across providers.

**Not a match**:
- synchronous quorum decisions on a low-latency critical path with a sub-10ms timeout budget — Large gate.

**Why this tier**: commit latency rises and heartbeats need tuning, but decisions still complete (Medium row).

**The agent should ask:**
- Does the workload depend on a distributed consensus or quorum system (leader election, synchronous replication, distributed locks)?
- Are quorum members located on a single provider today, or already split across providers?
- What is the consensus/heartbeat timeout configuration, and how does cross-provider RTT compare to it?
- Is quorum coordination on the synchronous critical path of a latency-sensitive operation, or an infrequent background process?

### Small Constraints

#### DPQ_G005-S1. Proximity Placement Features Require Explicit Configuration
**Synopsis**: Tightly coupled instances rely on placement groups for sub-millisecond latency; the feature exists everywhere but must be configured.

**Matches when the answer shows**:
- the workload relies on placement groups or proximity placement to co-locate instances.

**Not a match**:
- cross-provider latency between workloads — placement groups do not span providers.

**Why this tier**: portable concept with documented configuration (Small row).

**The agent should ask:**
- Does the workload have tightly-coupled components that communicate at high frequency?
- Are placement groups or proximity placement configured today?
- Would sub-millisecond inter-instance latency (versus single-digit milliseconds) affect workload performance, and is this tied to a specific cross-provider dependency in this workload?

#### DPQ_G005-S2. DNS Resolution Across Provider Boundaries Adds Hidden Latency
**Synopsis**: Cross-provider DNS forwarding adds latency per uncached lookup, outside application timers; TTLs and caching mitigate it.

**Matches when the answer shows**:
- calls across providers resolve names through forwarded DNS, AND
- the integration tolerates the added lookup latency with caching or TTL tuning.

**Not a match**:
- "DNS latency is negligible" during scaling or deployments — cache misses re-expose it; ask how often names change.

**Why this tier**: configuration-level mitigation (Small row).

**The agent should ask:**
- Do services resolve hostnames across provider boundaries at request time?
- Are DNS TTLs configured to minimise cross-provider resolution frequency?
- Is there a centralised DNS architecture, or does each provider manage its own namespace independently?
- Could service discovery bypass DNS entirely (e.g., IP-based routing via service mesh)?
- Has the actual cross-provider DNS resolution latency been measured for this workload's resolver chain?

#### DPQ_G005-S3. TLS/mTLS Connection Establishment Multiplies with Cross-Provider Communication
**Synopsis**: Each new cross-provider TLS connection adds handshake round-trips; pooling, keep-alive and TLS 1.3 amortise it.

**Matches when the answer shows**:
- cross-provider calls use TLS or mTLS, AND
- connection pooling or keep-alive can amortise handshakes within the budget.

**Not a match**:
- many short-lived connections inside a sub-10ms budget — Large gate when stated.

**Why this tier**: amortised with standard configuration (Small row).

**The agent should ask:**
- Are cross-provider connections pooled with keep-alive, or established per-request?
- What TLS version is in use (1.2 vs 1.3)?
- Are keepalive timeout settings tuned for the cross-provider RTT profile?
- Is there a connection warm-up strategy to pre-establish pools before traffic arrives?

#### DPQ_G005-S4. Tail Latency Under Cross-Provider Hops Should Be Measured, Not Assumed From Per-Hop Percentiles
**Synopsis**: End-to-end tail latency across sequential cross-provider hops must be measured under load, not inferred from medians or per-hop figures.

**Matches when the answer shows**:
- the latency figure given is a median or a single-hop number for a chain of cross-provider calls.

**Not a match**:
- measured end-to-end p95/p99 under representative load.
- "same city means same latency" — same-metro cross-provider still adds interconnect latency; ask what was measured.

**Why this tier**: measuring is a process step, not a placement constraint (Small row).

**The agent should ask:**
- Are latency SLOs defined at p50 only, or do they include p95/p99/p99.9 targets?
- How many sequential (not parallel) cross-boundary hops are in the critical path?
- Has end-to-end tail latency been measured under realistic load, or only inferred from per-hop or median figures?
- What is the business impact of tail-latency spikes (dropped requests, SLA breach, revenue loss)?
