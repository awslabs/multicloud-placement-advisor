# DPQ_G004: Tightly Coupled Interface

## Question
Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?

## Question Goal
Identifies integration dependencies between this workload and other workloads that benefit from co-location. Determines whether tightly coupled interfaces (shared databases, direct API calls, synchronous dependencies) create pressure to place this workload alongside the workloads it is tightly coupled to.

## Scope
**Covers**: Direct API call dependencies between workloads on the same provider, shared database or data store access across workloads, synchronous service-to-service dependencies requiring same-provider deployment, event-driven coupling where producer and consumer share provider infrastructure, shared middleware or integration layers hosted on one provider, batch processing chains with inter-workload data handoffs, service mesh or internal networking dependencies between workloads.
**Does not cover**: Data volume co-location (DPQ_G001), geographic data residency (DPQ_G002), provider-specific service dependencies (DPQ_G003), low-latency requirements specifically (DPQ_G005 — that question covers latency-driven co-location), downstream data consumption (DPQ_G006), point-to-point integration patterns within this workload (WCQ004), networking topology (WCQ005).

## Severity Test

**This question measures**: How strongly tightly coupled inter-workload interfaces pull this workload toward co-location with a specific provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Interfaces that cannot function across providers — shared managed databases, provider-native identity for inter-workload auth, or workflow orchestration services coordinating multiple workloads. Separating workloads would require re-architecting the data layer, identity plane, or orchestration. | The answer identifies which provider hosts the coupled workload AND ANY ONE of: (1) a shared database instance used by two or more workloads; (2) a provider-native identity trust chain (instance roles, managed identities, service accounts) for inter-workload auth; (3) a provider workflow service coordinating the workloads. | several of these together; transactions or stored procedures span workloads; many trust relationships. | access already runs over non-local paths or an external identity provider exists. |
| **Medium** | Interfaces that could be bridged cross-provider with significant adaptation — provider-specific event buses linking producers and consumers, provider-managed service meshes, or batch pipelines with provider-native handoff points. The communication pattern is portable but the infrastructure layer is not. | The answer identifies the provider AND describes inter-workload communication through a provider-managed intermediary (event bus, service mesh, managed ETL or pipeline handoff) where the business logic is decoupled but the routing or delivery infrastructure is provider-specific. | complex routing or filtering rules; many enrolled workloads. | events are in a standard format and consumers are HTTP endpoints. |
| **Small** | Interfaces that use portable protocols and could relocate with configuration changes — message queues with standard semantics, HTTP/gRPC APIs with provider-agnostic service discovery, or DNS-based endpoint resolution. Co-location is convenient but not structurally required. | The answer identifies the provider AND describes inter-workload communication over standard protocols (HTTP, gRPC, AMQP) or portable queue/discovery mechanisms, where switching requires endpoint and credential reconfiguration, not architectural change. Using events or separate APIs does not on its own establish this tier: the provider infrastructure under them can still bind the workloads. | many producer-consumer pairs to reconfigure. | a few endpoints. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_G004-ORG-L1. Tailspin Order Management platform: shared database, native identity and workflow on AWS
**Synopsis**: Tailspin's Order Management platform binds four workloads to "AWS" via one shared database, native identity trust and a provider workflow.

