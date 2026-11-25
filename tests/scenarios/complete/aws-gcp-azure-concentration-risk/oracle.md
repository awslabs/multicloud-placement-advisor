# AWS-GCP-Azure Concentration Risk

Mobile banking channel that serves as an alternative to an existing online channel on AWS, with data and commercial gravity distributed across all three major providers.

## Key Characteristics

- Current provider: AWS (primary), but workload distributed across providers
- Operating model: distributed
- All 10 WCQ = false (fully portable architecture — containers, open standards, Terraform)
- Data gravity split: AWS (S3 customer metadata), GCP (analytics cluster)
- DPQ_D002 = true for AWS (concentration risk — alternative channel to online banking on AWS, pushes AWAY from AWS)
- Commercial: Azure $100M commitment (largest), AWS $40M, GCP $40M
- Organisational: AWS Terraform IaC (but portable)
- Priorities: Performance=3, Cost=2, Resilience=5, Compliance=5, Lock-in avoidance=1

## Expected Outcome

- **Highest Gravity Provider**: azure | Tie(azure+gcp)
- **Gravity Lead**: Not firm
- **Multicloud Readiness**: Good
- **Migration Complexity**: medium
- **Key Insight**: Azure has the most gravity but the lead is not firm: the DPQ_D002 concentration-risk pull away from AWS is credited equally to Azure and GCP through the high-priority Resilience (5) and Compliance (5) drivers, and Azure edges GCP only on its commercial terms (DPQ_C004), with incumbent AWS a distant third despite its S3 data. Readiness is Good on the fully portable design, and moving off AWS is of medium complexity because of the leaving cost of the 60TB replicated S3 data and the AWS-specific Terraform.
- **Note**: Tie(azure+gcp) is an edge position: Azure's lead over GCP is not firm (its share is about half), and a GCP DPQ_G006 score of 2 instead of 1 gives GCP the same gravity as Azure's DPQ_C004 edge (14.2), so the two tie.
