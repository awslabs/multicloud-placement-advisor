# WCQ008: Proprietary Deployment

## Question
Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?

## Question Goal
Determines how severely deployment automation constrains placement. Covers provider-specific IaC template languages, CI/CD services, deployment strategies, and container registry CI/CD features. Deployment lock-in directly controls time-to-migrate because it must be rebuilt before anything else moves.

## Scope
**Covers**: Provider-specific IaC template languages vs portable alternatives (Terraform, Pulumi, Crossplane), provider-specific CI/CD services vs portable alternatives (GitHub Actions, GitLab CI, Jenkins), provider-specific deployment strategies, provider-specific container registry features that affect CI/CD pipelines, IaC modules with heavy provider-specific resource usage.
**Does not cover**: Container orchestration RUNTIME platforms (WCQ001 — compute platform choice), service mesh NETWORKING (WCQ005), auto-scaling RUNTIME policies (WCQ001), container runtime configuration/node OS images/GPU drivers (WCQ001), secrets management/IAM (WCQ006), security scanning/image signing/admission policies (WCQ006), Kubernetes provider-specific runtime extensions for ingress/CNI/CSI (WCQ005/WCQ003), general portability philosophy.

## Severity Test

**This question measures**: How deeply the workload's deployment and orchestration tooling is coupled to a specific provider, determining how much must be rebuilt to deploy elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Deployment tooling must be rebuilt from scratch — provider-native IaC templates, proprietary CI/CD pipelines, serverless deployment frameworks, or multi-account orchestration that has no portable equivalent and no automated translation path. | The answer names ANY ONE of these as the primary deployment mechanism: (1) a provider-native IaC template language (the provider's own declarative template format); (2) a provider-native CI/CD service; (3) high-level programmatic IaC pattern constructs tied to one provider; (4) serverless deployment extensions to the provider's template format; (5) provider-native multi-account or multi-region deployment orchestration. | custom resources or macros run provider logic during deploys; many pipelines. | only a small part of the estate uses the native mechanism. |
| **Medium** | Deployment uses portable tooling but the IaC resource definitions, module patterns, or deployment strategy logic are provider-specific and must be systematically rewritten for a new target. | The answer names a portable IaC tool (Terraform, Pulumi, Crossplane) or portable GitOps/CI tool AND describes ANY ONE of: provider-specific resource definitions; networking or IAM module patterns; provider-specific deployment strategies for non-Kubernetes targets; provider-specific annotations or CRDs across manifests; provider-specific registry features or state backends. | networking and IAM patterns run through every module; many manifests carry provider content. | modules are separated by lifecycle with clean interfaces. |
| **Small** | Deployment tooling and pipeline definitions are portable; only isolated provider-specific steps (authentication, artefact targets, deployment actions) need replacing using documented procedures. | EITHER (1) the answer names a portable CI/CD platform (GitHub Actions, GitLab CI, Jenkins) with provider-specific logic confined to a small number of authentication and deployment steps; OR (2) a Tekton-based CI/CD service where only task implementations need swapping — provided standard pipeline CRDs are actually used and provider-managed integrations (triggers, webhooks, registries, IAM) are isolated. Using Terraform or GitOps does not on its own establish this tier: resource definitions and manifest content stay provider-specific. | provider steps are interleaved with build logic. | isolated in reusable templates. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ008-ORG-L1. Contoso Platform Delivery pipeline: AWS-native IaC with macros, AWS CI/CD and multi-account orchestration
**Synopsis**: Contoso's Platform Delivery pipeline deploys with "AWS"-native IaC (custom resources, macros), AWS CI/CD and AWS multi-account orchestration.

