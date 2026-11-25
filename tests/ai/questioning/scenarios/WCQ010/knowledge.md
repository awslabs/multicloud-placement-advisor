# WCQ010: Usage Rights Restrictions

## Question
Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?

## Question Goal
Determines whether legal or capability barriers prevent modification even when source access exists. Covers licensing prohibitions, contractual modification restrictions, open-source licence complications, export controls, support warranty implications, skills gaps, and technical debt. Having source code is meaningless if you cannot legally or practically change it.

## Scope
**Covers**: Software licences prohibiting deployment on specific platforms, contractual clauses prohibiting modification or reverse engineering, open-source licence complications in cloud environments, vendor agreements tying usage rights to specific infrastructure, export control restrictions, enterprise support agreements voided by modification, warranty implications of custom builds, vendor certification requirements, insurance/regulatory implications of modifying certified systems, skills gaps in target platform, technical debt making changes risky, insufficient test coverage, documentation gaps.
**Does not cover**: Source code access (WCQ009 — that question covers whether you CAN see the code), technical architecture portability (WCQ001-008 cover each layer), data gravity (Data Gravity section), commercial spend commitments (Commercial section), provider-specific service lock-in (Differentiation section), event-driven architectures, workflow orchestration, API gateways, service mesh, or ANY technology-specific lock-in pattern.

## Severity Test

