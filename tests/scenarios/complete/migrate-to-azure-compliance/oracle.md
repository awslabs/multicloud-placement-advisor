# Azure Compliance Migration Candidate

Portable regulated workload currently on AWS. The organisation holds an Azure enterprise
agreement and has a regulatory steer toward Azure sovereign regions; resilience and
compliance are the paramount drivers.

## Key Characteristics

- Current provider: AWS; targets AWS / Azure / GCP
- All 10 WCQ = false (fully portable)
- Azure commercial: the organisation holds an Azure enterprise agreement, but every commercial answer (DPQ_C001–C008) is false, so the agreement adds no gravity
- Azure organisational: compliance/platform team Azure-certified (DPQ_O001), governance on Azure Policy (DPQ_O005)
- Priorities: Performance=2, Cost=1, Resilience=5, Compliance=5, Lock-in avoidance=1

## Expected Outcome

- **Highest Gravity Provider**: azure
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Excellent | Good
- **Migration Complexity**: low
- **Key Insight**: Azure has the most gravity and the lead is firm: with Resilience (5) and Compliance (5) the top drivers, the Azure-certified compliance and platform team (DPQ_O001) and the Azure Policy landing zone (DPQ_O005) are the only gravity in the answers, and the fully portable architecture (all 10 WCQ false) creates none on AWS. Readiness sits on the Good/Excellent edge, so moving off AWS is of low complexity.
