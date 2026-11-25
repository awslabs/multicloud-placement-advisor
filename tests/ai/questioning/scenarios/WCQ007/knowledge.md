# WCQ007: Proprietary Observability

## Question
Does the observability approach use methods that are not based on open standards or broadly supported formats?

## Question Goal
Determines how observability choices constrain placement. Covers proprietary tracing, provider-specific alerting logic, monitoring agents, log analytics query languages, custom metrics pipelines, and dashboard portability. Observability lock-in creates a dangerous operational gap during and after transition.

## Scope
**Covers**: Proprietary distributed tracing vs OpenTelemetry, provider-specific alerting/incident management logic, proprietary monitoring agents, provider-specific log analytics query languages, custom metrics pipelines using provider-specific ingestion, proprietary log formats, vendor-specific dashboard complexity, log routing and forwarding differences, synthetic monitoring portability, metric resolution and retention differences, notification/alerting integrations.
**Does not cover**: Compute (WCQ001), databases (WCQ002), storage (WCQ003), service integration (WCQ004), networking (WCQ005), security/IAM (WCQ006), deployment/CI-CD (WCQ008), source access (WCQ009), licensing (WCQ010), general data pipeline/ETL migration costs.

## Severity Test

**This question measures**: How deeply proprietary the observability stack is — tracing instrumentation, log query languages, alerting rules, dashboards, custom metrics pipelines, and monitoring agents — and how much must be re-instrumented, rewritten, or recreated to operate on a different provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Observability is built on proprietary SDKs, proprietary query languages with a substantial/complex saved-query library, trained anomaly-detection models with a large tuned baseline estate, and/or complex, numerous, or SLO-coupled synthetic monitoring scripts — requiring re-instrumentation of tracing, recreation of accumulated operational intelligence, and retraining of detection baselines. | ANY ONE of (each needing months of rework): (1) proprietary tracing SDKs in application code; (2) a substantial or business-critical body of alert rules or saved queries in a provider-specific query language; (3) ML-based anomaly detection with a large tuned baseline estate; (4) complex, numerous or SLO-coupled synthetic monitoring scripts. | several of these together; compliance reports run on the queries. | queries and thresholds are documented outside the provider. |
| **Medium** | Observability uses a mix of open standards (e.g. OpenTelemetry for ingestion) and proprietary downstream tooling — dashboards, custom metrics ingestion APIs, log routing configurations, or provider-specific log formats need adaptation, but instrumentation code itself is portable. Also covers smaller-scale versions of Large-tier concerns: a modest saved-query library, static-threshold-only alerting, or simple/standard-framework synthetic checks. | EITHER (1) the answer indicates OpenTelemetry or open-standard instrumentation is in place AND identifies proprietary dependencies in dashboards, alerting rules, log routing, custom metrics pipelines or provider-specific log enrichment that need reconfiguration; OR (2) describes a query, alerting or synthetic-monitoring estate that is real but not large, complex or business-critical in scale. Using OpenTelemetry does not on its own make observability portable: it standardises ingestion, not queries, alerts, dashboards or storage. | many dashboards; compliance-driven routing. | dashboards and routing are infrastructure-as-code. |
| **Small** | Observability is largely standards-based (OpenTelemetry instrumentation, standard log formats) with only collector configuration, notification channel setup, or log retention policy remapping needed on the target provider. | The answer confirms open-standard instrumentation AND indicates that remaining provider-specific elements are limited to collector distribution config, notification integrations, or retention tier mappings. | provider-specific automated alert actions exist. | vanilla upstream collector. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ007-ORG-L1. Contoso Production Telemetry stack: proprietary tracing SDK, large query estate and tuned anomaly baselines on AWS
**Synopsis**: Contoso's Production Telemetry stack uses "AWS" proprietary tracing in code, a large proprietary query/alert estate and tuned ML baselines.