**Matches when the answer shows**:
- the answer names the Order Management platform (Tailspin's) or one of its four workloads together with that platform (order capture, inventory, fulfilment, billing).

**What the organisation knows**:
- Four independently deployable workloads — order capture, inventory, fulfilment, and billing — all read from and write to a single AWS-managed relational database instance, relying on cross-workload transactions and shared stored procedures for single-transaction consistency.
- Inter-workload authentication runs entirely on AWS's native managed-identity trust chain, and a AWS-native workflow service orchestrates the order-to-fulfilment steps across all four workloads using provider-internal invocations.
- A past internal spike concluded that separating any one workload would require re-architecting the shared data layer, rebuilding a cross-provider identity federation plane, and rewriting the proprietary workflow definition from scratch.

**Not a match**:
- a platform the answer does not name as the Order Management platform — it is not unequivocally this workload.

**Why this tier**: a shared managed database, provider-native identity trust, and a proprietary orchestration service that are provider-internal by nature (Large row).

## External Knowledge

### Large Constraints
#### DPQ_G004-L1. Shared Managed Database Instances Binding Multiple Workloads to One Provider
**Synopsis**: Several workloads read or write the same provider-managed database instance, so they must stay together or the data layer must be re-architected.

**Matches when the answer shows**:
- two or more workloads read from or write to the same managed database instance (including read-only consumers), OR they share schemas, cross-database joins, stored procedures or a transaction boundary.

**Not a match**:
- this workload's own database engine features — WCQ002.
- data volume as the pull — DPQ_G001.

**Why this tier**: splitting means decomposing the shared database, building replication bridges and rewriting code that relies on cross-workload consistency; non-local access paths only partly relax it.

**The agent should ask:**
- How many distinct workloads read from or write to the same database instance?
- Do any workloads use cross-database joins, shared schemas, or shared stored procedures that span workload boundaries?
- Are workloads using provider-specific database features (proprietary SQL dialects, provider-specific CDC, managed replication)?
- Is there a single transaction boundary that spans multiple workloads — i.e., do workloads rely on ACID consistency within a single provider-managed database?
- Could the shared database be logically decomposed into per-workload data stores, or does the data model fundamentally require shared access?
- Is access to the shared database routed through non-local paths (cross-VPC, VPN, or public endpoints), and if so, does that change the co-location requirement?

---

#### DPQ_G004-L2. Workflow Orchestration Services Coordinating Multiple Workloads
**Synopsis**: A provider workflow orchestration service coordinates steps across several workloads, binding every participant to it.

**Matches when the answer shows**:
- a provider-managed workflow or state-machine service invokes several independently deployable workloads as steps, using provider-specific integration patterns (callback tokens, job tracking, provider-internal invocations).

**Not a match**:
- event choreography between workloads with no central orchestrator — DPQ_G004-M1.
- orchestration within this one workload — WCQ004.

**Why this tier**: the workflow definition, state and integrations are proprietary; moving one workload means rewriting the workflow or moving all participants together.

**The agent should ask:**
- Is a provider-managed workflow orchestration service coordinating steps across multiple independently deployable workloads?
- How many distinct workloads or services are invoked as steps within the workflow?
- Does the workflow use provider-specific integration patterns (synchronous job completion tracking, callback tokens, direct service invocations via provider-internal APIs)?
- Does the workflow contain business logic (branching, error handling, retry policies) that would need to be recreated, or is it purely sequential?
- Could the orchestration be replaced with asynchronous event-driven choreography between workloads, or does it require centralised state management?

---

#### DPQ_G004-L3. Provider-Native Identity Used for Inter-Workload Authentication
**Synopsis**: Workloads authenticate to each other with the provider's native identity (instance roles, managed identities, service accounts).

**Matches when the answer shows**:
- workloads authenticate or authorise calls to each other through provider-native identity, with policies written against provider resource identifiers.

**Not a match**:
- identity federated from an external identity provider or certificate infrastructure — weaker; ask whether it is used between workloads.
- the workload's own security implementation in general — WCQ006.

**Why this tier**: moving one workload severs the trust chain; a cross-provider identity plane must be built that does not exist today.

**The agent should ask:**
- Do workloads authenticate to each other using provider-native identity mechanisms (role assumption, managed identities, service accounts)?
- Are authorisation policies (IAM policies, RBAC bindings) written in terms of provider-specific resource identifiers?
- Is provider identity used for both authentication AND authorisation, or only one?
- Is there already an external identity provider or certificate infrastructure that could bridge cross-provider identity, or would one need to be built from scratch?
- How many distinct workload-to-workload trust relationships exist using provider-native identity?

---

### Medium Constraints
#### DPQ_G004-M1. Event Bus/Event Bridge Services Coupling Producers and Consumers
**Synopsis**: Several workloads publish to and consume from one provider's event bus, whose rules and delivery are provider-specific.

**Matches when the answer shows**:
- producers and consumers in different workloads communicate through a provider-specific event bus or event routing service.

**Not a match**:
- point-to-point queues with standard semantics — DPQ_G004-S1.

**Why this tier**: HTTP bridges and standard schemas allow incremental decoupling, but routing, filtering and delivery guarantees are rebuilt.

**The agent should ask:**
- How many distinct workloads publish to or consume from the same provider-specific event bus or event routing service?
- Are events in a standardised, portable format, or are they in a provider-specific schema?
- Do event routing rules contain complex filtering, transformation, or routing logic that would need to be recreated?
- Are event consumers invoked via provider-internal mechanisms (direct function invocation, provider-internal targets) or via HTTP endpoints that could receive events from any source?
- Are there cross-account event delivery patterns that rely on provider-specific trust relationships?

---

#### DPQ_G004-M2. Provider-Managed Service Mesh or Service Networking Layers Binding Workloads
**Synopsis**: Workloads communicate through a provider-managed service mesh or service networking layer sharing its control plane and trust domain.

**Matches when the answer shows**:
- several workloads are enrolled in a provider-managed service mesh or service network that provides their mTLS, traffic policies, discovery or observability.

**Not a match**:
- a self-managed open-source mesh the organisation operates — portable on conformant Kubernetes.
- network topology and connectivity — WCQ005.

**Why this tier**: a self-managed mesh is a portability path, but the control plane, CA federation and policies must be rebuilt.

**The agent should ask:**
- Is there a provider-managed service mesh or service networking layer through which workloads communicate?
- How many workloads are enrolled in the mesh or service network?
- Is the mesh based on a sidecar-proxy open-source project, or is it a proprietary L7 networking service with no open-source substrate?
- What provider-specific integrations does the mesh use (certificate management, observability, IAM-based authorisation)?
- Could workloads communicate directly via HTTP/gRPC without the mesh, or does the mesh provide essential capabilities (mTLS, traffic splitting, circuit breaking) that would need to be replaced?

---

#### DPQ_G004-M3. Batch Processing Chains with Inter-Workload Data Handoffs via Provider Services
**Synopsis**: Workloads form a batch chain whose handoffs run through provider-specific ETL, storage triggers or streaming services.

**Matches when the answer shows**:
- one workload's output feeds another's input through provider-specific services at the handoff (managed ETL, storage triggers, streaming, event notifications).

**Not a match**:
- a provider workflow service orchestrating the chain — DPQ_G004-L2.

**Why this tier**: stages can be refactored incrementally to standard formats and interfaces.

**The agent should ask:**
- Are there batch processing pipelines where one workload's output feeds another workload's input through provider-specific services?
- What provider-specific services are used at each handoff point (managed ETL, storage triggers, streaming services, event notifications)?
- Is the pipeline orchestration provider-specific, or could it run on standard orchestration tools?
- What data formats are used between stages — are they standard (CSV, Parquet, JSON) or provider-specific?
- Could individual stages operate independently with standard input/output interfaces, or is the chain tightly coupled by provider-specific invocation patterns?

---

### Small Constraints
#### DPQ_G004-S1. Shared Message Queue Services Between Workloads
**Synopsis**: Workloads exchange messages through a provider queue whose semantics are portable, so moving means reconfiguring endpoints and SDK calls.

**Matches when the answer shows**:
- workloads communicate through a message queue AND rely only on semantics other providers also offer.

**Not a match**:
- reliance on FIFO ordering, exactly-once or deduplicated delivery, transactional consumption or provider-specific SDK behaviour — Medium-level work.

**Why this tier**: replacing an equivalent queue is a documented operational task when the semantics carry over.

**The agent should ask:**
- Are workloads using provider-specific message queues for inter-workload communication?
- Which protocol/API is in use, and which delivery, ordering, deduplication, transaction, retention, and retry guarantees does the workload actually rely on?
- Do the queues use provider-specific features (FIFO ordering, message deduplication, dead-letter queue integration) that would need equivalent configuration on a new provider?
- Can the consumer safely tolerate the target provider's duplicate-delivery, ordering, or poison-message behavior, or does it assume the source provider's specific semantics?
- Is the message format standardised (JSON, Protobuf), or does it contain provider-specific metadata?
- How many producer-consumer pairs communicate through queues?

---

#### DPQ_G004-S2. Service Discovery via Provider-Specific Mechanisms
**Synopsis**: Workloads find each other through provider-specific service discovery or private DNS, which portable alternatives can replace.

**Matches when the answer shows**:
- workloads resolve each other through a provider service registry or private DNS zone.

**Not a match**:
- discovery tied into provider traffic management or health checking — ask what else depends on it.

**Why this tier**: in-cluster DNS and external discovery tools give documented paths; the work is configuration.

**The agent should ask:**
- Do workloads find each other through provider-specific service discovery or private DNS?
- Are workloads running on a container orchestration platform that provides portable in-cluster discovery?
- Are service discovery mechanisms integrated with other provider-specific features (health checking, traffic management) that would also need replacement?
- How many distinct workload-to-workload discovery relationships exist?
