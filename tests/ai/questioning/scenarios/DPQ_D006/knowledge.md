# DPQ_D006: Unique Proven Solutions

## Question
Does a provider have unique, proven solutions in a technology domain that is critical to the workload requirements?

## Question Goal
Identifies unique capabilities that are difficult to replicate on other platforms. Determines whether one provider offers a specific managed service, product, or capability with no functional equivalent on other providers, and that capability is critical to the workload.

## Scope
**Covers**: Provider-exclusive managed services with no cross-provider equivalent, proprietary technologies only available on one platform, unique integration capabilities between provider services, services with differentiated feature sets (not just branding differences), proven production track record for the unique solution, cost and feasibility of building equivalent capability elsewhere.
**Does not cover**: Technology domain expertise breadth (DPQ_D005 — that covers domain depth, this covers specific unique offerings), industry expertise (DPQ_D003), solution accelerators and frameworks (DPQ_D004), marketplace third-party solutions (DPQ_D007), innovation velocity (DPQ_D008), general workload architecture lock-in (WCQ001-WCQ010), service limits (DPQ_D012).

## Severity Test

**This question measures**: How exclusive and irreplaceable a provider's unique capability is — whether the workload depends on something only one provider can deliver, or on a capability available (in equivalent form) elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload depends on a provider capability with no functional equivalent on any other platform — proprietary hardware (custom AI accelerators, hardware clock infrastructure), non-exportable fine-tuned models on an exclusive base model, or a database engine whose consistency/data model cannot be replicated elsewhere. Leaving this provider means re-architecting around the absence of a capability, not re-implementing it. | ALL of: (1) the answer names a specific service or capability; AND (2) explains why no equivalent exists elsewhere (e.g. code compiled for a proprietary accelerator with custom kernels; hardware-clock external consistency relied on for cross-region transactions; a fine-tuned closed model whose weights cannot be exported). A managed service running a portable open-source engine is not exclusive — the underlying engine decides, not the brand. | correctness (not only performance) relies on it; custom kernels or long fine-tuning investment. | only one component uses it, with a degraded fallback acceptable. |
| **Medium** | The workload uses a provider-specific managed service or platform feature that has functional equivalents on other providers or in open-source, but migration requires rebuilding integrations, converting data formats, adapting pipeline definitions, or switching to a different but comparable model. The capability is replaceable; the migration work is substantial but bounded. | ALL of: (1) the answer names the specific service; AND (2) the nature of the dependency is one where alternatives exist — e.g. a managed ML pipeline service, a provider event bus for routing, a provider-exclusive model where similar models exist elsewhere, a workflow service orchestrating dozens of platform API calls. | dozens of integrations or API calls; extensive prompt engineering and evaluation on one model. | a few integrations; portable formats already in use. |
| **Small** | The workload uses a provider service where the underlying technology is standard or portable — the lock-in is limited to SDK calls, API wrappers, authentication configuration, or governance policy formats. The core logic, data model, or capability is not provider-specific. | ALL of: (1) the answer describes a dependency clearly at the API/SDK integration layer — e.g. calling a provider inference API for a model available on several platforms, a provider-specific IAM or governance policy format, standard SQL with minor proprietary extensions; AND (2) the core logic, data model or capability is not provider-specific. | many call sites or policies to translate. | one SDK wrapper. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D006-ORG-L1. Umbrella Logistics Global Ledger platform: relies on hardware-clock external consistency on AWS
**Synopsis**: Umbrella Logistics' Global Ledger platform relies on an "AWS" database's external consistency from proprietary hardware clocks no other provider has.

