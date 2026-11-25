# DPQ_G006: Data Consumed by One Provider

## Question
Does the workload have data which is consumed by a service/system already hosted in a provider?

## Question Goal
Identifies data consumption patterns creating affinity toward the consumer's location. Determines whether this workload produces data that is read by downstream services hosted on a specific provider, creating gravitational pull toward that provider.

## Scope
**Covers**: Analytics and BI tools consuming data from this workload on a specific provider, downstream application services reading this workload's output data, shared reference or master data consumed by provider-hosted services, data pipeline and ETL consumers hosted on one provider, reporting systems and dashboards reading from this workload's data stores, egress cost implications of serving data to cross-provider consumers, frequency and volume of downstream data consumption.
**Does not cover**: Data volumes hosted in one provider that this workload reads (DPQ_G001 — that is upstream gravity), geographic data residency (DPQ_G002), provider-specific service dependencies (DPQ_G003), tightly coupled interfaces (DPQ_G004), low-latency requirements (DPQ_G005), storage protocol portability (WCQ003), database engine lock-in (WCQ002).

## Severity Test

**This question measures**: How strongly downstream data consumers pull this workload toward a specific provider — through volume, frequency, coupling depth, and the number of consuming services.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Downstream consumers are deeply coupled to the workload's data through provider-native integrations (BI semantic models, embedded analytics, or proprietary ETL pipelines) that cannot be reconfigured — they must be rebuilt from scratch on another provider. This also includes data mesh/data-product networks and compliance/audit chains, but only in the specific case where governance, entitlement, lineage, or evidence requirements are genuinely non-reproducible on another provider (see M7, M8). | ALL of: (1) the answer names the provider; AND (2) describes consumers using provider-proprietary formats, APIs or governance layers that cannot be reproduced — e.g. BI semantic models with proprietary measures, embedded analytics through a provider SDK with identity-based multi-tenant row-level security, a provider-native ETL service with a proprietary transformation API, provider feature-store definitions; a data mesh or compliance chain counts only where governance or evidence is genuinely non-reproducible. Count the whole consumer graph, not only the first hop. | hundreds of semantic models or dashboards; customer-facing embedded pages; transitive consumers (reports, alerts) behind the first hop. | a few models with documented definitions. |
| **Medium** | Downstream consumers use provider-native services for triggers, event routing, cataloguing, state management, or governance, but the underlying patterns are reproducible on another provider with adaptation effort — streaming checkpoints, event bus subscriptions, serverless triggers, data catalogue entries, materialised views, data mesh/data-product subscriptions, or compliance reporting that must be recreated but follow well-understood patterns. | ALL of: (1) the answer names the provider; AND (2) describes consumers using provider-managed services with standard patterns underneath — e.g. a stream with a dozen serverless consumers, event bus subscriptions routing to functions, materialised views refreshing for dashboards, a data catalogue whose governance can be recreated, a compliance evidence chain that can be rebuilt in parallel. | many subscribers, triggers or catalogue tables; invisible auto-materialisation. | a handful of subscriptions. |
| **Small** | Downstream consumers access the workload's data through portable protocols or standard configurations — REST APIs, egress over the internet or dedicated interconnect, scheduled report delivery, or API gateway proxying — where the coupling is economic (egress cost) or operational (configuration), not architectural. | ALL of: (1) the answer describes consumption volume or frequency and the access method (e.g. terabytes a month over a dedicated interconnect, a REST API serving external consumers, a nightly file export to a third party); AND (2) the coupling is economic or configuration-level, not architectural. The provider name helps but the access pattern alone resolves this tier. "Free egress" announcements do not remove routine cross-provider egress cost. | high volume or many consumers pulling the same data. | small, infrequent extracts. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_G006-ORG-L1. Adventure Works Sales Data platform: consumed by proprietary BI models and embedded analytics on AWS
**Synopsis**: Adventure Works' Sales Data platform feeds hundreds of "AWS" BI semantic models and customer-facing embedded dashboards in proprietary formats.

