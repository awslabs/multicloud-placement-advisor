# Oracle: vmware-renewal-dc-exit

## Story
A contact-centre and back-office estate of roughly 600 VMs runs on an on-premises VMware platform, and the renewal quote has jumped enough to force a leave-or-extend decision at the same time as a data-centre exit. Microsoft pulls hard: the parent already holds a large, under-consumed Azure Consumption Commitment, Windows and SQL licences carry Software Assurance, and Azure VMware Solution promises a near lift-and-shift landing. Google counters with VMware Engine and migration credits, but has no existing commercial relationship to build on. The snag is that the estate is welded to VMware itself: NSX micro-segmentation, SRM/vRA automation, vROps monitoring, undocumented point-to-point integrations and sealed vendor appliances all have to be rebuilt for the estate to move cleanly.

## Key characteristics
- **Current provider:** on-premises (VMware vSphere) — not one of the two targets
- **Targets:** Azure and GCP
- **Operating model:** primary_secondary
- **Driver priorities:** Cost 5, Resilience 4, Performance 3, Compliance 2, Lock-in avoidance 1
- **Readiness blockers (5 answered Yes):**
  - WCQ004 — point-to-point integrations with hard-coded endpoints, no abstraction layer
  - WCQ005 — VMware NSX micro-segmentation (hundreds of distributed-firewall rules)
  - WCQ007 — VMware-specific monitoring (vROps / Log Insight dashboards and alerts)
  - WCQ008 — VMware automation and DR runbooks (vRA blueprints, SRM failover)
  - WCQ009 — closed-source vendor appliances as sealed vSphere virtual appliances
- **Gravity answers per provider (analysis-stage tiers and AI scores gravity uses; Pass 1 tier noted only where it differs):**
  - G001 on-premises = Medium (~60 TB across ~600 VMs on SAN datastores; analysis 5.0)
  - D009 on-premises = Medium (analysis 5.0; the PCI DSS Level 1 assessment covers the on-premises call recording, telephony and payment-capture systems; moving them means a new PCI DSS assessment and re-scoping the cardholder data environment, estimated at four to six months with an external assessor)
  - D004 Azure = Medium (analysis 5.0), GCP = Small (analysis 1.0; Pass 1 judged Medium) (AVS+HCX vs GCVE migration accelerators)
  - C001 Azure = Medium (analysis 5.0, Windows/SQL under SA, Hybrid Benefit), GCP = Small (analysis 2.0, licence-included images on native Compute Engine)
  - C004 Azure = Medium (analysis 5.0), GCP = Small (analysis 1.0; Pass 1 judged Medium) (migration funding + 1-yr flexible discount on both)
  - C007 Azure = Large (analysis 9.0, large under-consumed MACC, non-cancellable, shortfall billed at term end), GCP = Small (analysis 1.0, no commitment)
  - O001 Azure = Medium (analysis 5.0, Windows/Azure-certified admins), on-premises = Medium (VMware/NSX admins; analysis 5.0)
  - O005 Azure = Medium (analysis 5.0, Entra ID tenant + small CAF landing zone)

## Expected Outcome

- **Highest Gravity Provider**: azure
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Poor
- **Migration Complexity**: medium | high
- **Key Insight**: Azure has the most gravity among the targets and the lead is firm: the large under-consumed, non-cancellable MACC, Hybrid Benefit on the SA-covered Windows/SQL licences, the AVS/HCX accelerators and the existing Entra/CAF foundation outweigh GCP's credits and VMware Engine offer under Cost (5). Readiness is Poor, held back by five VMware-specific blockers, and moving off on-premises sits on the medium/high complexity edge.

## Outcome Detail (story)

- **Highest gravity provider:** Azure, with a firm lead over GCP.
- **Readiness band:** Poor (31.9–32.6).
- **Migration complexity:** on the medium/high edge (51.4–52.3, either side of the high cut-off).
  The current provider, on-premises, is not a target; its own gravity (the ~60 TB on SAN datastores, the PCI DSS
  Level 1 scope and the VMware/NSX skills) is the leaving cost that, with the readiness gap, sets the complexity
  of moving off it.

## Why
Azure out-pulls GCP decisively on the commercial axis, where the weight sits given Cost 5. The heaviest single fact is **C007: Azure = Large** — a large, under-consumed, non-cancellable consumption commitment with a shortfall billed at term end and this workload earmarked to draw it down, against GCP's **C007 = Small** (no commitment). C001 (Hybrid Benefit, Azure Medium vs GCP Small), the existing Entra ID tenant plus landing zone (O005 Azure Medium), and D004 (Azure Medium vs GCP Small) reinforce it; C004 (Azure Medium vs GCP Small) adds a little more. So Azure has the most gravity and the lead is firm.

Readiness is Poor: five independent VMware-specific blockers (NSX micro-segmentation, SRM/vRA automation, vROps monitoring, hard-coded point-to-point integrations, sealed vendor appliances) each demand months of redesign before the estate is portable. Those blockers, with the on-premises leaving cost (the SAN-held data, the PCI DSS Level 1 scope that needs a four-to-six-month re-assessment, and the VMware/NSX skills), put moving off on-premises on the medium/high complexity edge.

## Themes
- `research/themes/datacenter-exit.md` — pattern 1 (deadline-driven exit with stranded on-prem liabilities), pattern 2 (VMware repricing forces keep-vs-leave VMware), pattern 6 (undocumented point-to-point integrations make lift-and-shift risky), pattern 7 (on-prem-only VMware/Windows skills).
- `research/themes/microsoft-licensing.md` — pattern 1 (Azure Hybrid Benefit pull for SA-covered Windows/SQL), pattern 9 (VMware exit forces a Windows licensing re-think; AVS vs native decided largely on licensing).
- `research/themes/commercial-commitments.md` — pattern 2 (workload earmarked in the MACC demand plan with shortfall pressure), pattern 3 (EA renewal bundles cloud commitment with licences).
