# Post-Merger AWS + Azure Estate

A customer-facing order-management platform that entered the company through an acquisition. The
acquirer runs on AWS; the acquired business was built on Azure, where this workload's data,
commercial commitment and operational skills still sit. Neither footprint was chosen for this
workload — both are inherited and substantial, producing a genuine two-way AWS-vs-Azure contest.
Based on published M&A-driven multicloud patterns (Flexera 2026, multi-cloud BI consolidation).

## Key Characteristics

- Current provider: Azure; targets AWS / Azure / GCP; operating model single
- All 10 WCQ = false (portable; the contest is organisational/commercial, not technical lock-in)
- Azure pull (the acquired estate): 20TB order DB + history in Azure SQL read continuously
  (DPQ_G001), multi-year Azure committed spend with ~2yr remaining (DPQ_C007), the Azure-skilled
  team that came across in the acquisition (DPQ_O001)
- AWS pull (the acquiring parent): latency-sensitive synchronous integration to AWS-hosted
  fulfilment/inventory on every order (DPQ_G005), and the parent's AWS landing zone + central
  platform/governance team with a consolidate-onto-AWS mandate (DPQ_O005)
- GCP: no gravity (not part of either footprint)
- Priorities: Performance=3, Cost=4, Resilience=3, Compliance=2, Lock-in avoidance=3

## Expected Outcome

- **Highest Gravity Provider**: azure
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Good | Excellent
- **Migration Complexity**: medium
- **Key Insight**: Azure (the current provider) has the most gravity and the lead over AWS is firm: the 20TB Azure SQL order data, the live Azure commitment and the operating team sit there, outweighing the parent's latency-sensitive AWS integration and AWS landing zone, so the consolidate-onto-AWS mandate runs against where this workload's gravity points; GCP has no gravity. Readiness is Good in most runs and Excellent in some, and moving off Azure is of medium complexity.
