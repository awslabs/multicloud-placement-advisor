# Oracle: media-analytics-colo-exit

## Story

A streaming media company runs the ingestion and historical batch processing for its audience and
advertising-analytics platform on an ageing on-premises Hadoop cluster whose colocation contract
expires in 12 months, forcing a move to the cloud. That Hadoop tier holds the historical event data
and the packaged ETL jobs that land and aggregate the source feeds; the advertising data itself, the
in-warehouse ML and the ad-sales dashboards already run on GCP. The streaming platform itself runs on
AWS, so playback events arrive from there, but the analytics team's real work is audience and ad-sales
reporting built on advertising-platform data that lands natively in GCP's BigQuery, where ad-sales
already consume dashboards. With the colo being vacated and most of the old Hadoop data being archived
or deleted rather than migrated, the on-prem analytics tier is pulled two ways: toward AWS, where
the upstream event stream and a landing zone already sit, and toward GCP, where the advertising data and the
team's skills already live.

## Key characteristics

- **Current provider:** on-premises (being exited; not a target)
- **Target platforms:** AWS and GCP
- **Operating model:** primary / secondary
- **Driver priorities:** Performance 4, Cost 4, Resilience 2, Compliance 1, Lock-in avoidance 2
- **Readiness blockers (2 answered Yes):**
  - WCQ004 — source feeds are direct point-to-point connections (hard-coded endpoints, per-source
    point-to-point connectors configured in the packaged ETL tool, no integration layer), so each of
    ~12 feeds must be re-pointed individually.
  - WCQ009 — a packaged closed-source COTS ETL product with no source access drives ingestion;
    ~120 jobs need re-validation after export to the vendor's managed cloud edition.
- **Gravity by provider (analysis-stage tiers gravity uses; Pass 1 validated the same tiers):**
  - **GCP (most gravity):** G003 Large (ad-platform data lands only in BigQuery via first-party transfer;
    audience models trained and served in BigQuery ML), G006 Medium (ad-sales consume Looker
    dashboards + scheduled BigQuery materialised views), D005 Medium (recognised lead in audience/ad
    analytics with in-warehouse ML), C004 Medium (automatic sustained-use discounts + 1-year
    flexible spend-based committed-use discount), C007 Medium (~$3M/yr ad-linked commitment, ~10 months left,
    this workload earmarked to consume it), O001 Medium (analytics BU of ~8 with BigQuery/Looker
    certifications and native tooling, adaptable).
  - **AWS:** G004 Small (playback events pulled hourly in batch over standard object-store/Kafka;
    reconfiguration, not re-architecture), D005 Small (broadly equivalent general analytics, no
    exclusive advantage), C004 Medium (1-year Compute Savings Plan, flexible across instance
    families/regions/compute services, + migration funding), C007
    Small (large AWS commitment already consumed by streaming workloads; this workload a negligible
    share), O001 Small (light vendor-neutral AWS familiarity), O005 Medium (streaming AWS landing
    zone on Control Tower, reference-level; no GCP foundation yet).
  - **On-premises:** G001 Small (~300 TB in Hadoop but decommissioned at exit; only ~8 TB carried
    forward, the rest archived/deleted; periodic batch).

## Expected Outcome

- **Highest Gravity Provider**: gcp
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: medium
- **Key Insight**: GCP has the most gravity and the lead over AWS is firm: the GCP-only advertising feed and BigQuery ML (DPQ_G003), the Looker consumption, the ad-linked commitment and the team's skills all sit on GCP. Readiness is Moderate and the on-premises leaving cost is small because most Hadoop data is archived or deleted, so moving off on-premises is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** GCP, with a firm lead over AWS.
- **Readiness band:** Moderate (52.9–53.8).
- **Migration complexity:** medium (32.7–33.3). The current provider (on-premises) is
  not a target; its own gravity is small (G001 Small), so the complexity of moving off it comes mainly
  from the readiness gap.

## Why

GCP's lead comes from the data-and-consumption pull. The advertising data lands only in
BigQuery (G003 Large) and ad-sales reporting is already consumed there (G006 Medium); the team's
skills (O001 Medium), the ad-linked commitment (C007 Medium) and the analytics-domain lead (D005
Medium) all compound the same way. AWS's pulls are deliberately weaker: its only Medium ties are
the existing landing zone (O005) and a one-year Compute Savings Plan (C004), while its data link is a
loose hourly batch (G004 Small), its commitment is already consumed by other workloads (C007
Small), and its team skills are light (O001 Small). On-premises exerts almost no gravity because
the data is being archived or deleted at the colo exit rather than moved (G001 Small).

Readiness is Moderate: the two blockers (WCQ004 point-to-point source feeds, WCQ009 closed-source COTS
ETL) hold it down, and the GCP-only advertising feed and BigQuery ML (G003 Large) activate
multi-provider portability (REQ010), which costs Performance and Cost, the two highest priorities.
The colo contract expires in 12 months, so the readiness work falls inside that window.

## Themes

- `ai-analytics-pull.md` — Patterns: AI/analytics data gravity, in-warehouse ML (BigQuery ML /
  Vertex AI) and the ad-platform-to-warehouse native data integration that pins the analytics to GCP.
- `datacenter-exit.md` — Patterns: deadline-driven colocation/Hadoop exit, selective carry-forward
  of data (archive/delete at exit), split estate across an incumbent cloud (AWS streaming) and the
  analytics target (GCP).
- `commercial-commitments.md` — Patterns: provider spend commitments and discount programs
  (ad-linked GCP commitment, convertible savings plans, sustained-use/committed-use discounts,
  migration funding) as gravity rather than as a hard blocker.
