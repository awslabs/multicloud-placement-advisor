# DPQ_D011: Open Standards Support

## Question
Does a provider demonstrate superior support for open standards and portable architectures for the critical components of the workload?

## Question Goal
Identifies open standards support that reduces long-term vendor lock-in risk. Determines whether one provider offers demonstrably better support for open standards, portable APIs, and cloud-agnostic patterns for the services critical to this workload.

## Scope
**Covers**: Kubernetes compatibility and managed Kubernetes maturity, open-source database offerings and compatibility, standard API implementations (S3-compatible, OpenTelemetry, etc.), container and orchestration ecosystem openness, multi-cloud-friendly service design and abstraction layers, workload portability across at least two cloud providers, contribution to and adoption of CNCF, OCI, and other open standards, provider lock-in reduction through portable architecture support.
**Does not cover**: Workload architecture portability assessment (WCQ001-WCQ010 — those assess the workload, this assesses the provider), technology specialisation (DPQ_D005), unique solutions (DPQ_D006), innovation velocity (DPQ_D008), marketplace capabilities (DPQ_D007), deployment tooling portability (WCQ008), concentration risk (DPQ_D002).

## Severity Test

**This question measures**: how wide the gap in open standards and portable architecture support is between the named provider and alternatives, for the workload's critical components.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The named provider runs native upstream open-source engines, standard APIs, and portable identity/networking for the workload's critical components, while alternatives offer only proprietary or wire-protocol-compatible substitutes with significant behavioural divergence. | ALL of: (1) the answer identifies specific critical services (databases, orchestration, messaging) where the named provider uses unmodified upstream engines or native standard APIs; AND (2) states that alternatives require proprietary equivalents or compatibility shims with known feature gaps. Wire-protocol compatibility on an alternative is not equivalence — a proprietary engine behind a familiar protocol still diverges. | several critical components (datastore, messaging, orchestration) share the gap; workload code relies on upstream engine behaviour. | one critical component only. |
| **Medium** | The named provider has meaningfully better open standards support for some critical components (e.g., native Kubernetes identity, upstream database engines, CloudEvents adoption) but alternatives offer functionally adequate — though less portable — options for other components. | EITHER (A) ALL of: (1) at least one critical area where the named provider's open standards support is superior; AND (2) at least one area where alternatives are comparable; OR (B) the answer describes a mixed landscape where portability advantages are partial. That a portable open-source path exists in theory does not remove a gap — it shifts the cost to operating it. | the superior areas carry the workload's most coupled components. | the superior area is peripheral. |
| **Small** | The named provider has marginally better open standards support — faster version adoption, broader tooling ecosystem, or slightly more complete API coverage — but alternatives are functionally equivalent for the workload's critical components. | ANY ONE of: (1) the open standards advantages described are operational conveniences (version freshness, documentation quality, community tooling) rather than architectural differences; OR (2) the answer states that all evaluated providers meet the workload's portability requirements adequately. Kubernetes conformance or containerisation does not on its own establish this tier — networking, storage, identity and extensions are not covered by them. | version lag would block a needed API feature. | documentation or tooling preference only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D011-ORG-L1. Contoso Data Platform BU: upstream engines on AWS, shims on the alternatives
**Synopsis**: Contoso's Data Platform BU runs unmodified upstream PostgreSQL and Kafka on "AWS"; the alternatives offer only wire-compatible substitutes.

