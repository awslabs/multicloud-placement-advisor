# DPQ_D008: Innovation Velocity

## Question
Does a provider demonstrate superior innovation or release velocity in capabilities critical to the workload?

## Question Goal
Identifies provider investment and innovation velocity indicating long-term capability advantages. Determines whether one provider is shipping features, improvements, and new capabilities in domains critical to the workload at a pace that creates meaningful forward-looking differentiation.

## Scope
**Covers**: Feature release frequency in technology domains critical to the workload, R&D investment and capability roadmap alignment with workload needs, pace of service maturity and regional expansion, speed of adoption of emerging standards and technologies, ecosystem development velocity (SDKs, integrations, third-party tools), evidence from analyst reports, release notes, and published roadmaps, risk of technology obsolescence if placed on a slower-innovating provider.
**Does not cover**: Current technology specialisation depth (DPQ_D005 — that covers today's capabilities), current unique solutions (DPQ_D006), historical uptime (DPQ_D010), open standards support (DPQ_D011), marketplace breadth (DPQ_D007), solution accelerators (DPQ_D004), service limits (DPQ_D012), asymmetric service deprecation and lifecycle management timelines (see dedicated lifecycle/roadmap-risk question).

## Severity Test

**This question measures**: How exclusively one provider's innovation velocity in workload-critical technology domains creates a capability gap that competitors cannot close, pulling the workload toward that provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload depends on a provider's proprietary innovation trajectory — custom silicon, managed platform features, or model-exclusive access — where the capability gap compounds over time and no portable alternative exists. | ALL of: (1) the answer names a specific provider; AND (2) identifies proprietary capabilities (custom accelerators, exclusive model access, platform-native ML/AI pipelines) that the workload is optimised for; AND (3) indicates they cannot be replicated elsewhere without re-engineering. | several such dependencies; each retraining or release cycle deepens them. | the workload uses standard framework APIs on that silicon or platform. |
| **Medium** | One provider leads in a technology domain the workload needs (e.g., faster Kubernetes adoption, richer regional service availability, earlier standards adoption), but the gap is temporal — competitors are shipping similar capabilities months behind. | ALL of: (1) the answer names a provider; AND (2) identifies a specific domain where that provider ships capabilities faster (e.g. Kubernetes versions, managed runtime or engine versions, regional service availability, standard event formats); AND (3) the capabilities are based on open standards or portable abstractions that competitors also offer or will offer. | the workload has already been blocked by the lag; the region it must run in lags most. | the workload can wait for competitors. |
| **Small** | Analyst assessments or ecosystem breadth (SDK coverage, IaC support, release frequency) favour one provider, but the workload does not depend on bleeding-edge capabilities and can wait for competitors to catch up. | ANY ONE of: (1) the answer references THIS provider's general innovation reputation, analyst positioning, feature-announcement counts or ecosystem breadth rather than specific capabilities the workload actively depends on; (2) states the workload's technology needs are well-served by multiple providers today. | day-one IaC support for new services matters to the team. | the workload's needs are fully met today by every provider. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D008-ORG-L1. Contoso Recommendations BU model-training platform: custom silicon and exclusive model on AWS
**Synopsis**: Contoso's Recommendations BU trains on "AWS" custom accelerators with proprietary libraries and an AWS-native MLOps stack and exclusive model.

**Matches when the answer shows**:
- the answer names the Recommendations BU, or its model-training platform together with that BU.

**What the organisation knows**:
- The ranking models are trained on AWS's custom AI accelerator silicon using AWS's proprietary compiler, precision formats, and distributed-training libraries — not standard framework APIs — so the pipeline is optimised for hardware available only on AWS.
- The entire MLOps lifecycle (pipeline definitions, model registry, feature store, deployment endpoints) is built on AWS's managed ML platform, and the workload depends on a foundation model offered exclusively through AWS.
- A prior internal review concluded the capability gap compounds with each retraining cycle: moving provider would require rewriting the distributed-training code, re-benchmarking on standard GPUs, and rebuilding every pipeline and governance workflow from scratch, with no portable equivalent for the exclusive model.

**Not a match**:
- a training platform the answer does not name as the Recommendations BU's — it is not unequivocally this workload.

**Why this tier**: custom-silicon optimisation layers and a platform-native ML pipeline with exclusive model access are provider-locked (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D008-L1. Proprietary AI Accelerator Dependency
**Synopsis**: The workload's ML training or inference is optimised for a provider's custom AI accelerator through its proprietary compiler, precision formats or libraries.

**Matches when the answer shows**:
- models are trained or served on a provider's custom AI accelerator silicon, AND
- the code uses that provider's optimisation layers (accelerator SDK, compiler extensions, precision formats, distributed-training libraries) rather than standard framework APIs.

**Not a match**:
- running on that accelerator through standard framework APIs only — vendor documentation says such code needs minimal changes (weaker; ask which libraries are used).
- standard GPUs available from several providers.

**Why this tier**: moving means rewriting distributed-training code, revalidating precision and re-benchmarking; the coupling deepens with each optimisation and retraining cycle.

**The agent should ask:**
- Has the workload been optimised for a specific provider's custom AI accelerator (training or inference chips)?
- Are distributed training scripts using provider-specific libraries or compiler extensions rather than portable frameworks?
- What proportion of the ML pipeline relies on proprietary accelerator SDK calls versus standard framework APIs?
- If the workload moved to standard GPUs or a different provider's accelerator, what is the estimated re-engineering effort for the training code?
- How is the model retrained, and would each retraining cycle deepen the coupling?

---

#### DPQ_D008-L2. Provider Innovation Roadmap Coupling for AI/ML Platforms
**Synopsis**: The workload's MLOps lifecycle (pipelines, model registry, feature store, endpoints) runs on a provider's managed ML platform, or it uses a provider-exclusive model.

**Matches when the answer shows**:
- the ML pipeline is built on a provider's managed ML platform — its pipeline definitions, model registry, feature store, experiment tracking or deployment APIs — OR
- the workload depends on a foundation model available only through one provider's platform.

**Not a match**:
- pipelines on portable lifecycle tooling end to end (e.g. MLflow, Kubeflow, KServe, ONNX artefacts) — these cover only parts of the lifecycle, so ask what remains platform-native.
- an AI capability that exists only on one provider today, judged as a current unique solution — DPQ_D006.

**Why this tier**: no complete cross-provider abstraction exists for pipelines, registries and deployments, so moving is a system rebuild, not a configuration change.

**The agent should ask:**
- Is the ML pipeline built using the provider's managed platform services (pipeline definitions, model registry, deployment APIs)?
- Does the workload depend on foundation models that are exclusively available through a single provider's platform?
- How many custom pipeline steps, custom containers, or platform-specific integrations exist in the current MLOps workflow?
- Is there a portable model artefact format (ONNX, SavedModel) or does the model export depend on provider-specific serialisation?
- What would need to be rebuilt to achieve equivalent MLOps capability on a different platform?

---

### Medium Constraints
#### DPQ_D008-M2. Regional Service Availability Lag
**Synopsis**: The workload must run in a region where a capability it needs has not yet launched, though it exists elsewhere.

**Matches when the answer shows**:
- the workload must run in specific regions (residency, latency or sovereignty), AND a service it depends on or wants is available there on one provider but not yet on another.

**Not a match**:
- the residency requirement itself — DPQ_G002.
- global availability compared without a region constraint.

**Why this tier**: the gap is temporal and regional, but the placement cannot be solved by picking another region.

**The agent should ask:**
- In which regions must the workload operate, and are there data residency or sovereignty constraints?
- Are there specific services the workload depends on that are not yet available in the required regions?
- How does the workload adopt newly-launched services, and what is the acceptable lag between global launch and regional availability?
- Has the workload been blocked from adopting a capability because it was unavailable in the required region?
- Would the workload accept running specific components in a different region, or must all services be co-located?

---

#### DPQ_D008-M3. Managed Kubernetes Version Adoption Pace
**Synopsis**: The workload needs recent Kubernetes API features or versions that managed services adopt at different speeds.

**Matches when the answer shows**:
- the workload depends on Kubernetes features or minor versions only in recent upstream releases, OR on a specific release channel or support window, AND managed Kubernetes services differ in how soon they offer them.

**Not a match**:
- Kubernetes used on stable, widely available versions — no lag dependency.

**Why this tier**: the lag is weeks to months, not years; the feature is portable once the provider catches up.

**The agent should ask:**
- Does the workload require specific Kubernetes API features that are only available in recent upstream versions?
- Which release channel is the workload on, and how quickly does it need access to new Kubernetes versions?
- Is the team managing Kubernetes version upgrades proactively or reactively?
- What is the workload's Kubernetes version support window requirement, and does extended support matter?
- Has the workload been blocked from adopting a Kubernetes feature because the managed service lagged upstream?

---

#### DPQ_D008-M4. Event-Driven Architecture Standards Adoption Gap
**Synopsis**: The workload's eventing uses a provider's proprietary event schema where some providers have adopted the standard event format.

**Matches when the answer shows**:
- event routing, filtering or consumers are built around a provider-native event schema rather than the industry-standard event format.

**Not a match**:
- the current state of open-standards support in general — DPQ_D011.
- storage event schemas specifically — WCQ003.

**Why this tier**: transformation layers can be built; routing, filtering and consumer parsing must be adapted.

**The agent should ask:**
- Does the workload's event-driven architecture use provider-native event schemas or an industry-standard event format?
- How much filtering, routing, and transformation logic is built into the event service configuration?
- Would event consumers need to be modified to handle a different event envelope format?
- Is cross-provider or cross-platform event interoperability a requirement now or in the foreseeable future?
- How many distinct event types and routing rules exist in the current architecture?

---

#### DPQ_D008-M5. Managed Runtime and Engine Version Adoption Lag
**Synopsis**: The workload needs a new language runtime, managed database major version or engine version that providers support at different times.

**Matches when the answer shows**:
- the workload depends on a serverless runtime version, managed database major version or extension, or stream/compute engine version that one provider's managed service supports and another does not yet.

**Not a match**:
- Kubernetes versions — DPQ_D008-M3.

**Why this tier**: the runtime or engine is open and portable; the gap is timing.

**The agent should ask:**
- Does the workload depend on a specific serverless/FaaS runtime version, managed database major version, or compute/stream engine version not yet available on the current provider?
- How does the team track upstream runtime and engine releases against the managed service's supported versions?
- Has the workload been blocked from adopting a language, database, or engine feature because the managed service had not yet updated to support it?
- What is the team's tolerance for waiting on a provider to catch up to an upstream runtime or engine release versus migrating early?

---

### Small Constraints
#### DPQ_D008-S1. Analyst-Assessed Innovation Velocity Disparity
**Synopsis**: The answer cites analyst positioning or general innovation reputation, which signals trajectory but creates no technical barrier.

**Matches when the answer shows**:
- analyst quadrant positions, innovation reputation or announcement counts are given as the reason a provider is preferred.

**Not a match**:
- a specific capability the workload depends on — Medium or Large.

**Why this tier**: analyst position is an indirect indicator and may not hold in the workload's domain; assessing it follows established evaluation frameworks.

**The agent should ask:**
- In which technology domains does the workload need the provider to be innovating rapidly (AI, data analytics, security, edge, sustainability)?
- Is the workload's placement horizon short-term (1–2 years) or long-term (5+ years), and does innovation trajectory matter at that horizon?
- Has the organisation reviewed independent analyst assessments for the specific technology domains the workload depends on?
- Has the workload already encountered a situation where a needed capability was available on a competing provider but not on the current one?
- How does the organisation weigh innovation velocity against other placement factors like cost, compliance, or existing skills?

---

#### DPQ_D008-S2. SDK and Infrastructure-as-Code Coverage Gap
**Synopsis**: New services may lack SDK or infrastructure-as-code support on some providers for a while, creating provisioning friction.

**Matches when the answer shows**:
- the team provisions through infrastructure-as-code or SDKs and has met, or depends on, day-one tooling support for new services.

**Not a match**:
- the IaC tool's own portability — WCQ008.

**Why this tier**: friction, not a barrier — native tooling or API calls work until coverage arrives.

**The agent should ask:**
- Does the team provision infrastructure exclusively through IaC tools, and which tools are used?
- Has the team encountered situations where a new service lacked IaC resource support or SDK coverage?
- How important is day-one IaC support for newly-launched services to the team's adoption workflow?
- Does the team rely on third-party IaC (e.g., community-maintained providers) or provider-native IaC tooling?