**Matches when the answer shows**:
- the answer names the Global Ledger platform (Umbrella Logistics' cross-region ledger).

**What the organisation knows**:
- The platform depends on AWS's globally distributed relational database, which provides external consistency for cross-region transactions through AWS's proprietary hardware clock infrastructure (GPS receivers and atomic clocks in every data centre) — stronger than both linearizability and serializability.
- No other provider has replicated this hardware clock infrastructure; alternatives offer only software clocks with serializable isolation, so the ledger's transaction-ordering guarantee cannot be reproduced elsewhere.
- A past evaluation concluded that leaving AWS would mean re-architecting the ledger around weaker consistency — changing transaction logic, conflict resolution and data-ordering assumptions.

**Not a match**:
- a ledger or database the answer does not name as the Global Ledger platform (e.g. "our ledger") — it is not unequivocally this platform.
- other Umbrella Logistics workloads.

**Why this tier**: the workload depends on a database capability with no functional equivalent on any other provider (Large row).

**The agent should ask:**
- For the Global Ledger platform, which consistency guarantee do its cross-region transactions rely on — globally ordered external consistency, serializable isolation, strong or eventual consistency per request, or are you not sure?

## External Knowledge
### Large Constraints
#### DPQ_D006-L1. Dependency on proprietary accelerator hardware and its compiler toolchain for AI/ML workloads
**Synopsis**: AI/ML code is compiled for a provider's proprietary accelerator silicon, producing artifacts and custom kernels that run nowhere else.

**Matches when the answer shows**:
- the workload trains or serves on a provider's proprietary AI accelerator, AND
- the execution pipeline depends on its toolchain: compiled artifacts that run only on that hardware, custom kernels written to its instruction set, or provider-specific distributed training, serving or profiling libraries — standard framework code (e.g. PyTorch, JAX) carrying the accelerator's device references, sharding annotations or compilation directives counts.

**Not a match**:
- standard GPU code with portable weights (e.g. safetensors, ONNX) and no accelerator-specific compilation.

**Why this tier**: compilation, kernels, orchestration and serving are rebuilt and the model revalidated (Large row).

**The agent should ask:**
- Has the workload been compiled for or optimised to run on a provider-specific AI accelerator (not a standard GPU)?
- Does the workload use custom kernels written in a provider-specific bare-metal programming language?
- Does the training or inference pipeline depend on a provider-specific compiler toolchain, distributed runtime, or serving framework?
- Are model artifacts stored in standard formats (ONNX, safetensors) or in provider-specific compiled formats?
- What proportion of the ML engineering effort is in framework-level code (more portable) vs hardware-optimised kernel code (not portable)?

#### DPQ_D006-L2. Dependency on a globally distributed database engine whose consistency guarantees rely on proprietary hardware infrastructure
**Synopsis**: The workload relies on a global database's external consistency, achieved with proprietary hardware clocks no other provider has.

**Matches when the answer shows**:
- the workload uses a globally distributed relational database that provides external consistency through proprietary hardware clock infrastructure (e.g. GPS and atomic clocks in every data centre), AND
- cross-region transaction correctness or ordering relies on those globally ordered timestamps.

**Not a match**:
- a distributed database with software clocks (serializable isolation) — equivalents exist.
- single-region use of the same database with no reliance on global ordering — ask whether cross-region ordering is relied on.

**Why this tier**: there is no equivalent to migrate to; the workload is re-architected under weaker consistency (Large row).

**The agent should ask:**
- Does the workload rely on globally distributed transactions with strong consistency guarantees across regions?
- Would the workload tolerate serializable isolation (software clocks) instead of external consistency (hardware clocks)?
- Are there transaction ordering assumptions in the application logic that depend on globally meaningful timestamps?
- Could the workload be re-scoped to single-region strong consistency, accepting latency for cross-region reads?
- What domains does the workload serve — financial transactions, inventory management, distributed ticketing — where ordering guarantees directly affect correctness?

#### DPQ_D006-L3. Fine-tuned foundation models that cannot be exported from the provider's platform
**Synopsis**: The workload uses a closed model fine-tuned on the provider's managed service; the weights cannot be exported, and the base model may be exclusive.

**Matches when the answer shows**:
- the workload serves a closed, proprietary foundation model fine-tuned through the provider's managed fine-tuning (supervised, reinforcement or distillation), AND
- the fine-tuned weights can only be served through that provider's inference API.

**Not a match**:
- fine-tuning of open-weight models — the weights are exportable.
- a base model used without fine-tuning — DPQ_D006-M6 if exclusive, DPQ_D006-S1 if multi-platform.

**Why this tier**: the fine-tuning investment is rebuilt from scratch, and is impossible elsewhere if the base model is exclusive (Large row).

**The agent should ask:**
- Has the workload fine-tuned a foundation model through a provider's managed fine-tuning service?
- Is the fine-tuning based on a closed, provider-exclusive model, or an open-weight model whose fine-tuned weights can be exported?
- Is the fine-tuned model based on a provider-exclusive model family, or on a model available across multiple providers?
- How much investment (data preparation, compute, evaluation cycles) went into the fine-tuning?
- Does the organisation retain the original training data in a portable format that could be used to re-fine-tune on another platform?
- Could the workload achieve equivalent results using prompt engineering or retrieval-augmented generation with a portable base model instead of fine-tuning?

### Medium Constraints
#### DPQ_D006-M7. Dependency on a proprietary database engine with a unique consistency spectrum offering middle-tier semantics unavailable elsewhere
**Synopsis**: The workload uses a database with five per-request consistency levels; it matters only if middle tiers are relied on.

**Matches when the answer shows**:
- the workload uses a globally distributed database offering a spectrum of per-request consistency levels (strong, bounded staleness, session, consistent prefix, eventual), AND selects middle levels per request for latency or cost while its correctness does not depend on them.

**Not a match**:
- application correctness that depends on the middle tiers (bounded staleness, session, consistent prefix) — no other platform offers them, so that meets the Large gate when stated.
- only strong or eventual consistency in use — both have direct equivalents, so this is a standard database switch, not this constraint; ask which levels the code relies on.

**Why this tier**: most workloads use strong or eventual, which are portable (Medium row).

**The agent should ask:**
- Does the workload use per-request consistency level overrides, or does it operate at a single consistency level?
- If operating at strong or eventual only, this constraint is Medium at most — does the workload actually depend on the middle tiers (bounded staleness, session, consistent prefix) for correctness?
- Are there specific operations that depend on bounded staleness with precise lag guarantees?
- Does the workload use the multi-model capability (NoSQL, MongoDB, Cassandra, Gremlin, Table APIs) through a single database instance?
- How would the application behave if limited to strong-or-eventual as the only consistency choices?

#### DPQ_D006-M1. Workload architecture built on a provider-exclusive workflow orchestration engine with deep platform API integration
**Synopsis**: Workflows in the provider's orchestration engine call many platform API actions directly, each an integration point to reimplement.

**Matches when the answer shows**:
- workflows are defined in a provider orchestration engine's proprietary state-machine format, AND
- they invoke platform API actions or connectors directly (each call an integration point) without custom function code.

**Not a match**:
- workflows that only call the team's own functions — fewer integration points; ask what the steps call.

**Why this tier**: target platforms have orchestration engines; each integration is adapted (Medium row).

**The agent should ask:**
- How many distinct platform services does the workflow orchestrate through direct SDK/API integrations?
- Does the workflow use optimised integrations with synchronous completion tracking, or primarily simple request-response calls?
- Could the workflow logic be expressed using a portable orchestration framework (e.g., Temporal, Apache Airflow) without losing critical functionality?
- How many workflows exist, and what is the total complexity (number of states, branching logic, error handling)?
- Does the workflow use callback patterns or wait-for-completion semantics that are specific to the orchestration engine?

#### DPQ_D006-M2. Event-driven architecture built on a provider-exclusive event bus with broad first-party service integration
**Synopsis**: Events flow through a provider event bus fed natively by many first-party sources, with routing, enrichment and transformation in its config.

**Matches when the answer shows**:
- the workload routes events through a provider event bus receiving native events from first-party services or SaaS providers, AND
- routing rules, filtering, enrichment or transformation pipelines are defined in its configuration, or consumers assume its event schemas.

**Not a match**:
- a self-run broker with application-defined schemas.

**Why this tier**: event patterns and envelope standards exist; sources, schemas and pipelines are adapted systematically (Medium row).

**The agent should ask:**
- How many distinct first-party service event sources does the workload consume?
- Does the workload use declarative point-to-point integration primitives (source → filter → enrich → transform → target), or simple event routing?
- Are event schemas provider-specific, or does the workload use the CloudEvents specification?
- How many routing rules and transformation configurations exist?
- Could the event-driven architecture be rebuilt on a portable message broker (e.g., Apache Kafka, NATS) with custom integration code?

#### DPQ_D006-M3. Workload depends on a provider-exclusive managed service for a specialised domain with no cross-provider equivalent
**Synopsis**: The workload uses a provider's specialised managed service (medical data lake with NLP, broadcast transport, ground station, game servers) with few equivalents.

**Matches when the answer shows**:
- the workload depends on a provider's managed service for a specialised domain, e.g. a healthcare data lake with integrated medical NLP, broadcast-grade live video transport, satellite ground station access, industrial IoT with OPC UA, digital twin compositing, or game server hosting with matchmaking, AND a third-party or open-source alternative could be integrated and operated instead.

**Not a match**:
- services backed by physical infrastructure that cannot be replicated in software (ground stations, telco edge) with no third-party alternative — that meets the Large gate when the answer says why no equivalent exists.

**Why this tier**: most have third-party or open-source alternatives to integrate and operate (Medium row).

**The agent should ask:**
- Which specialised managed service does the workload depend on? (Identify the specific service)
- Is the dependency on the managed service's convenience (integrated operations) or on a capability that genuinely cannot be replicated (physical infrastructure, unique AI model)?
- Does a third-party or open-source alternative exist for the core capability?
- What compliance certifications or regulatory requirements does the managed service satisfy that would need to be independently obtained?
- What is the operational burden of self-managing the equivalent capability — is the organisation prepared for that?

#### DPQ_D006-M4. Proprietary database engine with exclusive data model, API, and CDC integration patterns
**Synopsis**: Data access uses a proprietary NoSQL engine's data model, expression API and change-stream triggers, which must be redesigned to move.

**Matches when the answer shows**:
- the workload uses a provider's proprietary NoSQL or document database through its SDK, partition-key schema, expression language or type-annotated format, OR
- it consumes the database's change data capture stream (ordering, old/new images, direct function triggers).

**Not a match**:
- a managed open-source engine (e.g. PostgreSQL) — portable engine.
- a proprietary consistency model relied on for correctness — DPQ_D006-L2 / -M7.

**Why this tier**: target databases and documented paths exist; access patterns, SDK calls and CDC consumers are reworked (Medium row).

**The agent should ask:**
- How deeply does application code depend on the proprietary database SDK and expression language vs using a standard query interface?
- Does the workload use the database's CDC mechanism, and if so, what downstream systems consume the change stream?
- Are data access patterns designed around the proprietary partition model, or are they abstractable behind a repository layer?
- Does the workload use the proprietary data export format, and what transformation would be needed for import elsewhere?
- How much data is stored, and what is the estimated migration window and downtime tolerance?

#### DPQ_D006-M5. AI/ML platform pipeline definitions, model registries, and feature stores that are provider-specific
**Synopsis**: ML operations run on a provider's ML platform (pipelines, model registry, feature store, experiment tracking); training code ports.

**Matches when the answer shows**:
- the workload's ML operations use a provider ML platform's pipeline definitions, model registry, feature store or experiment tracking.

**Not a match**:
- portable ML ops tools already in use (e.g. Kubeflow, MLflow, Feast).

**Why this tier**: portable alternatives exist; pipelines, features and deployments are recreated (Medium row).

**The agent should ask:**
- Does the workload use a provider's managed ML pipeline service, or a portable framework (Kubeflow, Airflow, MLflow)?
- How many pipeline definitions, registered models, and feature store configurations exist?
- Is the training code framework-agnostic (standard PyTorch/TF in containers), or does it use provider-specific training libraries?
- Does the model registry integrate with deployment automation that would need recreation?
- Could the ML operations layer be migrated to a portable framework (MLflow, Feast, Kubeflow) as an intermediary step?

#### DPQ_D006-M6. Workload depends on a provider-exclusive foundation model family not available on other platforms
**Synopsis**: The workload is built on a first-party model family available only on this provider; moving means switching models and re-evaluating.

**Matches when the answer shows**:
- the workload uses a foundation model family exclusive to the provider, with prompts, integration and evaluation built around it.

**Not a match**:
- a model family available on several providers — DPQ_D006-S1.
- a fine-tuned closed model with non-exportable weights — DPQ_D006-L3.

**Why this tier**: alternative models exist; prompts, evaluation and integration are adapted (Medium row).

**The agent should ask:**
- Which specific foundation model does the workload depend on?
- Is that model available on multiple providers, or is it exclusive to one platform?
- How much investment exists in prompt engineering, evaluation datasets, and application integration specific to this model?
- Has the organisation evaluated alternative models that are available cross-platform?
- Does the workload use provider-specific API features (content filtering, grounding, model routing) beyond the base model inference?

#### DPQ_D006-M8. Workload integration with a provider's identity platform that can be preserved via standards-based federation
**Synopsis**: The workload authenticates through the provider's enterprise identity platform; standards federation (SAML, OIDC, SCIM) can keep it.

**Matches when the answer shows**:
- the workload depends on the provider's identity platform (enterprise directory bridging, SaaS integrations, conditional access), AND
- moving can federate to it through standards rather than replace it.

**Not a match**:
- proprietary identity behaviour with no federation equivalent (e.g. conditional access, privileged identity workflows), where wholesale identity replacement is mandated — that meets the Large gate when stated; ask whether federation is acceptable.

**Why this tier**: trust, claim mapping and policy adaptation are bounded work (Medium row).

**The agent should ask:**
- Does the workload authenticate users through a provider identity platform that also serves the organisation's productivity suite and business applications?
- Can the target workload authenticate through standards-based federation (SAML/OIDC/SCIM) while retaining the existing enterprise IdP?
- Does the workload depend on proprietary identity behaviour (conditional access logic, privileged identity management, governance controls) that has no federation-based equivalent?
- Is the organisation requiring wholesale replacement of the identity platform, or would federation satisfy the migration?
- Is the identity dependency a workload-level concern (federatable) or an organisation-level concern (all authentication flows through this platform)?

### Small Constraints
#### DPQ_D006-S1. Provider-specific API and SDK integration for foundation model inference
**Synopsis**: The workload calls a model available on several platforms through one provider's inference API and SDK.

**Matches when the answer shows**:
- the workload calls a foundation model available on multiple providers through one provider's inference API, AND
- the coupling is the SDK, request format, authentication and endpoint configuration.

**Not a match**:
- a provider-exclusive model family — DPQ_D006-M6.
- model access taken as the lock-in — evaluate exclusive families, fine-tuned weights and API features separately.

**Why this tier**: the model ports; SDK and endpoint changes are mechanical (Small row).

**The agent should ask:**
- Does the application call the inference API directly, or through an abstraction layer that could be retargeted?
- How many distinct integration points call the inference API?
- Does the workload use provider-specific features beyond basic inference (content filtering, deployment types, cross-region routing) that would need additional adaptation?

#### DPQ_D006-S2. Multi-account or multi-project governance structures with provider-specific policy semantics
**Synopsis**: Governance across accounts or projects uses one provider's policy semantics (permission boundaries vs resource constraints).

**Matches when the answer shows**:
- the workload sits in a provider's account, project or subscription hierarchy with governance policies (permission boundaries, configuration constraints) in its format.

**Not a match**:
- application-level authorisation — WCQ006.

**Why this tier**: policy intent is mapped to the target's mechanism, a documented exercise (Small row).

**The agent should ask:**
- How many organisational units, accounts, or projects exist in the governance hierarchy?
- Are governance policies primarily permission boundaries, resource configuration constraints, or both?
- How many custom governance policies exist vs provider-recommended defaults?
- Is governance managed through infrastructure-as-code that could be systematically translated?

#### DPQ_D006-S3. Proprietary query language extensions embedded in application code
**Synopsis**: Application queries use a provider service's SQL extensions (functions, special types, layout directives) beyond ANSI SQL.

**Matches when the answer shows**:
- application code uses a provider analytics or database service's proprietary query extensions — functions, ML-in-SQL, special data types, physical layout directives or procedural extensions.

**Not a match**:
- heavy ML-in-SQL, procedural code or layout directives that affect correctness — moves toward the Medium row; ask how much depends on them.

**Why this tier**: mostly standard SQL with minor extensions is a translation exercise (Small row).

**The agent should ask:**
- What proportion of the workload's queries use standard SQL vs proprietary extensions?
- Does the workload use ML-in-SQL capabilities, procedural language extensions, or proprietary data types?
- Are there physical layout directives (interleaved tables, partitioning schemes) that affect query performance assumptions?
- Could proprietary query extensions be isolated behind a data access layer?
