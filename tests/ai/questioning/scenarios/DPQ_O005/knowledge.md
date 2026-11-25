# DPQ_O005: Cloud Foundation

## Question
Does the workload BU have a cloud foundation (landing zone, networks) on a provider?

## Question Goal
Identifies foundation infrastructure investment that creates natural provider affinity. Determines whether the business unit has a landing zone, account structure, network topology, and shared services platform on only one provider, and what building equivalent foundations elsewhere would require.

## Scope
**Covers**: Landing zone and account/subscription/project structure on one provider, centralised networking (hub-spoke, transit gateway, shared VPC) on one provider, shared services platform (logging, monitoring, identity) on one provider, security and compliance baselines baked into the foundation, cost and time to build equivalent foundation on an alternative provider, multi-account governance and organisational policy enforcement, DNS, certificate management, and identity integration at the foundation level, whether a parallel foundation exists on any other provider.
**Does not cover**: Team skills (DPQ_O001), BU organisational scope (DPQ_O002), BU-built accelerators (DPQ_O003), BU governance controls beyond foundation-level (DPQ_O004), networking at the workload level (WCQ005), security implementation at the workload level (WCQ006), provider solution accelerators for landing zones (DPQ_D004), commercial spend commitments (DPQ_C007).

## Severity Test

**This question measures**: How deep the business unit's foundation infrastructure investment is on a single provider — creating organisational gravity that anchors workloads to that provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The BU has a mature, deeply customised foundation on one provider — multi-account hierarchy encoding business rules, custom preventive guardrails, centralised hub-spoke networking with transit routing and inspection, federated IAM with cross-account trust, hybrid connectivity via dedicated physical links, and provider-embedded compliance evidence chains. No equivalent foundation exists on any other provider. | ALL of: (1) the answer names the provider; AND (2) describes multiple foundation layers (account structure, networking, identity, governance, or compliance); AND (3) gives indicators of maturity such as account/subscription counts, custom policies, years of refinement, or hybrid physical connectivity. | hundreds of accounts; years of refinement; regulated compliance evidence or regulator-approved key custody; RFC 1918 space largely consumed. | a partial foundation already exists on another provider. |
| **Medium** | The BU has a functional foundation on one provider — a landing zone with standard account structure, basic networking, and native tooling for logging and secrets — but it follows reference architecture patterns without heavy customisation. Or a partial parallel foundation exists on a second provider. | EITHER (A) ALL of: (1) the answer names the provider; AND (2) describes a foundation that uses the provider's reference landing zone or managed landing zone service with limited custom guardrails, standard networking, and no complex hybrid connectivity or bespoke compliance frameworks; OR (B) a partial parallel foundation exists on a second provider. A reference-architecture landing zone is provider-specific by design — it does not on its own establish the Small tier. | many private endpoints, detection rules or IaC modules to rewrite. | small estate close to the reference. |
| **Small** | The BU has minimal foundation infrastructure — a small number of accounts/subscriptions with flat structure, no centralised networking or governance, and no hybrid connectivity. Or the BU already operates equivalent foundations on multiple providers. | EITHER (A) the answer describes a simple setup (few accounts, no transit networking, no custom governance); OR (B) confirms that landing zones exist on more than one provider with comparable maturity. A multi-cloud IaC tool or multi-cloud posture scanning does not on its own establish this tier — resource definitions and preventive governance stay provider-specific. | tagging, DNS forwarding and cost allocation still need reimplementing. | nothing shared at all. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_O005-ORG-L1. Contoso Core Banking BU: mature single-provider foundation on AWS
**Synopsis**: Contoso's Core Banking BU runs a 180+ account "AWS" landing zone with hub-spoke transit, physical links, federated IAM and custom guardrails.

