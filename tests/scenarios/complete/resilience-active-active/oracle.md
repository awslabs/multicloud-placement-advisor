# Resilience Active-Active

Critical financial trading platform requiring multi-provider active-active deployment to meet regulatory resilience requirements and eliminate single-provider failure risk.

## Key Characteristics

- Real-time trading platform built active-active across providers for maximum resilience
- FCA/SEC operational-resilience mandates: an active replica is kept in sync on each provider (DPQ_G001), the dedicated private network path to each is required (DPQ_G003), and both landing zones were built in parallel to satisfy the regulatory active-active mandate (DPQ_O005)
- Active-active data replication across AWS Aurora and Azure Cosmos DB
- PCI-DSS and SOX compliance maintained on both providers
- Dual connectivity: Direct Connect + ExpressRoute
- Cross-trained team: 6 AWS engineers + 4 Azure engineers
- Dual financial commitments: $1.5M/year AWS + $1.2M/year Azure
- Cost is explicitly deprioritized (1) - resilience at any cost

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: medium
- **Key Insight**: AWS has the most gravity and the lead is firm: with Resilience (5) and Compliance (5) jointly dominant and Cost (1) deprioritised, the six-engineer AWS team with over three years of production operations, the AWS-side runbooks and $1.5M/year commitment, and the Aurora active replica outweigh the less experienced Azure half of the active-active estate. Readiness is Moderate and moving off AWS is of medium complexity.
