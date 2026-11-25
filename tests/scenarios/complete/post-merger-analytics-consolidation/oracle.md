# Oracle — Post-merger analytics consolidation

## Story
A retail group that runs on AWS has acquired an online marketplace whose analytics platform runs on GCP. Group finance and customer analytics now need the marketplace data joined with the group data lake every day, so the acquired platform is evaluated against both its current cloud and the group's estate. The acquired company's GCP commitment is almost spent and nearly expired, while the group's large multi-year AWS commitment is running behind and at shortfall risk. The group's governance standards and landing zone are AWS-only and mandatory, with the CISO granting just a time-limited exception for the acquired platform. The strongest pull is the daily consumption of the joined data in AWS plus the commercial, governance and foundation gravity on the AWS side.

## Key characteristics
- **Current provider:** GCP (the acquired marketplace analytics platform).
- **Targets:** GCP, AWS (the current provider is one of the two targets).
- **Operating model:** primary / secondary.
- **Driver priorities:** Performance 3, Cost 4, Resilience 3, Compliance 2, Lock-in avoidance 2 (cost-led).
- **Readiness blockers answered Yes (2):**
  - **WCQ003** — ~18 TB of order and clickstream history in BigQuery native-storage tables; provider-specific partitioning and lifecycle settings would be recreated.
  - **WCQ007** — ~25 dashboards and ~40 alert rules in Cloud Monitoring and Cloud Logging that would be rebuilt in the group's stack.
  - Only two blockers, both Medium tier, so readiness is Moderate.
- **Gravity answers per provider, with the tiers Pass 1 assigned:**
  - **G001 Data hosted** — GCP = Medium and AWS = Medium; the analysis stage, whose score is what gravity uses, scored GCP 5 (Medium) and AWS 5 (Medium). ~18 TB in BigQuery with hardcoded pipeline paths vs the ~300 TB group lake the data must join daily.
  - **G003 Exclusive service** — GCP = Small (one BigQuery ML product-ranking model via standard SQL).
  - **G006 Data consumed** — AWS = Large (joined data consumed daily by QuickSight/SPICE semantic models and Glue DynamicFrame ETL into Redshift).
  - **C004 Discount programmes** — AWS = Medium (Compute Savings Plans and reserved-node pricing added on the central FinOps team's advice).
  - **C007 Spend commitment** — GCP = Small (near-expiry, ~85% consumed, ~$1.2M residual); AWS = Large (~$60M EDP, 26 months left, ~20% behind, shortfall billed at term end, this workload earmarked to help close it).
  - **O001 Team skills** — GCP = Medium (~12 certified engineers, adaptable); AWS = Large (~80 engineers, 6+ years production, deep native incident response).
  - **O004 Governance controls** — AWS = Large (Control Tower governance-as-code, custom Config/Guard rules, auto-remediation, Audit Manager evidence; CISO exception expires in 6 months).
  - **O005 Cloud foundation** — AWS = Large (~60-account Control Tower landing zone, Transit Gateway, Direct Connect); GCP = Small (single flat project, no org policies).

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: medium
- **Key Insight**: AWS has the most gravity and the lead over GCP (the current provider) is firm: the daily AWS consumption of the joined data, the shortfall-risk AWS commitment, and the AWS skills, governance and landing zone all pull toward AWS. Readiness is Moderate with only the BigQuery storage and Cloud Monitoring blockers, so moving off GCP is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** AWS, with a firm lead (642.1 vs GCP 199.4). The current provider GCP is itself a target, and its gravity is the lower of the two.
- **Readiness band:** Moderate (51.4–54.3).
- **Migration complexity:** medium (36.3–38.3). GCP's own gravity is the leaving cost of moving off it.

## Why
Two facts drive AWS's lead. First, the joined finance and customer-360 dataset is consumed every day inside AWS through provider-proprietary semantic models and ETL (G006 AWS = Large), so the data's centre of gravity is AWS. Second, the group's AWS enterprise commitment is tracking ~20% behind with shortfall billed at term end and this workload is earmarked to help close it (C007 AWS = Large), while the acquired GCP commitment is nearly spent and carries negligible residual (C007 GCP = Small); with Cost the top driver (4) this weighs heavily toward AWS. The organisational and foundation pulls (O001, O004, O005 AWS = Large) reinforce the same direction, so AWS (642.1) far outweighs GCP (199.4) and the lead is firm. Only WCQ003 and WCQ007 depress readiness, which is Moderate; with GCP's leaving cost from the BigQuery data, the ML model, the near-expiry commitment and the GCP-skilled team, moving off GCP is of medium complexity.

## Themes
- **research/themes/mergers-acquisitions.md** — consolidate vs leave-in-place after a cross-CSP acquisition, overlapping spend commitments on two providers, divergent landing zones and security baselines, combined data that must be joined across clouds, split skills / retention risk of the acquired team.
- **research/themes/commercial-commitments.md** — the shortfall-risk AWS enterprise commitment versus the near-expiry, nearly consumed acquired-side commitment driving the C007 split.
- **research/themes/bu-autonomy-governance.md** — the group's mandatory AWS governance-as-code and landing-zone standards (O004, O005) with a time-limited CISO exception.
- **research/themes/ai-analytics-pull.md** — the data-gravity and analytics-consumption pull of the joined finance and customer-360 dataset consumed daily in AWS (G001, G006).