**Matches when the answer shows**:
- the answer names the Core Banking BU (Contoso's core banking business unit).

**What the organisation knows**:
- The BU operates a mature AWS landing zone of over 180 accounts in a multi-level hierarchy that encodes cost allocation, environment separation and compliance scope, refined over about six years.
- Networking is centralised hub-spoke with transit routing and traffic inspection, and connectivity to on-premises data centres runs over dedicated physical links into AWS.
- Identity is federated IAM with cross-account trust; custom preventive guardrails enforce policy at provisioning time, with compliance evidence chains in AWS-native services.
- No equivalent foundation exists on any other provider.

**Not a match**:
- a business unit the answer does not name as the Core Banking BU (e.g. "our BU") — it is not unequivocally this one.
- other Contoso business units.

**Why this tier**: a deeply customised multi-layer foundation with hybrid physical connectivity and no parallel foundation elsewhere (Large row).

**The agent should ask:**
- For the Core Banking BU, what does its foundation look like today — a large customised multi-account estate with transit networking and physical links, a reference or managed landing zone, a few flat accounts, comparable foundations on more than one provider, or something else?

## External Knowledge

### Large Constraints

#### DPQ_O005-L1. Organisational hierarchy and account topology encode irreplaceable business logic
**Synopsis**: The BU's multi-account hierarchy encodes cost allocation, environment separation, ownership and compliance scope in one provider's hierarchy model.

**Matches when the answer shows**:
- the BU runs a multi-level account, subscription or project hierarchy on the provider, AND
- that hierarchy encodes business rules: cost allocation, environment separation, blast-radius isolation, team ownership or where regulated workloads may run.

**Not a match**:
- a few accounts in a flat structure — Small row.
- "it's just organisational" — the hierarchy is the enforcement boundary for policy, cost and trust; ask what it encodes.

**Why this tier**: hierarchy models differ structurally, so a new one is designed and revalidated from scratch (Large row).

**The agent should ask:**
- How many accounts/subscriptions/projects does your foundation currently manage? How long did it take to design and stabilise this hierarchy?
- Does your account/subscription/project structure encode business rules like cost allocation, team ownership, or compliance scope — or is it a flat structure with tagging?
- Have you documented the mapping between your organisational hierarchy and your business structure (cost centres, teams, environments, compliance boundaries)?
- Has your organisation attempted to replicate this hierarchy on another provider? If so, what challenges were encountered?

#### DPQ_O005-L2. Preventive governance guardrails require complete redesign, not translation
**Synopsis**: Custom preventive guardrails (often hundreds of policies) are written in one provider's enforcement model and must be redesigned.

**Matches when the answer shows**:
- the foundation enforces custom preventive guardrails (permission boundaries, configuration enforcement, compliance-as-code policies), AND
- they are refined beyond the managed landing zone's defaults or map regulatory requirements.

**Not a match**:
- only the managed landing zone's default controls — Medium row.

**Why this tier**: enforcement semantics differ, so policies are re-expressed and compliance revalidated (Large row).

**The agent should ask:**
- How many custom preventive guardrails (beyond the provider's defaults) has your organisation implemented? How many detective controls?
- Are your guardrails derived from a specific compliance framework (PCI-DSS, HIPAA, SOC 2, etc.)? How long did the initial compliance mapping take?
- Does your governance model depend on provider-specific auto-remediation capabilities (e.g., policies that automatically deploy monitoring agents or configure logging)?
- How are your governance policies updated based on audit findings or security incidents?

#### DPQ_O005-L3. Foundation-level IAM architecture is structurally incompatible across providers
**Synopsis**: Foundation identity uses one provider's IAM model — cross-account trust, policy language, SSO centre, directory sync — that does not translate.

**Matches when the answer shows**:
- the foundation's identity uses the provider's IAM model with cross-account or cross-project trust, centralised SSO or federation, or directory synchronisation, AND
- shared services and security tools rely on that trust model.

**Not a match**:
- a single account with federated SSO and no cross-account trust — ask how access flows between accounts.

**Why this tier**: roles, policies, trust and federation are redesigned for a different identity model (Large row).

**The agent should ask:**
- How many custom IAM roles/policies exist in your foundation? Do you maintain a role catalogue?
- How does cross-account/subscription/project trust work in your foundation? How many trust relationships exist?
- What identity provider do you federate from (Entra ID, Okta, Ping, other)? Is the federation configured at the foundation level or per-account/subscription?
- Does your foundation rely on provider-specific identity features like conditional access policies, privileged access management, or managed identities?
- Does your foundation define shared workload-identity standards or federation brokers for cross-account/cross-project service-to-service authentication?

#### DPQ_O005-L4. Centralised hub-spoke networking is deeply coupled to provider-specific transit architecture
**Synopsis**: The foundation's hub-spoke networking uses the provider's transit routing and inspection model, with an IP plan built around it.

**Matches when the answer shows**:
- networking is centralised hub-spoke on the provider's transit construct, AND
- it includes traffic inspection insertion, segmented routing, or an RFC 1918 address plan designed around the provider's regional model.

**Not a match**:
- basic per-account networks with no transit — Medium or Small row.

**Why this tier**: transit, inspection and IP plan are redesigned; consumed address space can block a parallel foundation (Large row).

**The agent should ask:**
- What transit networking architecture does your foundation use (hub-spoke, mesh, other)? How many network segments are connected?
- How is centralised traffic inspection implemented? Does your foundation route all inter-segment traffic through a centralised firewall?
- What IP address management approach do you use? How much of your RFC 1918 space is allocated? Is there room for a parallel provider's address scheme without overlaps?
- How many firewall rules, route tables, and security groups exist in your centralised networking? How long did this take to build and tune?
- Does your network design support only the current provider, or was it designed with multi-provider connectivity in mind?

#### DPQ_O005-L5. Hybrid connectivity creates multi-year physical infrastructure dependencies
**Synopsis**: The foundation connects to on-premises over dedicated physical links at colocation facilities, which can only be built in parallel.

**Matches when the answer shows**:
- the foundation connects to on-premises data centres over dedicated physical links (cross-connects, provider-specific virtual interfaces or peerings, BGP).

**Not a match**:
- site-to-site VPN only.

**Why this tier**: physical procurement, facility and carrier lead times and contracts for a parallel build (Large row).

**The agent should ask:**
- How is your on-premises network connected to your cloud provider today? Through direct connections, VPN, or both?
- What colocation facilities are your hybrid connections terminated at? Are they under contract?
- Do you already have hybrid connectivity to any other cloud provider? If not, what lead time would establishing new physical connections require?
- How many BGP peering sessions do you manage today? How complex is your route advertisement configuration?

#### DPQ_O005-L6. Compliance evidence collection and audit frameworks are provider-embedded
**Synopsis**: Compliance evidence — from audit logs through control mappings to reports and auto-remediation — runs on the provider's native services.

**Matches when the answer shows**:
- the foundation's compliance evidence chain (posture management, control mappings to frameworks, auto-remediation, audit reports) runs on provider-native services.

**Not a match**:
- multi-cloud posture scanning taken as cross-cloud governance — it is largely read-only; ask where preventive controls and evidence live.

**Why this tier**: the chain is rebuilt and revalidated by auditors before it can replace the old one (Large row).

**The agent should ask:**
- Is your foundation subject to specific regulatory compliance requirements (PCI-DSS, HIPAA, SOC 2, FedRAMP, GDPR, etc.)?
- Do you use the provider's native compliance/posture management tools, or a third-party CSPM that operates across providers?
- How is compliance evidence collected and presented to auditors today? Is it automated or manual?
- How many custom compliance controls have you implemented beyond the provider's default frameworks?
- Would your auditors accept a parallel compliance framework on a different provider, or would they require a complete reassessment?

#### DPQ_O005-L7. Foundation-level encryption and key-management architecture is provider-embedded
**Synopsis**: Regulated key custody — HSM-backed or external key managers approved by a regulator — is built on the provider's key management.

**Matches when the answer shows**:
- the foundation's key management uses compliance-certified HSM custody or an external key manager, AND
- the custody arrangement (HSM location, split custody, dual control) is subject to regulator approval.

**Not a match**:
- a standard customer-managed key hierarchy with grants and rotation — reconfiguration of documented patterns, the operational side of DPQ_O005-M2 (Medium row).

**Why this tier**: custody is redesigned and re-approved by the regulator (Large row).

**The agent should ask:**
- Does your foundation use a centralised customer-managed key hierarchy? How many keys, key rings, or key vaults are in use across accounts/projects?
- Are any keys backed by dedicated HSMs or external/customer-supplied key material subject to regulator-approved custody arrangements?
- How are cross-account or cross-project key grants structured? How many exist?
- Is key rotation automated? Through provider-native tooling or a third-party key management solution?
- Would a regulator require re-approval of key custody arrangements if the foundation moved to a different provider?

### Medium Constraints

#### DPQ_O005-M1. Foundation-level logging and monitoring uses provider-specific query languages and architectures
**Synopsis**: Central logging, detection rules, dashboards and alerts are written in the provider's query language and schemas.

**Matches when the answer shows**:
- the foundation's central logging, SIEM detections, dashboards or alerts use provider-native services and query languages.

**Not a match**:
- a third-party SIEM ingesting exported standard-format logs — less coupled.

**Why this tier**: data exports; detection logic is rewritten to known patterns (Medium row).

**The agent should ask:**
- Does your foundation use the cloud provider's native SIEM/logging, or a third-party tool (Splunk, Elastic, Datadog)?
- How many custom detection rules, dashboards, and alerts have been built on top of the native logging platform?
- Are your audit logs exported to a provider-agnostic format (e.g., an open log schema, Parquet, or JSON in an object store), or are they only queryable through the provider's native tools?
- Is your security operations team trained primarily on the current provider's query language?

#### DPQ_O005-M2. Certificate and secrets management create operational coupling at the foundation level
**Synopsis**: Foundation certificates may be non-exportable and secrets are retrieved and rotated through provider APIs and identifiers.

**Matches when the answer shows**:
- the foundation issues managed certificates bound to provider keys, OR applications retrieve secrets through provider SDKs and identifier formats, OR rotation automation runs on provider-native functions and events.

**Not a match**:
- certificates from an external CA via ACME and secrets in a portable vault.

**Why this tier**: re-issue, re-point retrieval and rebuild rotation — reconfiguration (Medium row).

**The agent should ask:**
- Are your TLS certificates managed by the cloud provider's native certificate service, or do you use an external CA?
- Can your certificates be exported, or are they bound to the provider's managed infrastructure?
- How many applications retrieve secrets from the provider's native secrets management service? Is there a centralised secrets management pattern?
- Is certificate and secrets rotation automated through provider-native tooling, or do you use a third-party vault solution?

#### DPQ_O005-M3. Private endpoint/private link architecture creates per-service DNS dependencies
**Synopsis**: The foundation reaches managed services through many private endpoints, each with provider DNS zones and on-premises forwarding.

**Matches when the answer shows**:
- the foundation uses private endpoints to managed services, with provider-specific private DNS zones, CNAME chains or on-premises forwarding embedded in connection strings.

**Not a match**:
- on-premises conditional forwarding only — DPQ_O005-S1.

**Why this tier**: methodical, high-volume recreation of documented procedures (Medium row).

**The agent should ask:**
- How extensively does your foundation use private endpoints/private link for connecting to managed services?
- How many private endpoints exist across your foundation? Are they centrally managed or distributed?
- Does your on-premises DNS infrastructure have conditional forwarding rules pointing to cloud-specific private DNS zones?
- Are application connection strings hardcoded to private endpoint DNS names, or do they use a service discovery layer?

#### DPQ_O005-M4. Foundation-level infrastructure-as-code is provider-specific at the resource layer
**Synopsis**: Landing zone code defines the provider's resources (OUs, policies, networking, shared services), whatever the IaC tool.

**Matches when the answer shows**:
- the foundation is defined in IaC (provider-native or multi-cloud tool) whose resource definitions are provider-specific, OR it uses a provider-managed landing zone service.

**Not a match**:
- "a multi-cloud IaC tool makes the foundation portable" — only the engine, skills and pipelines transfer; ask what the modules define.

**Why this tier**: skills and patterns transfer; the code is rewritten (Medium row).

**The agent should ask:**
- What IaC tool does your foundation use (provider-native, or multi-cloud)?
- How many IaC modules or templates comprise your foundation? How many lines of code or resource definitions?
- How much customisation sits on top of the provider's reference landing zone architecture?
- If using a multi-cloud IaC tool, do your modules use provider-specific resources exclusively, or have you abstracted any layers?

### Small Constraints

#### DPQ_O005-S1. Foundation-level DNS conditional forwarding requires on-premises reconfiguration
**Synopsis**: On-premises DNS forwards cloud subdomains to the provider's resolvers; switching updates those rules.

**Matches when the answer shows**:
- on-premises DNS uses conditional forwarding or delegated subdomains to the provider's resolver endpoints.

**Not a match**:
- hundreds of private endpoint DNS zones — DPQ_O005-M3.

**Why this tier**: standard DNS administration; coordination is the main risk (Small row).

**The agent should ask:**
- How is on-premises DNS configured to resolve cloud-hosted names today? Through conditional forwarding, delegated subdomains, or another mechanism?
- How many on-premises DNS servers would need reconfiguration? Is this automated or manual?

#### DPQ_O005-S2. Tagging taxonomies and cost allocation metadata require reimplementation
**Synopsis**: The tagging taxonomy and cost allocation set-up are implemented in the provider's tagging and policy system.

**Matches when the answer shows**:
- the foundation's tagging strategy, tag enforcement or cost-allocation tags are configured in the provider.

**Not a match**:
- the business taxonomy itself — portable knowledge.

**Why this tier**: configuration and policy set-up to documented practice (Small row).

**The agent should ask:**
- How many mandatory tags does your foundation enforce? What do they represent (cost centre, environment, owner, compliance scope)?
- Is cost allocation primarily account/subscription-based or tag-based?
- Are tags enforced at provisioning time via policy, or applied after the fact?
