# Oracle — retail-personalisation-on-bigquery

## Story
A large online retailer runs a real-time product recommendation and personalisation platform that its
data science team built on GCP: ~250 TB of clickstream and catalogue history in BigQuery, models trained
in BigQuery ML and Vertex AI, and a low-latency serving store that returns on-site recommendations in
about 50 ms. Corporate IT, however, is Microsoft-centric — M365, Power BI, an Azure consumption commitment
and Microsoft governance tooling — and finance is asking whether the platform should consolidate onto the
corporate Azure cloud to tidy up spend and governance. The commercial and organisational pull toward Azure
is real, but the data gravity, the integrated data-to-AI stack and the sub-50 ms serving path all sit on
GCP, where performance is the top priority. The assessment sets the Microsoft-estate pull against the
data-and-performance gravity already on GCP.

## Key characteristics
- **Current provider:** GCP
- **Target platforms:** GCP, Azure (the current provider is a target)
- **Operating model:** primary_secondary
- **Driver priorities:** Performance 5 (top), Cost 3, Resilience 2, Compliance 2, Lock-in avoidance 2
- **Readiness blockers (portability "Yes" in scenario.json):**
  - WCQ003 — storage on BigQuery native tables, read through the BigQuery Storage API/SQL with no open-table path (the Bigtable/Memorystore serving store is HBase/Redis-compatible, so the warehouse is the real blocker)
  - WCQ008 — ML orchestration and deployment on Vertex AI Pipelines / Dataform / gcloud (not Terraform/K8s)
- **Gravity answers per provider (the tiers Pass 1 assigns):**
  - DPQ_G001 Data hosted in one provider — **GCP Large** (~250 TB, continuously queried by BigQuery/Vertex AI, deep Dataplex/Data Catalog governance)
  - DPQ_G003 Exclusive service access — **GCP Medium** (Vertex AI Feature Store + BigQuery ML; portable logic, provider-specific wiring)
  - DPQ_G005 Low-latency dependency — **GCP Medium** (~50 ms p99 serving path co-located with model endpoints)
  - DPQ_G006 Data consumed by one provider — **GCP Medium** (Looker dashboards + hourly materialised views), **Azure Small** (weekly Power BI extract)
  - DPQ_D005 Technology specialisation — **GCP Medium** (integrated data-to-AI lead; alternatives exist)
  - DPQ_C004 Discount programs — **Azure Medium** (EA/savings-plan discounts), **GCP Small** (automatic sustained-use, no commitment)
  - DPQ_C007 Spend commitment — **Azure Medium** (~$2M tranche, ~10 months left), **GCP Medium** (~$3M CUD, ~11 months left, on plan)
  - DPQ_O001 Team skills — **GCP Medium** (certified DS/ML team, no key-person), **Azure Medium** (larger certified corporate IT team, shallow ML ops)
  - DPQ_O004 BU governance controls — **Azure Medium** (Entra ID, Purview, Defender for Cloud managed baselines). GCP's Dataplex/Data Catalog is the warehouse data-catalogue/governance layer and is counted under the G001 data-gravity link, not here; O004 covers the corporate compliance-control baseline (identity, security posture, compliance mappings) on the Microsoft stack, so it is Azure-only by design rather than by oversight.

## Expected Outcome

- **Highest Gravity Provider**: gcp
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Poor
- **Migration Complexity**: medium
- **Key Insight**: GCP, the current provider, has the most gravity and the lead is firm: the ~250 TB BigQuery estate, the integrated BigQuery/Vertex AI stack and the ~50 ms serving path carry the top-priority Performance driver, while Azure's EA discount, commitment, corporate team and Microsoft governance sit on lower-weighted drivers. Readiness is Poor, held back by the BigQuery-native storage (WCQ003) and the GCP-specific ML orchestration and deployment (WCQ008), and moving off GCP is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** GCP, the current provider, with a firm lead over Azure.
- **Readiness band:** Poor (39.5–39.7). The two portability blockers (WCQ003, WCQ008) are
  what hold readiness down.
- **Migration complexity:** medium (50.3–51.4). GCP is the current provider and also a target;
  its own gravity is the leaving cost that, with the readiness gap, sets the complexity of moving off GCP.

## Why
The pattern comes from the data-and-performance gravity on GCP against a priority vector where Performance is
the top driver (5 of 14). GCP carries the single Large link — DPQ_G001, ~250 TB continuously queried with a
deep catalogue/governance layer — on data-locality drivers (Performance + Cost), plus Medium links on the
integrated data-to-AI stack (D005), the ~50 ms serving path (G005), in-warehouse ML wiring (G003), GCP
dashboard consumers (G006) and the certified DS/ML team (O001). Azure's pull is genuine but sits on
lower-weighted commercial and organisational drivers: an EA discount (C004 Medium), a mid-term Azure
commitment (C007 Medium), a larger but ML-shallow corporate team (O001 Medium), Microsoft governance tooling
(O004 Medium) and only a Small data-consumption pull (G006). Because the top-priority Performance driver
amplifies GCP's data and latency links while Azure's advantages fall on Cost/Compliance/Resilience
(weighted 3/2/2), GCP's total gravity (496.2) is far above Azure's (170.2), which is why the lead is firm.

Readiness is Poor because the warehouse storage is BigQuery-native with no open-table path (WCQ003) and the
training, transform and deployment pipelines are tied to Vertex AI Pipelines, Dataform/Dataflow and gcloud
(WCQ008). Those blockers, with GCP's own gravity as the leaving cost, put moving off GCP at medium complexity.

## Themes
Research theme `ai-analytics-pull.md`, patterns combined:
- **Pattern 2 — Integrated data-to-AI stack pull to GCP** (BigQuery + Vertex AI as one vertical stack;
  D005, G003, O001; readiness WCQ003, WCQ008).
- **Pattern 4 — Fabric / Power BI / Microsoft 365 consumption pull to Azure** (corporate Microsoft estate,
  MACC, bundled discounts, Entra/Purview governance; G006 Azure, C004, C007, O001, O004).
- **Pattern 6 — Data-lake gravity and the governance plane** (large warehouse estate with an anchored
  catalogue/governance layer that is the real lock-in; G001 Large, governance in Dataplex/Data Catalog).
