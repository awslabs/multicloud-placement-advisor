# DPQ_G003: Exclusive Service Access

## Question
Does the workload require frequent access from a service hosted by a provider?

## Question Goal
Identifies dependencies on provider-specific services that create gravitational pull. Determines whether the workload is consumed by or must interact with a service that only exists on one provider, creating co-location pressure.

## Scope
**Covers**: Provider-specific managed services that consume or feed data to this workload, proprietary analytics or ML services with no cross-provider equivalent, provider-native event processing services that trigger this workload, managed services with proprietary APIs that this workload depends on, provider-exclusive integration services connecting to this workload, frequency and criticality of the service interaction.
**Does not cover**: Data volume co-location (DPQ_G001), geographic/regulatory data residency (DPQ_G002), tightly coupled workload-to-workload interfaces (DPQ_G004), low-latency interface requirements (DPQ_G005), downstream data consumption patterns (DPQ_G006), general workload architecture portability (WCQ001-WCQ010), provider differentiation in service capabilities (DPQ_D005, DPQ_D006).

## Severity Test

**This question measures**: How strong the co-location pull toward a specific provider is, based on the workload's dependency on services that only exist on that provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload depends on a provider-exclusive service with no cross-provider equivalent, and the dependency involves non-portable artefacts (custom-trained models, proprietary state machine definitions, proprietary data models) that must be rebuilt from scratch on any other provider. | ALL of: (1) the answer names a provider-specific service; AND (2) describes non-exportable artefacts locked to it (e.g. custom models trained on the service, workflow definitions in a proprietary DSL, data stored in a proprietary NoSQL model, processing logic in an entirely proprietary query language). Similar-sounding services elsewhere ("both have a vision API") do not lower the tier — the artefacts are rebuilt and revalidated, not mapped. | dozens of models or definitions; interaction is frequent and on the critical path; services chain (event bus → function → proprietary database → analytics). | few artefacts with their training data and specifications kept. |
| **Medium** | The workload uses a provider-specific service whose core functionality has equivalents elsewhere, but operational configuration, integration wiring, or proprietary extensions must be systematically rebuilt. | ALL of: (1) the answer names a provider-specific service; AND (2) describes usage beyond the standard API surface (e.g. proprietary SQL extensions, provider-specific event routing rules, custom transformation logic); AND (3) the underlying data or business logic is portable. | complex fan-out or many rules, routes or pipelines. | a few extensions on otherwise standard use. |
| **Small** | The workload uses a managed service built on open-source or standard protocols, where migration follows documented procedures with minimal code changes. | ALL of: (1) the answer describes a service accessed via standard protocols or open-source APIs (e.g. AMQP, Kafka protocol, standard SQL, an open-source search engine); AND (2) provider specificity is only at connection or configuration level. Naming a managed open-source service does not on its own establish this tier — its proprietary operational extensions may be in use. | some provider operational extensions are configured. | connection settings only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_G003-ORG-L1. Contoso Fraud Analytics platform: custom models and proprietary streaming logic on AWS
**Synopsis**: Contoso's Fraud Analytics platform uses models custom-trained on an "AWS" ML service and streaming rules in AWS's proprietary query language.

