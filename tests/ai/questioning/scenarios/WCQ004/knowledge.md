# WCQ004: Point-to-Point Integration

## Question
Does the workload use direct point-to-point service connections rather than industry-standard integration patterns?

## Question Goal
Determines how severely integration patterns constrain placement. Covers hard-coded direct connections, proprietary event-driven architectures, provider-specific message queues used as integration backbone, and synchronous call chains without abstraction. Severity scales with the number of coupled services and depth of provider-specific integration logic.

## Scope
**Covers**: Hard-coded service endpoints and direct connections, proprietary event-driven architectures and event bus services, provider-specific message queue integrations used as integration backbone, proprietary API gateway routing logic, service discovery mechanisms tied to one platform, synchronous call chains without abstraction layers, provider-specific workflow orchestration used for service integration, serverless event trigger ecosystem incompatibilities, circuit breaker and retry patterns tied to provider SDKs.
**Does not cover**: Compute platform choice (WCQ001), database coupling (WCQ002), storage protocols (WCQ003), network infrastructure/topology (WCQ005), security/IAM (WCQ006), monitoring/observability (WCQ007), CI/CD deployment (WCQ008), source access (WCQ009), licensing (WCQ010), data gravity (Data Gravity section), service mesh networking infrastructure (WCQ005).

## Severity Test

**This question measures**: How deeply the workload's integration layer is coupled to provider-specific service connection patterns — and therefore how much integration code, configuration, and architecture must be rebuilt to move providers.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Integration logic is encoded in provider-proprietary orchestration, routing, or trigger systems that have no portable equivalent — workflow orchestrators with direct SDK service bindings, API gateways calling backend services without compute where the gateway configuration itself embeds business/transformation/error-handling logic, event bus routing rules with complex filter expressions, or serverless trigger ecosystems with provider-specific event payloads. | ALL of: (1) the answer names a specific proprietary integration service (a workflow engine, event bus, API gateway direct integration, or serverless trigger); AND (2) indicates business logic lives in its configuration — e.g. workflow steps call platform APIs directly, routing rules encode business decisions, the gateway policy carries transformation or error-handling logic, or functions parse provider-specific event formats. Calling it "just configuration" does not lower the tier when it encodes routing, transformation or compensation. | many workflow steps, routing rules or direct integrations; critical business processes (payments, fulfilment) run through them. | a handful of rules or steps; payload parsing already sits behind an adapter. |
| **Medium** | Services communicate through provider-managed messaging or discovery that has equivalents on other providers but with different semantics, APIs, and behaviour — message queues with provider-specific FIFO/dead-letter/filtering semantics, synchronous SDK calls scattered through application code without abstraction, provider-native service discovery, schema registries coupled to provider messaging, or API gateway direct service integrations limited to static passthrough/simple mapping with no embedded business logic. | ALL of: (1) the answer identifies provider-specific messaging, streaming, discovery, schema-registry or SDK integration patterns; AND (2) the business logic is in application code (or a gateway route performs only static request/response remapping), so the underlying capability exists on target providers — e.g. provider queues with fan-out/FIFO, services calling provider SDKs directly without an adapter layer. | many direct SDK call sites interleaved with business logic; ordering or dead-letter semantics drive error handling. | an adapter layer already isolates most calls. |
| **Small** | Integration coupling is limited to configuration-level references — hard-coded provider endpoints, resource identifiers in config files, or SDK retry/resilience settings using provider defaults. No business logic is embedded in integration infrastructure. | ALL of: (1) the only coupling points described are endpoint URLs, resource identifiers, or SDK configuration — e.g. hard-coded regional API URLs in environment variables, provider-specific resource-identifier formats in config, or default SDK retry behaviour; AND (2) no business logic sits in integration infrastructure. Running on Kubernetes does not on its own establish this tier — event buses, queues, triggers, orchestrators and gateways sit outside it. | references are scattered across many codebases or compiled into artifacts. | all references are externalised per environment. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ004-ORG-L1. Contoso Order Fulfilment: orchestration and event routing built on AWS-proprietary services
**Synopsis**: Contoso's Order Fulfilment flow is encoded in an "AWS" workflow orchestrator with direct service calls and an event bus whose rules encode business routing.

