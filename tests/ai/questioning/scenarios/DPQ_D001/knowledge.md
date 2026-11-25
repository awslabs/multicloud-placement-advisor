# DPQ_D001: Regulatory Exclusivity

## Question
Does the workload have regulatory requirements which can only be met or evidenced by a provider?

## Question Goal
Identifies provider-specific regulatory approvals or certifications that mandate provider selection. Determines whether the workload operates under regulatory frameworks where only one provider holds the necessary authorisations, accreditations, or government approvals.

## Scope
**Covers**: FedRAMP High or Moderate authorisation exclusive to certain providers, government-specific cloud regions with restricted provider access (GovCloud, sovereign clouds), industry-specific regulatory approvals held by only one provider, data sovereignty frameworks requiring specific provider certifications, HIPAA, PCI-DSS, or SOC certifications where evidence availability differs by provider, regional regulatory approvals (e.g., IRAP, C5, MTCS) with limited provider coverage, regulatory requirements for specific audit trail or evidence formats.
**Does not cover**: Compliance controls and security frameworks (DPQ_D009 — that covers controls, this covers regulatory mandates), data residency driven by geography rather than regulation (DPQ_G002), general security implementation (WCQ006), commercial SLA guarantees (DPQ_C006), industry expertise without regulatory implications (DPQ_D003), licensing restrictions (DPQ_C001).

## Severity Test