**Matches when the answer shows**:
- the answer names the Sales Data platform (Adventure Works' curated sales data platform).

**What the organisation knows**:
- The platform's curated sales tables are consumed by AWS's provider-native BI service, where a central team maintains hundreds of dashboards on proprietary semantic models — calculated measures, row-level security and hierarchies in AWS's proprietary expression language, with no reliable conversion path.
- Several dashboards are embedded into customer-facing portals through AWS's proprietary embedding SDK and identity-based multi-tenant row-level security.
- A past internal review concluded that moving the Sales Data store off AWS would require rebuilding every semantic model and re-engineering the entire embedding stack from scratch.

**Not a match**:
- data the answer does not name as the Sales Data platform (e.g. "our sales data") — it is not unequivocally this platform.
- other Adventure Works workloads.

**Why this tier**: downstream BI semantic models and embedded analytics in proprietary formats must be rebuilt from scratch (Large row).

**The agent should ask:**
- For the Sales Data platform, how do downstream consumers use its data — BI semantic models or embedded dashboards, streams, events or materialised views, plain exports or APIs, none of these, or something else?

## External Knowledge

### Large Constraints

#### DPQ_G006-L1. Provider-native BI semantic models consuming this workload's data
**Synopsis**: Downstream BI semantic models (measures, RLS, hierarchies) built on this workload's data are in a provider's proprietary format with no reliable conversion.

**Matches when the answer shows**:
- downstream BI on the provider builds semantic models over this workload's data — calculated measures, row-level security, relationships, KPIs or hierarchies in the BI platform's proprietary expression language, OR
- import-mode caches or live-query reports depend on the data store's SQL dialect.

**Not a match**:
- scheduled report delivery only — DPQ_G006-S3.

**Why this tier**: every measure, relationship, RLS rule and live connection is rebuilt manually (Large row).

**The agent should ask:**
- How many BI dashboards, reports, or analyses consume data from this workload's data stores?
- Are those BI tools provider-native (built into the cloud platform) or third-party tools that happen to run on the same provider?
- Do the BI tools use import/cache mode, live query mode, or a composite of both?
- How many calculated fields, custom measures, or row-level security rules exist in the semantic models?
- Are the semantic models maintained by a central BI team or distributed across business units?

#### DPQ_G006-L2. Embedded analytics integrations consuming this workload's data
**Synopsis**: Applications embed provider BI dashboards on this workload's data through its SDK, identity-based embed sessions and multi-tenant RLS.

**Matches when the answer shows**:
- customer-facing or internal applications embed provider BI dashboards over this workload's data, AND
- they rely on the provider's embedding SDK, embed-URL and session flows, or identity-based multi-tenant row-level security.

**Not a match**:
- links out to a BI portal with no embedding.

**Why this tier**: the whole embedding stack is replaced on every page that renders it, affecting end users (Large row).

**The agent should ask:**
- Is this workload's data consumed by any embedded analytics in customer-facing applications?
- How many application pages or portals embed provider-native BI components?
- Does the embedded analytics use multi-tenant row-level security? If so, how is tenant isolation implemented?
- Who owns and maintains the embedding integration — the workload team, a BI team, or a product team?

#### DPQ_G006-L3. Provider-native ETL/pipeline jobs with proprietary transformation logic consuming this workload's output
**Synopsis**: Downstream pipelines transform this workload's output with a provider ETL service's proprietary APIs, scripts and incremental state.

**Matches when the answer shows**:
- downstream pipelines consume this workload's output on a provider-native ETL service, AND
- they use proprietary transformation APIs, data-flow scripting or visual designers.

**Not a match**:
- standard Spark SQL, Beam or dbt logic with only packaging and connectors provider-specific — adaptation; ask how much logic is beyond the standard framework.

**Why this tier**: proprietary logic is rewritten, and incremental state (job bookmarks, watermarks) cannot transfer, so data may be reprocessed (Large row).

**The agent should ask:**
- Do downstream data pipelines consume this workload's output data? If so, which ETL/pipeline services do they use?
- Do those pipelines use provider-proprietary transformation APIs, or standard frameworks (Spark SQL, Apache Beam, dbt)?
- How is incremental processing state (bookmarks, watermarks, checkpoints) managed?
- How many pipeline jobs would need to be rewritten if the workload's data store moved to a different provider?
- Are pipeline definitions stored as infrastructure-as-code, or configured through visual designers?

#### DPQ_G006-L4. ML feature stores and model-training pipelines consuming this workload's data
**Synopsis**: A provider feature store and training pipelines read this workload's data, with proprietary feature definitions and online/offline serving.

**Matches when the answer shows**:
- a provider feature store computes features from this workload's data (feature definitions, freshness windows, point-in-time joins, online/offline stores), OR
- provider ML training pipelines read it, with artefacts, experiments and lineage in the provider's registries.

**Not a match**:
- an ad-hoc data science export to files — Small row.

**Why this tier**: feature logic, online/offline parity and models are re-implemented and revalidated (Large row).

**The agent should ask:**
- Does this workload's data feed a provider-native feature store or ML training pipeline?
- How many features or feature groups are derived from this workload's data, and how complex is the transformation logic?
- Is there an online (low-latency serving) component in addition to offline training, and how tightly is it coupled to the provider's data store?
- How are trained models, experiment metadata, and lineage records stored — in a provider-native registry or a portable format?
- Would retraining or re-validating models be required after migration, and what is the cost of that retraining?

### Medium Constraints

#### DPQ_G006-M1. Streaming consumers with provider-native checkpoint and state management
**Synopsis**: Downstream stream consumers keep checkpoints, leases and offsets in provider stores and use a provider schema registry.

**Matches when the answer shows**:
- downstream consumers read this workload's streams or change feeds, AND
- their checkpoints, partition leases or offsets live in provider-specific stores, OR they deserialise through a provider schema registry.

**Not a match**:
- an open protocol taken as operationally portable — the management plane (state, auth, monitoring) is provider-specific; ask where consumer state lives.

**Why this tier**: consumer groups and serialisers are re-established; replay or idempotency avoids gaps (Medium row).

**The agent should ask:**
- Do downstream consumers read from this workload's event streams or change feeds?
- What consumer libraries or frameworks are used — provider-native or open-source (e.g., standard Kafka consumers)?
- Where is consumer checkpoint/offset state stored?
- Is a schema registry used for message serialisation? If so, is it provider-native or self-managed?
- How many consumer applications maintain independent checkpoints against this workload's streams?

#### DPQ_G006-M2. Provider-native event bus subscribers consuming this workload's events
**Synopsis**: Downstream services subscribe to this workload's events on a provider event bus with its patterns, routing, dead-letter and cross-account setup.

**Matches when the answer shows**:
- downstream services consume this workload's events through a provider event bus, with subscription patterns, routing rules, dead-letter handling or cross-account delivery defined there.

**Not a match**:
- functions triggered directly by the data store — DPQ_G006-M3.

**Why this tier**: each subscriber's rule is recreated with known patterns (Medium row).

**The agent should ask:**
- Does this workload publish events to a provider-native event bus?
- How many downstream services subscribe to those events?
- Do subscribers use provider-specific event patterns or filters?
- Is there cross-account or cross-organisation event delivery?
- Are dead-letter queues and retry policies configured on the subscriptions?

#### DPQ_G006-M3. Serverless function consumers triggered by this workload's data stores
**Synopsis**: Provider functions are triggered by changes in this workload's data stores through provider trigger bindings and event formats.

**Matches when the answer shows**:
- provider serverless functions are triggered by this workload's data stores (event source mappings, change feed or database triggers), with provider batching, error policies, IAM or event formats.

**Not a match**:
- functions called over HTTP with portable payloads.

**Why this tier**: business logic ports; triggers and bindings are rebuilt (Medium row).

**The agent should ask:**
- Are serverless functions triggered by changes in this workload's data stores (inserts, updates, stream records)?
- How many distinct function triggers exist against this workload's data?
- Do the functions use provider-specific SDKs for data access, or abstract through standard protocols?
- Are there error handling configurations (dead-letter queues, retry policies) on the triggers that would need recreation?

#### DPQ_G006-M4. Data catalogue dependencies consumed by downstream services
**Synopsis**: Downstream engines and pipelines find this workload's data through a provider data catalogue (schemas, partitions, locations, policies).

**Matches when the answer shows**:
- downstream query engines, ETL or analytics discover this workload's data through a provider-native catalogue holding schemas, partitions, locations or access policies.

**Not a match**:
- the same catalogue assessed as part of a data mesh — DPQ_G006-M7; count once.

**Why this tier**: structured metadata is recreated and consumers updated (Medium row).

**The agent should ask:**
- Do downstream services discover this workload's data through a provider-native data catalogue?
- How many query engines or ETL services share this catalogue as their metastore?
- How many tables, schemas, or datasets from this workload are registered in the catalogue?
- Are access policies and data classifications managed through the catalogue?
- Is IaC used to define catalogue entries, or are they created imperatively (crawlers, manual registration)? IaC-managed catalogues are faster to externalise and recreate.

#### DPQ_G006-M5. Materialised views and pre-aggregation layers serving downstream reporting
**Synopsis**: Downstream reporting relies on materialised views or pre-aggregations over this workload's data, sometimes created invisibly by the platform.

**Matches when the answer shows**:
- reporting consumers depend on materialised views or pre-aggregated tables over this workload's data, OR on transparent query rewriting or auto-materialisation.

**Not a match**:
- reports querying base tables with no pre-aggregation — ask whether query plans use views.

**Why this tier**: views are recreated, after discovery work for invisible ones (Medium row).

**The agent should ask:**
- Do downstream reports or dashboards depend on materialised views built on this workload's data?
- Are materialised views manually defined, or does the platform auto-create them?
- Do reporting queries reference materialised views directly, or does the platform transparently redirect queries?
- How do materialised views refresh, and what is the refresh mechanism?

#### DPQ_G006-M6. Alerting and notification chains consuming this workload's business or operational metrics
**Synopsis**: Alarms, composite logic and automated actions on this workload's metrics are defined in a provider's monitoring service.

**Matches when the answer shows**:
- the workload's business or operational metrics feed provider alarms, composite alarms, notification channels or automated action chains.

**Not a match**:
- alerting in a vendor-neutral tool fed by standard exporters.

**Why this tier**: thresholds and logic transfer; every rule and action is recreated (Medium row).

**The agent should ask:**
- Do monitoring or alerting systems consume business metrics or operational data from this workload?
- How many alarm rules or alerting policies reference this workload's metrics?
- Are there composite alarms that combine multiple metric conditions?
- Do alarms trigger automated remediations (functions, workflows, runbooks)?
- Which operational teams depend on these alerts for incident response?

#### DPQ_G006-M7. Provider-native data product and data mesh consumption networks
**Synopsis**: This workload publishes data products shared zero-copy to many consumers through provider sharing, cataloguing and governance.

**Matches when the answer shows**:
- the workload publishes data products to several teams or business units through provider-native sharing (e.g. zero-copy read pointers), catalogue and access-request governance.

**Not a match**:
- governance, entitlement or lineage that cannot be reproduced on another provider (e.g. high fan-out in-place sharing whose controls do not cross tenant boundaries) — Large gate.
- consumer count taken as fixed — mesh networks grow; ask about planned consumers.

**Why this tier**: open formats, external catalogues and recreated grants are viable paths (Medium row).

**The agent should ask:**
- Does this workload publish data products consumed by other teams or business units?
- How many consumers subscribe to this workload's data through provider-native sharing mechanisms?
- Is there a data catalogue or governance layer managing access to this workload's data, and does it overlap with a general-purpose catalogue already assessed under M4?
- Are consumers using zero-copy / in-place sharing (linked datasets, shortcuts, resource links), or do they maintain their own copies?
- Is the governance layer (access grants, entitlements, lineage) reproducible on another provider, or does it depend on tenant-bound controls that cannot be replicated? This determines whether the finding should be treated as Medium or escalated to Large.
- How are access requests and permissions managed — through a provider-native portal or manual processes?

#### DPQ_G006-M8. Compliance and audit reporting systems consuming this workload's data
**Synopsis**: A provider compliance or audit service ingests this workload's own data (transactions, regulated datasets) as evidence.

**Matches when the answer shows**:
- a provider-native compliance or audit service ingests data produced by this workload (e.g. transaction records, regulated datasets) for retention, control linkage or evidence.

**Not a match**:
- infrastructure or configuration control evidence only — outside this question.
- an evidence chain that cannot be rebuilt in parallel, or new authorisations required on the target first — Large gate.

**Why this tier**: evidence formats and collection rules are rebuilt; the data migrates like other data (Medium row).

**The agent should ask:**
- Which specific data produced by this workload (as opposed to generic infrastructure or control evidence) is ingested into the compliance or audit chain?
- Would the compliance chain still function if only the workload's data store moved to a different provider, or is it entirely decoupled from the workload's own data?
- Is this workload subject to compliance frameworks (SOC 2, HIPAA, PCI DSS, GDPR) that require continuous evidence collection over its own produced data?
- Are compliance reports generated using provider-native audit and governance services? Do those services support export or multicloud evidence management?
- Do external auditors access compliance dashboards on the current provider?
- How long must historical compliance evidence be retained, and in what format?
- Would a migration require maintaining the existing compliance reporting system during a transition period, or obtaining new authorisations/certifications on the target provider before cutover?

### Small Constraints

#### DPQ_G006-S1. Egress cost differential for cross-provider data consumption
**Synopsis**: Consumers on another provider pull this workload's data, so egress fees apply per GB and per consumer; interconnects and architecture reduce them.

**Matches when the answer shows**:
- consumers outside the provider pull this workload's data, AND
- the concern is egress volume and cost (internet or dedicated interconnect).

**Not a match**:
- "free egress" taken as removing the cost — it applies to switching or exit, not routine consumption.

**Why this tier**: a quantifiable cost with standard mitigations (Small row).

**The agent should ask:**
- What volume of data do downstream consumers pull from this workload per month?
- How many distinct consumers on other providers pull this workload's data?
- Is there a dedicated interconnect between providers, or does data traverse the public internet?
- Has anyone quantified the current egress cost for cross-provider data consumption?
- Have data volume reduction techniques (CDC, compression, caching) been considered?

#### DPQ_G006-S2. Provider-native API gateway configurations consumed by downstream services
**Synopsis**: Downstream consumers reach this workload's data through a provider API gateway, mostly as an HTTP proxy.

**Matches when the answer shows**:
- downstream consumers call this workload's data through a provider API gateway using proxy integration, auth, rate limits or usage plans.

**Not a match**:
- direct service integrations or transformation templates in the gateway — more effort; ask which integration type is used.

**Why this tier**: declarative configuration recreated with new endpoints (Small row).

**The agent should ask:**
- Do downstream consumers access this workload's data through a provider-native API gateway?
- Which API gateway features do consumers depend on — simple proxying, or advanced features like request transformation, authorisation, or rate limiting?
- Are API gateway configurations managed as infrastructure-as-code?
- Could the gateway be replaced with a portable alternative (e.g., self-managed reverse proxy) without disrupting consumers?

#### DPQ_G006-S3. Scheduled report delivery configurations
**Synopsis**: Provider BI schedules deliver reports from this workload's data (schedules, recipients, formats).

**Matches when the answer shows**:
- the workload's data feeds scheduled report deliveries configured in a provider BI service.

**Not a match**:
- the semantic models behind the reports — DPQ_G006-L1.

**Why this tier**: operational configuration recreated by standard procedure (Small row).

**The agent should ask:**
- How many scheduled reports consume data from this workload?
- Are the report schedules and recipient lists documented outside the BI platform?
- How do scheduled reports run, and to how many recipients?
- Where does each scheduled report deliver to (individual recipients, shared distribution lists, or downstream systems), and does any recipient apply row-level security or further redistribute the data?

#### DPQ_G006-S4. Reverse-ETL / data activation pipelines syncing this workload's data to SaaS tools
**Synopsis**: A reverse-ETL pipeline syncs this workload's data to SaaS tools (CRM, marketing, support) with queries, field mappings and schedules.

**Matches when the answer shows**:
- this workload's data is synced to SaaS applications by a reverse-ETL or data-activation connector on the provider.

**Not a match**:
- proprietary transformation logic in the pipeline — DPQ_G006-L3.

**Why this tier**: sync configuration is portable metadata (Small row).

**The agent should ask:**
- Does this workload's data feed any reverse-ETL or data-activation pipelines into downstream SaaS tools?
- How many distinct sync pipelines and target SaaS applications are involved?
- Are the pipelines built on a provider-native service, or a third-party reverse-ETL tool hosted on this provider?
- Are field mappings and sync schedules documented outside the pipeline tool itself?
