# DPQ_D003: Industry Expertise

## Question
Does a provider have unique industry experience that directly aligns with the workload requirements?

## Question Goal
Identifies industry-specific expertise that provides competitive advantage or reduced implementation risk. Determines whether one provider has demonstrably deeper experience in the workload's industry vertical than alternatives, translating to faster delivery, better practices, or reduced risk.

## Scope
**Covers**: Healthcare-specific cloud solutions and compliance expertise, financial services industry cloud platforms and practices, retail and e-commerce optimised services, manufacturing and IoT industry solutions, government and public sector expertise, media and entertainment specialised services, provider-led industry advisory and professional services, published case studies and reference architectures for specific verticals.
**Does not cover**: Technology domain specialisation without industry focus (DPQ_D005), unique technology solutions (DPQ_D006), solution accelerators as tooling (DPQ_D004), regulatory certifications, security authorisations, and re-certification timelines (DPQ_D001, DPQ_D009), marketplace offerings (DPQ_D007), strategic ISV and vendor alliances and co-sell programmes with a provider (DPQ_C005), team skills within the organisation (DPQ_O001).

## Severity Test

**This question measures**: How exclusive and irreplaceable a provider's industry-specific expertise is for this workload — from proprietary vertical platforms with no equivalent, to industry-standard implementations available across providers.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The provider offers a proprietary industry platform, vertical application suite, or domain-specific capability that has no equivalent on other providers — the workload's business logic, data models, or workflows are encoded in the provider's industry-specific stack. | ANY ONE of: (1) the workload's business logic, data models or workflows run on the provider's proprietary vertical application platform (e.g. a full electronic health record suite, a core banking suite); OR (2) the workload runs in the provider's physically isolated government environment with a separate identity partition, or on air-gapped provider hardware; OR (3) the workload depends on a provider-proprietary industry capability with no equivalent elsewhere (e.g. uncompressed broadcast video transport). The answer must show the workload depends on it — a provider's industry reputation or certifications ("they know our industry", HIPAA eligibility) do not establish any tier. | heavy customisation; tight integration with the same provider's other industry applications; long contractual commitment. | a portable open standard (e.g. an open video transport standard) is an acceptable interim path. |
| **Medium** | The provider offers industry-specific services (AI/ML models, digital twins, media pipelines, supply chain platforms, standalone industry data models) that have equivalents on other providers or in third-party tools, but switching requires retraining models, re-integrating pipelines, or re-modelling data for the target platform's approach. | ALL of: (1) the answer names provider-specific industry services integral to the workload (e.g. clinical NLP, industry AI scoring, digital twins, an integrated media pipeline, a supply chain platform, a standalone industry data model, a telco-edge platform, or an architecture designed by the provider's industry advisory team); AND (2) alternatives exist on other providers or in third-party tools, so switching means retraining, re-integrating or re-modelling. | the service drives automated decisions; many assets, records or pipeline stages depend on it. | advisory use only; open model schemas or protocols. |
| **Small** | The provider implements an industry standard (FHIR, DICOM, OPC-UA, HLS/DASH) as a managed service — the core data model and API are portable, and only provider-specific extensions around analytics, access control, or event processing need reconfiguration. This tier also covers compliance-environment reconfiguration limited to a software-defined wrapper where the application itself is unchanged. | ALL of: (1) the answer describes a managed industry-standard API whose data format is portable (e.g. a managed FHIR store), OR a compliance environment that only needs reconfiguring for the new provider's controls, with no change to physical isolation, personnel controls or authorisation status; AND (2) only provider-specific extensions or controls need reconfiguring. Using a standard does not on its own establish this tier when the data has been transformed into a provider-specific representation. | many provider extensions (analytics export, event pipelines) are in use. | only standard operations. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_D003-ORG-L1. Contoso Health Clinical Records platform: runs on AWS's proprietary EHR suite
**Synopsis**: Contoso Health's Clinical Records platform runs on "AWS"'s proprietary electronic health record suite, heavily customised, with no equivalent elsewhere.

