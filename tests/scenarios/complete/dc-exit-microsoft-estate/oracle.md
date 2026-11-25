# Oracle: dc-exit-microsoft-estate

## Story
A manufacturer's back-office estate — ERP, inventory management and financial reporting on Windows Server and SQL Server — must leave its colocation data centre within 18 months when the contract ends. The estate is licensed under active Software Assurance and the operations team are Microsoft and VMware administrators. Both AWS and Azure offer migration funding, but Azure Hybrid Benefit on the large SA-covered licence estate, an EA-linked discount and commitment, and the team's Microsoft skills make Azure materially cheaper and lower-friction. AWS is a credible second target but carries a licence-included Windows cost and a thinner skills base.

## Key characteristics
- **Current provider:** on-premises (colocation data centre, exit in ~18 months)
- **Target platforms:** AWS, Azure
- **Operating model:** primary_secondary
- **Driver priorities:** Cost 5 (DRV002), Performance 3 (DRV001), Resilience 3 (DRV003), Compliance 2 (DRV004), Lock-in avoidance 2 (DRV005)
- **Readiness blockers (answered Yes in scenario.json):**
  - WCQ002 — business logic in T-SQL stored procedures and SQL Agent jobs (binds the data layer to SQL Server)
  - WCQ010 — licence usage-rights terms (SA cloud-deployment rules; a couple of vendor-certified packaged apps)
- **Gravity answers per provider (analysis-stage score/tier that gravity uses; Pass 1 gate tier noted only where it differs):**
  - DPQ_G001 data on the SAN — on-premises **Medium** (analysis 5.0; ~45 TB SQL + ~10 TB files, hard-coded SAN/UNC paths)
  - DPQ_G005 low-latency — on-premises **Small** (analysis 1.0; batch plant reporting, several-hundred-ms tolerance, not in critical path)
  - DPQ_C001 licence restrictions — AWS **Medium** (analysis 4.0; SQL Server under Licence Mobility, licence-included Windows), Azure **Large** (analysis 8.0; Azure Hybrid Benefit preserves the SA estate). The Pass 1 gate tiers for AWS (Large) and Azure (Small) both differ — the analysis tier is authoritative for gravity.
  - DPQ_C002 BYOL — Azure **Medium** (analysis 4.0; Hybrid Benefit enrolment + core conversion)
  - DPQ_C004 discounts — AWS **Small** (analysis 1.0; one-off migration credits, no commitment), Azure **Medium** (analysis 4.0; EA enrolment discount + migration funding)
  - DPQ_C007 spend commitment — Azure **Medium** (analysis 5.0; the Pass 1 gate tier was Large, which differs), on-premises **Medium** (analysis 4.0)
  - DPQ_O001 team skills — AWS **Small** (analysis 2.0; two AWS-experienced engineers + Terraform), Azure **Medium** (analysis 5.0; Microsoft admins, AZ-104), on-premises **Medium** (analysis 4.0; deep but shared and adaptable VMware/SAN skills)
  - DPQ_O005 cloud foundation — Azure **Medium** (analysis 4.0; Entra ID tenant + small CAF landing zone)

## Expected Outcome

- **Highest Gravity Provider**: azure
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Good
- **Migration Complexity**: medium
- **Key Insight**: Azure has the most gravity among the targets and the lead is firm: Azure Hybrid Benefit on the SA-covered licence estate, the EA discount and commitment, the Microsoft operations skills and the existing Entra/CAF foundation all pull toward Azure. Readiness is Good, held back by the T-SQL business logic and licence usage-rights terms, so moving off on-premises is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** Azure, with a firm lead over AWS (Azure 337.5, AWS 99.9).
- **Readiness band:** Good (60.6–62.1), close to the 60 band edge.
- **Migration complexity:** medium (33.0–34.5). The current provider (on-premises) is not a target; its own gravity (G001, G005, C007, O001) is the leaving cost that feeds the complexity of moving off it.

## Why
The pull toward Azure comes from the Microsoft-aligned commercial and organisational answers combined with **Cost at priority 5**. The licence axis (DPQ_C001) leads: Azure takes a Large licence tie because Azure Hybrid Benefit preserves the SA-covered estate at no extra licence charge, while AWS still carries a Medium licence tie (SQL Server can move under Licence Mobility, but Windows falls back to licence-included pricing). On top of that, Azure takes Medium ties on BYOL/Hybrid Benefit (DPQ_C002), the EA discount and migration funding (DPQ_C004), Microsoft operations skills (DPQ_O001) and the existing Entra/CAF foundation (DPQ_O005), while AWS picks up only Small ties on the one-off migration credits (DPQ_C004) and its two-engineer skills base (DPQ_O001). Azure's Large C001 link plus that cluster of Medium ties, against AWS's single Medium and two Small ties, produces a wide gravity margin (Azure 337.5 vs AWS 99.9), which is why the lead is firm. On-premises gravity (G001, G005, C007, O001) is real but belongs to the current provider the estate must leave.

Readiness is Good: only two workload constraints are true (WCQ002 T-SQL stored procedures and SQL Agent jobs; WCQ010 licence usage-rights terms), and neither blocks a SQL Server-on-cloud landing. Together with the on-premises leaving cost (186.1 against Azure's 337.5), that puts moving off on-premises at medium complexity.

## Themes
- **datacenter-exit.md** — pattern 1 (deadline-driven exit with stranded on-prem liabilities: colo term as on-prem gravity), pattern 4 (Microsoft licence-driven pull to Azure via SA/AHB), pattern 7 (on-prem/Microsoft-only skills favouring the Microsoft-aligned cloud)
- **microsoft-licensing.md** — pattern 1 (SA + Azure Hybrid Benefit pull for SQL/Windows), pattern 2 (Windows Server not bringable to Listed Providers), pattern 3 (EA/MACC renewal adding an Azure commitment)
- **commercial-commitments.md** — pattern 3 (EA renewal bundling the Azure spend commitment with licences)
