# Best-of-Breed Manufacturing Platform

Global manufacturer running one integrated platform where each capability is deliberately placed
on the provider that fits it best: ERP/MES core on Azure, real-time IoT telemetry ingestion on
AWS, and ML predictive-maintenance on GCP. A genuine three-way multicloud design driven by
capability fit per workload, not lock-in. Based on published Azure-centric best-of-breed
manufacturing multicloud patterns.

## Key Characteristics

- Current provider: Azure; targets AWS / Azure / GCP; operating model distributed
- All 10 WCQ = false (portable architecture — containers, open standards)
- Azure pull (the ERP/MES core): Microsoft EA committed spend (DPQ_C007), primary operational
  skills (DPQ_O001), and the enterprise landing-zone/governance foundation (DPQ_O005)
- GCP pull (predictive-maintenance ML): ~400TB historical sensor telemetry in BigQuery with
  frequent retraining (DPQ_G001), and GCP ML-platform specialism / Vertex AI (DPQ_D005)
- AWS pull (IoT ingestion): 1.2M msg/sec low-latency telemetry tier co-located on AWS (DPQ_G005)
- Priorities: Performance=4, Cost=3, Resilience=3, Compliance=2, Lock-in avoidance=2

## Expected Outcome

- **Highest Gravity Provider**: azure
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Good
- **Migration Complexity**: medium
- **Key Insight**: Azure has the most gravity and the lead is firm: the ERP/MES core's primary operational skills (DPQ_O001), enterprise landing-zone and governance foundation (DPQ_O005) and Microsoft EA committed spend (DPQ_C007), each resolved Large, outweigh GCP's ~400TB BigQuery telemetry and Vertex AI specialism (DPQ_G001, DPQ_D005) and AWS's IoT ingestion tier (DPQ_G005), even though the largest dataset sits on GCP. Readiness is Good on the portable design, and moving off Azure is of medium complexity because of the leaving cost of that Azure skills, foundation and commitment anchor.
