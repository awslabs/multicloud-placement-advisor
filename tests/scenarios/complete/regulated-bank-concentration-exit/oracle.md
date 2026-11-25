# Regulated Bank — Concentration-Risk Exit

A UK retail bank's payments-authorisation service, today concentrated on AWS, now under a
regulator-driven mandate (operational-resilience / cloud concentration-risk rules) to remove its
single-provider dependency. The workload is largely portable; the pull is AWAY from the AWS incumbent
toward diversification, with resilience and compliance dominant. Based on published UK banking
concentration-risk multicloud reporting (Form3 triple-active, Monzo resilience framing) and
AWS/Azure FSI multicloud guidance.

## Key Characteristics

- Current provider: AWS; targets AWS / Azure / GCP; operating model distributed
- All 10 WCQ = false (portable — no technical lock-in blocking an exit)
- Inverted (concentration-risk) gravity: DPQ_D002 = this service is the alternative path to a
  payments capability whose primary is already on AWS, and the regulator requires the alternative
  NOT share the incumbent's provider — so gravity is pushed AWAY from AWS and distributed across
  the alternatives (Azure, GCP), driven by Resilience + Compliance
- No other provider-naming gravity (the exit is mandate-driven, not data/commercial-driven)
- Priorities: Performance=2, Cost=2, Resilience=5, Compliance=5, Lock-in avoidance=4

## Expected Outcome

- **Highest Gravity Provider**: Tie(azure+gcp)
- **Multicloud Readiness**: Excellent
- **Migration Complexity**: low
- **Key Insight**: Azure and GCP are tied on gravity and neither leads: the only gravity answer is the inverted DPQ_D002 (a written supervisor direction that the alternative payments path must not share the primary's provider, with no tested exit today), which takes AWS's Large score and gives it equally to Azure and GCP through Resilience and Compliance, leaving AWS with none. With all 10 readiness questions No, readiness is Excellent and moving off AWS is of low complexity.
