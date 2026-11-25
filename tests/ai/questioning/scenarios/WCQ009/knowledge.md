# WCQ009: No Source Access

## Question
Does the workload include components where you lack access to the source code?

## Question Goal
Determines whether closed-source components create placement constraints. Covers COTS software certified for one provider, proprietary binaries, vendor-managed appliances, enterprise software with provider-specific deployment models, and SaaS consumed via standard APIs. This question identifies hard boundaries on what can and cannot be migrated.

## Scope
**Covers**: COTS software certified for only one cloud provider, proprietary binaries with platform-specific dependencies, vendor-managed appliances tied to one provider's infrastructure, enterprise software with provider-specific deployment models, SaaS consumed via standard APIs (portable interface), SaaS with proprietary data export limitations, vendor support constraints on multi-platform deployments.
**Does not cover**: Licensing restrictions on modification (WCQ010 — that question covers what happens when you HAVE source but can't legally/practically change it), skills gaps or technical debt (WCQ010), general architecture portability patterns (WCQ001-008), cloud-native managed service lock-in (other WCQ questions), open-core licensing models (WCQ010), data gravity (Data Gravity section), container portability as a general topic.

## Severity Test

**This question measures**: how much the absence of source code access constrains the workload's ability to be modified, ported, or replaced when placement changes

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Closed-source components are core to the workload AND no supported path exists to run them on a different provider — e.g. vendor certification excludes target platforms, compiled artifacts are silicon-specific and unreconstructable, or proprietary data models have no usable export. | ALL of: (1) the answer names specific closed-source software or platforms; AND (2) states ANY ONE of: the vendor does not support, certify or offer the component on other providers; compiled artifacts cannot be rebuilt (no retained source or weights); proprietary data cannot be extracted in usable form. | a high-availability feature the workload needs is unsupported elsewhere; models or data cannot be exported at all. | source, weights or a usable export are retained. |
| **Medium** | Closed-source components exist but can run on other providers with rebuild effort — e.g. marketplace redeployment, licensing restructuring, switching to the vendor's equivalent offering on the target provider, or recompiling/re-exporting when source, weights, or a usable export are retained. | ALL of: (1) the answer identifies closed-source dependencies; AND (2) indicates the software is available on other providers (different marketplace, different licensing terms, vendor-managed deployment) but deployment automation, configuration or commercial terms must be reworked — OR that a usable export exists but requires ETL or mapping work. | much automation around the current deployment; dual tenancy with the vendor's own cloud. | the same offering is listed on the target marketplace. |
| **Small** | Closed-source components are consumed through standard interfaces (APIs, standard protocols) or the organisation has full source access to all tightly-coupled components, making the closed-source layer a replaceable integration point. | ANY ONE of: (1) closed-source components are accessed via standard APIs with adequate data portability; (2) only loosely-coupled SaaS or utility services lack source access while core application code is fully owned. A vendor's "multicloud support" or running on VMs does not on its own establish this tier: certification and feature support decide placement. | many provider SDK call sites in owned code. | calls are already behind abstractions. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ009-ORG-L1. Contoso Core Trading database: closed-source engine with clustering unsupported off the vendor's cloud
**Synopsis**: Contoso's Core Trading database runs a closed-source engine whose HA clustering the vendor supports on no third-party cloud.

**Matches when the answer shows**:
- the answer names the Core Trading database (Contoso's trading database).

**What the organisation knows**:
- The workload runs a closed-source enterprise database from a vendor whose certification policy explicitly excludes competing clouds, and it depends on the vendor's real-time clustering feature for high availability — a feature the vendor states is unsupported on all third-party clouds with no exceptions.
- Contoso has no source access to the engine; the only vendor-sanctioned multicloud option is the vendor's "cloud within a cloud" model, which keeps the database control plane with the original vendor and requires maintaining a separate vendor cloud tenancy.
- A prior portability assessment concluded there is no supported path to run the same clustered architecture on the azure or gcp targets — migration would mean re-architecting high availability entirely or adopting the vendor's cloud-in-cloud deployment.

**Not a match**:
- a database the answer does not name as the Core Trading database — it is not unequivocally this workload.

**Why this tier**: a closed-source engine and uncertified clustering feature with no supported path on other providers (Large row).

## External Knowledge

### Large Constraints
#### WCQ009-L1. Enterprise software vendor has not certified its database products on competing cloud platforms
**Synopsis**: The workload runs a closed-source enterprise database whose vendor certifies only its own cloud, or uses a feature it supports nowhere else.

**Matches when the answer shows**:
- the workload runs a closed-source enterprise database whose vendor's certification policy excludes competing clouds, OR it uses a high-availability feature (e.g. real-time clustering) the vendor does not support on any third-party cloud.

**Not a match**:
- the licensing cost of that database on other providers — DPQ_C001.
- the vendor's own cloud-in-cloud model for its wider SaaS — WCQ009-M4.

**Why this tier**: with the feature unsupported elsewhere there is no supported path; HA must be re-architected or the vendor's cloud-in-cloud adopted.

**The agent should ask:**
- Does the workload run an enterprise database where the vendor's certification policy distinguishes between its own cloud and competing clouds?
- Does the workload use high-availability features (e.g. real-time clustering) that the database vendor explicitly does not support on third-party clouds?
- Has the organisation experienced a support escalation where the vendor refused to investigate because the workload was running on a non-certified platform?
- Is the organisation already using or considering the vendor's "cloud within a cloud" deployment model, and do they understand this requires maintaining a separate cloud tenancy?
- What is the contractual support tier, and does it include provisions for running on specific cloud platforms?

---

#### WCQ009-L2. Workloads compiled for provider-specific AI accelerator silicon
**Synopsis**: The workload's ML models exist only as artifacts compiled for a provider's AI accelerator, with no retained source, weights or kernel code.

**Matches when the answer shows**:
- models are compiled for a provider-specific AI accelerator AND only the compiled artifacts are retained (no model definition, weights, compiler inputs or kernel source), OR proprietary kernels must be redeveloped from scratch.

**Not a match**:
- source, weights and kernel code retained — recompiling is adaptation (Medium).
- accelerator dependency in owned code — WCQ001-L1.

**Why this tier**: unreconstructable compiled artifacts have no supported path to another target.

**The agent should ask:**
- Has the workload been compiled for a provider-specific AI accelerator (as opposed to standard GPUs available across providers)?
- Do you retain the original model definition, trained weights, compiler inputs, and all custom kernel source — or only the compiled artifact?
- Are there custom kernels or operator implementations written specifically for the provider's accelerator SDK?
- What proportion of the ML pipeline is tied to the provider's compilation toolchain versus standard framework code?
- Does the organisation have the ML engineering capacity to recompile and validate models for a different accelerator target?
- Are inference latency or throughput requirements calibrated to the specific accelerator's performance characteristics?

---

#### WCQ009-L3. COTS software with provider-specific instance-level certification requirements
**Synopsis**: The workload runs enterprise COTS certified per provider and instance type, and the needed configuration is not certified on the target.

**Matches when the answer shows**:
- an enterprise application platform with a per-provider, per-instance certification matrix runs the workload, AND the needed instance or scale-up configuration is not certified on the target, OR the answer states that a vendor-managed offering fixes the cloud provider for the contract term.

**Not a match**:
- an equivalent certified instance already validated on the target — Medium.
- a vendor-managed offering with no stated cloud provider commitment — ask what the contract says about switching.

**Why this tier**: certification gaps or a fixed cloud provider mean renegotiation and re-validation of the whole deployment.

**The agent should ask:**
- Does the workload run on an enterprise application platform that maintains a per-provider, per-instance-type certification matrix?
- What specific instance type is the workload running on, and has an equivalent certified instance already been validated on the target provider?
- Is the workload deployed through the vendor's managed cloud offering (e.g. a vendor-managed ERP service), and if so, which cloud provider was selected at contract signing?
- How much contract term remains, and what are the commercial implications of switching cloud providers within the managed offering?
- Are there scale-up requirements (very large memory) where certification gaps between providers exist?

---

#### WCQ009-L4. SaaS platforms with proprietary data models and restricted export capabilities
**Synopsis**: The workload's SaaS holds years of proprietary data model customisation or embedded models with no usable export.

**Matches when the answer shows**:
- a SaaS platform holds heavily customised proprietary data models, automation, AI models or governance configuration, AND no usable export preserves relationships, history or workflow semantics.

**Not a match**:
- a usable export that needs ETL and mapping — Medium.
- an export button that exists but has not been tested — ask whether the export is usable.

**Why this tier**: with no usable export, the data and its meaning are reconstructed from scratch.

**The agent should ask:**
- Does the SaaS platform provide data export in a standard, machine-readable format with full relational context?
- What customisation has been applied to the data model (custom objects, fields, relationships, workflows)?
- Has the organisation tested data export and reimport — not just whether export exists, but whether the exported data is usable?
- Are there rate limits, volume caps, or contractual restrictions on data export?
- Does the platform embed AI models, automation rules, or governance configurations that are not included in data exports?
- Does the contract include explicit data portability and exit terms covering format, timeline, and completeness?

---

### Medium Constraints
#### WCQ009-M1. Network security vendors building provider-specific managed services (not portable appliances)
**Synopsis**: The workload's network security vendor runs as a provider-specific managed service rather than a portable virtual appliance.

**Matches when the answer shows**:
- network security is consumed as a vendor's provider-specific managed service (separate SKU per cloud), with automation built around it.

**Not a match**:
- a self-managed virtual appliance — portable deployment.
- network topology itself — WCQ005.

**Why this tier**: policy intent transfers; deployment, APIs and runbooks are rebuilt for the target service — or an alternative, if none exists there.

**The agent should ask:**
- Are network security appliances deployed as provider-specific managed services, or as self-managed virtual appliances?
- Confirm whether an equivalent managed service exists on the target provider.
- How much automation (infrastructure-as-code, API-driven policy management) has been built around the current managed service?
- Are security policies documented in a vendor-neutral format, or only as provider-specific configurations?
- Would the organisation need to recertify or re-audit the security architecture after migration?

---

#### WCQ009-M2. Marketplace-deployed software that cannot be exported as machine images
**Synopsis**: The workload's closed-source software was deployed from a provider marketplace and must be re-purchased and redeployed elsewhere.

**Matches when the answer shows**:
- closed-source software was deployed from the provider's marketplace image or managed application, AND it is listed on the target marketplace.

**Not a match**:
- the vendor not listed on the target marketplace — that has no supported path (Large gate).
- marketplace commercial coupling (drawdown, private offers) — DPQ_D007.

**Why this tier**: re-licensing and redeployment, not image transfer.

**The agent should ask:**
- Was the software deployed from the cloud provider's marketplace, or installed from vendor-supplied media?
- Is the software available on the target provider's marketplace?
- Does the current provider's marketplace tooling impose export restrictions on the deployed image, and does this actually block migration or only the specific export mechanism?
- How much deployment automation (infrastructure-as-code templates, auto-scaling configurations) is built around the marketplace deployment?
- Are there licensing implications of re-purchasing through a different marketplace (committed spend credits, enterprise discount programmes)?
- Does the deployed image contain custom configuration or data that would be lost if redeploying from a fresh marketplace image?

---

#### WCQ009-M3. Software vendor licensing that imposes provider-specific cost structures
**Synopsis**: The workload's closed-source software costs differently by provider under the vendor's "Listed Provider" licensing.

**Matches when the answer shows**:
- the vendor's licensing classifies providers differently, so moving changes cost or needs dedicated hosts, or the vendor's licence terms bar some clouds outright (including licences held through a hosting or outsourcing company, such as SPLA).

**Not a match**:
- licence restrictions as such — DPQ_C001 / DPQ_C002.

**Why this tier**: commercial friction — re-evaluate the licensing model and financial case, not a binary blocker.

**The agent should ask:**
- Does the workload use software from a vendor that classifies specific cloud providers differently for licensing purposes?
- Is the workload currently benefiting from licensing advantages specific to the current cloud provider?
- Would migration to a different provider require dedicated host infrastructure to maintain licensing compliance?
- What is the financial impact of the licensing differential — is it material to the workload's total cost of ownership?
- Do the software vendor's licence terms bar deployment on certain clouds, including any licence held through a hosting or outsourcing company (such as SPLA)?

---

#### WCQ009-M4. Enterprise SaaS running exclusively on the vendor's own cloud infrastructure
**Synopsis**: The workload's enterprise SaaS runs only on the vendor's own cloud, offering other providers through a cloud-in-cloud model.

**Matches when the answer shows**:
- an enterprise SaaS runs on the vendor's own cloud, AND using it "on" another provider means a cloud-in-cloud deployment with a tenancy on the vendor's cloud.

**Not a match**:
- a database HA feature unsupported elsewhere — WCQ009-L1.

**Why this tier**: a supported path exists but needs new infrastructure, tenancy and certification checks.

**The agent should ask:**
- Is the enterprise SaaS running exclusively on the vendor's own cloud infrastructure?
- Does the vendor offer deployment options on other cloud providers, and if so, is it native deployment or a "cloud-in-cloud" model?
- Would adopting a multicloud deployment model require establishing a new cloud tenancy with the SaaS vendor's own cloud?
- What certification tiers are available on each cloud provider the vendor supports, and do they meet the workload's availability requirements?
- Is the organisation consuming the SaaS through standard APIs (making the underlying infrastructure less relevant), or does it depend on infrastructure-level integration?

---

### Small Constraints
#### WCQ009-S1. SaaS consumed via standard APIs with adequate data portability provisions
**Synopsis**: The workload consumes closed-source SaaS through standard APIs with complete, machine-readable data export.

**Matches when the answer shows**:
- SaaS is consumed through standard APIs (REST, GraphQL, standard protocols) AND data export is complete and machine-readable (verified or contractual).

**Not a match**:
- integrations built on proprietary SDKs, or an untested export.

**Why this tier**: verifying export, reimporting and updating endpoints follow an established path.

**The agent should ask:**
- Does the SaaS platform expose standard API interfaces, or are integrations built on proprietary SDKs?
- Has the organisation verified that data export produces complete, machine-readable output — not just that an export button exists?
- Does the workload serve EU customers specifically, and has the organisation confirmed its rights and obligations under the EU Data Act apply to its specific contractual and jurisdictional situation?
- Are there contractual data portability terms in place, or is the organisation relying on the vendor's voluntary export capabilities?

---

#### WCQ009-S2. Provider-embedded SDK calls in application code where source access exists
**Synopsis**: The organisation owns the source code; only embedded provider SDK calls must be replaced behind interfaces.

**Matches when the answer shows**:
- the organisation has full source access to the components that call provider SDKs (storage, configuration, secrets, logging, metrics, retries).

**Not a match**:
- components without source access — Medium or Large.

**Why this tier**: replacing SDK calls behind interfaces is a documented pattern, varying with packaging and native libraries.

**The agent should ask:**
- Does the organisation have full source code access for the application components that contain provider SDK calls?
- Has the team quantified the number and distribution of provider-specific SDK call sites?
- Are provider SDK calls concentrated in a few modules, or scattered throughout the codebase?
- Has the application already introduced abstraction layers (interfaces, adapters) over provider services, or are SDK calls made directly?
- Note: if the organisation does NOT have source code access, this constraint escalates — but source code access itself is the question this assessment covers.