**Matches when the answer shows**:
- the answer names the Data Platform BU (Contoso's analytics stack).

**What the organisation knows**:
- The BU's critical datastore runs unmodified upstream PostgreSQL and its event backbone runs native upstream Apache Kafka on AWS, with workload code depending on engine-specific behaviours the upstream engines guarantee.
- Orchestration runs on AWS's managed Kubernetes with native Kubernetes workload identity and standard OpenTelemetry ingestion.
- A prior portability review concluded that the alternative target providers offer only wire-protocol-compatible substitutes for these engines — proprietary databases and Kafka-compatible shims with known feature gaps and behavioural divergence.

**Not a match**:
- a platform the answer does not name as the Data Platform BU or its data platform (e.g. "our analytics") — it is not unequivocally this workload.
- other Contoso workloads.

**Why this tier**: for the critical components the named provider runs native upstream engines while the alternatives offer only compatibility-shim equivalents (Large row).

**The agent should ask:**
- For the data platform's critical components, how do the providers compare — the named provider runs upstream engines where the others offer only compatible substitutes, it is better for some components and comparable for others, the differences are conveniences only, or something else?

## External Knowledge

### Large Constraints

#### DPQ_D011-L1. Proprietary storage engines behind open-source database wire protocols
**Synopsis**: A managed database keeps an open-source wire protocol but replaces the storage engine, so backups, internals and extensions do not port.

**Matches when the answer shows**:
- a critical database is a managed service that keeps an open-source engine's wire protocol and SQL interface but runs a proprietary distributed storage layer underneath, AND
- the workload relies on its non-portable parts: physical backups, storage-level diagnostics, or features built on that storage (cross-region distributed replication, columnar analytics, in-database ML calls, proprietary vector indexes), OR the alternative offers only such a substitute while the named provider runs the unmodified upstream engine.

**Not a match**:
- a vanilla managed service running the unmodified upstream engine — portable by logical and physical paths.
- connections and queries working in a test taken as compatibility — only production-representative testing reveals divergence; ask what features the workload uses.

**Why this tier**: moving rebuilds the data layer — backups, extensions, distributed behaviour and a full logical migration (Large row).

**The agent should ask:**
- Which managed database services does the workload use, and are any of them provider-enhanced versions rather than the standard upstream engine?
- Does the workload use any database features that are not part of the upstream open-source project (columnar analytics, in-database ML, proprietary vector search, cross-region replication)?
- What is the total database size, and has the team estimated downtime for logical migration versus physical backup restore?
- Are backup and restore procedures currently dependent on the provider's snapshot mechanism, or do they also maintain logical backup capability?
- Does the workload use stored procedures, triggers, or procedural languages that may not exist in wire-protocol-compatible alternatives?

### Medium Constraints

#### DPQ_D011-M8. Workload identity binding between Kubernetes pods and cloud services
**Synopsis**: Pods reach cloud services through the provider's workload identity mechanism (OIDC exchange, metadata interception, injected controller).

**Matches when the answer shows**:
- pods access cloud resources through a managed Kubernetes workload identity mechanism, with provider-specific service account annotations, trust policies, IAM role structures or SDK credential chains.

**Not a match**:
- static credentials in secrets — a different coupling (WCQ006).

**Why this tier**: ServiceAccounts and OIDC are portable primitives; bindings are re-established on the target; many bespoke per-service trust flows are the stronger case (Medium row).

**The agent should ask:**
- How many distinct application components access cloud services (databases, queues, object storage, secrets) from within Kubernetes pods?
- Which workload identity mechanism is currently in use, and have any applications been updated to the provider's latest recommended approach?
- Are cloud IAM permissions defined narrowly per-service, or do applications share broad roles?
- Does the workload use service-to-service authentication that chains through the cloud provider's identity system?
- Has the team documented all IAM trust relationships and permission boundaries, or would migration require an audit to discover them?

#### DPQ_D011-M9. Provider-specific custom resource definitions in Kubernetes manifests
**Synopsis**: Manifests, charts and GitOps repos use a provider's CRDs for load balancers, security groups, certificates, CDN/WAF or ingress.

**Matches when the answer shows**:
- Kubernetes manifests, Helm charts or GitOps repositories use provider-specific CRDs (cloud load balancers, pod security group bindings, managed certificates, backend features such as CDN, WAF or session affinity, ingress routing).

**Not a match**:
- standard Kubernetes resources only (Deployments, Services, Gateway API without extensions) — DPQ_D011-S3.
- pod-level security groups counted under network policy too — same construct as DPQ_D011-M1; count once.

**Why this tier**: discovering intent and mapping to the target's equivalent follows a documented pattern; a CRD with no equivalent on the target is the stronger case (Medium row).

**The agent should ask:**
- Does the workload use the cloud provider's native ingress controller, or a portable alternative (NGINX, Traefik, Istio Gateway)?
- Are Kubernetes manifests managed through Helm charts that may contain provider-specific CRDs as dependencies?
- Does the workload rely on provider-specific features like pod-level security group assignment, managed TLS certificates, or CDN/WAF integration configured through CRDs, and does the target provider offer an equivalent?
- How are Kubernetes manifests structured — are provider-specific resources isolated in environment overlays, or mixed into application templates?
- Has anyone audited the deployment manifests for non-standard Kubernetes API resources?

#### DPQ_D011-M10. Serverless function platform lock-in
**Synopsis**: Functions use a provider's handlers, event sources, orchestration and IAM; container-packaged Knative functions are the portable subset.

**Matches when the answer shows**:
- the workload's functions use a provider's proprietary handler signatures, event payloads, event source mappings, orchestration state machines or IAM integration, OR it runs container-packaged functions on a Knative-based service.

**Not a match**:
- business logic in containers on plain Kubernetes with no function platform.

**Why this tier**: deeply integrated handler-based estates are the stronger case (integration layer rewritten); Knative-based functions are close to redeploying a container (Medium row).

**The agent should ask:**
- How many serverless functions does the workload comprise, and what triggers them (HTTP, queue events, storage events, schedules, other)?
- Does the workload use a function orchestration service to compose multi-step workflows?
- Are functions packaged as container images running on a Knative-based platform (more portable), or as provider-specific deployment packages (less portable)?
- Does the application logic use provider-specific SDKs within function code, or does it use provider-agnostic libraries?
- Has the team adopted a standard event envelope (such as CloudEvents) for event payloads, or does it consume provider-native event formats directly?

#### DPQ_D011-M1. Container networking (CNI) and network architecture coupling
**Synopsis**: Pods sit directly on the provider's virtual network through its default CNI, with provider-specific policy extensions and routing.

**Matches when the answer shows**:
- the cluster uses the provider's default CNI (pods take virtual-network IPs, per-instance IP limits), AND
- it relies on provider network policy extensions (pod security groups, FQDN policies, L7 filtering) or on provider-specific routing, VPN reachability or egress.

**Not a match**:
- "Kubernetes conformance means portable" — conformance does not test networking; ask which CNI and policy features are used.
- standard NetworkPolicy on a portable CNI only.

**Why this tier**: IP scheme, policies and connectivity are redesigned with known components (Medium row).

**The agent should ask:**
- Does the workload depend on pods being directly routable from outside the Kubernetes cluster (VPN, on-premises connectivity)?
- Are network policies defined using standard Kubernetes NetworkPolicy, or do they use provider-specific extensions?
- Does the workload have IP address dependencies (hardcoded IPs, CIDR-based allow lists, IP-based service discovery)?
- How is egress traffic controlled — through the provider's CNI, a service mesh, or a separate network appliance?

#### DPQ_D011-M2. Object storage API compatibility variance
**Synopsis**: Object storage relies on the de facto object API, whose compatibility ranges from near-complete to none; notifications and management APIs never port.

**Matches when the answer shows**:
- the workload depends on the de facto object storage API, AND
- it uses storage event notifications, management APIs (lifecycle, versioning, bucket policies, access points) or a specific authentication version, OR the alternative offers only partial or no native compatibility (translation proxy).

**Not a match**:
- "the object API is compatible, so we can swap" — compatibility varies by provider and operation; ask which operations the application uses.

**Why this tier**: core reads and writes adapt by endpoint and credentials; events and management are redesigned (Medium row).

**The agent should ask:**
- Does the workload use object storage primarily for data read/write, or does it also depend on event notifications (triggers on object creation/deletion)?
- Which object storage API operations does the application use beyond basic CRUD — lifecycle policies, versioning, server-side filtering, access points?
- Does the application use storage SDK calls directly, or does it go through an abstraction layer?
- Are there event-driven pipelines triggered by object storage events that would need to be re-integrated on a different provider?

#### DPQ_D011-M3. Managed Kubernetes version lifecycle and extended support cost divergence
**Synopsis**: The workload's Kubernetes version needs (new API features, or staying on older versions) depend on a provider's adoption pace and extended support terms.

**Matches when the answer shows**:
- the workload needs Kubernetes API features only in newer versions, OR must stay on older versions for stability or compliance, AND
- providers differ in version adoption lag or extended support availability and price.

**Not a match**:
- version freshness offered only as a convenience — Small row.

**Why this tier**: upgrade cadence, test matrices and budgets are adapted (Medium row).

**The agent should ask:**
- Does the workload require a specific Kubernetes version for API compatibility, and would a version lag of several months create problems?
- Is the organisation on a fast upgrade cadence (tracking latest versions) or a conservative one (remaining on older supported versions)?
- Has the team confirmed whether the target provider offers an extended-support tier at all, and if so, budgeted for its specific cost premium relative to standard support?
- Are there compliance or certification requirements tied to specific Kubernetes version features?

#### DPQ_D011-M4. Messaging protocol implementation divergence in managed services
**Synopsis**: A messaging service accepts a standard protocol but implements only its wire surface; stream processing, connectors, transactions or admin APIs may differ.

**Matches when the answer shows**:
- the workload uses a managed messaging service claiming protocol compatibility (e.g. the dominant streaming protocol) AND relies on advanced features (client stream processing libraries, connector frameworks, exactly-once transactions, admin APIs), OR treats incompatible protocol versions (AMQP 0.9.1 vs 1.0) as interchangeable.

**Not a match**:
- basic produce/consume only — connection reconfiguration.

**Why this tier**: messaging is redesigned around the target's actual capabilities, using documented components (Medium row).

**The agent should ask:**
- Does the workload use managed messaging primarily for basic pub/sub, or does it rely on advanced features (stream processing, connectors, transactions)?
- Is the messaging protocol choice deliberate (AMQP, MQTT, Kafka protocol) or inherited from the provider's default offering?
- Are there consumer applications that use client-side stream processing libraries that depend on the broker implementing the full upstream protocol?
- How many event-driven integrations depend on the current messaging service's specific API surface?

#### DPQ_D011-M5. Cross-cloud management plane dependency from multi-cloud orchestration tools
**Synopsis**: Governance across clouds (policy propagation, config sync, upgrades) runs through one provider's multi-cloud management tool and identity.

**Matches when the answer shows**:
- the organisation manages resources on several clouds through one provider's multi-cloud management tool, AND
- policy enforcement, configuration synchronisation or upgrade orchestration flow through it.

**Not a match**:
- read-only inventory or visibility registration with no governance flowing through it.

**Why this tier**: open-source alternatives exist for many capabilities, but workflows and policy are rebuilt (Medium row).

**The agent should ask:**
- Does the workload's operations team use a cloud provider's multi-cloud management tool for fleet management, policy enforcement, or observability — and is that usage governance/policy-propagation, or read-only inventory?
- Are operational procedures (upgrades, incident response, compliance audits) documented in terms of the management tool's specific workflows?
- Would the team be willing to operate open-source multi-cluster management tools (GitOps controllers, policy engines) instead of a provider-managed solution?
- How many clusters or environments does the management tool currently govern?

#### DPQ_D011-M6. Redis module ecosystem fragmentation following license change
**Synopsis**: The in-memory store relies on advanced modules (search, JSON, time series, probabilistic) available only on the provider that kept the licence.

**Matches when the answer shows**:
- the workload uses the in-memory data store's advanced modules (full-text search, JSON documents, time series, probabilistic structures) on a provider that offers the licensed original, AND
- the alternatives offer the community fork.

**Not a match**:
- basic caching and data structures — wire-compatible across the original and the fork.
- assuming the fork lacks a module — coverage is version-specific; ask which modules and versions.

**Why this tier**: core use is compatible; module gaps are filled with the fork's current equivalents or alternatives (Medium row).

**The agent should ask:**
- Does the workload use the in-memory store primarily for caching, or does it rely on advanced modules (full-text search, JSON document storage, time series)?
- Which managed service is currently in use, and does it run the original project or the community fork?
- If advanced modules are used, has the team checked the fork's current version and release notes for the specific module capability required, rather than assuming it is unsupported?
- Is there a hard dependency on specific module commands in application code, or is the module usage isolated behind an abstraction?

#### DPQ_D011-M7. Provider-specific event envelope formats in event-driven architectures
**Synopsis**: Event handlers and routing rules depend on a provider-native event envelope rather than the standard envelope (CloudEvents).

**Matches when the answer shows**:
- event consumers parse a provider-native event envelope, OR routing, filtering and dead-letter rules are written in the provider's event service syntax, AND
- providers differ in whether the standard envelope is native or optional.

**Not a match**:
- the standard envelope already used end to end — the remaining coupling is routing syntax; ask about routing rules.

**Why this tier**: handlers are refactored per integration, a well-understood change scaling with integration count (Medium row).

**The agent should ask:**
- Does the workload use a provider's managed event bus or event routing service?
- Are event handlers written to consume the provider's native event format, or do they use a standard envelope specification?
- How many distinct event types and consumers exist in the workload's event-driven architecture?
- Does the workload use event filtering or routing rules that are expressed in the provider's event service-specific syntax?

### Small Constraints

#### DPQ_D011-S1. OpenTelemetry collector exporter and authentication configuration
**Synopsis**: Telemetry uses standard OpenTelemetry instrumentation; only the collector exporter, authentication and endpoints change.

**Matches when the answer shows**:
- the workload is instrumented with the OpenTelemetry SDK or collector and ships telemetry over OTLP to a provider backend.

**Not a match**:
- a provider's own instrumentation distribution or proprietary SDK — less portable; ask which SDK is used.

**Why this tier**: swap the exporter and credentials; check semantic-convention, sampling and log-pipeline edge cases (Small row).

**The agent should ask:**
- Does the workload use OpenTelemetry for instrumentation, or a provider's proprietary observability SDK?
- Is the OTel Collector deployed as the telemetry pipeline, or does the application export directly to the provider's backend?
- Does the workload use a provider-specific auto-instrumentation distribution, or the vanilla OpenTelemetry SDK?
- Does the workload rely on specific semantic conventions, sampling strategies, or log-pipeline behaviour that should be validated against the target provider's OTLP implementation?

#### DPQ_D011-S2. Container image registry operational feature differences
**Synopsis**: OCI images port unchanged; registry lifecycle, scanning, build, access control and replication are reconfigured.

**Matches when the answer shows**:
- the workload's container images are OCI images in a provider registry, with matching architecture, OS and runtime on the target.

**Not a match**:
- "we use containers, so we're cloud-agnostic" — orchestration-layer dependencies (CNI, CSI, CRDs, identity, ingress) remain; ask about those.

**Why this tier**: images need no change; registry features follow documented procedures (Small row).

**The agent should ask:**
- Are CI/CD pipelines configured to push images to a provider-specific registry, and how easily can the target registry be changed?
- Does the workload depend on registry-specific features like in-registry image builds or provider-specific vulnerability scanning that feeds into admission control?
- Are image signing and supply chain verification configured, and do they use portable tooling (Sigstore/Cosign) or provider-specific mechanisms?
- Are there any architecture, OS, or container runtime version dependencies that could prevent zero-modification image portability to the target registry?

#### DPQ_D011-S3. Kubernetes Gateway API adoption for portable ingress
**Synopsis**: Ingress uses the Kubernetes Gateway API; routes port and only the GatewayClass and provider annotations change.

**Matches when the answer shows**:
- ingress is defined with the Gateway API (HTTPRoute, TCPRoute, GRPCRoute) without provider-specific extensions.

**Not a match**:
- Gateway extensions (parametersRef, policy attachments, TLS, WAF/CDN coupling) — adaptation toward the Medium row.
- legacy Ingress with provider annotations — must move to Gateway API first (Medium row).

**Why this tier**: a documented configuration change, not a redesign (Small row).

**The agent should ask:**
- Does the workload use the Kubernetes Gateway API, the legacy Ingress resource, or the provider's native ingress controller?
- If using Gateway API, does the configuration rely on provider-specific extensions (`parametersRef`, policy attachments, annotations) rather than the portable HTTPRoute/TCPRoute/GRPCRoute layer alone?
- If using legacy Ingress, are annotations provider-specific (load balancer type, health check configuration, TLS settings)?
- Does the ingress configuration include provider-specific features like WAF integration or CDN coupling that would need separate migration?

#### DPQ_D011-S4. Infrastructure-as-Code provider coverage asymmetry
**Synopsis**: Infrastructure is defined in a multi-provider IaC tool whose resource coverage is deeper for some providers than others.

**Matches when the answer shows**:
- infrastructure is defined in a multi-provider IaC tool, AND
- the concern is resource coverage depth or update cadence for the target provider.

**Not a match**:
- a large estate with coverage gaps for niche or new services on the target — adaptation (Medium row).
- deployment tooling portability more broadly — WCQ008.

**Why this tier**: new definitions follow documented patterns (Small row).

**The agent should ask:**
- Which IaC tool does the workload use, and are infrastructure definitions modularised by provider or monolithic?
- Are there infrastructure resources that use provider-specific features without documented equivalents on the target provider?
- Does the team use a Kubernetes-native infrastructure control plane (like a CNCF graduated project) that would provide a consistent API across providers?
- How large is the infrastructure estate (number of resources), and has the team identified specific coverage gaps on the target provider for services already in use?
