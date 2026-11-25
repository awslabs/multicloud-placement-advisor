# DPQ_D009: Compliance Exclusivity

## Question
Does the workload have compliance or controls requirements that can only be met or evidenced by a provider?

## Question Goal
Identifies provider-specific compliance certifications or security controls that are mandatory for the workload. Determines whether the workload requires specific compliance frameworks, audit capabilities, or security controls that only one provider can evidence or deliver.

## Scope
**Covers**: Compliance frameworks where only one provider holds certification (FedRAMP, HIPAA BAA, PCI-DSS attestation), provider-specific security controls required by compliance frameworks, audit logging and compliance reporting capabilities exclusive to one provider, data protection controls (DLP, classification, encryption) available only on one platform, compliance automation and continuous monitoring tools unique to one provider, government security clearances and classifications, specialised audit frameworks and evidence generation.
**Does not cover**: Regulatory mandates from government or industry bodies (DPQ_D001 — that covers regulatory mandates, this covers compliance controls and evidence), security implementation portability (WCQ006), data residency requirements (DPQ_G002), commercial SLA guarantees (DPQ_C006), governance controls built internally by the BU (DPQ_O004), general observability and audit logging format portability (WCQ007).

## Severity Test

**This question measures**: How strongly the workload's compliance posture is anchored to THIS provider's controls or evidence chain, judged by how hard it would be to re-establish elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload's compliance posture is deeply anchored to THIS provider and cannot be replicated without full re-accreditation — classified-environment accreditation on this provider, accumulated compliance automation with non-portable policy artefacts, or a formal certification evidence chain that would have to be regenerated from scratch and re-accredited (taking months or years) to move. | ALL of: (1) the answer names THIS provider; AND (2) identifies a compliance control, certification scope or evidence chain the workload relies on that is native to this provider (e.g. classified cloud accreditation, provider-native compliance automation with extensive custom rules, audit evidence tied to this provider's tools, or a provider-exclusive key-access control a contract mandates); AND (3) indicates moving would require full re-certification. | the sponsoring agency authorised only this provider for the scope; hundreds of custom rules and exemptions. | a meaningful share of evidence is customer-held and reusable. |
| **Medium** | The workload is built on THIS provider's specific compliance implementation: the framework is broadly available, but the certification scope, attestation mechanism or control implementation the workload relies on is this provider's and would need significant adaptation — re-scoping services, re-architecting attestation or key management, or partially rebuilding audit evidence — to re-establish on another provider. | ALL of: (1) the answer names THIS provider; AND (2) identifies a compliance capability the workload relies on that is this provider's specific implementation (narrower scope elsewhere, different attestation or key-management architecture, provider-specific control implementations); AND (3) it must be adapted or rebuilt to move. | several such implementations; an audit cycle falls inside the migration. | one service needs re-scoping. |
| **Small** | The workload's compliance posture is only loosely anchored to THIS provider: it rests on frameworks held broadly and the differences are operational — report portals, scan cadence, enforcement timing, agreement re-execution — needing reconfiguration rather than re-architecture. | ANY ONE of: (1) the answer references compliance frameworks common across providers (e.g. PCI-DSS, SOC 2, ISO 27001, HIPAA BAA) without identifying anything native to THIS provider; (2) describes differences limited to how compliance is monitored, reported or accessed. Holding a broadly-held certification does not on its own anchor the workload: the automation and evidence built on it may. | many agreements to re-execute. | one portal to learn. |

The answer is **sufficient** when it meets one tier's resolution criterion AND states:
- **What anchors it to this provider:** WHETHER the compliance posture rests on a control or evidence chain native to THIS provider (and would need re-accreditation or rebuilding to move), OR it is this provider's specific implementation of a broadly-available framework, OR it rests on frameworks held broadly with only operational differences. Naming the specific control, certification scope or evidence chain is a complete answer.

## Organisational Knowledge

### Large Constraints
#### DPQ_D009-ORG-L1. Contoso Federal Programs BU case management: AWS classified region and AWS-native compliance automation
**Synopsis**: Contoso's Federal Programs BU case management is accredited in an "AWS" classified region and runs AWS-native compliance automation.

**Matches when the answer shows**:
- the answer names the Federal Programs BU, or its case-management workload together with that BU.

**What the organisation knows**:
- The workload is accredited to operate in AWS's classified, air-gapped cloud region, and its sponsoring agency has authorised that specific AWS offering for the required classification level. Several managed services the workload depends on have no equivalent in any other provider's classified environment.
- Continuous compliance is run on AWS-native compliance automation: hundreds of provider-specific policy rules, control mappings, and remediation automations accumulated over years, plus a non-portable evidence chain (historical compliance scores, exemption records, audit trails).
- A prior assessment concluded that migrating would require full re-architecture, re-accreditation through the sponsoring agency (months to years), and rebuilding the entire compliance automation stack and evidence chain from scratch.

**Not a match**:
- a workload or BU the answer does not name as the Federal Programs BU's — it is not unequivocally this workload.

