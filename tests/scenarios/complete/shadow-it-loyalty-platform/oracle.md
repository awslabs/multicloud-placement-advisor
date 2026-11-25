# Oracle: Shadow-IT Customer Loyalty Platform

## Story
Marketing built a customer loyalty and rewards platform on its own Azure subscription, outside central IT, on a departmental credit card. It quietly became business-critical and then failed an internal audit because it sits outside the company's security and compliance coverage. Central IT's mature cloud foundation — landing zone, security operations, audit evidence and an under-consumed spend commitment — is all on AWS. The platform, however, is built heavily on provider-specific Azure services, so pulling it onto the central AWS estate needs genuine re-engineering, not a lift-and-shift.

## Key characteristics
- **Current provider:** Azure (a single shadow subscription).
- **Targets:** Azure, AWS (primary/secondary operating model).
- **Driver priorities:** Compliance 5 (top), Cost 3, Resilience 3, Performance 2, Lock-in avoidance 2.
- **Readiness blockers answered Yes (5):** WCQ001 durable serverless workflows (Azure Durable Functions); WCQ002 business logic in DB stored procedures/triggers (Cosmos server-side JS + Azure SQL T-SQL); WCQ003 provider-native document DB features (Cosmos DB SQL API, change feed); WCQ006 provider consumer identity (Azure AD B2C custom policies); WCQ008 portal-built, provider-specific deployment (ARM/Bicep + Azure DevOps).
- **Gravity answers per provider, with the tiers Pass 1 assigned:**
  - Azure: G001 data in Cosmos — Medium; G004 loose OIDC/REST coupling to the marketing portal — Small; C007 pay-as-you-go, no commitment — Small; O001 six Azure-certified marketing devs — Medium; O002 marketing BU standardised on Azure — Medium; O005 flat single subscription — Small.
  - AWS: C004 EDP discount rate + flexible Compute Savings Plans — Medium; C007 ~$40M under-consumed, non-cancellable EDP commitment — Large; O001 ~40-engineer platform team, 6+ yrs production — Large; O004 central SOC, custom Config/Guard rules, SOC 2/PCI evidence — Large; O005 Control Tower landing zone, ~120 accounts, Transit Gateway, SCPs — Large.

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Poor
- **Migration Complexity**: medium
- **Key Insight**: AWS has the most gravity and the lead is firm: central IT's ~40-engineer team, its SOC and audit-evidence coverage that the audit finding requires, the ~120-account landing zone and the under-consumed ~$40M commitment all sit on AWS, against a pay-as-you-go Azure subscription run by six marketing developers. Readiness is Poor, held back by five Azure-specific blockers (Durable Functions, DB-embedded logic, Cosmos-native storage, Azure AD B2C identity, portal/Bicep deployment), so moving off Azure is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** AWS, with a firm lead over Azure.
- **Readiness band:** Poor (33.7–35.1).
- **Migration complexity:** medium (49.9–51.2). Azure is both the current provider and a target;
  its own gravity (169.5) is the leaving cost that, with the readiness gap, sets the complexity of moving off Azure.

## Why
The largest gravity pulls are the three AWS Large organisational links — O001 (deep ~40-engineer AWS operations over 6+ years), O004 (central SOC and audit evidence on AWS, with the audit finding mandating that coverage) and O005 (the mature Control Tower landing zone with ~120 vended accounts and SCPs) — each contributing the most gravity because the organisational family carries the largest share of the weighted drivers. Against a Compliance-weighted (5) priority set, the audit finding makes O004 the heaviest single link. They are reinforced by a further Large commercial pull, C007 (the ~$40M, non-cancellable, under-consumed AWS commitment central IT wants to fill, which contributes less gravity than the organisational links), and a Medium one, C004 (AWS discount coverage). Azure's pulls are real but lighter — mostly Medium/Small skills, BU standardisation and ~6 TB of Cosmos data — so aggregate gravity clearly favours AWS (426.8 vs 169.5) and the lead is firm.

Readiness is Poor because five readiness blockers are true (Durable Functions, DB-embedded logic, Cosmos-native storage, Azure AD B2C identity, portal/Bicep deployment). Azure's own gravity is comparatively light (a pay-as-you-go subscription with no commitment, a flat single subscription, a small junior team), so the leaving cost is modest and moving off Azure is of medium complexity despite the Poor readiness.

**The audit finding.** The internal audit requires the platform to be brought under central IT's governance and audit-evidence coverage, which the O004 answer states exists only on AWS. That requirement is what gives O004 its Large weight under Compliance (5); the five portability blockers are what make the platform hard to move.

## Themes
Combines research/themes/bu-autonomy-governance.md patterns: **3 (shadow IT account becomes production)**, **1 (central landing zone pulls BU workloads to the foundation provider)**, **6 (cloud-of-choice mandate)**, **8 (central security/observability tooling decides placement)**, and **5 (skills concentrated on one provider)** — with the central-foundation pulls (O004/O005/C007 on AWS) set against a provider-specific Azure shadow build whose readiness debt makes it hard to move.