**This question measures**: How strongly a regulatory requirement ties the workload to THIS provider's authorisation, judged by where the requirement comes from and how hard it is to re-qualify elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | An EXTERNAL mandate binds the workload to THIS provider's authorisation: a law, a regulator, a government authorisation, or a binding customer or public-sector contract requires an authorisation, accreditation or sovereign region that THIS provider holds for the services the workload uses. Moving providers would violate the law or lose the authorisation. The mandate is external and cannot be revisited. | ALL of: (1) the answer names the specific mandate (e.g., SecNumCloud, GovCloud citizenship requirement, FedRAMP High for a service authorised on THIS provider); AND (2) names the law, regulator, government authorisation, or binding contract that requires it (naming a certification the workload "needs" is not enough); AND (3) states that THIS provider's authorisation is what the workload depends on. | the mandate's criteria exclude providers outright (e.g. by ownership or jurisdiction); qualification elsewhere takes years; many services sit inside the authorisation. | another qualified provider exists but holds a narrower service scope. |
| **Medium** | The workload is built on THIS provider's specific certification scope or evidence chain: the framework is broadly available, but the in-scope services, attestation or audit evidence the workload relies on are this provider's, and moving would require service-level re-verification or rebuilding compliance evidence on the target. No external law forces this provider — it is where the certified implementation currently sits. | ALL of: (1) the answer names the regulatory framework (e.g., BSI C5, HDS, IRAP PROTECTED, K-ISMS-P); AND (2) states that the in-scope services or compliance evidence the workload relies on are THIS provider's and would need re-verification or rebuilding to move. | many in-scope services must be re-verified; an audit cycle would show an evidence gap. | one or two services; evidence is mostly customer-controlled records. |
| **Small** | The requirement ties the workload only loosely to THIS provider: the certification is held equivalently elsewhere, or the requirement is voluntary (codes of conduct, optional certifications) and non-adherence can be met with alternative evidence. No external mandate and no re-qualification effort. | ALL of: (1) the answer names a certification or code of conduct (e.g., PCI DSS Level 1, EU Cloud Code of Conduct); AND (2) states that the requirement is voluntary or that equivalent certification is readily available, with no law, regulator or binding contract forcing THIS provider. | customers or other organisations it holds a contractual obligation to (for example a client's supplier-assurance terms, a procurement framework or a prime contractor) expect the code or certification contractually. | every candidate provider holds it at the same level. |

The answer is **sufficient** when it meets one tier's resolution criterion AND states:
- **Source of the requirement:** WHETHER a law, a regulator, a government authorisation, or a binding customer or public-sector contract or tender requires it, OR it is the provider's current certified implementation, OR it was adopted voluntarily. "Required under <a named law, regulation, regulator or contract>" is a complete answer.

## Organisational Knowledge

### Large Constraints
#### DPQ_D001-ORG-L1. Fabrikam Sovereign Records platform: legal sovereign mandate met only by AWS
**Synopsis**: Fabrikam's Sovereign Records platform is bound by a legal sovereign mandate that only "AWS" qualifies for, for the services in use.

**Matches when the answer shows**:
- the answer names the Sovereign Records platform (Fabrikam's platform for government-classified sensitive data).

**What the organisation knows**:
- The platform processes data that a national government classifies as sensitive, and that classification carries a legal mandate requiring a sovereign security qualification with immunity from extraterritorial law. Only AWS (a domestically controlled sovereign offering) holds that qualification for the specific services the platform uses.
- A past procurement review concluded that no other candidate provider can directly qualify under the mandate, because their ownership and legal jurisdiction fail the sovereignty criteria regardless of technical controls, and the qualification process takes years.
- Legal has confirmed that placing this workload on a non-qualified provider would breach the governing statute, not merely a conformance policy.

**Not a match**:
- a platform the answer does not name as the Sovereign Records platform (e.g. "our records platform") — it is not unequivocally this platform.
- other Fabrikam workloads.

**Why this tier**: a legal sovereign mandate structurally excludes all providers except AWS for the services in use (Large row).

## External Knowledge

### Large Constraints
#### DPQ_D001-L1. Sovereign security qualification mandates that exclude foreign-headquartered providers
**Synopsis**: A legal sovereign security qualification mandate (e.g. immunity from extraterritorial law) excludes providers by ownership or jurisdiction.

**Matches when the answer shows**:
- the workload handles data a national government classifies as sensitive, AND a law, regulator or government authorisation mandates a sovereign security qualification for it (e.g. SecNumCloud-style qualification requiring immunity from extraterritorial law), AND
- the qualification's criteria assess the provider's ownership or legal jurisdiction, so some providers cannot qualify whatever their technical controls.

**Not a match**:
- data residency driven by geography only — DPQ_G002.
- a national certification with no ownership or jurisdiction criteria — DPQ_D001-M2 / -M3.
- sovereignty as policy or doctrine rather than law — ask whether it is law and when it is enforced.

**Why this tier**: where the mandate carries force of law, placement on a non-qualified provider is illegal and qualifying elsewhere takes years (Large row).

**The agent should ask:**
- Does the workload process data classified as sensitive by a national government that mandates sovereign security qualifications?
- Is the workload subject to a specific sovereign qualification mandate (e.g., SecNumCloud in France, or emerging EU-wide requirements)?
- Has the organisation evaluated whether a joint-venture or locally operated sovereign cloud offering meets its needs, or does it require direct cloud provider access?
- Is the sovereign mandate currently law, or policy/doctrine that could change? What is the enforcement timeline?
- If the workload is on a provider that cannot directly qualify, has the organisation assessed the timeline and cost of migrating to a qualified provider?

#### DPQ_D001-L2. Government-isolated cloud regions with citizenship-restricted access and separate infrastructure partitions
**Synopsis**: The workload runs in an isolated government cloud partition (separate identity namespace, citizenship-screened staff) that has no direct portability.

**Matches when the answer shows**:
- the workload is deployed in a physically and logically isolated government region or partition (separate identity namespace, API endpoints and credentials), AND
- a law, regulator, government authorisation or binding contract requires that partition or its citizenship-restricted access (e.g. export-control rules requiring citizen-only access).

**Not a match**:
- a commercial region chosen for residency — DPQ_G002.
- isolation achieved purely in software within a commercial region, with no government partition requirement.
- a government partition chosen by preference, with no requirement that mandates it — ask what requires it.

**Why this tier**: leaving the partition means re-architecting identity, networking and service dependencies, and the target must offer an equivalent government partition.

**The agent should ask:**
- Is the workload currently deployed in a government-isolated cloud region? If so, which one?
- Does the workload depend on services that are only available in the government-isolated region and not in commercial regions (or vice versa)?
- Are there identity federation, networking, or cross-region dependencies between the government-isolated workload and other systems?
- Would the target provider's government region (or absence of one) meet the same isolation and personnel screening requirements?
- Has the organisation considered whether a software-defined isolation approach (rather than physical separation) would satisfy its regulatory requirements?

### Medium Constraints
#### DPQ_D001-M1. High-impact federal authorisation with progressive service scoping
**Synopsis**: The workload's services are authorised at a high federal impact level, and service-level authorisation scope differs between providers.

**Matches when the answer shows**:
- the workload needs a high federal impact-level authorisation (e.g. FedRAMP High, DoD IL4/IL5) AND relies on specific services inside that authorisation boundary, where the target's service-level scope differs.

**Not a match**:
- a platform-level authorisation alone — it does not mean every service is authorised; ask which services the workload uses.
- an indispensable service authorised at the required level on only one provider with no alternative — that meets the Large gate when the mandate and its source are named.

**Why this tier**: when several providers hold the impact level and only service scope differs, moving is a verification and re-architecture exercise.

**The agent should ask:**
- What federal authorisation impact level does the workload require (e.g., FedRAMP High, DoD IL4/IL5)?
- Which specific cloud services does the workload use, and has the organisation verified that each of those services is within the authorisation boundary at the required impact level?
- Do multiple providers hold the required impact-level authorisation, with the gap being service scope differences — or is the workload dependent on an indispensable service authorised on only one provider?
- If migrating providers, has the organisation checked the target provider's service-level authorisation scope — not just the platform-level authorisation?
- Is the organisation aware of the FedRAMP class-based transition and how it may affect its current authorisation requirements?
- Does the workload depend on any provider whose authorisation is limited to infrastructure services, requiring separate authorisations for platform/application services?

#### DPQ_D001-M2. Sector-specific regulatory mandates requiring a named certification from a specific national standards body
**Synopsis**: A sector regulation requires a named national certification (e.g. C5, HDS) and the certified service scope differs between providers.

**Matches when the answer shows**:
- the workload processes a regulated data category for which a national regulation names a required certification or attestation, AND the services it uses are in scope on the current provider while scope on the target is different or unverified.

**Not a match**:
- the provider holds the certification at platform level, with nothing said about which services are in scope — ask which services the workload uses.
- certifications every candidate provider holds for the same services — Small.

**Why this tier**: services outside the target's certification scope force re-architecture to in-scope services, plus ongoing scope verification.

**The agent should ask:**
- Does the workload process data in a sector where a national regulation mandates a specific named certification (e.g., C5 for German healthcare, HDS for French health data)?
- Has the organisation verified that the specific services the workload uses are within the certification scope on the current provider?
- If migrating, has the organisation checked whether the equivalent services on the target provider are within that provider's certification scope — not just whether the provider holds the certification?
- Is the organisation monitoring changes to certification scope documents, given that services can be added or removed between audit cycles?

#### DPQ_D001-M3. Regional government certification where provider coverage differs in tier or scope
**Synopsis**: A national certification scheme's tier (e.g. IRAP, K-ISMS, MTCS) required for the workload's data is held at different tiers by different providers.

**Matches when the answer shows**:
- the jurisdiction requires a specific tier of a national certification scheme for the workload's data (including privacy criteria for personal data), AND the providers hold different tiers or scopes.

**Not a match**:
- every candidate provider holds the required tier for the services in use — Small.

**Why this tier**: closing a tier gap means choosing a provider with the tier or building compensating controls — a material adaptation.

**The agent should ask:**
- Does the workload operate in a jurisdiction where the cloud provider must hold a specific tier of national certification?
- If the workload processes personal data, does the required certification include privacy criteria (not just security)?
- Has the organisation verified the current certification tier and status of the target provider — not relying on potentially outdated announcements — for the relevant jurisdiction?
- How many services does the workload use, and are all of them within the scope of the provider's certification or assessment at the required tier?

#### DPQ_D001-M4. Compliance evidence non-portability requiring evidence rebuild on migration
**Synopsis**: The workload's compliance evidence is produced by the provider's own tooling and attestations, which must be rebuilt on another provider.

**Matches when the answer shows**:
- the workload operates under a named regulatory framework, AND
- the compliance evidence for that framework relies on provider-specific tooling (automated control monitoring, policy-as-code rules, compliance dashboards) or on the provider's own attestations, AND would need rebuilding to move (including an audit-cycle evidence-continuity gap during migration).

**Not a match**:
- customer-controlled records (internal audit logs, policies) that can be migrated or remapped.
- provider-specific dashboards or policies with no regulatory framework behind them — DPQ_D009 / WCQ006.

**Why this tier**: rebuilding evidence, auditor familiarity and baselines is substantial but uses established frameworks.

**The agent should ask:**
- What compliance frameworks does the workload currently operate under, and how much of the evidence is generated by provider-specific tooling versus customer-controlled records?
- Has the organisation estimated the effort to rebuild provider-attested compliance evidence (automated controls, audit configurations, reporting) on a target provider?
- Is the organisation subject to audit cycles where a gap in evidence continuity during migration would create a compliance finding?
- Does the organisation's compliance programme depend on specific evidence formats or frequencies that differ between providers?

#### DPQ_D001-M5. Proposed machine-readable compliance reporting format standard (OSCAL / RFC-0024)
**Synopsis**: Emerging risk, not yet binding: the workload's compliance automation depends on a machine-readable evidence format (e.g. OSCAL) whose provider support varies.

**Matches when the answer shows**:
- compliance automation pipelines produce or depend on a specific machine-readable evidence format, AND provider support for that format matters to the workload.

**Not a match**:
- a future requirement that is not yet binding, stated on its own — it is an emerging risk, not a current constraint.

**Why this tier**: if adopted as binding, it would mean rebuilding compliance automation output — a format-pipeline adaptation, not a provider exclusion.

**The agent should ask:**
- Has the organisation confirmed whether RFC-0024 has been adopted as a binding FedRAMP requirement, or does it remain a proposal under comment?
- Is the workload subject to FedRAMP Rev5, FedRAMP 20x, or both — and does RFC-0024 (if adopted) apply to the workload's authorisation track?
- Does the organisation's current provider support machine-readable compliance reporting formats today, regardless of mandate status?
- Has the organisation built compliance automation pipelines that depend on a specific evidence format?
- If migrating providers, has the organisation assessed whether the target provider's compliance reporting format roadmap meets anticipated future federal requirements?

### Small Constraints
#### DPQ_D001-S1. EU voluntary codes of conduct with differential provider participation
**Synopsis**: The workload uses an industry-developed, regulator-approved code of conduct (GDPR Article 40) that providers join voluntarily, such as the EU Cloud Code of Conduct, as compliance evidence, and not every provider adheres.

**Matches when the answer shows**:
- adherence to a voluntary code of conduct is used as vendor-assessment or regulatory evidence (e.g. for GDPR processor compliance).

**Not a match**:
- a legal mandate that names a required certification — Medium or Large.

**Why this tier**: a non-adherent target needs alternative evidence of compliance — no re-qualification.

**The agent should ask:**
- Does the organisation use EU Cloud Code of Conduct adherence as part of its vendor assessment or as regulatory evidence for GDPR compliance?
- If the workload is on a provider that adheres and the target provider does not, how would the organisation demonstrate equivalent GDPR processor compliance?
- Is code of conduct adherence a contractual obligation to the organisation's customers or others?
- Does any law or regulator require this code or certification, or is adherence the organisation's own choice?

#### DPQ_D001-S2. Payment industry multi-standard certification scope differences
**Synopsis**: The workload needs payment-industry certification; the primary standard is held everywhere, supplementary standards (PIN, P2PE, 3DS) vary.

**Matches when the answer shows**:
- the workload's compliance programme requires payment-industry standards (e.g. PCI DSS) for payment processing or payment cryptography.

**Not a match**:
- a supplementary standard (PIN, P2PE, 3DS) genuinely required and absent on the target — that is a certification-scope gap (Medium gate).

**Why this tier**: the primary standard is held equivalently at the highest level by all major providers, so compensating controls suffice.

**The agent should ask:**
- Does the workload use cloud-native payment processing or payment cryptography services?
- Which specific PCI standards (DSS, 3DS, PIN, P2PE) does the workload's compliance programme require?
- If only PCI DSS is required, do all candidate providers hold equivalent Level 1 certification for the services in use?
- If a supplementary standard (3DS, PIN, P2PE) is genuinely required, has the organisation verified which providers' relevant services hold that specific standard, rather than assuming exclusivity to one provider?
