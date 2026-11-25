# WCQ006: Proprietary Security

## Question
Does the workload use security approaches that are not based on open standards or broadly supported methods?

## Question Goal
Determines how severely the security implementation constrains placement. Covers provider-specific IAM models, proprietary encryption and KMS, secrets management, identity federation, compliance controls, and security policy language differences. Security lock-in cannot be migrated incrementally and blocks compliance on the target.

## Scope
**Covers**: Provider-specific IAM models (roles, policies, service accounts, cross-service trust), proprietary encryption and KMS (key non-exportability), secrets management portability, identity federation implementations, workload identity patterns tied to metadata services, compliance controls implemented through provider-specific services, proprietary WAF implementations, DLP/data classification services, audit logging format portability, certificate management differences, security policy language differences.
**Does not cover**: Compute (WCQ001), database-level security embedded in the database engine (WCQ002), storage-specific access controls (WCQ003), service integration (WCQ004), network security infrastructure/firewalls (WCQ005), observability (WCQ007), deployment (WCQ008), source access (WCQ009), licensing (WCQ010), compliance certifications (Differentiation section). When citing NIST or other standards body documents, cite the PRIMARY source URL — not secondary news reporting.

## Severity Test

**This question measures**: how deeply the workload's security implementation is coupled to a single provider's proprietary IAM, encryption, compliance, and trust models — and therefore how much must be re-architected to operate on a different provider.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Security architecture is structurally bound to the provider — proprietary IAM policy languages with complex cross-service trust chains, provider-managed encryption keys whose ciphertext cannot be decrypted elsewhere, or extensive compliance-as-code rules written in the provider's native format. Migration requires re-authoring IAM policies, decrypting and re-encrypting data estates, and rebuilding compliance rule libraries from scratch. | ALL of: (1) the answer names specific provider-native IAM, key management or compliance services in active use; AND (2) indicates significant scale or complexity (many policies, cross-account or multi-hop trust, large data volumes encrypted with provider-managed keys, custom compliance rules). | several of these together; very large encrypted volumes; multi-hop trust chains. | an external key manager or policy-as-code layer already sits above provider IAM. |
| **Medium** | Security uses provider-specific services but in bounded, adaptable ways — workload identity bindings on managed Kubernetes, secrets stored in the provider's secrets manager with references spread across config, provider-native WAF with custom rules, or provider-specific DLP classifiers. These can be re-implemented on a target provider using documented procedures without re-architecting the workload itself. | ALL of: (1) the answer identifies provider-native security services in use; AND (2) describes usage that is contained (e.g. secrets referenced via environment variables, WAF with moderate custom rules, Kubernetes workload identity, a set of custom DLP classifiers) rather than architecturally pervasive. | references are embedded in code; many custom classifiers or rules. | references are abstracted behind configuration. |
| **Small** | Security relies on open standards with only thin provider-specific configuration — OIDC/SAML federation with provider-side trust setup, audit logs consumed through a normalisation layer, or managed TLS certificates that can be re-issued. The provider coupling is in configuration, not architecture. | ANY ONE of: (1) the answer states that security is built on open standards (OIDC, SAML, ACME, OCSF); (2) describes provider-specific usage limited to certificate management, federation trust configuration, or log format adaptation. Infrastructure-as-code or bring-your-own-key do not on their own establish this tier: they make security reproducible or give key custody, not portability. | private PKI or mutual TLS. | public-CA certificates only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ006-ORG-L1. Contoso Regulated Data Platform: large AWS IAM policy estate and AWS-KMS-bound encryption
**Synopsis**: Contoso's Regulated Data Platform has hundreds of "AWS" IAM policies with cross-account trust, and all data encrypted under AWS KMS.

