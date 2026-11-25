# DPQ_D005: Technology Specialisation

## Question
Does a provider have specialized, proven expertise in a technology domain that is critical to the workload requirements?

## Question Goal
Identifies technical expertise advantages that reduce risk for specialised workloads. Determines whether one provider has demonstrably deeper engineering capability or maturity in a technology domain critical to the workload (e.g., AI/ML, HPC, IoT, streaming).

## Scope
**Covers**: AI/ML platform maturity and GPU acceleration ecosystem depth, real-time data streaming and event-driven architecture expertise, IoT platform capabilities and edge computing maturity, container orchestration and Kubernetes ecosystem depth, high-performance computing (HPC) capabilities, serverless platform maturity and ecosystem breadth, data analytics and data warehousing specialisation, proven track record evidenced by published benchmarks, case studies, or analyst assessments.
**Does not cover**: Industry vertical expertise (DPQ_D003 — that covers industry, this covers technology domains), unique individual solutions (DPQ_D006 — that covers specific products, this covers domain breadth), solution accelerators as tooling (DPQ_D004), innovation velocity over time (DPQ_D008), service limits and scale (DPQ_D012), open standards support (DPQ_D011), compute lock-in at the workload level (WCQ001).

## Severity Test

**This question measures**: How exclusive and irreplaceable a provider's proven technology domain expertise is for the workload's critical requirements.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The provider has proprietary technology, custom silicon, or a platform capability in the critical domain that no other provider offers — the workload depends on something that simply does not exist elsewhere (e.g., custom AI accelerators, a proprietary analytics engine, a unique managed service with no cross-provider equivalent). | ALL of: (1) the answer names the provider; AND (2) EITHER names a proprietary technology or platform capability exclusive to that provider that the workload depends on (e.g. custom AI accelerator silicon with its compiler toolchain), OR states that the workload uses technology with no equivalent on other providers. A required rewrite does not on its own establish this tier — Large requires that the capability itself has no equivalent elsewhere. | the code is compiled or tuned for it (toolchain, kernels); performance or cost targets assume it. | only part of the workload uses it. |
| **Medium** | The provider leads in the critical domain with deeper maturity, richer ecosystem, or stronger track record, but competing providers offer functional alternatives — switching is feasible with effort, retuning, or reduced capability (e.g., managed open-source services with provider-specific extensions, GPU capacity with different pricing/availability, reference architectures that shaped the team's design). | ALL of: (1) the answer names the provider and a technology domain where it has a recognised lead or where the team has built expertise on it; AND (2) acknowledges that other providers have comparable (if less mature) offerings, so switching is feasible with effort, retuning or reduced capability. A documented migration path, translation tool or portable abstraction marks this tier (costly but feasible) — it is not evidence that no constraint exists. | many pipelines, definitions or tuned configurations must be rebuilt; multi-year commitments. | a documented migration path or portable abstraction already covers most of it. |
| **Small** | Multiple providers have broadly equivalent expertise in the critical domain — the differentiation is marginal, based on benchmarks, analyst positioning, or minor feature differences rather than fundamental capability gaps. | ALL of: (1) the answer describes a technology domain where all major providers compete at similar maturity, or states that no single provider has a meaningful expertise advantage; AND (2) any differentiation is benchmarks, analyst positioning, pricing or minor features. Running on Kubernetes or a managed open-source service does not on its own establish this tier — provider layers above and below the portable API still diverge. | edge-case certification or feature gaps need checking. | fully standard tooling (OCI images, open weights). |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D005-ORG-L1. Initech Model Training platform: depends on AWS's custom AI accelerator silicon
**Synopsis**: Initech's Model Training platform trains on "AWS"'s proprietary AI accelerator chips and exclusive compiler toolchain, which exist on no other provider.

**Matches when the answer shows**:
- the answer names the Model Training platform (Initech's critical AI/ML training platform).

**What the organisation knows**:
- The critical AI/ML training workload runs on AWS's proprietary custom AI accelerator silicon — not standard GPUs — and the training code is coupled to AWS's provider-exclusive compiler toolchain, hardware-specific tensor layout requirements and custom kernel interfaces that access the chip's instruction set directly.
- This custom silicon exists on no other provider; a past spike confirmed there is no path to run the compiled artefacts on another provider's hardware or on standard GPUs without rewriting the accelerator-facing code layer and re-optimising the models from scratch.
- The platform's performance and cost targets were set assuming this accelerator.

**Not a match**:
- a training workload the answer does not name as the Model Training platform (e.g. "our model-training workload") — it is not unequivocally this platform.
- other Initech workloads.

**Why this tier**: the workload depends on a provider-exclusive technology with no cross-provider equivalent (Large row).

**The agent should ask:**
- For the Model Training platform, what does training run on today — a provider's custom AI accelerator and its toolchain, standard GPUs with mainstream frameworks, a managed ML pipeline service, or something else?

## External Knowledge

### Large Constraints
#### DPQ_D005-L1. Custom AI Accelerator Silicon Creates Hard Platform Dependency
**Synopsis**: The workload trains or runs on one provider's custom AI accelerator chips, coupled to its compiler toolchain; that silicon exists nowhere else.

**Matches when the answer shows**:
- the workload trains or serves models on the provider's proprietary AI accelerator silicon (not standard GPUs), AND
- its code depends on the chip's toolchain: a proprietary compiler from framework code, hardware-specific tensor layouts, custom kernel interfaces, or an execution model the code is structured around.

**Not a match**:
- standard GPUs with mainstream frameworks — portable code; GPU capacity terms are DPQ_D005-M5.
- "GPUs are the same everywhere" offered against custom silicon — custom silicon is not portable at all.

**Why this tier**: custom silicon cannot be accessed on another provider; the accelerator layer is rewritten and models re-optimised (Large row).

**The agent should ask:**
- Does your AI/ML workload use any cloud provider's custom AI accelerator chips (as opposed to standard NVIDIA GPUs)?
- Has your training code been compiled through a provider-specific compiler toolchain?
- Do you use custom kernel interfaces that access the chip's instruction set directly?
- What percentage of your total training compute runs on custom silicon vs standard GPUs?
- Could your models be retrained on standard GPU hardware within acceptable time and cost bounds?

### Medium Constraints
#### DPQ_D005-M1. Managed ML Pipeline Orchestration Uses Provider-Specific SDKs
**Synopsis**: ML pipelines are defined with a provider's pipeline SDK and step model; open pipeline SDKs and experiment tracking give partial portability.

**Matches when the answer shows**:
- ML pipelines are authored with a provider's managed pipeline SDK, step definitions and execution model.

**Not a match**:
- experiment tracking and model packaging in an open cross-provider tool, with no provider pipeline definitions — DPQ_D005-S3.

**Why this tier**: alternatives exist; pipeline definitions are rewritten and retuned; pipelines in an open pipeline SDK on the managed service are the weaker case — partial portability that still needs adaptation (Medium row).

**The agent should ask:**
- Which ML pipeline service does your workload use?
- Are pipelines authored with the provider's proprietary SDK, or with a portable SDK (Kubeflow Pipelines, Airflow)?
- Do you use MLflow for experiment tracking, and is it hosted on the provider's managed service?
- How many pipeline definitions exist, and how tightly are they coupled to provider-specific step types?

#### DPQ_D005-M2. Managed Open-Source Stream Processing Retains Operational Coupling
**Synopsis**: Stream processing runs an open framework (Flink, Beam, Spark) on a provider-managed runner, with provider connectors, autoscaling or engine features.

**Matches when the answer shows**:
- stream processing uses an open-source framework on a provider-managed service, AND
- it relies on provider I/O connectors, runner-specific features (e.g. streaming-engine offload, vertical autoscaling), monitoring or autoscaling configuration.

**Not a match**:
- a proprietary stream processing language — DPQ_D005-M24.
- "open source means portable" — the processing logic ports; managed configuration and connectors do not.

**Why this tier**: logic is portable; operational configuration and connectors are reworked (Medium row).

**The agent should ask:**
- Is your stream processing logic written using Apache Flink, Apache Beam, or Spark APIs?
- Does your processing logic use provider-specific I/O connectors or general-purpose connectors (Kafka, JDBC)?
- Have you tested your processing pipeline on a different runner/provider?
- Do you rely on provider-specific managed service features (autoscaling modes, state backend optimisations)?

#### DPQ_D005-M3. Provider-Exclusive Model API Access Creates Integration Dependency
**Synopsis**: The workload is built against one provider's endpoint for a model family (rate limits, content filters, enterprise features); integration is rebuilt elsewhere.

**Matches when the answer shows**:
- the workload calls a model family through a provider-specific API endpoint, AND
- it depends on that endpoint's rate limits, content filtering, regional availability or enterprise features.

**Not a match**:
- a model family offered on several providers' marketplaces — treat exclusivity as narrow; ask where else the model is available.
- open model weights deployed by the team — DPQ_D005-S2.

**Why this tier**: the model may exist elsewhere; the integration layer is rebuilt (Medium row).

**The agent should ask:**
- Does your workload consume AI models through a provider-exclusive API (not available from other providers)?
- Is the model also available directly from the model vendor, or is the provider the sole access point?
- What provider-specific features do you depend on (content safety filtering, regional data residency, enterprise authentication)?
- How much integration code (authentication, error handling, rate limiting, content filtering) wraps the model API?

#### DPQ_D005-M4. Pre-Built AI Service APIs Use Incompatible Response Schemas
**Synopsis**: The workload calls a provider's pre-built vision, speech or language API whose response schema, confidence scores and entity types differ elsewhere.

**Matches when the answer shows**:
- the workload uses a provider's pre-built AI service (vision, speech, natural language), AND
- it depends on that API's response schema, confidence scoring, entity types or feature granularity.

**Not a match**:
- industry-trained AI services (clinical NLP, AML scoring) — DPQ_D003-M1.

**Why this tier**: the capability category exists everywhere, but no standard API means re-integration (Medium row).

**The agent should ask:**
- Does your workload use provider-specific pre-built AI services (vision, speech, NLP)?
- How deeply is the AI service response format embedded in your application logic?
- Could you use an abstraction layer or adapter pattern to decouple from the specific provider's API?

#### DPQ_D005-M5. GPU Capacity Commitments Create Contractual Lock-In
**Synopsis**: Multi-year GPU capacity commitments and price spreads for identical GPUs tie the workload to the provider economically.

**Matches when the answer shows**:
- the workload holds GPU capacity pre-commitments with the provider for guaranteed access.

**Not a match**:
- on-demand GPUs with standard code and no commitment — DPQ_D005 Small row.
- custom accelerator silicon — DPQ_D005-L1.

**Why this tier**: code is portable; breaking commitments costs non-cancellable spend or lost discounts (Medium row).

**The agent should ask:**
- Do you have multi-year GPU capacity commitments with your current provider?
- What are the financial penalties for early termination of these commitments?
- Is your GPU demand consistent enough to justify reserved capacity, or is it burst/episodic?
- Have you compared GPU pricing across providers for your specific hardware requirements?

#### DPQ_D005-M6. Edge Runtime Orchestration Is Provider-Specific Despite Portable Business Logic
**Synopsis**: Edge devices run a provider-managed edge runtime (component recipes, deployment manifests); container business logic ports.

**Matches when the answer shows**:
- edge deployments use a provider-managed edge runtime with its component model, deployment manifests or cloud-to-edge orchestration.

**Not a match**:
- edge orchestration on vendor-neutral Kubernetes at the edge.

**Why this tier**: containers port; the edge orchestration layer is rebuilt (Medium row).

**The agent should ask:**
- Does your edge deployment use a provider's managed edge runtime, or a portable alternative (KubeEdge, K3s)?
- How many edge devices/locations are managed through the provider's orchestration?
- Is your edge business logic containerised and separable from the provider's component model?
- Could you adopt a Kubernetes-based edge runtime?

#### DPQ_D005-M7. Managed Kubernetes Extensions Diverge Above the Portable API Layer
**Synopsis**: Core Kubernetes manifests port, but IAM bindings, node automation modes and add-ons of the managed service are provider-specific.

**Matches when the answer shows**:
- the workload runs on managed Kubernetes AND relies on its provider extensions: IAM bindings, node management or automation modes, provider add-ons or operational automation.

**Not a match**:
- "we use Kubernetes, so we're portable" with no inventory of extensions — ask which IAM, networking, storage and add-ons are used.

**Why this tier**: manifests port; extensions are reworked per provider (Medium row).

**The agent should ask:**
- Does your Kubernetes deployment use provider-specific IAM integration (workload identity, pod identity)?
- Are you using a provider's fully-managed automation mode (autopilot, auto mode) that controls the data plane?
- Which provider-specific add-ons or extensions do you depend on?
- How much of your operational tooling (monitoring, logging, autoscaling) is provider-specific vs open-source?

#### DPQ_D005-M8. Kubernetes CNI and CSI Configurations Are Provider-Specific
**Synopsis**: The cluster relies on the provider's default CNI/CSI plugins; network policy behaviour differs and persistent volumes must be backed up and restored.

**Matches when the answer shows**:
- the cluster uses the provider's default networking (CNI) or storage (CSI) plugin, AND
- the workload depends on its network policy enforcement or on provider persistent volumes.

**Not a match**:
- a self-managed portable CNI and stateless workloads.

**Why this tier**: standard interfaces, but plugins and volumes are provider-integrated (Medium row).

**The agent should ask:**
- Does your deployment use the provider's default CNI plugin, or a portable alternative (Cilium, Calico)?
- Do you rely on NetworkPolicy enforcement, and which CNI provides it?
- How much persistent data is stored in provider-specific volumes?
- Do you use intent-based StorageClass names that could be remapped to a different CSI driver?

#### DPQ_D005-M9. Service Mesh Portability Depends on Self-Management vs Managed Offerings
**Synopsis**: The workload uses a provider-managed mesh (a wrapped mesh or an eBPF model) whose management layer differs; standard mesh CRDs port.

**Matches when the answer shows**:
- the workload uses a provider-managed service mesh offering, AND
- it depends on its management layer or data-plane model (e.g. a provider wrapper over an open mesh, eBPF networking instead of sidecars).

**Not a match**:
- a self-managed open mesh with policies in standard CRDs — portable.

**Why this tier**: data-plane policy ports; the management layer is adapted (Medium row).

**The agent should ask:**
- Does your deployment use a provider-managed service mesh, or a self-managed open-source mesh?
- If self-managed, which mesh (Istio, Linkerd, Cilium Service Mesh)?
- How much configuration is in standard CRDs vs provider-specific management APIs?

#### DPQ_D005-M10. Schema Registry Implementations Are Provider-Specific Despite Portable Schema Definitions
**Synopsis**: Event schemas live in a provider's schema registry with its API and serialiser wire format, though the schema definitions are portable.

**Matches when the answer shows**:
- event schemas (Avro, JSON Schema, Protobuf) are managed in a provider's schema registry, AND
- producers or consumers depend on its API, versioning semantics or serialiser wire format (schema ID encoding).

**Not a match**:
- a cross-provider registry with a standard REST interface.

**Why this tier**: schemas port; registry integration and serialisers are reworked (Medium row).

**The agent should ask:**
- Which schema registry does your workload use — a provider-specific registry or a cross-provider alternative?
- Are your schemas in portable formats (Avro, JSON Schema, Protobuf)?
- Does your serialisation depend on the specific wire format of your current registry?

#### DPQ_D005-M11. Open Table Formats Reduce But Do Not Eliminate Data Lake Lock-In
**Synopsis**: Data sits in open table or file formats (Iceberg, Delta, Parquet), but the catalog and governance layer over it is provider-specific.

**Matches when the answer shows**:
- the data lake uses open table or file formats, AND
- access controls, table discovery or schema-evolution policy run in a provider's catalog and governance layer.

**Not a match**:
- "our data is in Parquet, so it's portable" with no catalog dependency stated — ask where catalog and governance live.

**Why this tier**: data ports; catalog and governance are rebuilt (Medium row).

**The agent should ask:**
- Does your data lake use open table formats (Iceberg, Delta Lake, Hudi), or provider-native tables?
- Which catalog/governance layer manages your tables — a provider-specific service or an open catalog?
- How important is real-time cross-provider query federation for your workload?

#### DPQ_D005-M12. Edge ML Inference Pipelines Couple Training Cloud to Inference Edge
**Synopsis**: Models are compiled and deployed to the edge through a provider pipeline tied to its edge runtime; open model formats reduce this.

**Matches when the answer shows**:
- models trained in the cloud are compiled, optimised or deployed to edge devices through a provider-specific pipeline producing artifacts for its edge runtime.

**Not a match**:
- open model formats (e.g. ONNX) run with a portable runtime at the edge.

**Why this tier**: the coupling is in compilation and deployment; open formats are an existing path; the provider service that produced edge-only artifacts has been discontinued, so treat this as a legacy-workload risk (Medium row).

**The agent should ask:**
- Does your edge inference use models compiled through a provider-specific compilation service?
- Have you standardised on ONNX or another open model format for edge deployment?
- How tightly coupled is your edge inference to the training provider's ecosystem?

#### DPQ_D005-M13. HPC Job Schedulers Diverge Between Proprietary Managed Services and Portable Slurm
**Synopsis**: HPC jobs are submitted through a provider's proprietary batch service and job definitions rather than portable Slurm scripts.

**Matches when the answer shows**:
- HPC or batch jobs are defined and submitted through a provider's proprietary managed batch/job service and API.

**Not a match**:
- Slurm job scripts — portable at the job level; the cluster infrastructure is DPQ_D005-M31.

**Why this tier**: job definitions are rewritten for another scheduler (Medium row).

**The agent should ask:**
- Does your HPC workload use a provider's proprietary batch scheduler or Slurm?
- If Slurm, is it self-managed or through a provider's managed Slurm service?
- How many job scripts would need to be adapted for infrastructure differences (instance types, storage paths)?

#### DPQ_D005-M14. Parallel File Systems Are Portable at the Application Layer But Not the Operational Layer
**Synopsis**: The workload uses a managed parallel file system (e.g. Lustre); POSIX I/O ports, but tiers, object-store links and data transfer are the cost.

**Matches when the answer shows**:
- the workload uses a provider-managed parallel file system, AND
- it depends on its performance tiers, object-storage integration or interconnect coupling, or must transfer its data between providers.

**Not a match**:
- ordinary network file shares — WCQ003.

**Why this tier**: application I/O ports; configuration and data transfer are the migration cost (Medium row).

**The agent should ask:**
- Does your HPC workload use a managed parallel file system, and which one?
- Is your application I/O written against POSIX APIs or provider-specific storage APIs?
- What volume of data resides in the parallel file system, and what are the transfer time constraints?

#### DPQ_D005-M15. MPI Code Is Source-Portable But Performance Tuning Is Not
**Synopsis**: MPI code ports, but provider-specific runtime tuning (pinning, collectives, network provider) is lost and must be redone. Same constraint as M29.

**Matches when the answer shows**:
- the workload runs MPI with provider-specific runtime tuning (process pinning, collective algorithm selection, network provider settings) that its performance relies on.

**Not a match**:
- untuned MPI with no performance target.
- the interconnect fabric difference — DPQ_D005-M29 is the same constraint; do not count both.

**Why this tier**: no recompilation, but re-tuning and benchmarking are mandatory (Medium row).

**The agent should ask:**
- Has your MPI application been performance-tuned for a specific provider's interconnect?
- What are your performance requirements (latency, throughput), and what degradation is acceptable during migration?
- Do you use custom collective communication algorithms tuned to specific network characteristics?

#### DPQ_D005-M16. Reference Architectures Create Knowledge Gravity
**Synopsis**: The team designed and operates the workload by one provider's reference architectures, so moving means retraining and redesigning procedures.

**Matches when the answer shows**:
- the workload's design and operations follow a provider's prescriptive reference architectures or framework guidance, AND
- the team's knowledge and operational procedures are built around that provider's service patterns.

**Not a match**:
- a provider's industry advisory engagement — DPQ_D003-M5.

**Why this tier**: technical changes plus retraining and procedure redesign, all feasible (Medium row).

**The agent should ask:**
- Has your team's architecture been designed following a specific provider's Well-Architected guidance or reference architectures?
- How deeply has the team specialised in one provider's technology stack?
- What is the retraining effort to bring the team up to speed on a target provider's equivalent patterns?

#### DPQ_D005-M17. Serverless Cold Start and Performance Tuning Does Not Transfer
**Synopsis**: The workload's serverless performance depends on one platform's memory-CPU coupling, concurrency model and cold-start mitigation.

**Matches when the answer shows**:
- serverless functions are tuned to a platform's memory-CPU coupling, per-instance concurrency, scaling semantics or cold-start mitigation, AND
- performance targets rely on that tuning.

**Not a match**:
- handler signatures and programming model — DPQ_D005-M30.

**Why this tier**: load testing and tuning are repeated on the target (Medium row).

**The agent should ask:**
- Has your serverless workload been performance-tuned for a specific provider (provisioned concurrency, memory/CPU optimisation, concurrency settings)?
- Do you have performance SLAs that depend on specific cold-start characteristics?
- How sensitive is your workload to latency variability during scaling events?

#### DPQ_D005-M18. Kafka-Compatible Services With Non-Kafka Backends Have Hidden Feature Gaps
**Synopsis**: The workload uses a Kafka-protocol service on a non-Kafka backend, where transactions, compression or Streams features may be limited.

**Matches when the answer shows**:
- the workload connects with Kafka clients to a provider's Kafka-compatible service that is not Apache Kafka underneath, AND
- it uses (or plans) features with documented gaps there (transactional APIs, specific compression, Kafka Streams).

**Not a match**:
- a managed service running actual Apache Kafka — DPQ_D005-S4.
- a proprietary streaming API — DPQ_D005-M23.

**Why this tier**: clients connect, but feature gaps must be found and worked around (Medium row).

**The agent should ask:**
- If you use a Kafka-compatible service, is it running actual Apache Kafka or a protocol-compatible alternative?
- Do you use advanced Kafka features (exactly-once transactions, Kafka Streams, specific connector ecosystem)?
- Have you tested your full Kafka feature surface against the service's compatibility documentation?

#### DPQ_D005-M19. Serverless Container Platforms Accept OCI Images But Diverge in Operational Models
**Synopsis**: Containers run on a provider's serverless container platform; images port, but scaling, networking, concurrency and pricing configuration do not.

**Matches when the answer shows**:
- the workload runs OCI images on a provider's serverless container platform, AND
- it depends on that platform's scaling rules, networking, concurrency or pricing model.

**Not a match**:
- the image registry itself — DPQ_D005-S1.

**Why this tier**: images port; operational configuration is rebuilt (Medium row).

**The agent should ask:**
- Does your serverless container deployment target a specific platform's operational model?
- Have you evaluated Knative as a portable abstraction layer?
- Do you depend on scale-to-zero behaviour, and does your target platform support it?

#### DPQ_D005-M20. Serverless Orchestration Workflows Use Incompatible Definition Languages
**Synopsis**: Workflows are written in a provider's orchestration language with steps referencing its services by native identifiers; a documented migration path exists.

**Matches when the answer shows**:
- serverless workflows are defined in a provider's orchestration language (declarative state machine or imperative), AND
- steps reference provider resources (queues, functions, databases, APIs) by provider-native identifiers.

**Not a match**:
- treating a documented migration guide as "no lock-in" — it marks costly but feasible (this tier), not zero.

**Why this tier**: workflows are rewritten and integrations remapped, along known paths (Medium row).

**The agent should ask:**
- Does your workload use a provider's serverless orchestration service?
- How many workflow definitions exist, and how complex are they (number of states/steps, branching logic, error handling)?
- Do your workflows integrate directly with provider-specific services (databases, queues, APIs)?
- Have you evaluated the CNCF Serverless Workflow Specification or other portable orchestration frameworks?

#### DPQ_D005-M21. Serverless Event Trigger Ecosystems Are Deeply Provider-Coupled
**Synopsis**: Functions are triggered by provider services with provider event payloads, source mappings and permissions. Overlaps M22; score once.

**Matches when the answer shows**:
- serverless functions are triggered directly by provider services through event source mappings or trigger configuration, AND
- code depends on provider-specific event payloads, routing filters or permission models.

**Not a match**:
- "we just need to change the API calls" — handlers, payloads, triggers, routing and IAM all change; ask which layers are used.
- adopting a standard event envelope taken as portability — the envelope is standard; triggers and routing are not.
- the event-bus routing topology itself — DPQ_D005-M22; do not count both.

**Why this tier**: equivalent triggers exist on every provider; configuration is rebuilt for the target (Medium row).

**The agent should ask:**
- How many distinct event sources trigger your serverless functions?
- Are your events routed through a provider-specific event bus/grid, or do you use a message broker (e.g., Kafka) as an intermediary?
- Have you adopted CloudEvents format for your event payloads?
- What percentage of your event-driven logic is in the trigger/routing configuration vs the function business logic?
- Do your event routing rules use provider-specific filtering operators (content-based filtering, pattern matching)?

#### DPQ_D005-M22. Provider-Specific Event Bus Routing Topologies Cannot Be Migrated Without Rework
**Synopsis**: Event routing rules, filters, transformations and targets are defined on a provider's event bus and must be redesigned. Overlaps M21; score once.

**Matches when the answer shows**:
- event routing rules, filter expressions, input transformations, targets and dead-letter configuration are defined in a provider's event bus service.

**Not a match**:
- function triggers alone — DPQ_D005-M21; do not count both.

**Why this tier**: the routing capability is substitutable; the topology is redesigned (Medium row).

**The agent should ask:**
- How many event routing rules does your workload define?
- Do you use content-based filtering, input transformation, or archive/replay features in your event bus?
- Is your event routing topology defined as infrastructure-as-code, and in which provider's format?
- What is the blast radius if the event routing layer were rebuilt from scratch?

#### DPQ_D005-M23. Proprietary Streaming APIs Require Producer/Consumer Rework
**Synopsis**: Producers and consumers use a provider's proprietary streaming API and scaling model (shards, subscriptions, throughput units), not the Kafka protocol.

**Matches when the answer shows**:
- producer and consumer code use a provider's proprietary streaming service SDK, data model and partitioning or ordering semantics (e.g. shards, topic/subscription/ack, throughput units).

**Not a match**:
- Kafka-protocol clients — DPQ_D005-S4 or -M18.

**Why this tier**: a substantial but known migration, with Kafka as a portable target (Medium row).

**The agent should ask:**
- Does your workload use a provider's proprietary streaming service, or an open-protocol service (e.g., managed Kafka)?
- How many producers and consumers interact with the streaming service?
- Does your application logic depend on provider-specific features (shard-level ordering, server-side fan-out, exactly-once semantics)?
- Have you evaluated migrating to a Kafka-based service for portability?

#### DPQ_D005-M24. Proprietary Stream Processing Languages Require Pipeline Rework
**Synopsis**: Stream processing logic is written in a provider's proprietary SQL-like streaming language with no drop-in equivalent.

**Matches when the answer shows**:
- stream processing pipelines are authored in a provider-proprietary query language.

**Not a match**:
- pipelines in Flink, Beam or Spark — DPQ_D005-M2.

**Why this tier**: pipelines are rewritten, with open frameworks as a viable target (Medium row).

**The agent should ask:**
- Is your stream processing logic written in a provider-proprietary query language, or does it use an open-source framework (Apache Flink, Apache Beam, Spark Structured Streaming)?
- If proprietary, how many stream processing pipelines exist and how complex are they?
- Could the processing logic be re-expressed in an open-source framework?

#### DPQ_D005-M25. Data Warehouse SQL Dialects Require Query-Level Rewriting and Schema Redesign
**Synopsis**: Analytics depend on a warehouse's SQL dialect and physical design (nested fields, distribution/sort keys); translation tools exist.

**Matches when the answer shows**:
- analytical queries, procedures or views use a warehouse's proprietary SQL dialect, OR the schema depends on its physical design (nested/repeated fields, distribution and sort keys).

**Not a match**:
- warehouse UDFs calling provider compute — WCQ002-M7.

**Why this tier**: every major provider has a warehouse and tooled translation; rewriting and redesign are known work (Medium row).

**The agent should ask:**
- Which cloud data warehouse does your workload use, and how extensively does it use provider-specific SQL extensions?
- Do your queries, views, or stored procedures use provider-specific data types (semi-structured types, nested/repeated fields)?
- Is your schema designed around provider-specific physical tuning mechanisms (distribution keys, sort keys, partitioning)?
- How many SQL objects (queries, views, stored procedures, UDFs) would need translation?

#### DPQ_D005-M26. Provider-Specific Kubernetes Infrastructure Operators Require CRD Rebuilds
**Synopsis**: Cloud resources are provisioned through a provider's Kubernetes infrastructure operator and CRDs, held in GitOps manifests.

**Matches when the answer shows**:
- the workload provisions cloud infrastructure through a provider-specific Kubernetes operator, AND
- application logic or GitOps manifests read or write its custom resources.

**Not a match**:
- application-level operators (databases, queues inside the cluster) — DPQ_D005-S6.
- a cross-provider infrastructure abstraction (e.g. Crossplane) already in use.

**Why this tier**: CRDs and manifests are rewritten, with cross-provider abstractions as a known path (Medium row).

**The agent should ask:**
- Does your Kubernetes deployment use provider-specific infrastructure operators to provision cloud resources (databases, queues, storage)?
- How many Custom Resource Definitions reference provider-specific cloud services?
- Are your GitOps repositories (Flux, ArgoCD) populated with provider-specific CRDs?
- Have you evaluated Crossplane (CNCF incubating) as an abstraction layer over provider-specific infrastructure?

#### DPQ_D005-M27. Managed ETL Pipeline Definitions Are Provider-Specific
**Synopsis**: ETL runs on a provider's managed ETL service (proprietary data frames, visual flows, connectors, scheduling); standard Spark/Beam logic is reusable.

**Matches when the answer shows**:
- data pipelines are defined in a provider's managed ETL service — its data frame extensions, visual transformation flows, connector configuration or scheduling.

**Not a match**:
- standard Spark or Beam code run on generic compute.

**Why this tier**: the orchestration wrapper is rebuilt; transformation logic is partly reusable (Medium row).

**The agent should ask:**
- Does your ETL/ELT use a provider's managed service, or an open-source orchestrator (Airflow, Dagster) with portable transformations (Spark, Beam)?
- Are your transformations written in standard Spark/Beam APIs or in provider-specific abstractions?
- How many pipeline definitions exist, and do they use visual/no-code authoring tools?
- Do your pipelines use provider-specific connectors for data sources and sinks?

#### DPQ_D005-M28. IoT Device SDKs Embed Provider-Specific Patterns Into Firmware
**Synopsis**: Device firmware embeds a provider's IoT SDK (identity, provisioning, shadows/twins, OTA); hardest for fleets without remote updates.

**Matches when the answer shows**:
- device firmware uses a provider's IoT SDK for authentication, provisioning, device-state synchronisation (shadows or twins), OTA updates or fleet management.

**Not a match**:
- devices using only standard MQTT with no provider SDK — DPQ_D005-S5.
- "MQTT is a standard, so devices are portable" — the device-management layer on top is provider-specific; ask what the firmware embeds.

**Why this tier**: switching cost is high for constrained fleets (no OTA, certification, physical access) and lower for updatable ones (Medium row).

**The agent should ask:**
- Does your workload include IoT devices with firmware that uses a cloud provider's device SDK?
- How many devices are deployed, and can they receive over-the-air firmware updates?
- Do your devices use provider-specific features (device shadows/twins, fleet provisioning)?
- Are your devices resource-constrained (MCU-class) or can they run general-purpose Linux with standard MQTT clients?
- Are your deployed devices subject to certification or physical-access constraints that would block a remote migration?

#### DPQ_D005-M29. HPC Interconnect Fabrics Differ Across Providers With Performance, Not Functional, Impact
**Synopsis**: Tightly coupled HPC is tuned to one provider's interconnect fabric; it still runs elsewhere but slower. Same constraint as M15.

**Matches when the answer shows**:
- tightly coupled HPC communication is tuned to the provider's high-speed interconnect fabric (e.g. OS-bypass datagram fabric, InfiniBand RDMA, custom fabric).

**Not a match**:
- MPI runtime tuning — DPQ_D005-M15 is the same constraint; do not count both.

**Why this tier**: the workload runs on any fabric; migration costs performance, not function (Medium row).

**The agent should ask:**
- Does your HPC workload use tightly-coupled inter-node communication (MPI, NCCL)?
- Has your application been tuned for a specific provider's interconnect fabric?
- What are your latency and bandwidth requirements for inter-node communication?
- Could your workload tolerate the performance variability of running on a different interconnect?

#### DPQ_D005-M30. Serverless Function Runtimes Use Incompatible Programming Models
**Synopsis**: Function code uses one platform's handler signature, binding model and execution environment; a portable OSS serverless layer exists.

**Matches when the answer shows**:
- serverless function code is written to a provider's handler signature, binding/trigger configuration model or execution environment.

**Not a match**:
- functions on a portable serverless layer on Kubernetes (e.g. Knative).

**Why this tier**: code changes are needed, but FaaS exists everywhere with an OSS path (Medium row).

**The agent should ask:**
- How many serverless functions does your workload include?
- Is the business logic cleanly separated from provider-specific handler/trigger code, or are they intertwined?
- Have you evaluated Knative or other portable serverless frameworks?
- What percentage of function code is business logic vs provider-specific glue (event parsing, SDK calls, trigger configuration)?

#### DPQ_D005-M31. HPC Cluster Orchestration Infrastructure Is Provider-Specific; Job Scripts Are Portable
**Synopsis**: The HPC cluster is defined in a provider's cluster tool (instance types, placement, interconnect, mounts) while Slurm job scripts port.

**Matches when the answer shows**:
- the HPC cluster is defined with a provider's cluster orchestration tool and provider-native infrastructure, networking and storage settings.

**Not a match**:
- a proprietary batch service for job submission — DPQ_D005-M13 (same constraint, scheduler dimension).

**Why this tier**: the infrastructure layer is rebuilt; job scripts transfer (Medium row).

**The agent should ask:**
- How are your HPC clusters provisioned — through a provider's orchestration tool or through portable infrastructure-as-code?
- Are your job scripts written for Slurm (portable) or a provider-specific managed batch service?
- How are clusters rebuilt or scaled, and how much operational automation surrounds the cluster lifecycle?

### Small Constraints
#### DPQ_D005-S1. Container Image Registry Migration Is Mechanical and Well-Tooled
**Synopsis**: OCI images move between registries with standard tools; only lifecycle, scanning, webhooks and CI endpoints change.

**Matches when the answer shows**:
- the workload stores OCI container images in a provider registry, with provider lifecycle policies, scanning or webhooks.

**Not a match**:
- the platform that runs the containers — DPQ_D005-M19 or WCQ001.

**Why this tier**: images are fully portable; reconfiguration is documented (Small row).

**The agent should ask:**
- Do you use provider-specific registry features (lifecycle policies, automated scanning, registry-triggered builds)?
- How many images need to be migrated, and is your CI/CD pipeline configured to push to a specific registry?
- Does your migration need to preserve image signing or multi-architecture manifest lists?

#### DPQ_D005-S2. Open Model Weights Are Portable; Deployment Wrappers Are Not
**Synopsis**: Open model weights port by standard formats; only the provider's serving wrapper is rebuilt, subject to licence and fine-tuning caveats.

**Matches when the answer shows**:
- the workload serves open-weight models deployed through a provider's model hub or serving infrastructure.

**Not a match**:
- fine-tuning adapters, tokenizer configuration or model licence terms that restrict movement — ask about each.
- a provider-specific model endpoint — DPQ_D005-M3.

**Why this tier**: the weights move; the serving wrapper is rebuilt (Small row).

**The agent should ask:**
- Are your deployed models open-weight models available from community hubs, or provider-exclusive models?
- Can you export model weights in a standard format (ONNX, SafeTensors)?
- How much custom deployment infrastructure surrounds the model serving layer?
- Have you applied fine-tuning adapters, and does the model licence permit redeployment on another provider?

#### DPQ_D005-S3. MLflow Provides Cross-Provider Experiment Tracking Portability
**Synopsis**: Experiment tracking and model packaging use an open, cross-provider tracking tool; only deployment is rebuilt.

**Matches when the answer shows**:
- the workload tracks experiments and packages models with an open cross-provider tracking tool (e.g. MLflow, managed or self-hosted).

**Not a match**:
- pipelines defined in a provider pipeline SDK — DPQ_D005-M1.

**Why this tier**: metadata ports with documented migration (Small row).

**The agent should ask:**
- Do you use MLflow for experiment tracking and model registry?
- Is your MLflow deployment self-managed or on a provider's managed service?

#### DPQ_D005-S4. True Managed Kafka Services Provide Wire-Protocol Portability
**Synopsis**: The workload uses a managed service running real Apache Kafka with standard clients; only IAM, networking and monitoring change.

**Matches when the answer shows**:
- the workload produces and consumes with standard Kafka APIs against a managed service running actual Apache Kafka.

**Not a match**:
- a Kafka-compatible layer on a non-Kafka backend — DPQ_D005-M18.

**Why this tier**: wire-protocol portability; effort is operational integration (Small row).

**The agent should ask:**
- Does your managed Kafka service run actual Apache Kafka, or a protocol-compatible alternative?
- How much operational integration (IAM policies, monitoring, encryption) surrounds your Kafka deployment?

#### DPQ_D005-S5. IoT Protocol Portability Is High for Standard MQTT, Low for Provider-Specific Topic Structures
**Synopsis**: Devices speak standard MQTT; any coupling is provider reserved topics for device state, needing topic updates.

**Matches when the answer shows**:
- devices connect over standard MQTT (possibly with provider reserved topics for device state).

**Not a match**:
- firmware embedding a provider IoT SDK — DPQ_D005-M28.

**Why this tier**: the protocol ports; topic conventions are updated (Small row).

**The agent should ask:**
- Does your device firmware use standard MQTT topic patterns, or provider-specific reserved topics (for shadows/twins)?
- Which MQTT QoS levels does your application require?
- Are there devices that depend on provider-specific protocol extensions?

#### DPQ_D005-S6. Application-Level Kubernetes Operators Are Portable Across Conformant Clusters
**Synopsis**: Operators run software inside the cluster (databases, queues, caches) and port across conformant clusters, subject to image, storage, ingress and IAM checks.

**Matches when the answer shows**:
- the workload uses Kubernetes operators that manage software running inside the cluster.

**Not a match**:
- operators that provision cloud resources — DPQ_D005-M26.

**Why this tier**: the operator pattern is standard; remaining dependencies are checked individually (Small row).

**The agent should ask:**
- Which Kubernetes operators does your deployment use — application-level or infrastructure-provisioning?
- Do any of your operators have dependencies on provider-specific APIs or services?
- Do your operators reference provider-specific container images, storage classes, ingress controllers, or IAM identities?

#### DPQ_D005-S7. Analyst Positioning and Benchmarks Inform Selection But Do Not Create Lock-In
**Synopsis**: The provider's claimed lead rests on analyst positioning or published benchmarks, which inform selection but create no migration constraint.

**Matches when the answer shows**:
- the provider's advantage is evidenced only by analyst evaluations or benchmarks (e.g. TPC-H, TPC-DS).

**Not a match**:
- benchmarks offered as proof one provider is best — they favour each architecture and create no constraint; ask what the workload depends on.

**Why this tier**: no technical constraint (Small row).

**The agent should ask:**
- Has analyst positioning or benchmark performance influenced your current provider selection?
- Are there domain-specific capability requirements (e.g., AI/ML, analytics, HPC) where analyst differentiation is relevant to your placement decision?

#### DPQ_D005-S8. Compliance Certification Coverage Is Broadly Equivalent But Diverges at the Edges
**Synopsis**: Core certifications (HIPAA, PCI DSS, SOC 2, ISO 27001, FedRAMP) cover analytics and AI services on all major providers; edge cases need checking.

**Matches when the answer shows**:
- the workload needs core compliance certifications for its analytics or AI/ML services, held by all major providers.

**Not a match**:
- a required certification missing for a critical service or a sovereign environment — can be a hard blocker; assess under DPQ_D001.
- industry-specific regulatory fit — DPQ_D003.

**Why this tier**: coverage is broadly equivalent (Small row).

**The agent should ask:**
- Does your workload operate under specific compliance requirements (FedRAMP High, HIPAA, PCI DSS)?
- Are all the specific services you use certified for your required compliance programs on your current provider?
- Would a target provider's equivalent services also be certified for the same programs?
- Is any required certification unavailable for a critical service or a sovereign/regulated deployment target?
