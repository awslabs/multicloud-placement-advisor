# DPQ_O001: Team Skills

## Question
Does the workload business unit have significant operational experience and skills with a provider?

## Question Goal
Identifies team expertise that creates operational efficiency but limits flexibility. Determines whether the workload's business unit has deep skills concentrated in one provider, and what the retraining cost and operational risk would be for placement on an alternative provider.

## Scope
**Covers**: Provider-specific certifications held by the team, years of operational experience on a specific provider, depth of troubleshooting and incident response expertise, hiring pipeline and talent availability for specific provider skills, training investment required for an alternative provider, operational risk during the skills transition period, cross-training and multi-cloud skills within the team, team size and concentration of expertise in key individuals.
**Does not cover**: BU organisational scope and standardisation (DPQ_O002), BU-built accelerators and reusable assets (DPQ_O003), BU governance and compliance controls (DPQ_O004), cloud foundation infrastructure (DPQ_O005), usage rights and technical capability barriers (WCQ010), provider solution accelerators (DPQ_D004), industry expertise of the provider (DPQ_D003).

## Severity Test

**This question measures**: How deep the team's operational skills and experience are concentrated in one provider, creating organisational gravity that resists placement on an alternative.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The team's production expertise — incident response, troubleshooting, performance tuning — is deeply embedded in one provider's tooling and has been built over years of operational experience. Key-person risk may concentrate this further. Replicating this expertise on another provider would take 6+ months of production operation. | The answer names a provider AND ANY ONE of: (1) multi-year production operations experience on it; (2) provider-specific incident response or troubleshooting skills; (3) expertise concentrated in a small number of individuals with no cross-training. | both deep production expertise and key-person concentration; regulated or complex environment; no one has target-platform experience. | expertise is documented in runbooks and spread across several people. |
| **Medium** | The team holds provider-specific certifications and uses provider-native operational tooling (monitoring, deployment, IaC), but the underlying skills are adaptable. Retraining is a structured effort of weeks to months, not a ground-up rebuild. | The answer names a provider AND ANY ONE of: (1) certification investment; (2) use of provider-native operational tooling; (3) a hiring pipeline oriented to one provider — AND no deep production troubleshooting dependency or key-person concentration. | specialty certifications with no equivalent elsewhere; all operational tooling is provider-native; hiring targets one provider only. | some vendor-neutral tooling is already in use. |
| **Small** | The team has some provider familiarity but also uses vendor-neutral tooling (Kubernetes, Terraform, cross-platform observability), holds cross-cloud certifications, or has members with multi-provider experience. Switching providers requires standard upskilling, not re-specialisation. | ANY ONE of: (1) cross-provider experience within the team; (2) use of vendor-neutral tooling and practices; (3) an established training programme that has successfully upskilled teams before. The existence of provider training courses on its own does not establish this tier. | only a few members have multi-provider experience. | the team has migrated workloads between providers before. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_O001-ORG-L1. Contoso Settlements platform team: years of AWS production expertise held by two engineers
**Synopsis**: Contoso's Settlements platform team has seven years of AWS production expertise concentrated in two engineers with no cross-training.

**Matches when the answer shows**:
- the answer names the Settlements platform, the Settlements workload or its platform team.

**What the organisation knows**:
- The team has run the Settlements workload in production on AWS for seven years, resolving several hundred production incidents using AWS's native log-analytics query language and its proprietary threat-detection and investigation services.
- Deep incident-response and performance-tuning expertise is concentrated in two senior engineers who author every runbook; there is no cross-training and the runbooks reference AWS tooling throughout.
- A past internal readiness review concluded that rebuilding this operational muscle memory on another provider would take well over six months of target-platform production operation, because the diagnostic instincts and runbook library are tightly coupled to AWS.

**Not a match**:
- a team or workload the answer does not name as the Settlements platform — it is not unequivocally this team.

**Why this tier**: multi-year AWS production experience, provider-specific incident-response expertise, and key-person concentration with no cross-training (Large row).

## External Knowledge

### Large Constraints
#### DPQ_O001-L1. Concentrated incident response and troubleshooting expertise in proprietary toolchains
**Synopsis**: The team's incident response and troubleshooting skills are built in one provider's toolchain (query languages, detection, runbooks) over years of production.

**Matches when the answer shows**:
- the team has operated the workload in production on one provider for years, OR
- its incident response, log analytics, threat hunting or troubleshooting relies on that provider's own query languages, detection services, investigation tools or runbooks.

**Not a match**:
- certifications or day-to-day use of native tooling without production troubleshooting depth — DPQ_O001-M1 / -M3.
- troubleshooting standardised on a cross-platform observability tool — weaker; ask which tools the team uses in incidents.

**Why this tier**: operational intuition and incident pattern recognition cannot be trained in a classroom — they take months (6+ in complex or regulated environments) of production operation on the target to rebuild.

**The agent should ask:**
- How many years has the team operated this workload in production on the current provider?
- How many production incidents has the team resolved, and does the team have documented runbooks that reference provider-specific tooling?
- Does the team use the provider's native query language for log analytics and threat hunting, or has it standardised on a cross-platform observability tool?
- How many team members can independently diagnose and resolve a production outage without escalating externally?

#### DPQ_O001-L2. Key-person dependency for provider-specific operational knowledge
**Synopsis**: The team's provider expertise sits with one or two people, so the workload is fragile now and any move depends on those same people.

**Matches when the answer shows**:
- deep provider expertise (security operations, cost optimisation, architecture, incident response) is held by one or two individuals, with no cross-training, or exists only as tacit knowledge.

**Not a match**:
- expertise spread across the team and documented in runbooks.
- governance or ownership structure of the business unit — DPQ_O002 / DPQ_O004.