**Matches when the answer shows**:
- the answer names the Platform Delivery pipeline (Contoso's delivery pipeline).

**What the organisation knows**:
- All infrastructure is defined in AWS's provider-native IaC template language, including custom-resource and macro/transform mechanisms that execute AWS-side logic during deployment — there is no abstraction layer above the native format.
- Builds and releases run entirely on AWS's proprietary CI/CD service, and the estate uses AWS's multi-account deployment orchestration as the primary roll-out mechanism.
- A prior portability assessment flagged that the IaC templates and CI/CD pipelines would need to be rebuilt from scratch for any other provider, because no automated cross-provider translation exists for the native template language or the proprietary pipeline definitions.

**Not a match**:
- a pipeline the answer does not name as the Platform Delivery pipeline — it is not unequivocally this workload.

**Why this tier**: provider-native IaC, proprietary CI/CD and multi-account orchestration rebuilt from scratch to deploy elsewhere (Large row).

## External Knowledge

### Large Constraints
#### WCQ008-L1. Proprietary IaC template languages require complete rewrite for migration
**Synopsis**: The workload's infrastructure is defined in a provider's native IaC template language, possibly with custom resources or macros.

**Matches when the answer shows**:
- infrastructure is defined in the provider's own declarative template language, OR templates use custom resources, macros or transforms that run provider-side logic during deployment.

**Not a match**:
- a portable IaC tool with provider resources — WCQ008-M1.

**Why this tier**: no automated translation between template languages exists; definitions are rebuilt for every resource type.

**The agent should ask:**
- What IaC template language defines your infrastructure today? Is it a provider-native format, or a portable tool?
- How many resource types and individual resources are defined in that language?
- Do your templates use custom resources, macros, or transform mechanisms that execute provider-specific logic during deployment?
- Is there any abstraction layer between your templates and the provider-native format?

#### WCQ008-L2. High-level programmatic IaC constructs encode hidden provider-specific decisions
**Synopsis**: The workload is deployed through high-level programmatic IaC pattern constructs that implicitly create many provider-specific resources.

**Matches when the answer shows**:
- a programmatic IaC framework is used at pattern or composition level (one construct creating many provider resources implicitly).

**Not a match**:
- low-level one-to-one resource mappings in a portable tool — WCQ008-M1.

**Why this tier**: implicit resource trees spread across code must be understood and redesigned for the target — design, not translation.

**The agent should ask:**
- Do you use a programmatic IaC framework (CDK, Pulumi, or similar)?
- If so, at what abstraction level? Do you primarily use low-level one-to-one resource mappings, curated constructs with sensible defaults, or high-level patterns that compose many resources?
- How many high-level pattern constructs are in your codebase, and do you understand the full resource tree each one generates?
- Do you have shared IaC libraries or internal construct packages that other teams consume?

#### WCQ008-L3. Serverless deployment packaging is deeply coupled to provider-specific resource models
**Synopsis**: The workload's serverless functions are packaged and released through the provider's serverless deployment extensions and traffic-shifting.

**Matches when the answer shows**:
- serverless functions are deployed with the provider's serverless template extensions, gradual traffic shifting (canary, linear) via provider deployment services, or pre/post-traffic hooks.

**Not a match**:
- serverless execution limits — WCQ001-M3.
- event trigger bindings — WCQ004.

**Why this tier**: packaging, event mapping and deployment strategy form a coupled unit rebuilt for the target.

**The agent should ask:**
- Does your workload use a serverless deployment framework with provider-specific template extensions?
- Do your serverless deployments use gradual traffic-shifting strategies (canary, linear) that depend on provider-specific deployment services?
- How many serverless functions are deployed this way, and how complex are their event source mappings?
- Are pre-traffic and post-traffic validation hooks wired into the deployment pipeline?

#### WCQ008-L4. Multi-account/multi-region deployment orchestration encodes organisational governance
**Synopsis**: The workload is rolled out across accounts and regions by the provider's multi-account deployment orchestration tied to its hierarchy.

**Matches when the answer shows**:
- deployments use provider-native multi-account or multi-region orchestration (organisational units or management groups, auto-deploy to new units, drift protection, failure-tolerance rollback).

**Not a match**:
- landing-zone governance as an organisational investment — DPQ_O004 / DPQ_D004.

**Why this tier**: hierarchy models do not map, so the governance in the orchestration is redesigned.

**The agent should ask:**
- Do you use provider-native multi-account or multi-region deployment orchestration?
- How many accounts/subscriptions/projects are deployed to, and how are they organised hierarchically?
- Do you use automatic deployment to new organisational units, drift protection, or deny-assignment mechanisms on deployed resources?
- Is the deployment sequencing (which regions/accounts deploy first) coupled to provider-specific failure-tolerance thresholds or rollback mechanisms?

#### WCQ008-L5. Provider-specific CI/CD pipeline definitions with no interchange standard
**Synopsis**: The workload's build and release pipelines are defined in a provider's native CI/CD service.

**Matches when the answer shows**:
- pipelines run on a provider-native CI/CD service, or reference provider-managed build images, task libraries or deployment actions throughout.

**Not a match**:
- a portable CI/CD platform with a few provider steps — WCQ008-S2.

**Why this tier**: no pipeline interchange format exists; pipelines are reverse-engineered and rebuilt.

**The agent should ask:**
- Which CI/CD service defines your build and deployment pipelines? Is it a provider-native service, or a portable tool like GitHub Actions, GitLab CI, or Jenkins?
- How many pipelines exist, and how complex are they (number of stages, conditional logic, parallel branches)?
- Do your pipelines reference provider-managed build images, provider-specific task libraries, or provider-native deployment actions?
- If using a portable CI/CD tool, what percentage of pipeline steps contain provider-specific authentication or deployment logic?

### Medium Constraints
#### WCQ008-M1. Portable IaC tools still contain a large majority of provider-specific resource definitions
**Synopsis**: The workload's IaC uses a portable tool, but nearly all resource definitions are provider-specific.

**Matches when the answer shows**:
- a portable IaC tool (Terraform/OpenTofu, Pulumi, Crossplane) defines infrastructure with provider-specific resources or managed resources.

**Not a match**:
- Crossplane compositions already maintained per provider — weaker.

**Why this tier**: tool, workflow and module structure transfer; resource definitions are rewritten with familiar tooling.

**The agent should ask:**
- Do you use a portable IaC tool? If so, which one?
- Looking at your own codebase, what proportion of your IaC code is provider-specific resource definitions versus reusable tool-level logic?
- If using Crossplane, do you have composite resource definitions with per-provider compositions, or do you use provider-specific managed resources directly?
- How much of your team's IaC expertise is in the tool itself versus the provider-specific resource model?

#### WCQ008-M2. IaC modules encode architecturally incompatible networking and IAM patterns
**Synopsis**: The workload's IaC modules encode one provider's networking topology and IAM model throughout.

**Matches when the answer shows**:
- modules encode networking topology (subnet layout, connectivity, firewall rules) or embed IAM resources, often from a provider's verified module registry.

**Not a match**:
- IAM policy design depth — WCQ006.

**Why this tier**: patterns are known per provider but must be redesigned — a pervasive change.

**The agent should ask:**
- How many IaC modules do you maintain, and do they come from a provider-specific verified module registry?
- Do your modules encode networking topology decisions (subnet layout, connectivity patterns, firewall rules)?
- Do your IaC modules embed identity and access management resources as part of their deployment-role mechanics?
- Have you separated infrastructure modules by lifecycle and change frequency, or are networking/IAM/compute tightly coupled in the same modules?

#### WCQ008-M3. Provider-specific deployment strategy definitions for non-Kubernetes targets
**Synopsis**: The workload's blue/green, canary or rolling releases for VMs, PaaS or serverless rely on the provider's deployment-strategy mechanisms.

**Matches when the answer shows**:
- deployment strategies for non-Kubernetes targets are defined in provider formats or depend on provider multi-service orchestration or rollback behaviour.

**Not a match**:
- Kubernetes-native rollouts — WCQ008-M4 for manifest content.
- serverless gradual traffic shifting through provider deployment services — WCQ008-L3.

**Why this tier**: strategies are re-implemented with different failure semantics.

**The agent should ask:**
- What deployment strategies do you use (blue/green, canary, rolling, all-at-once)?
- For non-Kubernetes workloads, are your deployment strategies defined in provider-specific formats?
- Do your deployment pipelines depend on multi-service orchestration (e.g., a deployment service coordinating with a load balancer and a compute platform)?
- How does your pipeline handle deployment failures — does it depend on specific rollback behaviour from the provider?

#### WCQ008-M4. GitOps repository content couples Kubernetes manifests to provider-specific infrastructure
**Synopsis**: The workload deploys via GitOps, but its manifests carry provider workload-identity annotations or cloud-resource CRDs.

**Matches when the answer shows**:
- a GitOps tool deploys manifests containing provider-specific annotations (e.g. workload identity) or provider CRDs that manage cloud resources.

**Not a match**:
- manifests with no provider-specific content.

**Why this tier**: the content is mechanically identifiable and replaced at scale.

**The agent should ask:**
- Do you use a GitOps tool for deploying Kubernetes workloads?
- Do your Kubernetes manifests contain provider-specific workload identity annotations?
- Does your GitOps repository also contain provider-specific Kubernetes CRDs for cloud resource management?
- How many manifests contain provider-specific content, and is this content generated from templates or manually maintained?

#### WCQ008-M5. Container registry features create CI/CD pipeline dependencies
**Synopsis**: The workload's pipelines depend on provider registry features (lifecycle rules, replication, in-registry builds) and registry URIs.

**Matches when the answer shows**:
- the provider's container registry is used for lifecycle policies, replication or build tasks, or image URIs and registry authentication run through pipelines and manifests.

**Not a match**:
- image signing and scanning — WCQ006.

**Why this tier**: OCI registries are portable; URIs and features are adapted systematically.

**The agent should ask:**
- Which container registry do you use, and do you use provider-specific features beyond basic image storage (lifecycle policies, geo-replication, build tasks)?
- How many distinct image references exist across your pipeline definitions and deployment manifests?
- How is registry authentication configured within your CI/CD pipeline credentials?
- Do you rely on build-within-registry capabilities that blur the line between your CI system and the registry?

#### WCQ008-M6. IaC state backend and locking mechanisms couple deployment tooling to provider-specific storage
**Synopsis**: The workload's IaC state and locking live on provider-specific storage and lock primitives.

**Matches when the answer shows**:
- IaC state is stored in a provider object store with a provider lock construct, or imported-resource ownership ties state to provider identifiers.

**Not a match**:
- a provider-independent state service.

**Why this tier**: swappable with documented procedures, but needs planned state migration.

**The agent should ask:**
- Where is your IaC state stored, and does it depend on a provider-specific object store or locking construct?
- Have you planned for how state ownership and the dependency graph would be migrated during a staged cutover to a different provider?
- Do any of your modules import existing resources in a way that ties their ownership records to provider-specific identifiers?

### Small Constraints
#### WCQ008-S1. Provider-native CI/CD with Tekton-based foundation offers portable pipeline definitions
**Synopsis**: The workload's CI/CD service is built on Tekton, using standard pipeline CRDs with provider integrations isolated.

**Matches when the answer shows**:
- the CI/CD service is Tekton-based AND standard pipeline CRDs are used AND provider-managed integrations are isolated.

**Not a match**:
- provider triggers, webhooks, registries or IAM woven throughout tasks — closer to Medium.

**Why this tier**: pipeline structure transfers; tasks and auth are swapped.

**The agent should ask:**
- If your CI/CD service is built on an open-source pipeline framework, have you verified which layers are standard versus provider-specific?
- Do you use provider-specific pre-built tasks, or have you written your own Tekton tasks that are provider-agnostic?
- Are provider-managed integrations (triggers, webhooks, registry access, IAM/service accounts) isolated to specific points in the pipeline, or are they woven throughout task definitions and workspace configuration?

#### WCQ008-S2. Portable CI/CD platforms still require provider-specific authentication and deployment steps
**Synopsis**: The workload's pipelines run on a portable CI/CD platform with a few isolated provider-specific steps.

**Matches when the answer shows**:
- a portable CI/CD platform is used and provider-specific logic is limited to a few authentication, artefact or deployment steps.

**Not a match**:
- deployment strategies or targets inside the pipeline that are provider-specific — Medium.

**Why this tier**: isolated steps replaced with established patterns.

**The agent should ask:**
- How many of your pipeline steps are provider-specific (authentication, deployment, artefact storage), relative to your total pipeline?
- Are provider-specific steps isolated in dedicated pipeline stages, or interleaved with build/test logic?
- Do you use reusable workflow templates or composite actions that abstract provider-specific steps?