**This question measures**: how severely legal, licensing, contractual, regulatory, or capability barriers prevent the organisation from modifying this workload's implementation

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Hard barriers block modification — licence terms prohibit deployment on target platforms, government/regulatory certifications are provider-specific and non-transferable, vendor customisations must be unwound before migration, or no automated tests exist to validate changes. | ANY ONE of: (1) a licence term prohibits deployment on the target platform (e.g. the target is not on the vendor's authorised-cloud list); (2) a regulatory or government authorisation or certification must be re-obtained on the target (with its timeline); (3) a validated or vendor-certified system requires full revalidation or a certification the target does not yet hold; (4) technical debt or vendor customisations so severe the workload cannot run on the target without prior remediation; (5) no repeatable automated tests exist to validate the change. A perpetual licence does not on its own remove a deployment prohibition — the right to use is not a right to deploy anywhere. | several barriers stack (e.g. a licence prohibition plus a non-transferable certification); the timeline is outside the organisation's control (vendor or government certification). | a natural re-authorisation or renewal cycle can absorb the change. |
| **Medium** | Modification is possible but carries material overhead — licence terms impose dedicated-host requirements or cost asymmetry on the target platform, compliance certifications must be re-scoped and re-assessed, skills gaps require structured training before execution, or change management governance adds months to the timeline. | ALL of: (1) ANY ONE of: licence mobility with restrictions (e.g. dedicated hosts, a less favourable counting ratio), a compliance re-scope and re-assessment cycle, a quantified skills gap on the target platform, or a formal change approval process gating the migration; AND (2) the constraint adds cost, time or process burden without outright blocking. | several overheads combine; the workload is critical to financial reporting or regulated operations. | the reassessment can align with the next scheduled audit. |
| **Small** | Modification faces only minor procedural friction — target provider is already certified by the OS/software vendor, copyleft obligations require a legal review but no architectural change, or standard training closes the skills gap. | ALL of: (1) the constraints are resolved through routine processes — confirming an existing certification on the target, a licence compliance review with no architectural change, or a standard training programme; AND (2) no prerequisite remediation is needed. | several routine reviews must complete before cutover. | a single confirmation. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ010-ORG-L1. Contoso Licensed Analytics suite: licence prohibits deployment on the target clouds
**Synopsis**: Contoso's Licensed Analytics suite runs vendor software whose authorised-cloud list includes "AWS" but not the azure or gcp targets.

**Matches when the answer shows**:
- the answer names the Licensed Analytics suite (Contoso's commercially licensed analytics software).

**What the organisation knows**:
- The suite runs commercially licensed vendor software whose agreement names a closed, vendor-controlled list of authorised cloud environments. AWS is on the list, but the azure and gcp migration targets are not, so the existing on-premises/AWS licences cannot be brought to the target platforms — a deployment prohibition, not merely a cost asymmetry.
- The deployment is also a vendor-certified, validated configuration; running on a non-certified platform voids support entitlements and would require full re-certification before go-live.
- A prior legal and licensing review concluded that migration to the targets is blocked until the vendor authorises the target platform or the licensed component is replaced, because licence mobility rights do not extend to unauthorised clouds.

**Not a match**:
- software the answer does not name as the Licensed Analytics suite (e.g. "our analytics tools") — it is not unequivocally this workload.
- other Contoso workloads.

**Why this tier**: licence terms prohibit deployment on the targets and the vendor certification does not transfer — a hard barrier (Large row).

**The agent should ask:**
- For the Licensed Analytics suite, what do the licence terms allow on azure and gcp — deployment as-is, deployment with restrictions such as dedicated hosts or a different counting ratio, no deployment at all, or are you not sure?

## External Knowledge

### Large Constraints
#### WCQ010-L1. Closed-List Authorised Cloud Environment Restrictions for Commercial Software Licences
**Synopsis**: A vendor's closed list of authorised clouds excludes the target, so existing licences cannot be deployed there.

**Matches when the answer shows**:
- the workload runs commercially licensed software (e.g. a database or middleware) whose vendor keeps a closed list of authorised cloud environments for existing licences, AND
- the target platform is not on that list (no licence-counting rules there, or deployment prohibited).

**Not a match**:
- the target is on the list but with a less favourable counting ratio — a cost asymmetry (Medium row: licence mobility with restrictions).
- a perpetual licence offered as proof the software can run anywhere — ask whether the vendor's authorised list covers the target.

**Why this tier**: for an unauthorised platform the licence cannot be brought, or the organisation runs in a compliance grey zone (Large row).

**The agent should ask:**
- Does any component of this workload run commercially licensed database or middleware software where the vendor maintains a list of authorised cloud deployment environments?
- Have you verified that the target cloud platform is on the vendor's authorised deployment list, and what licence counting ratio applies there compared to the current platform?
- What is the current licence type — perpetual, subscription, or cloud-included — and does the agreement include licence mobility rights to the target platform?
- If the target platform is not authorised, has the organisation evaluated the cost and timeline of replacing the licensed software component with an alternative?
- If the target platform is authorised but subject to a less favourable counting ratio, has the cost differential been quantified against the migration business case?

#### WCQ010-L2. Enterprise Application Platform Certification Requirements Restricting Infrastructure Choice
**Synopsis**: An enterprise application is supported only on vendor-certified instance types, and the target lacks a certified configuration for the workload.

**Matches when the answer shows**:
- the workload runs enterprise application software that the vendor supports only on certified infrastructure (specific certified instance types and sizes), AND
- the target has no certified configuration that meets the workload's sizing (running off-certification would void support).

**Not a match**:
- an operating system vendor certification the major providers already hold — WCQ010-S1.
- certified instance types already available on the target at the needed size — ask what sizing is required.

**Why this tier**: migration waits on the vendor's certification cycle, which the customer cannot accelerate (Large row).

**The agent should ask:**
- Does this workload run enterprise application software that requires vendor certification of the underlying cloud infrastructure?
- Have you confirmed that the target cloud platform has certified instance types that meet the workload's sizing requirements (memory, CPU, storage throughput)?
- If the required certification does not exist on the target platform, what is the vendor's certification timeline and can the migration schedule accommodate it?
- What happens to vendor support coverage during the migration transition period — is there a grace period or does support lapse the moment the workload leaves certified infrastructure?

#### WCQ010-L3. Government Cloud Security Authorisation Programmes Are Provider-Specific and Non-Transferable
**Synopsis**: The workload operates under a government security authorisation granted to this provider's offering; the target needs its own and the ATO is re-established.

**Matches when the answer shows**:
- the workload operates under a national government cloud security authorisation (e.g. an Authority to Operate tied to the provider's authorisation package), AND
- moving requires the target to hold its own authorisation at the needed level and the ATO to be re-established.

**Not a match**:
- a standard industry certification (payment card, healthcare) re-assessed by a qualified assessor — WCQ010-M2.
- export-controlled data needing an isolated environment — WCQ010-L4.

**Why this tier**: authorisations do not transfer; re-authorisation can take years and several concurrent ones multiply (Large row).

**The agent should ask:**
- Does this workload operate under any government cloud security authorisation (national or regional)?
- How many concurrent government certifications does the current deployment hold, and which would need to be re-obtained on the target platform?
- Has the destination cloud provider already obtained the required authorisation at the impact level this workload needs?
- What is the organisation's current ATO expiration timeline, and could a provider migration be aligned with a natural re-authorisation cycle?
- Who is the authorising official, and have they been engaged on the feasibility of re-authorisation on a different platform?

#### WCQ010-L4. Workloads Containing Export-Controlled Defence Technical Data Require Jurisdictionally Isolated Cloud Environments
**Synopsis**: Defence technical data under arms export regulations must sit in an isolated in-country environment with access limited to authorised persons.

**Matches when the answer shows**:
- the workload stores or processes technical data controlled under arms export regulations, AND
- it requires a jurisdictionally isolated environment (government region, assured workload environment or contractual isolation) restricting data location and operator access to authorised persons.

**Not a match**:
- encryption classification under dual-use export controls — WCQ010-M3.
- encryption alone offered as the isolation — equivalent isolation includes operator access controls, physical residency and validated cryptographic modules.

**Why this tier**: there is no transferable certification; the compliance programme is re-validated against the target's isolation (Large row).

**The agent should ask:**
- Does this workload process or store data classified under arms export regulations (such as defence technical data or controlled technology)?
- Is the workload currently deployed in a government-specific cloud region, and does the target provider offer an equivalent jurisdictionally isolated environment?
- Has the organisation's export compliance programme been validated against the current cloud provider's security architecture, and what would re-validation require on a different provider?
- Are there encryption classification requirements that constrain which cloud regions or providers are permissible?

#### WCQ010-L5. GxP-Validated Systems May Require Revalidation on Infrastructure Change
**Synopsis**: A GxP-validated system's infrastructure change can trigger revalidation, from scoped reverification up to full requalification.

**Matches when the answer shows**:
- the workload is a GxP-validated computerised system (pharmaceutical, biotech, medical device) or feeds validated systems, AND
- the infrastructure change triggers revalidation through the qualification lifecycle (e.g. IQ/OQ/PQ), with regulatory notification.

**Not a match**:
- a risk-based impact assessment concluding only a bounded, scoped reverification — process overhead without a block (Medium row); ask what the assessment concluded.

**Why this tier**: full requalification takes months and multiplies across dependent validated systems (Large row).

**The agent should ask:**
- Is this workload a GxP-validated computerised system, or does it feed data into validated systems?
- How many validated systems in the organisation's estate depend on the infrastructure being changed?
- What is the current validation status — when was the last IQ/OQ/PQ performed, and is the validation documentation current?
- Has a risk-based impact assessment been performed to determine whether the infrastructure change requires full requalification or a bounded reverification?
- Does the organisation have the qualified resources (validation engineers, QA) to execute revalidation, or would this need to be contracted?
- Has the regulatory authority been consulted about the acceptability of a cloud infrastructure change?

#### WCQ010-L6. Financial Regulatory Exit Strategy and Notification Requirements
**Synopsis**: A critical financial function under supervisory engagement needs a tested exit plan, transition provisions and regulator notification to change provider.

**Matches when the answer shows**:
- the workload is designated a critical or important function under financial outsourcing regulation, AND
- changing provider requires a tested exit plan, contractual transition provisions and regulator notification or supervisory engagement.

**Not a match**:
- a non-critical workload with no such designation — governance overhead (Medium row, e.g. WCQ010-M9).

**Why this tier**: demonstrating exit readiness for a critical function is a multi-year planning exercise (Large row).

**The agent should ask:**
- Is this workload classified as a critical or important function under the organisation's regulatory outsourcing framework, and is it subject to active supervisory engagement?
- Does an exit plan exist for the current cloud provider, and has it been tested?
- What regulatory notification requirements apply — must the regulator be informed before, during, or after the migration?
- Do current contracts with the cloud provider include transition assistance provisions (data portability, transition period, service continuity)?
- What is the supervisory expectation for the migration timeline — is there a minimum lead time for regulatory engagement?

#### WCQ010-L7. Open-Source Relicensing and Fork Divergence Creating Irreconcilable Ecosystem Splits
**Synopsis**: A key open-source component was relicensed and forked; the workload depends on fork-specific features that require reindexing or rewriting to move.

**Matches when the answer shows**:
- the workload depends on an open-source component that changed to a restrictive source-available licence and has diverging forks, AND
- it uses features, extensions or APIs that exist in only one fork, so migrating means reindexing or rewriting.

**Not a match**:
- forks that remain highly compatible for what the workload uses — a contained compatibility check; ask which fork-specific features are used.
- "it's open source, so no licensing constraints" — relicensing and provider-specific forks can apply; ask which version or fork runs.
- dependence on one provider's managed service more broadly — WCQ001–WCQ008.

**Why this tier**: load-bearing fork-specific dependence is a significant engineering effort (Large row).

**The agent should ask:**
- Does this workload depend on any open-source component that has undergone a licence change in the past three years?
- Which version or fork of the component is the workload currently running — the original project, a cloud provider's managed service, or a foundation-governed fork?
- Has the workload adopted any features or extensions that exist only in one fork and not the other, such that reindexing or rewriting would be required to migrate?
- If running a managed service, does the target cloud provider offer a compatible managed service, and what is the verified API/feature compatibility level?
- Has the team assessed the cost of migrating between divergent forks versus replacing the component entirely?

#### WCQ010-L8. Vendor Software Customisations Creating Upgrade and Support Barriers
**Synopsis**: Vendor-packaged software is customised in its core (modified or cloned standard programs), which must be unwound before moving to a standard cloud version.

**Matches when the answer shows**:
- the vendor software is customised beyond configuration: modified vendor core code, cloned standard programs or tightly coupled enhancements, AND
- the target deployment model requires a standard version, so the customisations must be decommissioned or re-architected first.

**Not a match**:
- configuration and supported extension points only.

**Why this tier**: remediation can be a multi-year programme that must finish before migration (Large row).

**The agent should ask:**
- Has this workload's vendor-supplied software been customised beyond standard configuration — are there modifications to vendor core code, cloned standard programmes, or tightly-coupled enhancements?
- Is there an inventory of customisations, and has each been assessed for cloud compatibility?
- Does the target deployment model (SaaS, managed, IaaS) require a specific version of the vendor software, and are current customisations compatible with that version?
- Has the vendor provided guidance on migrating customised deployments to cloud, and what is the vendor's recommended extensibility model going forward?
- What percentage of the custom code is actively used versus dormant — can any be retired rather than migrated?

#### WCQ010-L9. Workloads with No Repeatable Automated Tests Cannot Validate Functional Equivalence After Migration
**Synopsis**: No repeatable automated functional or performance tests exist, so equivalence after migration cannot be validated.

**Matches when the answer shows**:
- the workload has no repeatable automated functional or performance test suite, AND
- validation relies on manual one-off checks or an operator's tacit knowledge, with no baseline to compare before and after.

**Not a match**:
- an automated suite that runs against both environments, even if coverage is partial — ask what it covers.

**Why this tier**: building the test suite is a ground-up prerequisite outside the migration scope (Large row).

**The agent should ask:**
- Does this workload have automated functional tests that can be run against both the current and target environments?
- Is there a documented performance baseline for the workload in its current environment?
- If no automated tests exist, has the team estimated the effort to build a test suite sufficient for migration validation?
- Who currently validates that the workload is "working correctly" — is this based on automated checks, manual procedures, or operator intuition — and is that process repeatable at migration scale?
- What is the rollback decision process if post-migration testing reveals regressions?

#### WCQ010-L10. Technical Debt That Must Be Remediated Before Migration Can Proceed
**Synopsis**: End-of-life dependencies, tight coupling or undocumented vendor changes mean the workload cannot run on the target until remediated.

**Matches when the answer shows**:
- the workload has technical debt that is a hard blocker on the target: end-of-life technologies or dependencies with no target equivalent, components too tightly coupled to move independently, or undocumented vendor modifications, AND
- it must be remediated before migration (not "cleaned up after").

**Not a match**:
- debt that is deferrable refactoring — ask which items are migration blockers.

**Why this tier**: the workload literally cannot run on the target without prior remediation (Large row).

**The agent should ask:**
- Has a technical debt assessment been performed specifically for this workload, identifying which debt items are migration blockers versus deferrable?
- Are there dependencies on end-of-life technologies, libraries, or frameworks that have no equivalent on the target platform?
- Are there tightly-coupled components that cannot be moved independently — if so, what is the blast radius of migrating them together?
- Has the remediation effort been estimated in terms of time, cost, and risk — and is it included in the migration business case?
- Is the team that accumulated the technical debt still available to explain the design decisions, or has institutional knowledge been lost?

### Medium Constraints
#### WCQ010-M1. Operating System and Server Software Licence Deployment Restrictions on Named Cloud Providers
**Synopsis**: On competitor clouds the vendor's licence terms require dedicated hosts and active subscription, a structural cost the vendor's own cloud avoids.

**Matches when the answer shows**:
- the workload runs commercially licensed OS or server software whose terms on the target require dedicated single-tenant hosts, active subscription coverage, or exclude flexible deployment benefits, AND
- the restriction adds cost or architecture constraints without prohibiting deployment.

**Not a match**:
- the target is not authorised at all — WCQ010-L1.

**Why this tier**: deployment is allowed but forces dedicated infrastructure and cost (Medium row).

**The agent should ask:**
- Does this workload run commercially licensed operating systems or server applications that have deployment restrictions on specific cloud providers?
- Is the current licence covered by an active subscription or maintenance agreement that includes cloud deployment rights?
- Has the team costed dedicated-host infrastructure on the target platform versus shared tenancy, and does the business case account for this difference?
- Would transitioning to cloud-provider-included licences be more cost-effective than bringing existing licences?

#### WCQ010-M2. Industry Compliance Certifications Validated Against Specific Cloud Deployment Architecture
**Synopsis**: An industry certification (payment card, healthcare) was assessed on this deployment; moving means re-scoping and re-assessing with an assessor.

**Matches when the answer shows**:
- the workload holds an industry compliance certification or assessment (e.g. payment card, healthcare) scoped to its current cloud deployment, AND
- moving requires re-scoping the boundary, re-mapping controls to the target's shared responsibility model and re-performing the assessment.

**Not a match**:
- "we passed last year's audit, so we're covered" — certifications do not transfer automatically; ask when the next assessment is and whether target attestations cover the services.
- a government security authorisation — WCQ010-L3.

**Why this tier**: a multi-month assessor engagement, but no hard block (Medium row).

**The agent should ask:**
- What industry compliance certifications does the current deployment hold (payment card, healthcare, other)?
- Has the organisation mapped its current compliance controls to the specific cloud provider's shared responsibility model, and is this mapping documented?
- Does the target cloud provider's attestation cover all the services the workload would use?
- When is the next scheduled compliance assessment, and could a migration be timed to align with the natural reassessment cycle?
- For healthcare workloads: does a business associate agreement exist with the target cloud provider, and does it cover the required services?

#### WCQ010-M3. Encryption Classification Under Export Controls Constraining Deployment Regions
**Synopsis**: Encryption above mass-market thresholds is export-classified, so the classification may need re-performing for the target provider or region.

**Matches when the answer shows**:
- the workload incorporates encryption classified under dual-use export controls (above mass-market thresholds), AND
- the target provider's cryptographic implementation or region may need re-classification, licence exceptions or reporting.

**Not a match**:
- arms-export-controlled defence technical data — WCQ010-L4.

**Why this tier**: a compliance analysis to re-perform, adding process but not blocking (Medium row).

**The agent should ask:**
- Does this workload incorporate encryption that has been classified under export control regulations?
- Has a self-classification been filed for the current deployment, and would the target provider or region require re-classification?
- Does the item qualify for mass-market treatment, and has that determination been re-checked against the target provider's implementation and target region?
- Are there specific geographic restrictions on where the workload's encryption components can be deployed?
- Does the organisation have an export compliance programme that covers cloud deployment decisions?

#### WCQ010-M4. Source-Available Licences Creating Governance and Compliance Barriers
**Synopsis**: A dependency's source-available licence restricts offering it as a service, which can limit how it is repackaged or deployed on the target.

**Matches when the answer shows**:
- the workload depends on a component under a source-available (non-OSI) licence, AND
- the target deployment model may trigger its use restrictions (e.g. offering the functionality as a service, including to internal business units).

**Not a match**:
- treating source-available as open source — they differ legally; ask what the licence restricts.
- a relicensed component with load-bearing fork-specific dependence — WCQ010-L7.

**Why this tier**: legal review and possibly a replacement, without a re-architecture (Medium row).

**The agent should ask:**
- Does this workload depend on any component licensed under a source-available (non-OSI-approved) licence?
- Has the organisation's legal team reviewed the licence terms against the intended deployment model on the target platform?
- Does the target deployment model involve offering any component's functionality as a service to third parties (including internal business units), which might trigger use restrictions?
- Are there alternative permissively-licensed components that could replace the source-available dependency?

#### WCQ010-M5. Open Core Models Creating Tiered Portability Between Open-Source Base and Proprietary Enterprise Features
**Synopsis**: Production relies on an open-core product's proprietary enterprise features, licensed on terms that may not carry to the target.

**Matches when the answer shows**:
- the workload runs open-core software whose production deployment relies on proprietary enterprise features (e.g. security integrations, compliance reporting, advanced access control), AND
- those features' commercial terms are tied to a deployment model or a cloud-specific managed service.

**Not a match**:
- the open-source base alone meets production needs.

**Why this tier**: the base ports; enterprise terms must be renegotiated or replaced (Medium row).

**The agent should ask:**
- Does this workload use any open-core software where the production deployment relies on proprietary enterprise features?
- Which specific enterprise features are in use, and are they available on the target platform under the same commercial terms?
- If the vendor offers a cloud-managed version, is the current licence transferable to a self-hosted deployment on a different cloud?
- Has the team assessed whether the open-source base alone (without enterprise features) would meet production requirements?

#### WCQ010-M6. Cyber Insurance Policies May Treat Configuration Changes as Material Modifications Where Warranty or Consent Clauses Apply
**Synopsis**: The cyber insurance policy treats stated security controls as warranties or needs insurer consent for material change, so migration needs a notification process.

**Matches when the answer shows**:
- the organisation's cyber insurance treats application answers about security controls as warranties OR requires insurer consent for material changes, AND
- the migration may temporarily alter those controls (endpoint detection, MFA, backup and restore, encryption or key management).

**Not a match**:
- no warranty or consent clause — updating representations at renewal is routine.

**Why this tier**: a notification and compensating-controls process, not a block (Medium row).

**The agent should ask:**
- Does the organisation hold cyber insurance, and do the policy application answers reference specific cloud infrastructure or security configurations?
- Does the policy treat those answers as warranties, or does it require insurer consent for material changes to the insured environment?
- Has the insurer been notified of the planned migration, and is there a defined process for updating warranty conditions?
- During the migration transition period, will all stated security controls remain continuously in effect?
- Is the migration timeline aligned with the insurance renewal cycle to minimise exposure?

#### WCQ010-M7. Workforce Skills Gaps Specific to the Target Platform's Requirements
**Synopsis**: The team lacks workload-specific skills on the target platform and needs structured training before migration.

**Matches when the answer shows**:
- the team lacks skills on the specific target platform for this workload (e.g. networking, security, database, identity federation, IaC), AND
- a structured training or hiring programme is needed before execution.

**Not a match**:
- "they've done cloud training" — generic training is not a workload-specific skills match; ask whether they have run production workloads on the target.
- a minor gap closed by standard training — Small row.

**Why this tier**: multi-month readiness before execution, but not a block (Medium row).

**The agent should ask:**
- What specific skills does the team currently have on the target cloud platform — have they operated production workloads there?
- Has a formal skills gap assessment been performed mapping required capabilities against current team expertise?
- Is there a training programme aligned to the migration phases, with skills readiness gates before each phase?
- Are there specific workload components (e.g., networking, security, database) where the skills gap is particularly acute?
- Has the organisation assessed whether to build skills internally, hire, or engage external consultancies, systems integrators or managed service providers — and what is the timeline for each?

#### WCQ010-M8. Institutional Knowledge Gaps and Undocumented Dependencies Blocking Migration Planning
**Synopsis**: Inventory, dependencies and deployment steps live in people's heads or drifted documents, so migration scope cannot be planned reliably.

**Matches when the answer shows**:
- workload inventory, dependency maps, deployment processes or runtime configuration exist only as institutional knowledge or outdated documents, OR key individuals hold knowledge the migration depends on.

**Not a match**:
- inventory from automated discovery with validated documentation.

**Why this tier**: discovery and documentation add time before planning is reliable (Medium row).

**The agent should ask:**
- How was the workload inventory for this migration created — automated discovery tooling, manual documentation, or institutional knowledge?
- Has automated dependency discovery been run for at least two weeks to capture actual runtime communication patterns?
- Are there specific individuals whose departure would make migration of this workload impossible — and is their knowledge documented?
- Are the deployment processes documented accurately enough that a new team member could execute them?
- When was the architecture documentation last validated against the running system?

#### WCQ010-M9. Formal Change Management Approval Requirements in Regulated Financial Services
**Synopsis**: The workload is under financial IT change controls (e.g. SOX), so migration needs change-board approval, risk assessment and audit evidence.

**Matches when the answer shows**:
- the workload affects financial reporting or is under banking IT change management requirements, AND
- the migration must pass formal change advisory board approval, documented risk assessment and preserved audit trails.

**Not a match**:
- a critical function with supervisory exit-plan obligations — WCQ010-L6.

**Why this tier**: governance adds months, but does not block (Medium row).

**The agent should ask:**
- Is this workload subject to financial regulatory IT change management requirements (SOX, banking supervision, or equivalent)?
- Has the change advisory board been engaged on the migration as a material IT change?
- What audit evidence must be preserved throughout the migration — and is the tooling in place to capture it on both source and target platforms?
- Is there a precedent in the organisation for migrating a similarly regulated workload, and what governance timeline was required?

### Small Constraints
#### WCQ010-S1. Enterprise Operating System Cloud Provider Certification Programmes
**Synopsis**: The OS vendor certifies cloud providers; the target already holds certification for the distribution and version, so this is a confirmation.

**Matches when the answer shows**:
- the workload runs an enterprise OS distribution whose vendor certifies cloud providers, AND
- the answer states the target provider is already certified for that distribution and version.

**Not a match**:
- a smaller or regional target provider without certification — ask the vendor's support status for it.
- enterprise application certification on specific instance types — WCQ010-L2.

**Why this tier**: confirming an existing certification is routine (Small row).

**The agent should ask:**
- Is the target cloud provider certified by the OS vendor for the specific distribution and version this workload runs?
- If migrating to a smaller or regional cloud provider, has the OS vendor's support status been confirmed for that provider?

#### WCQ010-S2. Copyleft Licence Obligations Triggered by Changes in Cloud Deployment Model
**Synopsis**: A deployment-model change may trigger copyleft obligations (including network-interaction variants), resolved by legal review and source disclosure.

**Matches when the answer shows**:
- the workload includes copyleft-licensed components, AND
- the deployment-model change may trigger obligations (e.g. exposing components to external network users), addressed by legal review with no architectural change.

**Not a match**:
- source-available licences with use restrictions — WCQ010-M4.

**Why this tier**: a legal compliance review, not a redesign (Small row).

**The agent should ask:**
- Does this workload include components under copyleft licences (including stronger variants that cover network interaction)?
- Will the deployment model change during migration in a way that exposes copyleft-licensed components to external network users?
- Has the legal team reviewed copyleft compliance obligations for the target deployment model?