**Matches when the answer shows**:
- the answer names the Production Telemetry stack (Contoso's production observability stack).

**What the organisation knows**:
- Every service is instrumented with AWS's proprietary tracing SDK (provider-specific span model, context-propagation headers, and auto-instrumentation agents) directly in application code, not OpenTelemetry.
- Operations run on a large, business-critical estate of saved queries and log-based alert rules written in AWS's proprietary log-analytics query language — hundreds of troubleshooting runbooks, compliance reports, and alerting rules — plus AWS ML-based anomaly detection with a large tuned baseline estate built from months of historical metric data.
- A prior portability assessment flagged that migration would require re-instrumenting every service to OpenTelemetry, manually recreating the accumulated query/alert library, and retraining anomaly-detection baselines from scratch, incurring a period of degraded detection during rebaselining.

**Not a match**:
- an observability stack the answer does not name as the Production Telemetry stack — it is not unequivocally this workload.

**Why this tier**: proprietary tracing instrumentation, a large query/alert estate and tuned anomaly baselines that take months to rebuild (Large row).

## External Knowledge

### Large Constraints
#### WCQ007-L1. Proprietary Distributed Tracing Instrumentation Requiring Re-Instrumentation
**Synopsis**: The workload's services are instrumented with a provider's proprietary tracing SDK or agents, with provider-specific span models and headers.

**Matches when the answer shows**:
- application code uses a provider-proprietary tracing SDK or auto-instrumentation agent (not OpenTelemetry), OR downstream systems depend on proprietary span attributes or trace formats.

**Not a match**:
- OpenTelemetry instrumentation exporting to the provider — Medium or Small.

**Why this tier**: tracing is re-instrumented and revalidated across services, with dual header propagation during migration where needed.

**The agent should ask:**
- Which tracing SDK does the workload currently use — a provider-proprietary SDK, or OpenTelemetry?
- How many services in the distributed system are instrumented, and how many use auto-instrumentation agents vs. manual instrumentation?
- Do any provider-managed services (load balancers, API gateways, message queues) inject proprietary trace context headers into request flows?
- Has any migration to OpenTelemetry already been started or planned?
- Are there proprietary span attributes, annotations, or trace document formats that downstream systems (alerts, dashboards, analytics) depend on?

#### WCQ007-L2. Proprietary Log Analytics Query Language Investment
**Synopsis**: The workload's operations depend on a large or business-critical library of saved queries, log alerts and log-derived metrics in a provider's query language.

**Matches when the answer shows**:
- saved queries, log-based alert rules or log-derived metrics exist in the provider's proprietary log query language and are relied on operationally (troubleshooting runbooks, security investigations, compliance reports).

**Not a match**:
- a handful of simple queries — Medium gate item 2.

**Why this tier**: no query standard exists; computational models differ, so the estate is largely redesigned by hand — scaling with size and criticality.

**The agent should ask:**
- How many saved queries, log-based alerts, and log-derived metrics exist in the current provider's log analytics platform?
- Are these queries documented outside the provider's platform (e.g., in runbooks, wikis, or version control)?
- Do compliance or audit processes depend on specific log queries that run on a schedule?
- What is the complexity distribution — are most queries simple filters, or do they use advanced features (anomaly detection, joins, statistical aggregations, subqueries)?
- How many team members write and maintain these queries, and what is their familiarity with alternative query languages?

#### WCQ007-L3. Proprietary Alerting Logic and Anomaly Detection Models
**Synopsis**: The workload's alerting uses provider ML anomaly detection with a large tuned baseline estate that cannot be exported.

**Matches when the answer shows**:
- alerting uses the provider's ML-based anomaly detection or dynamic thresholds with tuned baselines.

**Not a match**:
- static-threshold alerts only — Medium (thresholds can be documented and carried over).

**Why this tier**: trained baselines cannot be exported; rebaselining needs weeks of history and leaves a detection gap.

**The agent should ask:**
- How many alert rules exist, and what proportion are static threshold vs. anomaly-detection/dynamic threshold?
- Does the workload use composite or multi-condition alarms that combine multiple metric signals?
- How long did it take to tune current anomaly detection thresholds to acceptable false-positive rates?
- Are there operational workflows (incident response, escalation, auto-remediation) tightly coupled to the alerting system's state transitions or specific action types?
- Do any alerts trigger provider-specific automated actions (compute instance recovery, autoscaling, serverless function invocation)?

#### WCQ007-L4. Synthetic Monitoring Portability Depends on Script Complexity
**Synopsis**: The workload has complex, numerous or SLO-coupled synthetic monitoring scripts integrated with the provider's observability stack.

**Matches when the answer shows**:
- synthetic tests are complex browser automation scripts, numerous, or coupled to SLO calculations.

**Not a match**:
- a few simple HTTP uptime checks on standard frameworks — Medium gate item 2.

**Why this tier**: no synthetic-monitoring standard exists; bespoke tests tied to service maps, dashboards and alerts need substantial rework.

**The agent should ask:**
- How many synthetic monitors (API checks, browser tests, uptime checks) are configured?
- Do synthetic tests use complex browser automation scripts, or are they primarily simple HTTP endpoint checks?
- Are synthetic test results feeding SLO calculations or compliance reporting?
- What geographic test locations are currently in use, and are specific locations required by business or compliance needs?
- Are synthetic tests integrated into deployment pipelines (canary deployment validation)?

### Medium Constraints
#### WCQ007-M1. Provider-Specific Log Routing and Forwarding Architecture
**Synopsis**: The workload's log routing (fan-out, filtering, cross-account aggregation, compliance routing) is built on the provider's routing model.

**Matches when the answer shows**:
- logs are routed through provider-specific routing (subscription filters, diagnostic settings, sinks, connector hubs) with multi-destination fan-out, filtering, transformation or compliance-driven rules.

**Not a match**:
- a single default destination with no rules.

**Why this tier**: routing decisions carry over but the configuration is redesigned for the target's model.

**The agent should ask:**
- How complex is the current log routing topology — simple single-destination, or multi-destination fan-out with filtering?
- Do log routing rules implement compliance requirements (e.g., PII-containing logs to specific regions, audit logs to immutable storage)?
- Are there ingestion-time transformations (enrichment, filtering, redaction) applied during log routing?
- How many log sources feed into the routing configuration?
- Is cross-account or cross-region log aggregation in use?
- Is the log routing configuration defined as infrastructure-as-code, or only through the provider's console?

#### WCQ007-M2. Custom Metrics Pipeline Ingestion API Differences
**Synopsis**: The workload publishes custom metrics through a provider's ingestion API or metric-extracting log format.

**Matches when the answer shows**:
- custom metrics are emitted through provider SDK calls or a provider-specific structured log format that auto-extracts metrics.

**Not a match**:
- metrics emitted through OpenTelemetry or a shared telemetry library — a configuration change at that boundary.

**Why this tier**: publishing code and namespace/dimension design are adapted to the target's metric model.

**The agent should ask:**
- How does the workload emit custom metrics — via provider SDK calls, a provider-specific structured log format that auto-extracts metrics, or OpenTelemetry?
- How many custom metric namespaces and unique metric names exist?
- What is the maximum dimension cardinality in use — could it exceed limits on the target provider?
- Does the workload use a provider-specific structured logging format that auto-extracts metrics from log data?
- Are custom metrics used in capacity planning, billing, or customer-facing SLA reporting?
- How many call sites publish metrics directly, and is publishing wrapped behind a shared telemetry library or abstraction layer?

#### WCQ007-M3. Dashboard Definitions and Visualisation Complexity
**Synopsis**: The workload's operational dashboards are defined in a provider's proprietary dashboard schema.

**Matches when the answer shows**:
- operational or executive dashboards are built in the provider's dashboard service, especially with embedded queries or cross-service correlations.

**Not a match**:
- dashboards in a cross-provider tool fed by portable data sources.

**Why this tier**: metric references, queries and widget schemas are translated at once — manual recreation.

**The agent should ask:**
- How many dashboards exist, and how many are actively used for operational monitoring vs. executive reporting?
- Do dashboards reference custom widgets, embedded queries, or cross-service metric correlations?
- Are dashboards managed as infrastructure-as-code, or only through the provider's console?
- Which teams depend on these dashboards for incident response, and what is the acceptable gap during migration?

#### WCQ007-M4. Metric Resolution and Retention Differences
**Synopsis**: The workload depends on sub-minute metric resolution or long metric history that the target's resolution or retention may not match.

**Matches when the answer shows**:
- operations rely on sub-minute metric resolution, OR trend analysis, capacity planning or compliance needs long metric history held in the provider's store.

**Not a match**:
- metrics already exported and retained externally.

**Why this tier**: history cannot be re-ingested usefully; baselines and planning data are rebuilt.

**The agent should ask:**
- Does the workload rely on sub-minute metric resolution (e.g., one-second granularity) for any operational or business-critical metrics?
- How far back does trend analysis or capacity planning depend on historical metric data?
- Are there compliance requirements specifying minimum metric retention periods?
- Has a metric export or archival strategy been implemented?

#### WCQ007-M5. Provider-Specific Log Entry Data Models and Enrichment
**Synopsis**: The workload's logs, queries and alerts rely on the provider's log envelope, special field names or auto-enriched fields.

**Matches when the answer shows**:
- the application uses a provider-specific structured logging format, OR queries, alerts or dashboards reference provider auto-enriched fields, OR ingestion-time enrichment or redaction is configured in the provider.

**Not a match**:
- standard log formats with no provider enrichment.

**Why this tier**: logging output and the queries that reference enriched fields are reworked; ingestion pipelines rebuilt.

**The agent should ask:**
- Does the application use a provider-specific structured logging format that embeds metrics or triggers special provider-side processing?
- Do queries, alerts, or dashboards reference provider-automatically-enriched fields (resource IDs, request IDs, auto-discovered fields)?
- Are there ingestion-time transformation pipelines (enrichment, redaction, filtering) configured in the current provider?
- What logging framework does the application use, and how tightly is it coupled to the provider's log format expectations?

### Small Constraints
#### WCQ007-S1. Notification and Alerting Integration Reconfiguration
**Synopsis**: Alert notifications go to email, SMS, webhooks or incident tools through the provider's notification routing.

**Matches when the answer shows**:
- the observability concern is notification channels and routing rules to standard targets.

**Not a match**:
- alerts that trigger provider-specific automated remediation that operations depend on — weigh as Medium or Large.

**Why this tier**: targets are similar; configuration is redone.

**The agent should ask:**
- What notification channels are configured (email, SMS, webhooks, third-party integrations)?
- Do any alerts trigger provider-specific automated remediation actions?
- Are notification routing rules complex (conditional routing, suppression schedules, escalation chains)?
- Do any remediation or escalation actions carry outsized operational importance that would justify a higher severity tier?

#### WCQ007-S2. Log Retention Policy Remapping
**Synopsis**: The workload's log retention and archival tiers must be remapped to the target's storage model.

**Matches when the answer shows**:
- the concern is log retention periods, archival or storage tiers (possibly compliance-driven).

**Not a match**:
- reliance on capabilities only some tiers offer (live tail, anomaly detection, natural-language query) — a capability trade-off to weigh.

**Why this tier**: a mapping exercise, more complex under compliance retention rules.

**The agent should ask:**
- What are the current log retention periods, and are they driven by compliance requirements or cost optimisation?
- Does the workload use automatic tiering or explicit tier selection?
- Are there compliance requirements specifying that logs must remain queryable (not just archived) for specific durations?
- Do any current logs rely on tier-specific capabilities (e.g., live tail, anomaly detection, natural-language query) that could be lost by mapping to a lower-cost tier on the target provider?

#### WCQ007-S3. OpenTelemetry Collector Distribution Differences
**Synopsis**: The workload uses OpenTelemetry with a provider's collector distribution, whose exporters and auth extensions change.

**Matches when the answer shows**:
- OpenTelemetry is in place with a provider-specific collector distribution, exporters, authentication extensions or resource detectors.

**Not a match**:
- proprietary SDKs in code — WCQ007-L1.

**Why this tier**: instrumentation stays; collector configuration is updated.

**The agent should ask:**
- Is the workload using a provider-specific OpenTelemetry Collector distribution, or a vanilla upstream collector?
- Does the collector configuration include provider-specific exporters, authentication extensions, or resource detectors?
- Is the collector deployed as a sidecar, daemon, or gateway, and is this deployment model available on the target provider?
