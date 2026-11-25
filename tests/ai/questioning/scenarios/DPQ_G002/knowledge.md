# DPQ_G002: Exclusive Data Residency

## Question
Does the workload need to store or process data in a location which is served by a provider?

## Question Goal
Identifies geographic or regulatory constraints that limit provider options for specific locations. Determines whether data sovereignty, residency laws, or geographic coverage gaps mean only one provider can serve the required location.

## Scope
**Covers**: Data sovereignty and residency requirements mandating specific jurisdictions, geographic regions served by only one provider, regulatory requirements for in-country data processing (GDPR, China data localisation, etc.), provider availability zone and region coverage gaps, government cloud regions with restricted provider access, cross-border data transfer restrictions limiting provider options, data classification requirements tied to specific geographic boundaries.
**Does not cover**: Data volumes creating co-location gravity without residency mandates (DPQ_G001), service-specific dependencies (DPQ_G003), interface coupling (DPQ_G004), latency requirements (DPQ_G005), downstream consumption patterns (DPQ_G006), regulatory compliance certifications as provider differentiators (DPQ_D001, DPQ_D009), general networking topology (WCQ005).

## Severity Test

**This question measures**: How strongly a geographic or regulatory data-residency constraint ties the workload to THIS provider, judged by where the constraint comes from.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | An EXTERNAL obligation binds the workload to THIS provider's location: a statute or regulation, a regulator, or a binding customer or public-sector contract (such as a government tender) requires the data to reside in a jurisdiction or sovereign offering that THIS provider serves, and moving it would breach that obligation. The obligation is external and cannot simply be revisited. | ALL of: (1) the answer identifies the jurisdiction or regulatory regime (a named country, region or regime; a national law's own country counts); AND (2) identifies the law, regulator, or binding contract that requires the data to reside there, by name or by what it is (e.g. "the national data-residency act") — "for compliance" or "it has to stay in-country" with NO law, regulator or contract identified is not enough; AND (3) states that THIS provider's region or sovereign offering is what satisfies it. | no other provider operates qualifying infrastructure in the jurisdiction (single-provider presence, accredited isolated region, local-operator model); qualifying elsewhere takes years. | several providers operate qualifying in-country regions, so the obligation fixes the location but not the provider. |
| **Medium** | An INTERNAL decision ties the workload to THIS provider's location: a board or executive mandate, an internal data-location policy, or a risk-appetite decision keeps the data on this provider, with no external law, regulator or binding contract requiring it. The tie is real but can be revisited, or the requirement forces material architectural adaptation (cross-border data flows, transfer mechanisms, DR/backup placement) to move off this provider. | EITHER (A) ALL of: (1) the answer describes an internal data-location policy, mandate or risk decision keeping the data on THIS provider; AND (2) makes clear that no law, regulator or binding contract requires it; OR (B) the answer describes a residency requirement that would force significant re-architecture of data flows, transfer mechanisms or DR/backup to move off this provider. | a board-level mandate; many flows (backups, DR replicas, logs, analytics) or several jurisdictions' transfer instruments must be redesigned. | the policy is under review; one flow needs re-pointing. |
| **Small** | A best-practice or preference ties the workload loosely to THIS provider's location. The residency need is satisfiable by region configuration or standard compliance scoping that other providers also support — no external obligation, internal mandate or re-architecture involved. | ALL of: (1) the answer describes a region preference or a standard compliance programme (e.g., SOC 2, ISO 27001 region scoping) satisfiable by region configuration; AND (2) no law, regulator, binding contract or internal mandate forces the location. | many implicit global services (DNS, logging, key management, CDN) must be audited against the boundary. | one region-restriction setting covers everything in use. |

The answer is **sufficient** when it meets one tier's resolution criterion AND states:
- **Source of the requirement:** WHETHER a law, a regulator, or a binding customer or public-sector contract requires the data to stay on this provider, OR it is an internal policy, OR it is a best-practice preference. "Required under <a named law, regulation, regulator or contract>" is a complete answer.

## Organisational Knowledge