**Why this tier**: moving needs distributed expertise that does not exist today, built while those individuals also keep production running.

**The agent should ask:**
- How many team members have production-level operational expertise on the current provider (not just development or deployment, but incident response and troubleshooting)?
- If those individuals were unavailable, could the remaining team maintain the workload's SLAs?
- Is provider expertise documented in runbooks, or does it exist only as tacit knowledge?
- Has the team experienced a production incident where the outcome depended on one person's provider-specific knowledge?

### Medium Constraints
#### DPQ_O001-M1. Provider-specific certification investment creating sunk-cost bias
**Synopsis**: The team has invested in one provider's certifications, which carry no credit to another provider's path.

**Matches when the answer shows**:
- the team holds provider-specific certifications (foundational, professional or specialty) or the organisation invests its training budget in one provider's certification path.

**Not a match**:
- vendor-neutral certifications (e.g. from cloud-native standards bodies or infrastructure-as-code tool vendors) — they carry across providers (Small).

**Why this tier**: the credentials and implementation detail do not transfer, but the underlying cloud concepts do — recertifying adapts existing capability.

**The agent should ask:**
- What provider-specific certifications does the team hold, and at what level (foundational, professional, specialty)?
- Does the team hold any vendor-neutral certifications (e.g., from cloud-native standards bodies or infrastructure-as-code tool vendors)?
- What percentage of the team's certifications are in provider-specific specialty areas that have no equivalent on other providers?
- What is the organisation's annual training and certification budget, and how much has been invested in the current provider?

#### DPQ_O001-M2. Hiring pipeline and talent pool constrained to a single provider
**Synopsis**: The team's hiring pipeline, job descriptions and interviews target one provider's skills, so switching restructures recruitment.

**Matches when the answer shows**:
- recruitment, job descriptions or interview processes are built around one provider's services or certifications, OR hiring for that provider's skills is hard in the organisation's region.

**Not a match**:
- adjacent technology-ecosystem skills on their own (e.g. enterprise directory or middleware) — ask whether hiring is aligned to a provider.

**Why this tier**: restructuring hiring means adapting existing HR processes for a new target — talent availability varies by region and role.

**The agent should ask:**
- What cloud provider skills does the team's current hiring pipeline target?
- In the organisation's geography and industry, how difficult has it been to hire for the current provider's skills? Would hiring for an alternative provider be easier or harder?
- Does the team have existing technology ecosystem skills (enterprise directory, application frameworks, enterprise middleware) that create an adjacency advantage with a specific provider?
- How many open positions are currently unfilled due to skills scarcity on the current provider?

#### DPQ_O001-M3. Proprietary operational tooling expertise that does not transfer
**Synopsis**: The team operates through one provider's native monitoring, query, deployment and automation tooling, whose skills must be relearned elsewhere.

**Matches when the answer shows**:
- daily operations use the provider's native observability stack, query languages, infrastructure-as-code format or automation services, OR
- the team runs managed container orchestration and depends on that provider's managed-service features (networking, storage provisioning, identity, auto-scaling).

**Not a match**:
- cross-platform observability and vendor-neutral infrastructure-as-code — Small.
- container orchestration skills on their own as proof of portability — the provider-specific managed layer still has to be learned.

**Why this tier**: the team retrains on equivalent but different tools — restructuring existing capability with documented alternatives.

**The agent should ask:**
- Has the team standardised on the provider's native observability stack, or does it use a cross-platform observability tool?
- Does the team use the provider's native infrastructure-as-code format, or a vendor-neutral tool?
- Are operational runbooks and automation scripts built on provider-specific services, or on portable tooling?
- If the workload runs on managed container orchestration, how much of the operational process depends on provider-specific managed service features versus standard orchestration APIs?

### Small Constraints
#### DPQ_O001-S1. Formal training programme availability and self-service learning resources
**Synopsis**: The organisation has an established training programme that has upskilled teams on new platforms before.

**Matches when the answer shows**:
- the organisation runs a structured cloud training programme, OR it has successfully upskilled teams on a new technology platform before.

**Not a match**:
- provider training catalogues existing on their own — they mitigate only once the team's current skill depth and concentration is known (DPQ_O001-L1, -L2).
- a team with years of single-provider incident-response expertise — Large, whatever training exists.

**Why this tier**: training paths are documented for every major provider; following them needs time and budget, not new capability.

**The agent should ask:**
- What is the team's current provider-specific operational skill depth and concentration (see L1, L2 probes) — is expertise broad and cross-trained, or narrow and concentrated in a few individuals with deep single-provider production experience?
- Does the organisation have an established cloud training programme, or is skills development ad-hoc?
- What is the team's capacity to dedicate time to training (e.g., structured learning days, or only on-the-job learning)?
- Has the organisation successfully upskilled teams on a new technology platform before? What was the timeline?

#### DPQ_O001-S2. Cross-training and multi-cloud skills within the team
**Synopsis**: The team already has cross-provider experience or vendor-neutral skills that carry to another provider.

**Matches when the answer shows**:
- team members have hands-on experience with more than one provider, have migrated workloads between providers, or the team uses vendor-neutral infrastructure-as-code, orchestration or observability tooling.

**Not a match**:
- container skills alone, with the operational layer on one provider's managed service — DPQ_O001-M3.

**Why this tier**: existing cross-provider skills directly lower switching cost; assessing them is a standard skills audit.

**The agent should ask:**
- What percentage of the team has hands-on experience with more than one cloud provider?
- Does the team use any vendor-neutral tools (infrastructure as code, container orchestration, observability) that would transfer to an alternative provider?
- Has the organisation invested in cloud-native standards body certifications alongside provider-specific certifications?
- Are there team members who have previously migrated workloads between providers?
