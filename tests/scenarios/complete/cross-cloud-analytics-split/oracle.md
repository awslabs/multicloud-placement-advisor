# Cross-Cloud Analytics Data Split

A customer-insights analytics workload whose operational source data is generated and stored on
AWS (an S3 data lake fed by the production app), while the analytics and ML modelling estate lives
in GCP BigQuery. The workload reads heavily from both at once — a genuine two-direction data-gravity
pull — with query performance to the data as the dominant driver. Based on published cross-cloud
analytics patterns (AWS S3 Tables × BigQuery, BigQuery Omni, Niveus Redshift→BigQuery).

## Key Characteristics

- Current provider: AWS; targets AWS / Azure / GCP; operating model distributed
- All 10 WCQ = false (portable; the contest is where the data lives, not technical lock-in)
- GCP pull (analytics data gravity): 900TB curated BigQuery estate + BI serving layer queried
  continuously (DPQ_G001), and GCP BigQuery-ML analytics specialism for the models (DPQ_D005)
- AWS pull (source data gravity): raw operational events land in an AWS S3 data lake, ~60TB/month
  with two years retained (~1.4PB), queried continuously in place (DPQ_G001), and the pipeline's
  upstream source (DPQ_G006)
- Azure: no gravity
- Priorities: Performance=5 (dominant), Cost=3, Resilience=3, Compliance=2, Lock-in avoidance=2

## Expected Outcome

- **Highest Gravity Provider**: aws | Tie(aws+gcp) | gcp
- **Gravity Lead**: Not firm
- **Multicloud Readiness**: Excellent | Good
- **Migration Complexity**: medium | low
- **Key Insight**: Data gravity pulls in two directions and the lead is contested and not firm: AWS holds the raw source, a ~1.4PB S3 data lake queried continuously in place (DPQ_G001 Large) that also feeds the pipeline (DPQ_G006), while GCP holds the 900TB curated BigQuery estate and BI serving layer (DPQ_G001 Large) plus BigQuery-ML specialism (DPQ_D005), so the lead is close to a coin-flip between AWS and GCP (leader share about 0.5), with an occasional tie; it is decided by the one-point DPQ_G001 split between the two lakes, which is sensitive to the wording of the other data-gravity questions scored in the same call (DPQ_G006). Readiness is Good or Excellent on the portable design, and moving off AWS sits on the low/medium complexity edge, driven by the leaving cost of the AWS source data lake.