**Matches when the answer shows**:
- the answer names the Regulated Data Platform (Contoso's regulated data platform).

**What the organisation knows**:
- Authorisation is implemented as several hundred fine-grained policies in AWS's proprietary IAM policy language, with complex cross-account trust chains and provider-specific condition keys — the action namespaces and resource-addressing scheme map to no other provider one-to-one.
- The entire data estate at rest is encrypted with AWS-managed KMS keys, using envelope encryption where data keys are wrapped by AWS's KMS; the ciphertext is in AWS's unpublished format and can only be decrypted by calling AWS's KMS API.
- A prior portability assessment flagged that migration would require re-authoring the full IAM policy library from scratch and decrypting then re-encrypting the whole encrypted data estate under a new provider's KMS, because neither the policies nor the ciphertext are portable.

**Not a match**:
- a platform the answer does not name as the Regulated Data Platform — it is not unequivocally this workload.

**Why this tier**: a large proprietary IAM policy estate and provider-locked encryption (Large row).

## External Knowledge

### Large Constraints
#### WCQ006-L1. Provider-Native IAM Policy Languages Are Structurally Incompatible and Non-Portable
**Synopsis**: The workload's authorisation is a large body of fine-grained policies in the provider's proprietary IAM policy language.

**Matches when the answer shows**:
- the workload's authorisation logic is encoded in the provider's IAM policy language — fine-grained conditions, resource-based policies, attribute-based conditions or cross-account trust. Using the provider's IAM service on its own does not show this.

**Not a match**:
- a few coarse role assignments — contained (Medium or Small).
- storage-specific access policies — WCQ003-M13.

**Why this tier**: action namespaces, condition keys and authorisation models do not map; every policy is re-authored from its intent — months for large estates.

**The agent should ask:**
- How many IAM policies does this workload use? Are they managed centrally or per-service?
- Do policies use advanced features like resource-based policies, cross-account trust, or attribute-based access control conditions?
- Are IAM policies generated programmatically (via infrastructure-as-code) or manually configured?
- Has the organisation invested in a policy-as-code layer (e.g., using an open-source policy engine) that abstracts above the provider's native IAM?

#### WCQ006-L2. Provider-Managed Encryption Keys and Ciphertext Are Non-Exportable by Design
**Synopsis**: The workload's data at rest is encrypted with provider-managed keys, so the ciphertext can only be decrypted through that provider's key service.

**Matches when the answer shows**:
- data at rest is encrypted with provider-managed or provider-generated keys (including envelope encryption where data keys are wrapped by the provider's key service), at meaningful volume.

**Not a match**:
- keys held in an external key manager the workload controls — weaker.
- imported key material (bring your own key) taken as portability — symmetric ciphertext stays provider-bound.

**Why this tier**: all encrypted data must be decrypted, moved securely and re-encrypted, with key policies and rotation rebuilt.

**The agent should ask:**
- Is data at rest encrypted using provider-managed keys, customer-managed keys within the provider, or externally managed keys (e.g., via a third-party key manager)?
- How much data is encrypted? What is the volume and distribution across services?
- Does the workload use envelope encryption where the data encryption keys (DEKs) are wrapped by the provider's key management service?
- Has the organisation deployed an external key management solution that could provide key portability?
- Are there regulatory or compliance requirements governing how key material must be handled during migration?

#### WCQ006-L3. Compliance-as-Code Rules Are Provider-Specific and Non-Transferable
**Synopsis**: The workload operates under a large compliance-as-code rule library in the provider's native compliance service.

**Matches when the answer shows**:
- the workload is governed by managed or custom compliance rules (conformance packs, policy initiatives, constraints) in the provider's native compliance service, AND that rule set, its remediations or its evidence would have to be rebuilt in the target's model.

**Not a match**:
- compliance rules in a provider-agnostic policy engine — weaker.
- the compliance evidence or certification question — DPQ_D009.

**Why this tier**: rules reference provider resource types and schemas; the library is re-implemented and re-validated — multi-month in regulated settings.

**The agent should ask:**
- How many compliance rules (managed and custom) does the workload operate under?
- Are rules generated from compliance frameworks (NIST, CIS, PCI-DSS) using the provider's built-in mappings?
- How much custom compliance logic has been written (custom evaluation functions, custom policy definitions)?
- Does the organisation use a provider-agnostic policy engine (such as an open-source general-purpose policy engine) for compliance evaluation?
- Who owns the compliance rule library — is it a central security team, and are they staffed to re-implement?
- Does the compliance program rely on auto-remediation coupled to the provider's native automation service (e.g., automatic remediation actions tied to policy definitions), which would need to be rebuilt alongside the rules themselves?

#### WCQ006-L4. Cross-Service Trust Chains Are Architecturally Unique to Each Provider
**Synopsis**: The workload's services authenticate through provider-specific trust chains (role assumption, scope assignments, impersonation), often multi-hop.

**Matches when the answer shows**:
- services rely on provider-native service-to-service trust — cross-account or cross-project access, assumed roles, managed identities, impersonation — especially multi-hop chains.

**Not a match**:
- trust between separate workloads as a co-location question — DPQ_G004-L3.

**Why this tier**: the trust primitives differ, so the trust architecture is redesigned, not reconfigured.

**The agent should ask:**
- Does the workload use cross-account or cross-project trust relationships?
- How many services in the workload rely on provider-native service-to-service authentication (e.g., service roles, managed identities)?
- Are there multi-hop trust chains (identity A delegates to B delegates to C)?
- Has the organisation documented its trust architecture, or is it implicitly encoded in IAM configurations?

### Medium Constraints
#### WCQ006-M1. Workload Identity Mechanisms for Kubernetes Are Provider-Specific
**Synopsis**: The workload's Kubernetes pods get cloud identities through the provider's workload-identity binding mechanism.

**Matches when the answer shows**:
- managed Kubernetes services bind service accounts to cloud IAM identities through the provider's workload-identity mechanism.

**Not a match**:
- a portable workload identity layer (e.g. SPIFFE/SPIRE) already deployed.

**Why this tier**: manifests and trust bindings are modified by documented procedures; application code using standard SDKs is unchanged.

**The agent should ask:**
- Does the workload run on managed Kubernetes? Which provider's Kubernetes service?
- How many services use the provider-native Kubernetes workload identity mechanism?
- Are service account bindings managed through infrastructure-as-code, making them systematically replaceable?
- Has the organisation evaluated or deployed SPIFFE/SPIRE as a portable identity layer?

#### WCQ006-M2. Secrets Management Services Embed Provider-Specific References Throughout Workload Configuration
**Synopsis**: The workload's secrets live in the provider's secrets manager, referenced by provider identifiers across configuration, with provider rotation.

**Matches when the answer shows**:
- secrets are stored in the provider's native secrets manager and referenced across code, configuration, IaC or pipelines, OR rotated through provider-native integrations.

**Not a match**:
- a cross-provider secrets manager.

**Why this tier**: secret values are portable; references and rotation logic are updated wherever they appear.

**The agent should ask:**
- How many secrets are stored in the provider's native secrets manager?
- Are secret references embedded in application code, or abstracted through environment variables or a configuration layer?
- Does the workload use provider-specific automatic rotation (e.g., database credential rotation via provider-native integrations)?
- Has the organisation considered a cross-provider secrets management solution?

#### WCQ006-M3. DLP and Data Classification Taxonomies Are Non-Portable
**Synopsis**: The workload uses the provider's DLP or classification service with custom detectors or classification-driven workflows.

**Matches when the answer shows**:
- a provider-native DLP or data classification service is used, with custom identifiers or classifiers, or results drive downstream automation.

**Not a match**:
- sensitivity labelling as compliance-evidence lock-in across an ecosystem — DPQ_D009-M3.

**Why this tier**: classification intent transfers; custom rules are re-implemented and tuned.

**The agent should ask:**
- Does the workload use a provider-native DLP or data classification service?
- How many custom classification rules or data identifiers has the organisation defined?
- Are classification results used downstream in automated workflows (e.g., triggering alerts, blocking data movement)?
- Is classification integrated with provider-specific features (sensitivity labels in documents, data masking in analytics, or document rights management), deepening the ecosystem coupling beyond detection alone?

#### WCQ006-M4. WAF Rules Use Provider-Specific Configuration Languages with Partial Standards Coverage
**Synopsis**: The workload's web application firewall uses the provider's WAF with custom rules, rate limits or bot management beyond the common baseline.

**Matches when the answer shows**:
- a provider-native WAF is used with custom rules, exclusions, rate limiting, bot management or provider-specific managed rule sets.

**Not a match**:
- network firewalls — WCQ005.

**Why this tier**: the baseline is a common start; custom rules and tuning are re-implemented; a baseline-only WAF is the weaker case.

**The agent should ask:**
- Does the workload use a provider-native WAF or a third-party WAF appliance?
- How many custom WAF rules has the organisation created beyond the managed rule sets?
- Is the WAF configuration managed through infrastructure-as-code?
- Does the workload rely on provider-specific WAF features (bot management, account takeover prevention, fraud detection)?

### Small Constraints
#### WCQ006-S1. Audit Log Formats Differ but Standards-Based Normalisation Is Emerging
**Synopsis**: The workload's audit logs feed a SIEM or reports that parse the provider's audit schema, which can be normalised.

**Matches when the answer shows**:
- the concern is audit log schema in SIEM rules, compliance reports or alerting pipelines.

**Not a match**:
- observability log queries and alerts — WCQ007.

**Why this tier**: pipelines are adapted with ETL and schema mappings; open schemas (e.g. OCSF) help.

**The agent should ask:**
- Where do audit logs flow today — a SIEM, a data lake, a compliance reporting tool?
- Does the current pipeline parse provider-specific log fields, or does it already normalise to a common schema?
- How many alerting rules or compliance reports depend on the specific audit log schema?
- Has the organisation adopted or evaluated OCSF or another normalisation standard?

#### WCQ006-S2. Certificate Lifecycle Management Varies in Exportability and Automation
**Synopsis**: The workload's TLS certificates come from the provider's managed certificate service and are tied to its endpoints.

**Matches when the answer shows**:
- managed TLS certificates are bound to provider load balancers or CDN, or exportability and automation are the concern.

**Not a match**:
- certificates the workload owns and installs itself, with no provider certificate service — no provider coupling.

**Why this tier**: public-CA certificates can be re-issued anywhere; the work is operational; private PKI, mutual TLS or pinning is the stronger case.

**The agent should ask:**
- Does the workload use provider-managed certificates or externally issued certificates?
- Are certificates tightly integrated with provider-specific load balancers or CDN services?
- How many certificates are in use, and how are they rotated?
- Does the organisation use an ACME-compatible certificate automation workflow?
- Does the workload depend on private PKI, mutual TLS, or certificate pinning — cases that involve non-exportable CA hierarchies or service-mesh identity and carry a larger migration effort than public-CA TLS alone?

#### WCQ006-S3. Identity Federation Configuration Differs Despite Standards-Based Protocols
**Synopsis**: The workload federates identity over OIDC or SAML; only the provider-side trust and attribute mapping differ.

**Matches when the answer shows**:
- federation with external identity providers or other clouds uses standard OIDC or SAML.

**Not a match**:
- reliance on provider-specific extensions (conditional access, permission sets) — weaker portability.

**Why this tier**: protocol-level portability; per-provider trust setup is documented.

**The agent should ask:**
- Does the workload federate with the organisation's own identity provider (corporate IdP) or with external identity providers?
- Are federation integrations using standard OIDC/SAML, or do they rely on provider-specific extensions (e.g., conditional access policies, permission sets)?
- How many federated trust relationships exist?
- Does the workload use cross-cloud identity patterns (one provider authenticating workloads from another)?
