# Oracle: public-sector-sovereign-case-management

## Story
A national government agency must move its citizen case management system off ageing on-premises hardware. The contracting authority requires the country's highest national data-sovereignty label, which for the services this workload needs is held only by a partner-operated sovereign cloud built on GCP and run by a domestically controlled operator. The agency is a Microsoft 365 shop with an existing Entra identity tenant, so there is a natural pull toward Azure — but Azure's in-country region, while it keeps data in-country, is not partner-operated and does not carry the sovereignty label. Compliance is the overriding priority, and the sovereign label is a hard regulatory requirement. The gravity sits clearly with the labelled GCP-based sovereign offering; what holds the workload back is its readiness to leave on-premises.

## Key characteristics
- **Current provider:** on-premises (not one of the two targets).
- **Targets:** Azure and GCP.
- **Operating model:** primary_secondary — realised as active/standby within the sovereign GCP environment (two regions of the sovereign operator), so the secondary does not place regulated data on a non-accredited platform and does not breach the sovereignty mandate.
- **Driver priorities:** Compliance 5, Resilience 3, Lock-in avoidance 3, Performance 2, Cost 2. Compliance dominates.
- **Readiness blockers answered Yes (2):**
  - WCQ004 — point-to-point links to national registries (population, land, benefits) with hard-coded endpoints and no adapter layer.
  - WCQ006 — security/identity bound to the on-premises directory (proprietary LDAP schema, Kerberos realm, entitlements) rather than OIDC/SAML federation.
- **Gravity answers per provider, with the tier Pass 1 assigned:**
  - DPQ_G001 data volume — on-premises = Medium (~40 TB live case files, system of record).
  - DPQ_G002 residency driver (external sovereignty law) — GCP = Large, Azure = Small.
  - DPQ_G004 tightly coupled interface — Azure = Small (M365 documents via standard Graph API).
  - DPQ_D001 regulatory mandate (external procurement framework) — GCP = Large (binding sovereign qualification the workload depends on).
  - DPQ_D009 compliance anchoring — GCP = Large (native accredited evidence chain, full re-accreditation to move), Azure = Small (broadly-held certs, operational differences only).
  - DPQ_D011 open standards — GCP = Medium (sovereign stack on Kubernetes / PostgreSQL-compatible / OpenTelemetry).
  - DPQ_C004 discount programs — Azure = Medium (government EA volume discount, flexible, no stranded-cost penalty).
  - DPQ_O001 team skills — Azure = Small, GCP = Small (small 8-person team, transferable general skills, no provider lock).
  - DPQ_O005 cloud foundation — Azure = Medium (Entra tenant from Microsoft 365 plus a separately provisioned basic Azure subscription, reference-pattern foundation).

## Expected Outcome

- **Highest Gravity Provider**: gcp
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: medium
- **Key Insight**: GCP has the most gravity and the lead is firm: the national sovereignty label, the binding procurement framework and the accredited evidence chain held only by the partner-operated sovereign cloud all pull to GCP under Compliance (5), well above Azure's Microsoft 365 and EA pull. Readiness is Moderate, held back by the point-to-point registry links and the directory-bound identity, so moving off on-premises is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** GCP, with a firm lead over Azure.
- **Readiness band:** Moderate (44.4–45.6).
- **Migration complexity:** medium (39.2–40.0). The current provider (on-premises) is not a target; its own gravity (G001) is the leaving cost that, with the readiness gap, sets the complexity of moving off it.

## Why
On the gravity side the picture is unambiguous: GCP carries three Large links at the required scope — DPQ_G002 (residency driver), DPQ_D001 (regulatory mandate), DPQ_D009 (compliance anchoring) — all three touching Compliance (priority 5), plus a Medium on DPQ_D011, which is an open-standards/portability pull on Lock-in avoidance (priority 3), not Compliance. Azure's pulls are all weaker and on lower-priority drivers (Small on DPQ_G002/DPQ_D009/DPQ_G004/DPQ_O001, Medium on DPQ_O005 and on DPQ_C004, which is Cost). So GCP's lead is wide and firm, and its gravity (280.0) is far above the on-premises leaving cost (30.3).

Readiness is Moderate because two readiness blockers remain: the point-to-point registry integration and the directory-bound identity. With only the ~40 TB system of record as on-premises gravity, those two blockers put moving off on-premises at medium complexity.

## Themes
- `research/themes/sovereignty-residency.md` — EU/national public-sector sovereignty tiers and partner-operated sovereign variants (the SecNumCloud-style "highest label held only by a domestically controlled, partner-operated cloud" pattern; in-country-region-without-the-label counter-pattern).
- `research/themes/microsoft-licensing.md` — the Microsoft 365 / productivity-suite and government-EA pull toward Azure (existing Entra tenant, public-sector volume discount) that competes with, but does not override, the sovereignty mandate.
- `research/themes/datacenter-exit.md` — the deadline-driven move off ageing on-premises hardware for a system of record, with point-to-point registry integrations and directory-bound identity as the exit blockers.