### Large Constraints
#### DPQ_G002-ORG-L1. Northwind National Health Records service: legal in-country residency met only by AWS
**Synopsis**: Northwind's National Health Records service must keep citizen health records in-country by statute, and only "AWS" has an accredited region there.

**Matches when the answer shows**:
- the answer names the National Health Records service (Northwind's service storing and processing citizen health records).

**What the organisation knows**:
- The service must store and process citizen health records inside a specific national jurisdiction, mandated by that country's data localisation statute, with no lawful path to host the primary data anywhere else.
- AWS is the only provider operating an accredited production region inside that jurisdiction; a past internal review confirmed no competing hyperscaler has in-country infrastructure, and the nearest alternative regions sit outside the national border and would breach the mandate.
- The accreditation AWS holds for this region took years to obtain, so even an announced competitor region could not satisfy the obligation within the programme's timeframe.

**Not a match**:
- records or a service the answer does not name as the National Health Records service (e.g. "our records") — it is not unequivocally this service.
- other Northwind workloads.

**Why this tier**: a statutory single-jurisdiction residency obligation that only AWS's accredited in-country region satisfies today (Large row, stronger case).

**The agent should ask:**
- For the National Health Records service, what keeps its records in their current location — a law, regulator or binding contract, an internal policy or risk decision, a region preference, none of these, or something else?

## External Knowledge

### Large Constraints
#### DPQ_G002-L1. Mainland China data localisation mandates a local-operator cloud
**Synopsis**: Mainland China localisation law requires in-country infrastructure run by a licensed local operator, which only some providers have.

**Matches when the answer shows**:
- the workload stores or processes personal information of mainland China residents or data classified as "important data", AND
- that data is in scope of mainland China localisation law (e.g. Cybersecurity Law Art. 37, Data Security Law, PIPL Art. 38–39) or a CAC transfer ruling, AND
- the data must sit on infrastructure inside mainland China (a licensed local-operator region: separate accounts, billing, identity and API endpoints).

**Not a match**:
- a nearby region outside the mainland (e.g. Hong Kong SAR or another country) — it does not satisfy mainland localisation, whatever the proximity.
- cross-border transfer handled by a PIPL mechanism (standard contract, certification, security assessment) with no in-country storage obligation — that is a transfer constraint (DPQ_G002-M1).
- China customers served from outside China with no in-scope data — ask what data is collected and where it is stored.

**Why this tier**: the law binds the data to mainland infrastructure, and a provider without an agreement with a licensed local operator cannot be made to have one (Large row).

**The agent should ask:**
1. Does your workload store, process, or generate data subject to China's Cybersecurity Law, Data Security Law, or PIPL?
2. Do you currently hold or can you obtain an ICP licence (recordal or commercial)?
3. Does your workload require unified global management (single identity, single billing), or can it operate as an isolated deployment with a separate account?
4. Does your workload require cross-border data transfer between mainland China and other jurisdictions? If so, which PIPL transfer mechanism applies (CAC security assessment, standard contract, or certification), and is your entity classified as a CIIO?
5. Which provider currently hosts this workload, and does that provider operate mainland China regions through a local operator?
6. Must the data be stored in mainland China specifically, or does the obligation accept a region outside the mainland?

---

#### DPQ_G002-L2. Classified government workloads requiring accredited isolated sovereign regions
**Synopsis**: A national security classification requires an accredited air-gapped or isolated environment that only some providers hold in that country.

**Matches when the answer shows**:
- the workload's data is classified at an elevated national security level (e.g. secret, top secret or equivalent), AND
- that classification requires an accredited air-gapped or logically isolated environment separated from commercial cloud, with cleared provider and customer staff.

**Not a match**:
- a commercial region of the same provider — government, sovereign and commercial regions are separate realms (separate accounts, catalogues, certifications); moving between them is a migration, not a setting.
- an unclassified or official-level public-sector workload in a commercial region.
- a general government compliance certification held by most providers — DPQ_G002-S2 or DPQ_D001.

**Why this tier**: only providers already accredited for that classification in that jurisdiction can host it, and accreditation takes years outside the customer's control (Large row).

**The agent should ask:**
1. What is the data classification level of your workload under your national classification scheme?
2. Does the workload require a physically air-gapped (disconnected) environment, or would a logically isolated government cloud region suffice?
3. Which government cloud accreditations or authorisations are required (e.g., specific impact levels, national security standards)?
4. Does your staff hold the security clearances required to operate in the target environment?
5. Are you currently deployed in a classified cloud environment, and if so, which provider and accreditation level?

---

#### DPQ_G002-L4. Jurisdictions with single-provider in-country region presence
**Synopsis**: A law or contract keeps data in a country where only one provider runs a production region, so no other provider can serve it.

**Matches when the answer shows**:
- a law, regulation or binding contract requires the data to stay within a specific country, AND
- only one provider currently operates a production region in that country (the answer says so, or asserts no alternative in-country region exists).

**Not a match**:
- a region that is announced or "coming soon" — announcements are non-binding and lag operational availability by over a year; judge on regions operating today.
- a country where several providers run regions — the law fixes the location, not the provider (DPQ_G002-M5, or the Large row's weaker case).
- a requirement a neighbouring country in the same regulatory bloc satisfies — ask whether national or bloc level.
- an internal policy rather than a law or contract — Medium row.

**Why this tier**: with one in-country provider and a legal residency obligation, moving either breaches the obligation or waits an uncertain period for a competitor region (Large row).

**The agent should ask:**
1. In which specific country or countries must your data physically reside?
2. Is this residency requirement legally mandated (statute or regulation), contractually imposed (customer contract, government tender), or an internal policy decision?
3. Have you verified which cloud providers currently operate production regions within that jurisdiction? (Note: provider region availability changes — verification at assessment time is essential.)
4. If only one provider currently has presence, would co-location or on-premises deployment (including provider-managed on-premises cloud infrastructure) be an acceptable alternative?
5. Is the residency requirement at the national level, or could a neighbouring country within the same regulatory bloc (e.g., EU member state) satisfy the requirement?

---

### Medium Constraints
#### DPQ_G002-M4. EU operational sovereignty beyond data residency
**Synopsis**: A mandate requires an EU-operated sovereign offering (EU entity, EU-resident staff, isolation from non-EU law), which several providers offer.

**Matches when the answer shows**:
- a sector regulation, procurement rule or contract requires operational sovereignty, not only EU residency: an EU-incorporated operator, EU-resident personnel with administrative access, and isolation from extraterritorial (non-EU) law, AND
- the workload therefore needs a structurally separate sovereign offering, which several providers operate.

**Not a match**:
- EU data residency alone (data stored in an EU region) — residency controls where data sits; sovereignty adds who operates it and under whose law.
- GDPR or Schrems II cited on their own — they do not by themselves impose operational sovereignty; ask which rule or contract imposes it.
- a mandate naming a jurisdiction-specific approved offering that only one provider has, or one that no existing offering meets — that meets the Large gate when the law or contract is named.

**Why this tier**: moving means legal and architectural restructuring into another sovereign offering, but several exist, so the workload is not locked to one provider (Medium row, re-architecture branch).

**The agent should ask:**
1. Do your requirements mandate data residency within the EU, or do they extend to full operational sovereignty (EU-entity operator, EU-resident personnel, isolation from non-EU legal jurisdictions)? What specific regulation, procurement rule, or contract term imposes this?
2. Has your Data Protection Officer or legal counsel assessed the implications of Schrems II and potential EUCS requirements on your current cloud arrangements?
3. Are you in a regulated EU sector (financial services, healthcare, public sector) that imposes additional sovereignty requirements beyond baseline GDPR?
4. Must the cloud operator and all personnel with administrative or support access to the environment be EU-resident and employed by an EU-incorporated entity?
5. Does your mandate name or require a specific single-provider offering, or can it be satisfied by any of the multiple EU sovereign offerings currently available in the market?

---

#### DPQ_G002-M1. Cross-border transfer mechanisms tied to this provider's contracts
**Synopsis**: The workload's cross-border transfer instruments (SCCs, DPAs, TIAs) name this provider's entity; moving means renegotiating and re-assessing them.

**Matches when the answer shows**:
- the workload transfers personal data across jurisdictions with transfer restrictions (e.g. EU to US), AND
- that transfer relies on instruments tied to THIS provider's processing entity (e.g. SCCs in its DPA, transfer impact assessments of its practices, DPA residency or processing-location commitments).

**Not a match**:
- no restricted transfers — data stays in one jurisdiction.
- reliance on an adequacy decision that covers any provider equally — ask what instrument the transfer rests on.
- transfer instruments the customer holds with its own entities (e.g. BCRs) that do not name the provider.

**Why this tier**: the instruments are standard and documented, but legal review, renegotiation and new TIAs take months for multi-jurisdiction flows (Medium row, re-architecture branch).

**The agent should ask:**
1. Does your workload transfer personal data across jurisdictional borders (e.g., EU to US, or between other jurisdictions with transfer restrictions)?
2. What transfer mechanisms are currently in place — SCCs, BCRs, reliance on adequacy decisions, or derogations?
3. Have you completed Transfer Impact Assessments for your current provider arrangement?
4. How many jurisdictions are involved in your data processing chain?
5. Does your current DPA include data residency commitments or processing location restrictions that would need renegotiation?

---

#### DPQ_G002-M2. On-premises sovereign deployment for jurisdictions without a public region
**Synopsis**: In-country residency is met by provider infrastructure in the customer's own facility, because no public region exists there; capital and facilities needed.

**Matches when the answer shows**:
- residency requires in-country processing in a jurisdiction with no public cloud region, AND
- the workload runs, or would run, on provider-managed infrastructure deployed in the customer's facility (full-region equivalent or appliance-scale).

**Not a match**:
- a connected on-premises unit whose control-plane, support, telemetry or backup data leaves the country when the regulator requires those in-country too — residency is not met; ask which flows leave.
- on-premises infrastructure that is not the provider's cloud stack (plain colocation) — that is not this provider's offering.

**Why this tier**: the offering exists and is documented, but hardware capital, facility preparation, procurement and training are significant (Medium row, re-architecture branch).

**The agent should ask:**
1. Is your workload required to reside in a jurisdiction that has no public cloud region from any provider?
2. Can your organisation provision and maintain the physical facility (data centre space, power, cooling, physical security) required for on-premises cloud infrastructure?
3. What is your tolerance for upfront or fixed hardware costs for dedicated hardware?
4. Do you need the full breadth of cloud services, or would a subset (compute, storage, databases) suffice?
5. Is the on-premises requirement permanent, or a bridge until a public cloud region becomes available in the jurisdiction?
6. For connected (non-fully-air-gapped) deployment models, has the regulator confirmed that control-plane, support, telemetry, and backup data may remain outside the country, or must these also stay in-country?

---

#### DPQ_G002-M3. India payment data localisation for financial services
**Synopsis**: Indian payment-system data must be stored only in India; moving means keeping every copy (backups, DR, logs, analytics) in-country.

**Matches when the answer shows**:
- the workload processes payment transactions in scope of the RBI payment data localisation directive (payment system operators and their service providers), AND
- end-to-end transaction data, or a copy of it (backup, DR replica, log, analytics extract), is or must be kept inside India.

**Not a match**:
- non-payment personal data of Indian residents with no sectoral mandate — ask which rule applies.
- an Indian-region deployment chosen by preference with no payment data in scope — Small row.

**Why this tier**: several providers run Indian regions, so the work is re-architecting backups, DR and analytics to stay in-country, not changing provider (Medium row, re-architecture branch).

**The agent should ask:**
1. Does your workload process payment transactions subject to RBI's data localisation directive?
2. Where is payment data currently stored — including backups, DR replicas, and analytics copies?
3. Does your disaster recovery architecture replicate data to regions outside India?
4. Are your logs, monitoring data, or analytics pipelines aggregated to a location outside India?
5. Which cloud provider regions within India do you currently use?

---

#### DPQ_G002-M5. National and sectoral residency regimes where several providers serve the country
**Synopsis**: A national or sectoral residency law (e.g. Russia 242-FZ, Vietnam, Indonesia) keeps in-scope data in-country where several providers operate.

**Matches when the answer shows**:
- a named national or sectoral residency statute requires in-scope data (e.g. citizens' personal data, sector financial data) to be collected, stored or processed in-country, AND
- several providers operate in-country regions there, so the impact is re-architecting backups, DR and analytics flows to keep in-scope data inside.

**Not a match**:
- only one provider has in-country infrastructure there — DPQ_G002-L4.
- mainland China or India payment data — DPQ_G002-L1, DPQ_G002-M3.
- the statute does not cover the workload's data categories or entity type — ask which data is in scope.

**Why this tier**: the law fixes the location, not the provider; the work is legal scoping and re-architecting flows (Medium row, re-architecture branch).

**The agent should ask:**
1. Which specific national or sectoral residency statute applies to your workload (e.g., Russia 242-FZ, Vietnam Cybersecurity Law, Indonesia PDP Law)?
2. What categories of data are in scope, and does your workload process any of them?
3. Have you verified which cloud providers currently operate in-country regions for this jurisdiction?
4. Do your backup, DR, or analytics pipelines move in-scope data outside the jurisdiction?
5. Is there a local presence or local-entity requirement in addition to the data storage requirement?

---

### Small Constraints
#### DPQ_G002-S1. Policy-enforced region restriction configuration
**Synopsis**: Residency is met by region-restriction policy that every provider offers; needs deliberate setup and audit of implicit cross-region flows.

**Matches when the answer shows**:
- the workload keeps data in a chosen region through policy or configuration (e.g. organisation-level allowed-region policies, replication boundaries), AND
- no law, contract or internal mandate requires THIS provider's location.

**Not a match**:
- assuming the region choice contains all data — global components (DNS, identity, CDN, support, billing metadata, logging, key management) can process data elsewhere; configuration alone does not guarantee containment. Ask what has been audited.
- a law or contract requiring the location — Large row.

**Why this tier**: provider-native configuration, no architecture change; other providers offer the same controls (Small row).

**The agent should ask:**
1. Have you configured explicit region restriction policies using your provider's policy-as-code framework?
2. Have you audited for implicit cross-region data movement — including logging, monitoring, DNS resolution, CDN caching, and service metadata?
3. Have you identified which global resources or services are excluded from your region restriction policy's scope, and whether any of them touch in-scope data?
4. Do your backup and disaster recovery configurations keep data within the required jurisdiction?
5. Are policy violations monitored and alerted in real-time?

---

#### DPQ_G002-S2. Standard compliance programme region scoping
**Synopsis**: A standard, non-exclusive certification (e.g. ISO 27001, SOC 2, PCI DSS) is scoped per region and service; moving means verifying scope on the target.

**Matches when the answer shows**:
- the workload must meet a standard compliance programme that major providers all hold (e.g. ISO 27001, SOC 2, HIPAA, PCI DSS), AND
- the location question is only which services in which regions are in that programme's scope.

**Not a match**:
- a provider-specific government authorisation (e.g. high federal impact levels, national government cloud approvals) held by few providers — DPQ_G002-L2 or DPQ_D001.
- a programme that mandates a specific environment type (government cloud vs commercial) — ask which.

**Why this tier**: certifications overlap across providers; the work is a standard audit check against published scope (Small row).

**The agent should ask:**
1. Which compliance frameworks are your workload required to meet?
2. Does the compliance programme mandate a specific cloud environment type (e.g., government cloud vs. commercial cloud), or a provider-specific government authorization rather than a general certification?
3. Are the specific services your workload uses within the provider's certification scope for your target region?
4. Do you need provider-issued compliance attestation documents (SOC reports, audit letters) for your auditors?