**Matches when the answer shows**:
- the answer names the Fraud Analytics platform (Contoso's real-time fraud scoring).

**What the organisation knows**:
- The real-time scoring workload consumes events from AWS's proprietary managed streaming service and is triggered by AWS's native event bus; routing rules and windowing logic are written in AWS's proprietary streaming query language.
- The fraud models are custom-trained on AWS's managed ML service and served only through AWS inference endpoints; the weights have never been exported.
- A past internal spike concluded that the custom models would have to be retrained from scratch and the streaming logic rewritten, because neither artefact is portable.

**Not a match**:
- a workload the answer does not name as the Fraud Analytics platform or fraud scoring workload (e.g. "our analytics") — it is not unequivocally this workload.
- other Contoso workloads.

**Why this tier**: custom-trained models and proprietary streaming definitions are non-portable artefacts locked to one provider (Large row).

**The agent should ask:**
- For fraud scoring, what does it rely on from the provider's services — models trained on a managed ML service, streaming logic in a provider query language, standard protocols and SQL only, none of these, or something else?

## External Knowledge

### Large Constraints

#### DPQ_G003-L1. Proprietary AI/ML Service APIs With Non-Exportable Custom Models
**Synopsis**: The workload uses custom models trained on a provider's AI service (vision, speech, language, document); the models cannot be exported.

**Matches when the answer shows**:
- the workload calls a provider's managed AI service through its proprietary API, AND
- it uses custom models trained through that service (custom classifiers, document extractors, speech or voice models) that run only on the provider's inference endpoints.

**Not a match**:
- models trained in standard frameworks and kept as portable artefacts — the serving and pipelines are the coupling; ask what is provider-specific.
- pre-built AI APIs with no custom models — re-integration only (Medium row).
- a service that documents a custom-model export path — verify before assuming lock-in.

**Why this tier**: every custom model is re-labelled, retrained and revalidated on the target (Large row).

**The agent should ask:**
- Does the workload use any provider-specific AI services (vision, speech, NLP, document processing, translation)?
- Has the organisation trained custom models on any of these services (custom classifiers, custom document extractors, custom voices, custom language models)?
- How many custom-trained models exist, and how long did training and validation take?
- Are the custom models in production-critical paths, or are they experimental?
- Could the workload accept a quality regression during re-training on a different provider?

#### DPQ_G003-L2. Foundation Model Fine-Tuning on Provider-Hosted Platforms
**Synopsis**: The workload serves foundation models fine-tuned on the provider's platform, with its RAG, guardrails, agents or prompt flows.

**Matches when the answer shows**:
- the workload uses foundation models fine-tuned through the provider's managed platform whose weights can only be served there, OR
- it relies on the platform's proprietary orchestration constructs (retrieval-augmented generation configuration, guardrails, agents, prompt flows).

**Not a match**:
- fine-tuned open-weight models whose weights are downloadable under the model's licence — exportable; ask about the licence.

**Why this tier**: fine-tuning is re-run and orchestration rebuilt from scratch (Large row).

**The agent should ask:**
- Has the workload fine-tuned any foundation models through a provider's managed service?
- Are the fine-tuned models based on proprietary or open-weight base models?
- Can the fine-tuned weights be downloaded, or are they only accessible through the provider's inference API?
- Has the workload built RAG pipelines, agent configurations, or guardrails using the provider's proprietary constructs?
- What was the investment (time, compute cost, training data curation) in the current fine-tuning?

#### DPQ_G003-L3. Proprietary Workflow Orchestration State Machine Definitions
**Synopsis**: Workflows are state machines in a provider's proprietary DSL, often calling provider APIs directly; no translator exists.

**Matches when the answer shows**:
- workflows are defined in a provider's serverless orchestration DSL (states, transitions, error handling, retries), AND
- definitions embed direct provider-service integrations.

**Not a match**:
- workflows in the vendor-neutral open specification, or a self-run portable engine.

**Why this tier**: every definition and integration call is redesigned with no tooling (Large row).

**The agent should ask:**
- Does the workload use a provider-specific workflow orchestration service?
- How many workflow definitions exist, and what is their complexity (number of states, branching logic, error handling)?
- Do the workflow definitions contain direct service integration calls (calling provider APIs without intermediary code)?
- Are the workflows business-critical (processing orders, managing approvals, orchestrating pipelines)?
- Has the organisation considered an open-source workflow engine as an abstraction layer?

#### DPQ_G003-L6. Provider-Specific NoSQL Databases with Proprietary Data Models and Query APIs
**Synopsis**: The data access layer is written against a provider's proprietary NoSQL model (partition keys, single-table, request units, tunable consistency).

**Matches when the answer shows**:
- application code is written directly against a provider's proprietary NoSQL API and data model, embedding its partition-key design, single-table patterns, capacity units or tunable consistency.

**Not a match**:
- a managed version of a standard database engine — DPQ_G003-S1.
- a consumer of the database's change feed alone, with portable data access — event wiring (DPQ_G003-M4).

**Why this tier**: the data access layer, data model and change consumers are rewritten (Large row).

**The agent should ask:**
- Does the workload use a provider-specific NoSQL database with a proprietary query API (not standard SQL, not a managed open-source database)?
- How deeply embedded are provider-specific data access patterns in the application code (single-table design, partition key strategies, request-unit optimisation)?
- Does the workload use the database's change feed or streams feature for event-driven processing?
- How many tables/collections exist, and what is the estimated data volume?
- Is there existing application code that could be adapted, or would the data access layer need to be rewritten from scratch?

### Medium Constraints

#### DPQ_G003-M1. Proprietary Analytics Query Engines with Provider-Specific Extensions
**Synopsis**: Analytics run on a provider's serverless query engine; core SQL is standard but proprietary extensions and scheduled queries carry logic.

**Matches when the answer shows**:
- the workload uses a provider's serverless query engine with proprietary SQL extensions (partition projection, provider function libraries, in-database ML, catalog integration), scheduled queries or materialised views.

**Not a match**:
- standard SQL with no proprietary extensions or scheduling — Small row.

**Why this tier**: core SQL ports; extensions and scheduling are rewritten; heavy in-database ML or procedural code is the stronger case (Medium row).

**The agent should ask:**
- Does the workload use a provider-specific serverless query engine?
- How extensively does it use proprietary SQL extensions beyond standard ANSI SQL (partition projections, in-database ML, provider-specific functions)?
- Are there saved queries, scheduled queries, or materialised views that encode business logic?
- Does the query engine integrate with a provider-specific metadata catalog that would also need migration?
- Does the workload use a proprietary procedural language (which would push this toward large severity)?

#### DPQ_G003-M2. Provider-Specific Real-Time Stream Processing with Proprietary Query Languages
**Synopsis**: Stream processing runs on a provider's managed service — open-source engine with provider connectors, or an entirely proprietary query language.

**Matches when the answer shows**:
- stream processing runs on a provider's managed service built on an open-source engine, with provider-specific connectors, templates, state management or deployment.

**Not a match**:
- processing logic (windowing, temporal joins, late arrivals, routing) written in an entirely proprietary streaming query language — no translator exists, so it meets the Large gate as a non-exportable artefact.

**Why this tier**: pipeline code ports; connectors, state and deployment are rebuilt (Medium row).

**The agent should ask:**
- Does the workload use a provider-specific stream processing service?
- Is the service based on an open-source engine with proprietary management, or does it use an entirely proprietary query language?
- How complex are the streaming queries (number of windows, temporal joins, custom aggregations)?
- Are there legacy streaming SQL applications using deprecated proprietary dialects that would need full rewriting?
- Does the stream processing tightly couple to provider-specific transport services (proprietary message streams, event hubs)?

#### DPQ_G003-M3. Provider-Specific Business Intelligence Semantic Layers and Expression Languages
**Synopsis**: Dashboards and semantic models use a provider BI service's formula and modelling languages; tier depends on where metric definitions are authoritative.

**Matches when the answer shows**:
- the workload's reporting uses a provider BI service's semantic layer, formula language, report formats or embedding APIs, AND
- metric definitions, hierarchies and row-level rules are governed upstream (warehouse, transformation tool, source control) and only re-expressed in the BI layer.

**Not a match**:
- the BI semantic model as the sole authoritative definition of business metrics with no upstream source — rebuilding it is a non-portable artefact (Large gate).

**Why this tier**: the BI layer is recreated, not invented (Medium row).

**The agent should ask:**
- Does the workload include a provider-specific BI service (dashboards, reports, embedded analytics)?
- How many dashboards, reports, and calculated fields exist?
- Is there a semantic modelling layer (metric definitions, dimension hierarchies) encoded in a proprietary language?
- Is the BI semantic layer the sole authoritative source of these definitions, or are they governed elsewhere (data warehouse, dbt, source control)?
- Are BI visualisations embedded in customer-facing applications using provider-specific embedding APIs?

#### DPQ_G003-M4. Provider-Native Event Bus and Serverless Function Trigger Coupling
**Synopsis**: The workload is triggered through a provider event bus and function triggers with proprietary envelopes, filters, routing and bindings.

**Matches when the answer shows**:
- the workload is triggered by a provider event bus or function trigger, AND
- it depends on provider event formats, content filters, routing rules, trigger features (batching, checkpointing, bisection) or declarative data bindings.

**Not a match**:
- "the standard envelope solves portability" — payloads, routing and delivery stay proprietary; ask what the handlers parse.

**Why this tier**: business logic ports; event wiring and parsing are rebuilt (Medium row).

**The agent should ask:**
- Does the workload consume events from a provider-specific event bus?
- How many event routing rules exist, and how complex is the filtering logic?
- Does the workload's serverless function code depend on provider-specific event envelope formats or binding abstractions?
- How many distinct event source integrations trigger the workload (storage events, database change streams, queue messages, scheduled events)?
- Do the events use a standards-based format (CloudEvents) or an entirely proprietary envelope?

#### DPQ_G003-M5. Provider-Specific IoT Rules Engines and Device Management
**Synopsis**: Devices connect by standard protocols, but cloud-side rules, device state and fleet management run on a provider's IoT platform.

**Matches when the answer shows**:
- devices connect over MQTT or AMQP to a provider IoT platform, AND
- cloud-side processing uses its rules engine SQL, device state documents, fleet management or action routing.

**Not a match**:
- a self-managed MQTT broker feeding standard streaming — less cloud-side lock-in.

**Why this tier**: the device fleet ports; cloud-side rules and state are rebuilt (Medium row).

**The agent should ask:**
- Does the workload include IoT device connectivity through a provider-managed IoT platform?
- How many cloud-side rules exist, and how complex is the routing logic (how many downstream services do rules fan out to)?
- Does the workload use provider-specific device state management (device twins/shadows)?
- How large is the device fleet, and what protocols do devices use (MQTT, AMQP, HTTPS, CoAP)?
- Would a self-managed MQTT broker be acceptable, or is a fully managed IoT platform required?

#### DPQ_G003-M6. API Gateway Policy and Transformation Layer Lock-In
**Synopsis**: API definitions port by OpenAPI, but the gateway's transformations, authorisers, rate limits and caching are provider-specific.

**Matches when the answer shows**:
- the workload is fronted by a provider API gateway, AND
- it relies on its request/response transformations, authorisation integrations, rate limiting, caching or developer portal.

**Not a match**:
- a gateway used as a plain proxy with routes imported from OpenAPI.

**Why this tier**: policies follow known patterns and are recreated (Medium row).

**The agent should ask:**
- Does the workload route traffic through a provider-specific API gateway?
- Are there complex request/response transformations using provider-specific template or expression languages?
- How tightly is the API gateway's authorisation coupled to a provider-specific identity service?
- Are there custom API gateway policies beyond basic routing (rate limiting, caching, request validation, IP filtering)?
- Is there a developer portal with significant content that would need recreation?

#### DPQ_G003-M7. Proprietary ETL/Data Integration Pipeline Definitions
**Synopsis**: Pipelines run on a provider's ETL service; code-based logic (Spark/SQL) ports, while job definitions, schedules and visual flows do not.

**Matches when the answer shows**:
- data pipelines run on a provider's managed ETL service, AND
- transformation logic is code (Spark/SQL) extractable from the provider wrapper, with the job definitions, scheduling, bookmarks or quality rules provider-specific.

**Not a match**:
- visual-designer pipelines built on proprietary expressions with no code equivalent, or pipelines with embedded direct-service integrations — non-portable artefacts (Large gate).

**Why this tier**: the orchestration wrapper is rebuilt; transformation logic is not (Medium row).

**The agent should ask:**
- Does the workload depend on a provider-specific ETL or data integration service?
- Is the pipeline logic already exported or version-controlled as standard SQL/Spark code, or does it exist only as a proprietary visual/DSL definition?
- How many pipeline/job definitions exist? Are they defined visually, in code, or both?
- Do the pipelines use provider-specific transformation APIs layered over standard processing frameworks (and thus convertible to standard code), or entirely proprietary constructs with no code equivalent?
- What expression language features are used (conditional logic, lookups, custom transformations)?
- Are there provider-specific data quality rule definitions that encode business validation logic?

#### DPQ_G003-M8. Custom AI Accelerator Hardware Dependencies
**Synopsis**: Models are compiled for a provider's AI accelerator; source checkpoints port, so moving is recompile, retune and revalidate.

**Matches when the answer shows**:
- the workload trains or serves models on a provider's custom AI accelerator with its toolchain, AND
- source checkpoints in standard framework formats are kept.

**Not a match**:
- unavailable source checkpoints, irreproducible custom kernels, or performance/economics that require re-engineering training — non-portable artefacts (Large gate).
- general compute portability — WCQ001; do not double-count.

**Why this tier**: recompiling with a documented toolchain is adaptation (Medium row).

**The agent should ask:**
- Does the workload use provider-exclusive AI accelerator hardware for training or inference?
- Has the workload's model compilation been optimised specifically for the proprietary hardware?
- Are source models preserved in standard framework formats, or only in hardware-compiled formats?
- How much training infrastructure (distributed training configurations, sharding strategies) is hardware-specific?
- What is the performance sensitivity — would re-targeting to standard GPUs be acceptable, or is the proprietary hardware's cost-performance ratio a hard requirement?
- Are source checkpoints available, or would migration require recreating irreproducible custom kernels?

### Small Constraints

#### DPQ_G003-S1. Managed Open-Source Services with Provider-Specific Operational Extensions
**Synopsis**: The workload uses a managed open-source service (search, processing, cache) through its standard API; provider extensions add some friction.

**Matches when the answer shows**:
- the workload uses a provider-managed open-source service through its standard wire protocol and query language.

**Not a match**:
- extensive use of the managed service's proprietary extensions (storage tiers, security model, index policies, autoscaling) or a diverged fork — toward the Medium row; ask which extensions are used.

**Why this tier**: migration follows established playbooks (Small row).

**The agent should ask:**
- Does the workload use managed versions of open-source technologies?
- Is the workload using only the standard API surface, or does it rely on provider-specific extensions (proprietary security plugins, tier-specific APIs, provider-specific index management)?
- Has the managed service diverged from upstream open-source (forks, proprietary kernels)?
- Would the workload accept self-managed deployment of the open-source technology on the target platform?

#### DPQ_G003-S2. Message Queue and Notification Services Using Standard Protocols
**Synopsis**: Messaging connects through a standard protocol (AMQP 1.0, Kafka, MQTT, JMS), so clients can be redirected with connection changes.

**Matches when the answer shows**:
- the workload's messaging clients connect through a standard protocol.

**Not a match**:
- proprietary features above the protocol (filter expressions, sessions, auto-forwarding, managed capture to provider storage) or an entirely proprietary messaging API — Medium row.

**Why this tier**: client redirection follows a documented path (Small row).

**The agent should ask:**
- What messaging/queuing services does the workload use?
- Do clients connect via standard protocols (AMQP, Kafka, MQTT, JMS) or provider-proprietary APIs?
- Does the workload depend on provider-specific messaging features (proprietary filter expressions, ordered sessions, managed event capture)?
- Could the workload tolerate a brief interruption to redirect messaging clients to a new endpoint?
