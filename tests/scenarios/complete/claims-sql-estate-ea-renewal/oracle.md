# Oracle: claims-sql-estate-ea-renewal

## Story

A general insurer runs its .NET and SQL Server claims processing estate on AWS. At the triennial Microsoft Enterprise Agreement renewal it is offered Azure Hybrid Benefit on its SQL Server and Windows Server licences plus a new Azure consumption commitment, and a licence assessment shows a real but modest saving if the estate moves to Azure. The claims service, however, depends on sub-5 ms synchronous calls to the fraud-scoring and document-imaging services that remain hosted on AWS, and the operations team's depth is on AWS. With cost ranked low and performance and resilience ranked high, the Microsoft commercial pull toward Azure is far smaller than the latency coupling and operational gravity on AWS.

## Key characteristics

- **Current provider:** AWS
- **Target platforms:** AWS, Azure (operating model: primary/secondary)
- **Driver priorities:** Performance 4, Cost 2, Resilience 4, Compliance 3, Lock-in avoidance 3
- **Readiness blockers answered Yes (WCQ):**
  - WCQ002 — claims adjudication business logic (premium/excess calculations, status transitions, fraud thresholds, audit capture) runs inside the SQL Server engine as several dozen T-SQL stored procedures and triggers.
  - WCQ010 — SQL Server and Windows Server licences under a Microsoft EA with Software Assurance; any re-platform needs a licence compliance re-assessment, and legacy .NET Framework ties parts of the estate to Windows.
- **Gravity answers per provider (analysis-stage tiers gravity uses; Pass 1 agreed except where noted):**
  - DPQ_G001 — AWS Medium (≈12 TB self-managed SQL Server on EC2 + ≈45 TB tiered/replicated S3 imaging store, hardcoded paths).
  - DPQ_G004 — AWS Medium (API Gateway + EventBridge coupling to the AWS policy-admin system).
  - DPQ_G005 — AWS **Large** (sub-5 ms synchronous fraud-scoring call plus first-page imaging retrieval on the critical path).
  - DPQ_C001 — AWS Small (SQL Server BYOL established on EC2 via licence mobility); Azure Medium (Azure Hybrid Benefit on SQL Server, procurement/metering friction).
  - DPQ_C002 — Azure Medium (Windows Server AHB, programme-eligibility/entitlement-reconciliation friction).
  - DPQ_C004 — AWS Small (automatic volume discount, no lock); Azure Medium (EA renewal committed-use discount bundle).
  - DPQ_C007 — AWS Medium (existing AWS commitment, ~10 months left, meaningful share); Azure Medium (proposed new Azure consumption commitment, prospective/ramped).
  - DPQ_O001 — AWS Medium (team of ~12, AWS certs/native tooling, no key-person); Azure Small (analysis score 2.0 — baseline .NET/Azure DevOps familiarity, shallow Azure ops).
  - DPQ_O005 — AWS Medium (standard Control Tower landing zone, ~6 accounts).

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Poor | Moderate
- **Migration Complexity**: medium
- **Key Insight**: AWS has the most gravity and the lead is firm: the Large sub-5 ms fraud-scoring and imaging coupling (DPQ_G005), the SQL Server and S3 data and the AWS operations depth outweigh Azure's mainly commercial EA-renewal pull on the low-ranked Cost driver. Readiness sits on the Moderate/Poor edge, held back by the T-SQL business logic (WCQ002) and the Microsoft licence ties (WCQ010), and moving off AWS is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** AWS, the current provider and a target.
- **Gravity lead:** firm.
- **Multicloud readiness:** on the Moderate/Poor edge, at about 40 (39.5–40.9).
- **Migration complexity:** medium (50.2–51.7), from the readiness gap plus the leaving cost of AWS's own gravity.

## Why

The deciding fact is **DPQ_G005 at Large for AWS**: the claims service has sub-5 ms synchronous dependencies on fraud-scoring and document-imaging services hosted on AWS, in the critical path, and G005 is weighted on Performance (4) and Resilience (4) — the two highest priorities. Azure's pull is almost entirely commercial (C001/C002/C004/C007), weighted on Cost (2) and Lock-in (3); with Cost ranked low, the modest licence saving is heavily discounted. AWS therefore accumulates far more gravity than Azure — a Large latency link plus several Mediums against Azure's bundle of Mediums on low-priority drivers.

AWS is both the current provider and the provider with the most gravity, so the gravity it holds is also the leaving cost that, together with the readiness gap from the T-SQL logic (WCQ002) and the licence ties (WCQ010), makes moving off AWS of medium complexity.

## Themes

Combines patterns from the research theme files:

- **microsoft-licensing.md** — pattern 1 (Azure Hybrid Benefit pull for SQL Server / Windows estates with Software Assurance → C001, C002, C004, O001), pattern 2 (Windows Server 2022+ BYOL favoured on Azure under SA → C002), pattern 3 (EA renewal with a MACC/consumption commitment → C007, C004), and pattern 5 (heavy T-SQL business logic in the database keeps the estate on SQL Server → WCQ002).
- **commercial-commitments.md** — pattern 3 (EA renewal bundles the Azure commitment with licence discounts → C001/C002 Azure, C004, O001, WCQ010/WCQ002) and pattern 2 (the workload earmarked in the Azure demand plan under a prospective MACC → C007 Azure).

The counterweight that keeps AWS ahead on gravity — the licence assessment showing only a modest saving, and the low-latency coupling to AWS-hosted fraud/imaging services (G005) under a low Cost priority — is the brief's own "licence assessment / low-latency coupling" pattern, which outweighs the Microsoft commercial pull.