**Matches when the answer shows**:
- the answer names the Order Fulfilment workload or process (Contoso's end-to-end fulfilment flow).

**What the organisation knows**:
- The end-to-end fulfilment process is encoded in AWS's proprietary managed workflow orchestrator, where workflow steps make direct SDK calls to AWS platform services (payment, inventory, notification) rather than invoking application code; the orchestration definition embeds the business logic, compensation and error-handling semantics.
- Routing between services runs through AWS's proprietary event bus with complex filter expressions whose pattern-matching rules encode business routing decisions, and several consumers parse AWS's provider-specific event payload format.
- A prior portability assessment flagged that both the workflow definitions and the event-bus routing rules would need rewriting from scratch in any other provider's orchestration language, because no portable equivalent or automated translation exists.

**Not a match**:
- a process the answer does not name as Order Fulfilment (e.g. "our order system") — it is not unequivocally this workload.
- other Contoso workloads.

**Why this tier**: workflow-embedded service bindings and event-bus routing logic are provider-specific and need a full rebuild to move (Large row).

**The agent should ask:**
- For Order Fulfilment, where does the integration logic live today — in workflow or event-bus configuration, in message queues with the logic in application code, in endpoint configuration only, or somewhere else?

## External Knowledge

### Large Constraints
#### WCQ004-L1. Workflow orchestration services with direct platform service integrations
**Synopsis**: Business processes run in a provider's proprietary workflow orchestrator whose steps call platform services directly; moving means a manual rewrite.

**Matches when the answer shows**:
- multi-step processes are defined in a provider-managed workflow orchestrator using its proprietary state-machine or definition language, AND
- workflow steps call platform service APIs directly (SDK integrations, managed connectors) rather than invoking application code.

**Not a match**:
- an orchestrator whose steps only invoke the workload's own functions or containers, with logic in that code — ask what the steps call.
- an open, portable workflow engine the workload runs itself.

**Why this tier**: no general translation exists between workflow languages; every definition and service binding must be rewritten; compensation, callback/wait-for-token or retry logic in the definition is the stronger case (Large row).

**The agent should ask:**
- How many workflow definitions exist in the workload, and how many steps does each contain?
- Do workflow steps call platform services directly via SDK integrations, or do they invoke application code that then calls services?
- Are workflows used for critical business processes (e.g., payment processing, order fulfilment) where correctness during migration is non-negotiable?
- Do any workflows use callback/wait-for-token patterns that depend on the orchestrator's specific asynchronous integration model?
- Has the team quantified how many distinct platform service APIs are called from within workflow steps?

---

#### WCQ004-L3. Proprietary event bus architectures with complex routing and filtering rules
**Synopsis**: Event routing runs on a provider's event bus whose filter rules, transformations and target bindings are provider-specific, even with a standard envelope.

**Matches when the answer shows**:
- events are routed by a provider-managed event bus, AND
- routing rules use pattern matching or advanced filter operators (prefix, suffix, numeric, anything-but, exists), input transformations or target bindings that encode business routing decisions.

**Not a match**:
- adopting a standard event envelope (e.g. CloudEvents) as proof of portability — the envelope is standard; the filter syntax, routing and target bindings are not.
- simple event-type matching to one target — ask how complex the rules are.

**Why this tier**: every rule, filter, transformation and binding must be rebuilt in the target's syntax (Large row).

**The agent should ask:**
- How many event buses and routing rules does the workload use?
- Do routing rules use simple event-type matching, or complex pattern matching with advanced operators (prefix, suffix, numeric comparisons)?
- Are input transformations applied to events before delivery to targets?
- Does the workload rely on cross-account or cross-region event routing?
- What event envelope format is used — a proprietary format, or the CloudEvents standard — and how many distinct filter/target bindings would need rebuilding regardless of envelope format?

---

#### WCQ004-L4. Serverless function trigger ecosystems with deep event source coupling
**Synopsis**: Functions are bound to event sources through a provider's trigger model and parse its provider-specific event payloads.

**Matches when the answer shows**:
- serverless functions are triggered through a provider's trigger model (platform-polled event source mappings with batch/window/bisect settings, declarative trigger bindings, or routed HTTP events), AND
- functions are triggered by provider data sources (database change streams, object storage events, managed streams) OR the function code parses provider-specific event payloads.

**Not a match**:
- functions invoked over plain HTTP with portable payloads.
- event parsing behind an adapter, with business logic separated from trigger handling — ask how event parsing is structured.

**Why this tier**: trigger binding, payload parsing and error semantics must be rebuilt on the target's function platform (Large row).

**The agent should ask:**
- How many serverless functions exist, and what triggers each one?
- Are functions triggered by database change streams, object storage events, or managed streaming services?
- Does the function code parse provider-specific event payload formats, or is event parsing abstracted behind an adapter layer?
- Are trigger configurations (batch size, parallelisation, error handling) tuned for specific performance requirements that must be replicated?
- Has the team separated business logic from trigger-handling/infrastructure code within functions?

---

### Medium Constraints
#### WCQ004-M5. API gateway direct service integrations that bypass compute
**Synopsis**: The API gateway calls platform services (databases, queues, orchestrators) directly; effort scales with how much logic sits in its transformation config.

**Matches when the answer shows**:
- API gateway routes call backend platform services directly, without application compute, using the gateway's request/response mapping or transformation templates, AND
- the routes perform static passthrough or simple field remapping.

**Not a match**:
- gateway policies that encode material business decisions, conditional transformations, compensation or error handling — that meets the Large gate (proprietary gateway integration with logic in its configuration).
- a gateway that only proxies to application compute — ask whether routes call services directly.

**Why this tier**: the route type exists elsewhere; only the transformation syntax differs (Medium row).

**The agent should ask:**
- Does the API gateway route requests through application compute (functions, containers), or does it call backend platform services directly?
- Are material business decisions, transformations, compensation, or error-handling logic encoded in the gateway policy, or is it static passthrough/simple mapping?
- How many API routes use direct service integrations with transformation templates, and how many of those carry business logic versus simple field remapping?
- What types of transformations are performed — simple header manipulation, or complex request/response reshaping with conditional logic?
- Are gateway-level authorisation integrations tied to the provider's identity service?
- Could the team quantify the number of distinct transformation templates that would need rewriting?

---

#### WCQ004-M1. Provider-specific message queue semantics used as integration backbone
**Synopsis**: Services integrate through provider queues whose FIFO, dead-letter and filtering semantics differ across providers despite equivalents.

**Matches when the answer shows**:
- provider-managed queues or topics are the integration backbone between services, AND
- the workload depends on their specific semantics: fan-out pattern, FIFO model (message groups, sessions, ordering keys), dead-letter and redrive behaviour, or subscription filter syntax.

**Not a match**:
- a managed open-source broker taken as lock-in-free — the wire protocol ports, but triggers, dead-letter configuration and fan-out built around it can be provider-native; ask what surrounds it.
- business logic inside the messaging configuration (e.g. routing rules encoding business decisions) — WCQ004-L3.

**Why this tier**: the patterns exist on targets but must be remapped to different semantics and APIs (Medium row).

**The agent should ask:**
- Does the workload use fan-out patterns, and if so, how are they implemented (notification-to-queue, topic-subscription, multiple subscriptions)?
- Does the workload depend on FIFO ordering guarantees, and how is message grouping implemented?
- How are dead-letter queues used — for alerting only, or for automated retry/redrive workflows?
- Do services use message filtering at the queue/topic level, and if so, how complex are the filter expressions?
- Is the message queue integration abstracted behind an application-level messaging library, or do services call provider SDK queue APIs directly?

---

#### WCQ004-M2. Synchronous service call chains without abstraction layers
**Synopsis**: Application code calls provider SDK APIs directly at many call sites, with business logic interleaved, so each call site is a coupling point.

**Matches when the answer shows**:
- application code constructs provider SDK clients, calls platform service APIs and handles provider-specific responses or error codes directly, AND
- there is no adapter or abstraction layer between business logic and those calls (or synchronous function-to-function chains).

**Not a match**:
- calls isolated behind ports-and-adapters — weaker; but an abstraction hides the API, not differences in service behaviour (ordering, delivery guarantees), so ask what semantics the adapters rely on.

**Why this tier**: refactoring behind adapters is well-understood, scaling with the number of call sites (Medium row).

**The agent should ask:**
- Does the application code call provider SDK APIs directly, or through an abstraction layer (repository pattern, adapter interfaces, service wrappers)?
- How many distinct provider service APIs are called from application code?
- Is business logic separated from infrastructure code, or are they interleaved in the same functions/methods?
- Has the team adopted a hexagonal architecture or similar pattern that would facilitate swapping provider implementations?
- Are provider-specific error codes handled inline in business logic, or in centralised error-handling adapters?
- How deep are synchronous call chains between functions/services, and do any call sites carry transactional dependencies that would need re-validation after migration?

---

#### WCQ004-M3. Provider-specific service discovery for non-Kubernetes workloads
**Synopsis**: Services register and find each other through a provider's managed discovery service (DNS/API registry, platform auto-registration).

**Matches when the answer shows**:
- services on managed container or serverless platforms (not Kubernetes) register, discover and health-check through the provider's managed discovery service or its managed DNS zones.

**Not a match**:
- in-cluster Kubernetes DNS discovery — portable across providers.
- hard-coded endpoints with no registry — WCQ004-S1.

**Why this tier**: discovery has portable implementations, but registration, lookup and health checks must change across all services (Medium row).

**The agent should ask:**
- How do services discover each other — via provider-specific discovery services, Kubernetes DNS, hardcoded endpoints, or a third-party registry?
- Are services registered automatically by the platform, or does the application manage registration?
- How many services participate in the discovery mesh?
- Is the workload running on Kubernetes (where discovery is more portable) or on provider-specific compute platforms?
- Do services cache discovery results, and if so, how would stale entries be handled during migration?

---

#### WCQ004-M4. Event schema registries coupled to provider messaging services
**Synopsis**: Event payloads are validated through a provider's schema registry (discovery, code bindings, publish-time enforcement) tied to its messaging.

**Matches when the answer shows**:
- the workload validates events through a provider schema registry coupled to its event bus, streaming or pub/sub service, AND
- producers or consumers use its serialiser/deserialiser libraries, generated code bindings or broker-side validation.

**Not a match**:
- schemas in open formats validated only in application code with a portable registry.

**Why this tier**: open schema formats port; registry, client libraries and enforcement must be reconfigured (Medium row).

**The agent should ask:**
- Does the workload use a schema registry for event validation?
- Are schemas defined in portable formats (Avro, Protobuf, JSON Schema) or in provider-specific formats?
- Is schema validation enforced at the infrastructure layer (broker rejects invalid messages) or at the application layer?
- How many schemas are registered, and how do they evolve?
- Do producers and consumers use provider-specific serialiser/deserialiser libraries that would need replacement?

---

#### WCQ004-M6. Managed streaming and change-data-capture consumer semantics
**Synopsis**: Stream consumers depend on one provider's partition assignment, checkpoint/offset tracking, consumer coordination and replay window.

**Matches when the answer shows**:
- the workload consumes a managed stream or change-data-capture feed, AND
- consumer code depends directly on that provider's shard/partition assignment, checkpoint or offset tracking, consumer-group coordination or retention/replay behaviour.

**Not a match**:
- streaming consumed through a portable client and protocol with offsets held in an application-controlled store.
- trigger bindings or payload parsing — WCQ004-L4; schema registry — WCQ004-M4.

**Why this tier**: durable, replayable streaming exists across providers, but checkpointing and coordination must be re-implemented (Medium row).

**The agent should ask:**
- Does the workload consume from a managed streaming service, and does consumer code interact directly with shard/partition and offset/checkpoint APIs?
- How is consumer-group coordination implemented, and does it rely on provider-specific coordination primitives?
- Does the workload depend on replay/retention behaviour (e.g., rewinding to reprocess events), and how long is the retention window?
- Is checkpoint/offset state stored in a provider-managed store, or in an application-controlled store that could be ported independently?

---

### Small Constraints
#### WCQ004-S1. Hard-coded service endpoints and provider-specific resource identifiers in configuration
**Synopsis**: Code or config embeds provider endpoints, resource identifiers or connection strings; remediation is externalising and replacing them.

**Matches when the answer shows**:
- provider-specific service endpoints (regional API URLs), resource identifier formats or connection strings appear in code or configuration, AND
- they are the coupling points, with no business logic in integration infrastructure.

**Not a match**:
- integration logic in workflow, event-bus or gateway configuration — WCQ004-L1 / -L3 / -M5.

**Why this tier**: configuration work with known techniques; no architectural change; scattered or compiled-in references are the stronger case (Small row).

**The agent should ask:**
- Are service endpoints and resource identifiers externalised in configuration (environment variables, config files) or hard-coded in application source?
- How many distinct provider-specific endpoints are referenced across the codebase?
- Are resource identifiers (e.g., provider-specific resource-identifier formats) used in business logic or only in infrastructure configuration?
- Does the deployment process support per-environment configuration overrides?
- Are these references compiled into deployment artifacts, or externalised such that they can be swapped without a rebuild?

---

#### WCQ004-S2. Provider SDK retry and resilience configuration
**Synopsis**: The workload relies on a provider SDK's retry, backoff and error classification (defaults or explicit), which a different SDK may change silently.

**Matches when the answer shows**:
- the workload relies on provider SDK retry behaviour (defaults or explicit configuration such as adaptive token-bucket retry, pipeline backoff policies or per-RPC idempotency retries), OR
- resilience patterns (circuit breaker, timeout, bulkhead) are built with provider SDK constructs.

**Not a match**:
- resilience implemented in a portable library independent of the provider SDK.

**Why this tier**: the patterns are provider-agnostic in concept; migration means configuring the target SDK to match (Small row).

**The agent should ask:**
- Does the application explicitly configure SDK retry behaviour, or rely on defaults?
- Are circuit breaker, bulkhead, or timeout patterns implemented using provider SDK constructs or portable libraries?
- How sensitive is the workload to changes in retry timing (e.g., financial transactions where duplicate processing has consequences)?
- Are retry configurations documented, or would they need to be reverse-engineered from SDK defaults?