**Why this tier**: classified-region accreditation and AWS-native compliance automation with its evidence chain (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D009-L1. Classified workload compliance environments limit provider choice to two or three platforms
**Synopsis**: The workload is accredited in a provider's classified, air-gapped cloud environment, with services and sponsoring-agency authorisation specific to it.

**Matches when the answer shows**:
- the workload operates at, or needs authorisation for, a government classification level (e.g. IL5/IL6, Secret, Top Secret) in a provider's classified cloud environment, AND its accreditation or the services it uses are specific to that provider's classified offering.

**Not a match**:
- a non-classified government region — DPQ_D001.
- the classification requirement with no service or authorisation tie to one provider — ask which services and which authorisation.

**Why this tier**: classified environments are architecturally distinct with narrower, different service scopes; moving needs re-architecture and re-accreditation through the sponsoring agency.

**The agent should ask:**
- Does the workload operate at or require authorisation for government classification levels (e.g., IL4, IL5, IL6, Secret, Top Secret)?
- If classified, which specific services does the workload consume in the classified environment? Are those services available at the required classification level on alternative providers?
- Is the workload's accreditation tied to the current provider's specific classified cloud offering?
- What is the sponsoring agency's timeline and process for re-accreditation if the workload were to migrate?

---

#### DPQ_D009-L2. Compliance automation built on provider-native tools creates hundreds of non-portable policy artefacts
**Synopsis**: The workload's continuous compliance runs on provider-native tools with hundreds of rules, mappings, exemptions and an evidence history.

**Matches when the answer shows**:
- continuous compliance monitoring uses the provider's native compliance tools (conformance packs, regulatory initiatives, organisation policies), with rules, control mappings, remediations, exemptions or attestation history built on them, AND moving would require rebuilding that compliance state and re-certifying.

**Not a match**:
- compliance monitoring in multi-cloud third-party tooling — the rules move with the tool (Medium or Small row).
- the BU's own governance controls as an organisational investment — DPQ_O004.

**Why this tier**: policy languages, resource types and evaluation engines differ; the automation and compliance state are rebuilt from the ground up.

**The agent should ask:**
- Has the organisation implemented continuous compliance monitoring using the current provider's native compliance tools?
- How many compliance frameworks are monitored through provider-native automation?
- What is the volume of custom rules, exemptions, and manual attestations accumulated in the current compliance tooling?
- Does the organisation have compliance-as-code artefacts (conformance packs, policy initiatives, organisation policies) committed to version control?
- Has the organisation invested in third-party multi-cloud compliance tools, or is all compliance monitoring provider-native?

---

### Medium Constraints
#### DPQ_D009-M1. Provider-specific compliance certifications that narrow provider choice for specialised workloads
**Synopsis**: The workload needs a specialised certification or a service inside a certification scope that only some providers cover.

**Matches when the answer shows**:
- the workload needs a specialised certification (e.g. PCI PIN/P2PE with a managed payment-HSM service, a niche data-protection code, regulator filing capability), OR a specific service that is in scope of a certification on one provider but not on others.

**Not a match**:
- broadly held certifications for the services in use — Small.
- a regulatory mandate that names a required certification — DPQ_D001.

**Why this tier**: the workload is adapted to a different certified service portfolio — difficult but documented.

**The agent should ask:**
- Does the workload require any payment-specific compliance beyond basic PCI-DSS (PCI PIN, PCI P2PE, PCI 3DS)? If so, does it require a fully managed payment-HSM service, or can it operate with a customer-managed HSM path?
- Does the workload require compliance certifications that are held by only one or two providers (e.g., specific data protection codes of conduct, financial regulatory filing capabilities)?
- Which specific services does the workload use, and are those services within the compliance scope on alternative providers?
- Has the organisation verified that the target provider's compliance scope covers all services the workload requires, not just the provider's general certification?

---

#### DPQ_D009-M2. Confidential computing attestation mechanisms are non-portable between providers
**Synopsis**: The workload relies on hardware-attested confidential computing whose attestation service differs by provider.

**Matches when the answer shows**:
- the workload uses confidential computing, secure enclaves or hardware attestation, with attestation verification in application code or required by compliance or contract.

**Not a match**:
- encryption at rest or in transit only.

**Why this tier**: equivalent capabilities exist; the application is adapted to a different attestation service and isolation model.

**The agent should ask:**
- Does the workload use confidential computing, secure enclaves, or hardware-based attestation?
- Are attestation verification checks embedded in application code?
- Does a compliance framework or customer contract mandate hardware-attested execution?
- Would the workload need to maintain attestation compatibility across providers (e.g., a multicloud deployment)?

---

#### DPQ_D009-M3. Sensitivity labelling and data classification systems create ecosystem-level lock-in
**Synopsis**: The workload's data classification uses a provider-native labelling system with custom detectors and label-driven enforcement.

**Matches when the answer shows**:
- provider-native data classification or sensitivity labelling is in use, with custom detectors, label hierarchies or labels that drive encryption or access decisions.

**Not a match**:
- DLP and classification as a workload security implementation — WCQ006.

**Why this tier**: no label portability standard exists; labels, detectors and rules are re-implemented.

**The agent should ask:**
- Has the organisation implemented provider-native data classification or sensitivity labelling?
- How extensive is the classification policy — how many custom detectors, label categories, and policy rules exist?
- Do sensitivity labels enforce encryption or access control decisions (not just classification)?
- Does the labelling system span beyond cloud infrastructure into productivity tools or endpoints?

---

#### DPQ_D009-M4. External key management architectures differ fundamentally between providers
**Synopsis**: Compliance requires keys held outside the provider (hold-your-own-key), integrated through that provider's external key architecture.

**Matches when the answer shows**:
- the workload uses external key management or key sovereignty, integrated through the provider's specific external-key architecture (double encryption, direct calls to the external key manager).

**Not a match**:
- a mandated justification-based key-access control that no other provider can provide — that meets the Large gate.
- key management as security design in general — WCQ006.

**Why this tier**: external key management exists on several providers; integration and encryption architecture are adapted.

**The agent should ask:**
- Does the workload use external key management (hold-your-own-key, key sovereignty)?
- Do compliance requirements mandate visibility into or control over why the provider accesses encryption keys? If so, is this mandate contractual or regulatory, and is an equivalent control achievable on another provider?
- Which external key manager is in use, and does it support connectors for multiple cloud providers?
- Is the encryption architecture dependent on provider-specific double-encryption or direct-call-to-external-key patterns?

---

#### DPQ_D009-M5. Re-accreditation and audit evidence regeneration after migration
**Synopsis**: The workload's formal certification evidence is tied to the current provider and needs reassessment and partial rebuild on migration.

**Matches when the answer shows**:
- the workload holds formal certifications (e.g. PCI-DSS, SOC 2, HITRUST, FedRAMP) whose evidence is held in provider tools, AND moving would trigger a new assessment scope or cycle.

**Not a match**:
- an evidence chain so provider-locked that no reusable evidence exists and the target cannot certify at all — that meets the Large gate.

**Why this tier**: a migration reassessment and audit cycle taking months; provider attestation reports cover only that provider and cannot demonstrate compliance on another, while narratives, risk assessments and exported logs are reusable.

**The agent should ask:**
- Which formal compliance certifications does the workload currently hold (PCI-DSS, SOC 2, HITRUST, FedRAMP)?
- When is the next scheduled audit cycle? Would a migration align with or disrupt this cycle?
- Is the audit evidence chain (findings, logs, configuration snapshots, exemption records) entirely stored in provider-native tools, or is a meaningful portion (control narratives, risk assessments, exported logs) reusable?
- What provider-exclusive capability, if any, does the target provider lack that would prevent the workload from completing certification there at all?
- Has the organisation's QSA or auditor expressed any opinion on the portability of the current evidence package?
- What is the contractual or regulatory consequence of a gap in certification during migration?

---

### Small Constraints
#### DPQ_D009-S1. Provider compliance report portability through emerging machine-readable standards
**Synopsis**: Machine-readable compliance documentation (OSCAL) is emerging but unevenly adopted and not yet mandatory.

**Matches when the answer shows**:
- the workload's compliance process consumes or produces machine-readable compliance packages, or is subject to the proposed federal requirement for them.

**Not a match**:
- compliance automation pipelines that depend on one provider's tools — DPQ_D009-L2.

**Why this tier**: the standard and tooling exist; adoption follows an established path.

**The agent should ask:**
- Is the organisation subject to the federal compliance framework that has proposed mandating machine-readable packages (RFC-0024)?
- Does the current provider publish compliance documentation in machine-readable formats?
- Has the organisation invested in tooling that can consume or produce machine-readable compliance data?

---

#### DPQ_D009-S2. Provider compliance report and attestation access mechanisms differ but are functionally equivalent
**Synopsis**: The workload needs only compliance reports and agreements (e.g. a HIPAA BAA) that every major provider offers through its own portal.

**Matches when the answer shows**:
- the concern is accessing compliance reports or re-executing agreements (BAAs, DPAs) on another provider.

**Not a match**:
- an agreement or report that the target does not offer for a service the workload uses — Medium.

**Why this tier**: documented procedures on every major provider.

**The agent should ask:**
- Which compliance agreements (BAAs, DPAs, NDAs for compliance reports) are currently in place with the current provider?
- Are there contractual timelines or dependencies on these agreements that would be disrupted by a provider change?
- Does the target provider offer the required agreement or report for every service the workload uses, not just for the provider in general?

---

#### DPQ_D009-S3. Compliance monitoring scan cadences and enforcement models vary between providers
**Synopsis**: Compliance monitoring cadence and enforcement (change-triggered vs periodic, preventive vs detective) differ operationally by provider.

**Matches when the answer shows**:
- the concern is evaluation cadence or enforcement model of compliance monitoring.

**Not a match**:
- hundreds of custom rules with evidence history — DPQ_D009-L2.

**Why this tier**: reconfiguration, not re-architecture.

**The agent should ask:**
- Does the organisation depend on real-time (change-triggered) compliance evaluation, or is periodic batch scanning sufficient?
- Are preventive controls (deny non-compliant resource creation) in use, or is the model detective-only?
- What remediation automation is in place, and how tightly is it coupled to provider-native event systems?
