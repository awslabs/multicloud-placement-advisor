# Cost-Arbitrage Portable Workload

A batch media-transcoding and rendering workload kept deliberately cloud-agnostic so the
organisation can place capacity where pricing is best and preserve negotiating leverage. Fully
portable (containers, open formats). It carries an AWS committed-spend discount today, but GCP's
preemptible / sustained-use pricing is attractive for the burst compute, and the FinOps team
prioritises cost above all. Based on published cost-arbitrage / negotiating-leverage multicloud
reporting (CIO "cost still biggest driver", Promethium cost-leverage guidance).

## Key Characteristics

- Current provider: AWS; targets AWS / Azure / GCP; operating model single
- All 10 WCQ = false (fully portable — the whole point is placement flexibility)
- AWS pull (cost): existing AWS Compute Savings Plan with ~14 months left that the steady-state
  transcoding tier consumes (DPQ_C007, Large — a non-cancellable commitment with 12+ months left)
- GCP pull (cost): burst rendering tier qualifies for GCP preemptible/spot + sustained-use
  discounts (DPQ_C004, Small — no contractual obligation), and GCP per-second billing and
  sustained-use pricing align better with the bursty, short-lived jobs (DPQ_C008, Medium) — both
  Cost-driven
- Azure: no gravity
- Priorities: Cost=5 (dominant), Lock-in avoidance=4, Performance=2, Resilience=2, Compliance=1

## Expected Outcome

- **Highest Gravity Provider**: aws | Tie(aws+gcp)
- **Gravity Lead**: Not firm
- **Multicloud Readiness**: Excellent
- **Migration Complexity**: low
- **Key Insight**: On these answers the single AWS Compute Savings Plan commitment (C007, Large) narrowly outweighs GCP's two cost advantages (C004 preemptible/sustained-use discounts, C008 burst-aligned pricing), so AWS has the most gravity in most runs but the lead is not firm: GCP sits close behind and ties AWS in one run. Readiness is Excellent with all ten workload constraints false, so moving off AWS is of low complexity.

## Outcome Detail (story)

- **Highest gravity provider:** AWS, or tied AWS+GCP. This is a
  pure cost contest on the Cost driver (priority 5): every gravity answer is Cost-driven. The AWS
  savings plan scores Large (8); GCP's preemptible/sustained-use discounts score Small
  (2, sometimes 3) and its per-second/sustained-use pricing fit scores Medium (5). That puts
  AWS at about 8 points-equivalent against GCP's 7, and level with GCP when C004 scores 3.
- **Gravity lead:** not firm. Rank acceptability for AWS is 88.5%, just under the 90% firm
  threshold, because GCP is close enough behind that ordinary within-tier score drift ties it. The
  AWS pull is real but time-boxed (~14 months left on the savings plan).
- **Readiness band:** Excellent (90.3); no workload constraint is true.
- **Migration complexity:** low (8.4). The workload is fully portable, and
  the only leaving cost from AWS's own gravity is the savings-plan commitment.