**Matches when the answer shows**:
- the answer names the Clinical Records platform (Contoso Health's clinical records system).

**What the organisation knows**:
- The platform runs on AWS's proprietary vertically integrated electronic health record suite — not general-purpose infrastructure — where clinical workflows, population health analytics and patient engagement are encoded in AWS's proprietary application schemas and workflow engine.
- The EHR suite integrates tightly with AWS's compliance and patient-billing applications, each with proprietary data models, and the deployment has been heavily customised over several years.
- A past evaluation of alternatives concluded there is no equivalent platform on any other provider and no adaptation path — moving would mean procuring and rebuilding an entirely different vendor's application suite from scratch.

**Not a match**:
- a healthcare workload the answer does not name as the Clinical Records platform or clinical records workload (e.g. "our patient app") — it is not unequivocally this workload.
- other Contoso Health workloads.

**Why this tier**: the workload's business logic and data models are locked into a proprietary industry application stack with no cross-provider equivalent (Large row).

**The agent should ask:**
- For the clinical records workload, what does it rely on from the provider — a full industry application suite, industry AI or data-model services, a managed industry-standard store such as FHIR, compliant infrastructure only, or something else?

## External Knowledge

### Large Constraints
#### DPQ_D003-L1. Proprietary Industry Application Platform Dependency
**Synopsis**: The workload runs on a provider's vertically integrated industry application suite (EHR, core banking, retail planning, asset management) with proprietary schemas.

**Matches when the answer shows**:
- the workload is built on a provider's industry application platform — a full application stack, not infrastructure — such as an electronic health record suite, core banking suite, retail merchandise planning or asset lifecycle management, AND
- business processes, workflows and data models are encoded in that provider's proprietary schemas, workflow engine or inter-application dependencies.

**Not a match**:
- the answer describes general-purpose infrastructure hosting a third-party application — ask whether the workload depends on the provider's own industry application suite.
- an industry data model used standalone, without the full suite — DPQ_D003-M6.

**Why this tier**: there is no adaptation path; leaving means rebuilding or procuring a different vendor's suite (Large row).

**The agent should ask:**
- Is the workload built on a provider's industry application platform (EHR, core banking suite, retail planning, asset management) rather than on general-purpose infrastructure?
- Are business processes and workflows defined within the provider's proprietary application layer?
- How deeply are inter-application dependencies embedded — e.g., does the core banking system integrate with the same provider's compliance, payments, and treasury systems?
- What is the contractual commitment length for the industry application, and what are the exit terms?
- Has the organisation customised the application extensively, increasing the cost of rebuilding on an alternative?

#### DPQ_D003-L2. Government-Specific Isolated Infrastructure with Separate Identity Partitions
**Synopsis**: The workload runs in a physically isolated government partition (separate identity, endpoints, naming) or on air-gapped provider hardware.

**Matches when the answer shows**:
- the workload runs in a provider's physically isolated government region or partition with a separate identity namespace, API endpoints and resource naming, OR on air-gapped provider-specific hardware.

**Not a match**:
- a software-defined compliance boundary on commercial infrastructure — DPQ_D003-S2.
- re-authorisation or re-certification timelines — DPQ_D001 / DPQ_D009.
- treating government clouds as interchangeable — isolated partitions, software-defined boundaries and air-gapped appliances are different; ask which the requirement needs.

**Why this tier**: identity, networking and operational tooling are rebuilt for a different partition model (Large row).

**The agent should ask:**
- Does the workload run in a physically isolated government region or air-gapped environment?
- Are there government-mandated requirements for physical isolation versus logical compliance controls?
- How deeply is the workload integrated with the provider's government-specific identity partition (separate accounts, endpoints, resource naming)?
- Is the workload on air-gapped infrastructure that requires provider-specific hardware?
- Does a software-defined compliance approach (compliance controls applied to folders/projects in the public cloud) satisfy the workload's government requirements, or is physical isolation mandatory?
- (For re-authorisation and re-certification timelines specifically, refer to DPQ_D001/DPQ_D009.)

#### DPQ_D003-L3. Proprietary Uncompressed Video Transport Protocols for Broadcast Production
**Synopsis**: Live broadcast production moves uncompressed video over a provider-proprietary cloud transport with no managed equivalent elsewhere.

**Matches when the answer shows**:
- live broadcast or contribution workflows transport uncompressed video (e.g. up to UHD at 60fps) over a provider-proprietary cloud protocol, AND
- uncompressed quality is a requirement, so compressed feeds are not acceptable.

**Not a match**:
- compressed contribution or streaming delivery (HLS/DASH) — DPQ_D003-M3 / -S1.
- an open transport standard (e.g. SMPTE 2110, JPEG XS) already in use.

**Why this tier**: nothing equivalent exists to migrate to without changing the production workflow (Large row).

**The agent should ask:**
- Does the workload use cloud-native uncompressed video transport for live broadcast production?
- Is the uncompressed transport protocol a core architectural dependency, or could the workflow tolerate compressed contribution feeds?
- How many production facilities or workflows depend on this protocol?
- Would adopting SMPTE 2110 or JPEG XS as an interim transport standard provide an acceptable, more portable path, or does the workload require the provider's specific uncompressed implementation?
- Are there plans to adopt open standards for cloud-based uncompressed video transport that might reduce this dependency in future?

### Medium Constraints
#### DPQ_D003-M6. Provider-Proprietary Industry Data Models in Business Application Layers
**Synopsis**: A provider's industry data model is the workload's canonical schema (system of record) across its CRM, automation and analytics apps.

**Matches when the answer shows**:
- the workload uses a provider's industry-specific data model as the system of record for business entities (e.g. patient, financial customer, product hierarchy, claim), AND
- its relationships and business rules must be re-mapped and re-integrated on another platform.

**Not a match**:
- a data model inseparable from a full proprietary vertical suite — DPQ_D003-L1 already scores it; do not count both.
- an open standard format (e.g. FHIR resources) used as-is — DPQ_D003-S1.

**Why this tier**: re-modelling and re-integration against known components, not a new capability (Medium row).

**The agent should ask:**
- Does the workload use a provider's industry-specific data model as its canonical data schema (not just for storage, but as the system of record for business entities)?
- Is the data model a standalone schema dependency, or is it inseparable from a full proprietary vertical application suite already captured under DPQ_D003-L1?
- How many business applications (CRM, analytics, workflow automation) depend on this industry data model?
- Are business rules and entity relationships encoded in the data model layer, or are they maintained in application code that could be ported?
- What volume and complexity of data is stored in the proprietary schema — is this thousands or millions of records with deep relationship graphs?

#### DPQ_D003-M1. Provider-Specific Industry AI/ML Services
**Synopsis**: The workload uses a provider's industry-trained AI service (clinical NLP, AML scoring, retail recommendations, anomaly detection) with non-exportable models.

**Matches when the answer shows**:
- the workload uses a provider's purpose-built industry AI/ML service with proprietary APIs and non-exportable trained models (e.g. clinical NLP extracting medical codes, anti-money-laundering risk scoring, retail recommendations, manufacturing anomaly detection), AND
- it is integrated into business workflows.

**Not a match**:
- a general-purpose ML platform with the customer's own exportable models — DPQ_D005.

**Why this tier**: alternatives exist; switching means retraining, re-integrating and validating outputs (Medium row).

**The agent should ask:**
- Does the workload use provider-specific industry AI/ML services (clinical NLP, AML scoring, retail recommendations, manufacturing predictive maintenance)?
- How deeply are these AI services integrated into business workflows — are they advisory or do they drive automated decisions?
- What is the tolerance for model retraining and output validation during migration?
- Could an open-source or third-party alternative deliver equivalent domain accuracy, or is the provider's model quality a differentiator?
- How much domain-specific training data has been fed into the provider's service, and is that data exportable?

#### DPQ_D003-M2. Industry-Specific Digital Twin and IoT Platform Dependencies
**Synopsis**: Industrial assets are modelled in a provider's digital twin platform (twin graph, asset models, cloud analytics), even if edge protocols are open.

**Matches when the answer shows**:
- the workload models assets in a provider's digital twin platform — twin definitions, relationship graph, time-series and analytics integrations — whether the model language is proprietary or openly published.

**Not a match**:
- open industrial connectivity (e.g. OPC-UA, MQTT) with no provider twin platform — DPQ_D003-S1.

**Why this tier**: connectivity and sensor data adapt, but twin models, graphs and analytics are reconfigured (Medium row).

**The agent should ask:**
- Does the workload use a provider-specific digital twin platform?
- What modelling language or schema does the twin use — proprietary or an openly published specification?
- How many assets are modelled in the twin graph, and how complex are the relationships?
- Is the edge connectivity layer using open industrial protocols (OPC-UA, MQTT) or provider-specific gateways?
- Does the digital twin integrate with provider-specific analytics services that would also need to be replaced?

#### DPQ_D003-M3. Integrated Media Processing Pipelines
**Synopsis**: The media pipeline (ingest, encode, package, ad insertion, delivery) uses one provider's services with provider-specific handoffs between stages.

**Matches when the answer shows**:
- several stages of the media pipeline use the same provider's media services, AND
- integration between stages (event triggers, format handoffs, DRM key exchange, ad-marker handling) is provider-specific.

**Not a match**:
- a single stage using standard HLS/DASH/CMAF output — DPQ_D003-S1.
- treating a provider service retirement as isolated to that service — it cascades through the pipeline; ask about continuity risk.

**Why this tier**: each stage has alternatives, but the pipeline is re-integrated on the target (Medium row).

**The agent should ask:**
- How many stages of the media pipeline use the same provider's services?
- Are there provider-specific integration points between stages (event triggers, format handoffs, DRM workflows)?
- Does the workload use any provider-proprietary protocols or formats (beyond standard HLS/DASH/CMAF)?
- Is ad insertion tightly coupled to the provider's pipeline, including SCTE-35 marker handling?
- How was the current pipeline vendor selected — was it a deliberate architectural choice or organic adoption?
- Has the organisation assessed the continuity risk of media service deprecation by the current provider?

#### DPQ_D003-M4. Provider-Specific Supply Chain and Demand Forecasting Platforms
**Synopsis**: Supply chain or demand forecasting runs on a provider platform with proprietary data models and embedded forecasting and fulfilment logic.

**Matches when the answer shows**:
- the workload uses a provider's supply chain or demand forecasting platform, AND
- enterprise data is ingested into its proprietary model, or forecasting rules, optimisation constraints or fulfilment workflows are encoded in it.

**Not a match**:
- a customer-deployed open-source accelerator — portability is higher; ask whether it is a managed service.

**Why this tier**: multiple vendors offer the capability; data is re-modelled and models retrained (Medium row).

**The agent should ask:**
- Does the workload use a provider-specific supply chain or demand forecasting platform?
- How much historical data has been ingested into the provider's proprietary data model?
- Are ERP connectors and channel integrations provider-specific, or do they use standard formats (EDI, APIs)?
- How much business logic (forecasting rules, optimisation constraints, fulfilment workflows) is encoded in the provider's platform versus maintained in application code?
- Is the platform a proprietary managed service with embedded business logic, or a customer-deployed open-source accelerator framework where portability is inherently higher?

#### DPQ_D003-M5. Provider-Led Industry Advisory Creating Architectural Path Dependency
**Synopsis**: The architecture was designed by the provider's industry advisory team around its reference patterns, creating path dependency.

**Matches when the answer shows**:
- the workload's architecture was designed with the provider's industry advisory or professional services team, or follows its industry reference architecture or lens, AND
- the implementation uses that provider's services at most layers, or depends on ongoing advisory engagement.

**Not a match**:
- "it's just consulting" — the advisory shapes service choices; ask which decisions exist only in the provider-led design.
- a reference architecture followed with portable abstractions throughout.

**Why this tier**: the design can be adapted, but its choices must be re-evaluated for the target (Medium row).

**The agent should ask:**
- Was the workload's architecture designed with guidance from the provider's industry advisory or professional services team?
- Does the architecture follow a provider-published industry reference architecture or Well-Architected lens?
- How closely does the implementation follow the reference architecture — are there portable abstractions, or does it use provider-specific services at every layer?
- Is there a dependency on ongoing advisory engagement for operations, optimisation, or compliance?
- Which decisions, runbooks, data models, or compliance workflows exist only in the provider-led design, and could an independent team implement them elsewhere?

#### DPQ_D003-M7. Telecommunications and 5G/Edge Network Platform Dependencies
**Synopsis**: Network functions run on a provider's 5G core or telco-edge platform with provider-specific orchestration and edge footprint.

**Matches when the answer shows**:
- the workload runs 5G core, virtualised RAN or telco-edge functions on a provider's platform, AND
- orchestration, network slicing, latency routing or edge placement are expressed in that platform's constructs.

**Not a match**:
- standards-based orchestration portable across platforms.

**Why this tier**: 3GPP standards are shared, but orchestration and edge placement are re-implemented and re-validated (Medium row).

**The agent should ask:**
- Does the workload run on a provider-specific 5G core or telco-edge platform?
- Are network functions orchestrated through provider-specific tooling, or through portable, standards-based orchestration?
- How dependent is the workload on the provider's specific edge site footprint for latency guarantees?
- How much re-validation (latency, resilience, regulatory) would be required to move network functions to another provider's edge platform?

### Small Constraints
#### DPQ_D003-S1. Industry Standard API Implementations with Provider-Specific Extensions
**Synopsis**: The workload uses a provider's managed implementation of an industry standard (FHIR, DICOM, HL7v2, OPC-UA, HLS/DASH); only extensions need reconfiguring.

**Matches when the answer shows**:
- the workload stores or exchanges data through a provider-managed implementation of an industry standard (e.g. a managed FHIR or DICOM store, OPC-UA connectivity, HLS/DASH delivery), AND
- the data is exportable in the standard format.

**Not a match**:
- data transformed into a provider-specific representation — the standard no longer carries it; ask whether it exports in the standard format.
- a provider's industry data model as system of record — DPQ_D003-M6.

**Why this tier**: the data model is portable by standard; only analytics, access control and event extensions are reconfigured (Small row).

**The agent should ask:**
- Does the workload use a provider-managed implementation of an industry standard (FHIR, DICOM, HL7v2, OPC-UA, HLS/DASH)?
- How extensively does the workload use provider-specific extensions beyond the standard API (analytics, access control, event pipelines)?
- Is the workload's data exportable in the standard format, or has it been transformed into a provider-specific representation?
- How critical is the provider's value-add processing (e.g., integrated NLP, analytics export) versus the core standard-compliant operations?

#### DPQ_D003-S2. Industry Compliance Environment Configuration Differences
**Synopsis**: The compliance environment is a software-defined boundary (folder or project controls, policy frameworks) around an unchanged application.

**Matches when the answer shows**:
- the workload's industry compliance posture is a software-defined boundary on shared infrastructure (folder/project-level controls, compliance policy frameworks, encryption configuration), AND
- the application does not change when the boundary is reconfigured for the target.

**Not a match**:
- requirements mandating physical isolation, dedicated personnel controls (e.g. citizen-only administration), services outside a compliant control package, or a fresh re-authorisation — that is the isolated-government case (DPQ_D003-L2); authorisation timelines are DPQ_D001 / DPQ_D009.
- "industry certifications mean industry expertise" — certifications set baselines, not industry capability; ask what industry services the workload uses.

**Why this tier**: documented reconfiguration of the wrapper; the application is unchanged (Small row).

**The agent should ask:**
- How is the workload's compliance environment implemented — physically isolated region, software-defined boundary, or compliance-specific policy framework?
- Are compliance controls applied at the infrastructure level (separate region/account) or the application level (folder policies, encryption configuration)?
- Does the workload's regulatory requirement mandate physical isolation or dedicated personnel controls, or can it be satisfied by a software-defined boundary on shared infrastructure?
- Does the target provider offer an equivalent compliance mechanism for the workload's regulatory requirements without requiring a full isolated environment (see DPQ_D003-L2 if it does)?
- Would migrating trigger a fresh security re-authorisation? (If so, refer to DPQ_D001/DPQ_D009 for authorisation-timeline scoring; score here only the operational reconfiguration effort.)
