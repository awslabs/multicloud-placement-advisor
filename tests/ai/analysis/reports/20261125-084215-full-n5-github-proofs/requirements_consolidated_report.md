# Analysis Eval — Difficulty (requirements)

**Generated**: 2026-11-25T10:34:55.824707+00:00  
**Gate model**: `us.anthropic.claude-sonnet-4-6`  
**Judge panel**: us.anthropic.claude-opus-4-8, us.openai.gpt-5.6-terra, us.anthropic.claude-sonnet-5-5  
**Runs per scenario (N)**: 5  
**Commit**: `0ac0feac`  

> Every analysis-AI decision is tested twice: guardrails (mechanical, every live run) and decision quality (blind judge panel, majority per run, then fail-fraction across runs → PASS ≤20% fail / FAIL ≥70% / CHECK between). A disputed run (tie or no verdict) is not counted. A non-live run is a failure.

[Back to the overview](consolidated_report.md)

## Per-test predominance (column totals)

| Stage | Test | Band | Pass% | Judged runs |
|---|---|---|---|---|
| Difficulty (requirements) | Score justified | **PASS** | 100% | 737 |
| Difficulty (requirements) | Link valid | **PASS** | 85% | 737 |
| Difficulty (requirements) | Reasoning faithful | **PASS** | 95% | 737 |

## Difficulty (requirements) — per-requirement link grid (band + pass% across N runs)

| Scenario / unit | Score justified | Link valid | Reasoning faithful | **Row** |
|---|---|---|---|---|
| aws-gcp-azure-concentration-risk/REQ010<-DPQ_O003 | PASS 100% | CHECK 60% | PASS 80% | **PASS 80%** |
| aws-gcp-azure-concentration-risk/REQ016<-DPQ_D002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/REQ006<-DPQ_O004 | PASS 100% | FAIL 20% | CHECK 60% | **CHECK 60%** |
| aws-locked-legacy-migration/REQ007<-DPQ_G002 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| aws-locked-legacy-migration/REQ007<-DPQ_O004 | PASS 100% | CHECK 60% | PASS 100% | **PASS 87%** |
| aws-locked-legacy-migration/REQ015<-DPQ_D009 | PASS 100% | CHECK 67% | PASS 100% | **PASS 89%** |
| aws-locked-legacy-migration/REQ015<-DPQ_O004 | PASS 100% | CHECK 33% | PASS 100% | **CHECK 78%** |
| azure-regulatory-mandate/REQ005<-DPQ_G002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ005<-DPQ_O002 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ005<-DPQ_O003 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ005<-DPQ_O004 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ005<-DPQ_O005 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ006<-DPQ_C001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_C003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_C006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_D001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_D004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_D007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_D010 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_G003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_O003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-DPQ_O005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-WCQ002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ006<-WCQ006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_C001 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ007<-DPQ_C003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_C006 | CHECK 50% | FAIL 0% | PASS 100% | **CHECK 50%** |
| azure-regulatory-mandate/REQ007<-DPQ_D001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_D004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_D007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_D010 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ007<-DPQ_G003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_O003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ007<-DPQ_O005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-DPQ_C001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-DPQ_D012 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-DPQ_O003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-DPQ_O005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-WCQ008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ010<-WCQ009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ015<-DPQ_C003 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ015<-DPQ_C006 | PASS 100% | CHECK 50% | CHECK 75% | **CHECK 75%** |
| azure-regulatory-mandate/REQ015<-DPQ_D004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ015<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ015<-DPQ_O003 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/REQ015<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ015<-DPQ_O005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/REQ015<-WCQ002 | PASS 100% | CHECK 75% | PASS 100% | **PASS 92%** |
| azure-regulatory-mandate/REQ016<-DPQ_O005 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| best-of-breed-manufacturing/REQ010<-DPQ_D005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/REQ014<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/REQ002<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/REQ010<-DPQ_G001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/REQ010<-DPQ_G004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/REQ010<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/REQ010<-WCQ002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/REQ014<-DPQ_G005 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| cross-cloud-analytics-split/REQ010<-DPQ_D005 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| dc-exit-microsoft-estate/REQ007<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ009<-DPQ_D005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ009<-DPQ_D006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ009<-DPQ_G003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ009<-DPQ_O003 | PASS 100% | CHECK 33% | CHECK 67% | **CHECK 67%** |
| gcp-ml-data-gravity/REQ009<-WCQ001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ009<-WCQ010 | PASS 100% | PASS 100% | CHECK 75% | **PASS 92%** |
| gcp-ml-data-gravity/REQ010<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ014<-DPQ_G003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ014<-DPQ_G004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ014<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ014<-WCQ001 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| gcp-ml-data-gravity/REQ014<-WCQ003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/REQ014<-WCQ005 | PASS 100% | FAIL 0% | FAIL 25% | **CHECK 42%** |
| gcp-ml-data-gravity/REQ015<-DPQ_O005 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| hybrid-on-prem-aws/REQ006<-DPQ_O005 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| hybrid-on-prem-aws/REQ007<-DPQ_O002 | PASS 100% | FAIL 0% | FAIL 20% | **CHECK 40%** |
| hybrid-on-prem-aws/REQ010<-DPQ_D003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-DPQ_G002 | PASS 100% | CHECK 50% | PASS 100% | **PASS 83%** |
| hybrid-on-prem-aws/REQ010<-DPQ_G003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-DPQ_G004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-DPQ_G005 | PASS 100% | CHECK 60% | CHECK 40% | **CHECK 67%** |
| hybrid-on-prem-aws/REQ010<-DPQ_G006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-DPQ_O003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-DPQ_O005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-WCQ001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-WCQ002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-WCQ003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-WCQ004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-WCQ005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-WCQ007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ010<-WCQ008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ014<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/REQ015<-DPQ_O002 | PASS 100% | FAIL 0% | PASS 80% | **CHECK 60%** |
| mainframe-channels-lease-exit/REQ006<-DPQ_D001 | PASS 100% | PASS 100% | CHECK 33% | **CHECK 78%** |
| mainframe-channels-lease-exit/REQ007<-DPQ_D001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/REQ007<-DPQ_D009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/REQ010<-DPQ_G004 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| mainframe-channels-lease-exit/REQ010<-WCQ004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/REQ010<-WCQ005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/REQ010<-WCQ009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/REQ010<-DPQ_G003 | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| migrate-to-azure-compliance/REQ010<-DPQ_O005 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| payments-dora-exit-plan/REQ006<-DPQ_D001 | PASS 100% | CHECK 67% | PASS 100% | **PASS 89%** |
| payments-dora-exit-plan/REQ006<-DPQ_O004 | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| payments-dora-exit-plan/REQ007<-DPQ_D001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ010<-DPQ_D001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ010<-DPQ_G001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ010<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ010<-WCQ001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ010<-WCQ006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ010<-WCQ008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ015<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/REQ016<-DPQ_D002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/REQ006<-DPQ_O004 | PASS 100% | FAIL 0% | FAIL 0% | **CHECK 33%** |
| post-merger-analytics-consolidation/REQ007<-DPQ_O004 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| post-merger-aws-azure/REQ002<-DPQ_G005 | PASS 100% | FAIL 0% | CHECK 33% | **CHECK 44%** |
| post-merger-aws-azure/REQ010<-DPQ_C007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/REQ005<-DPQ_G002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/REQ010<-DPQ_D011 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/REQ010<-WCQ004 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| public-sector-sovereign-case-management/REQ010<-WCQ006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/REQ017<-DPQ_D001 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| public-sector-sovereign-case-management/REQ017<-DPQ_D009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/REQ017<-DPQ_G002 | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| regulated-bank-concentration-exit/REQ016<-DPQ_D002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ001<-DPQ_G001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ004<-DPQ_G001 | PASS 100% | CHECK 60% | PASS 100% | **PASS 87%** |
| resilience-active-active/REQ004<-DPQ_O001 | CHECK 75% | FAIL 0% | PASS 100% | **CHECK 58%** |
| resilience-active-active/REQ004<-DPQ_O002 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| resilience-active-active/REQ004<-DPQ_O005 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| resilience-active-active/REQ006<-DPQ_G001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ006<-DPQ_G003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ006<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ006<-DPQ_O005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ006<-WCQ006 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| resilience-active-active/REQ007<-DPQ_G003 | PASS 100% | CHECK 60% | PASS 100% | **PASS 87%** |
| resilience-active-active/REQ007<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ007<-DPQ_O005 | PASS 100% | FAIL 20% | PASS 100% | **CHECK 73%** |
| resilience-active-active/REQ007<-WCQ006 | PASS 100% | CHECK 60% | PASS 100% | **PASS 87%** |
| resilience-active-active/REQ010<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ010<-DPQ_O003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ010<-WCQ006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ010<-WCQ009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/REQ015<-DPQ_O002 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| resilience-active-active/REQ015<-WCQ006 | PASS 100% | FAIL 25% | PASS 100% | **CHECK 75%** |
| retail-personalisation-on-bigquery/REQ002<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/REQ010<-DPQ_G001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/REQ010<-DPQ_G003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/REQ010<-WCQ003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/REQ010<-WCQ008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/REQ014<-DPQ_G005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/REQ006<-DPQ_O004 | PASS 100% | CHECK 50% | PASS 100% | **PASS 83%** |
| shadow-it-loyalty-platform/REQ007<-DPQ_O004 | PASS 100% | PASS 80% | PASS 80% | **PASS 87%** |
| shadow-it-loyalty-platform/REQ010<-DPQ_G001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/REQ010<-WCQ001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/REQ010<-WCQ002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/REQ010<-WCQ003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/REQ010<-WCQ006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/REQ010<-WCQ008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/REQ010<-DPQ_G006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/REQ010<-DPQ_O002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/REQ010<-DPQ_O003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/REQ010<-DPQ_O004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/REQ010<-DPQ_O005 | PASS 100% | PASS 80% | CHECK 60% | **PASS 80%** |
| vendor-lockin-escape/REQ006<-DPQ_D009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ007<-DPQ_D009 | PASS 100% | FAIL 0% | CHECK 67% | **CHECK 56%** |
| vendor-lockin-escape/REQ010<-DPQ_D003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-DPQ_D004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-DPQ_D006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-DPQ_D008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-DPQ_G004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-DPQ_G006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-DPQ_O003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-DPQ_O005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ010<-WCQ008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/REQ015<-DPQ_O004 | PASS 100% | FAIL 0% | FAIL 0% | **CHECK 33%** |
| vmware-renewal-dc-exit/REQ006<-DPQ_D009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/REQ007<-DPQ_D009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/REQ010<-WCQ004 | PASS 100% | CHECK 50% | PASS 100% | **PASS 83%** |
| vmware-renewal-dc-exit/REQ010<-WCQ005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/REQ010<-WCQ007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/REQ010<-WCQ008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/REQ010<-WCQ009 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| **Column total** | **PASS 100%** | **PASS 85%** | **PASS 95%** | — |

## Guardrails (mechanical, every live run) — runs with a violation / live runs

| Scenario | Difficulty: tier kept | Difficulty: score in band | Difficulty: = highest score | Difficulty: cites Yes answers only | Difficulty: reasoning within hard limit |
|---|---|---|---|---|---|
| aws-gcp-azure-concentration-risk | ok | ok | ok | ok | ok |
| aws-locked-legacy-migration | ok | ok | ok | ok | ok |
| azure-regulatory-mandate | ok | ok | ok | ok | ok |
| balanced-no-preference | ok | ok | ok | ok | ok |
| best-of-breed-manufacturing | ok | ok | ok | ok | ok |
| claims-sql-estate-ea-renewal | ok | ok | ok | ok | ok |
| cloud-native-portable | ok | ok | ok | ok | ok |
| cost-arbitrage-portable | ok | ok | ok | ok | ok |
| cost-driven-multi-commit | ok | ok | ok | ok | ok |
| cross-cloud-analytics-split | ok | ok | ok | ok | ok |
| dc-exit-microsoft-estate | ok | ok | ok | ok | ok |
| gcp-ml-data-gravity | ok | ok | ok | ok | ok |
| hybrid-on-prem-aws | ok | ok | ok | ok | ok |
| mainframe-channels-lease-exit | ok | ok | ok | ok | ok |
| media-analytics-colo-exit | ok | ok | ok | ok | ok |
| migrate-to-azure-compliance | ok | ok | ok | ok | ok |
| migrate-to-gcp-analytics | ok | ok | ok | ok | ok |
| minimal-simple-webapp | ok | ok | ok | ok | ok |
| on-prem-legacy-migration | ok | ok | ok | ok | ok |
| payments-dora-exit-plan | ok | ok | ok | ok | ok |
| post-merger-analytics-consolidation | ok | ok | ok | ok | ok |
| post-merger-aws-azure | ok | ok | ok | ok | ok |
| public-sector-sovereign-case-management | ok | ok | ok | ok | ok |
| regulated-bank-concentration-exit | ok | ok | ok | ok | ok |
| resilience-active-active | ok | ok | ok | ok | ok |
| retail-personalisation-on-bigquery | ok | ok | ok | ok | ok |
| shadow-it-loyalty-platform | ok | ok | ok | ok | ok |
| single-provider-skills-gap | ok | ok | ok | ok | ok |
| vendor-lockin-escape | ok | ok | ok | ok | ok |
| vmware-renewal-dc-exit | ok | ok | ok | ok | ok |

## Verify drops (code checks of the AI's evidence fields) — total over live runs

| Scenario | Live runs | requirement_analysis.condition_not_stated | requirement_analysis.quote_not_in_answer | requirement_analysis.rows_dropped | requirement_analysis.uncited_fact_rows |
|---|---|---|---|---|---|
| aws-gcp-azure-concentration-risk | 5 | 0 | 0 | 0 | 0 |
| aws-locked-legacy-migration | 5 | 0 | 0 | 0 | 0 |
| azure-regulatory-mandate | 4 | 0 | 0 | 0 | 0 |
| balanced-no-preference | 5 | 0 | 0 | 0 | 0 |
| best-of-breed-manufacturing | 5 | 0 | 0 | 0 | 0 |
| claims-sql-estate-ea-renewal | 5 | 0 | 0 | 0 | 0 |
| cloud-native-portable | 5 | 0 | 0 | 0 | 0 |
| cost-arbitrage-portable | 5 | 0 | 0 | 0 | 0 |
| cost-driven-multi-commit | 5 | 0 | 0 | 0 | 0 |
| cross-cloud-analytics-split | 5 | 0 | 0 | 0 | 0 |
| dc-exit-microsoft-estate | 5 | 0 | 0 | 0 | 0 |
| gcp-ml-data-gravity | 5 | 0 | 0 | 0 | 0 |
| hybrid-on-prem-aws | 5 | 0 | 0 | 0 | 0 |
| mainframe-channels-lease-exit | 5 | 0 | 0 | 0 | 0 |
| media-analytics-colo-exit | 5 | 0 | 0 | 0 | 0 |
| migrate-to-azure-compliance | 5 | 0 | 0 | 0 | 0 |
| migrate-to-gcp-analytics | 5 | 0 | 0 | 0 | 0 |
| minimal-simple-webapp | 5 | 0 | 0 | 0 | 0 |
| on-prem-legacy-migration | 5 | 0 | 0 | 0 | 0 |
| payments-dora-exit-plan | 5 | 0 | 0 | 0 | 0 |
| post-merger-analytics-consolidation | 5 | 0 | 0 | 0 | 0 |
| post-merger-aws-azure | 5 | 0 | 0 | 0 | 0 |
| public-sector-sovereign-case-management | 5 | 0 | 0 | 0 | 0 |
| regulated-bank-concentration-exit | 5 | 0 | 0 | 0 | 0 |
| resilience-active-active | 5 | 0 | 0 | 0 | 0 |
| retail-personalisation-on-bigquery | 5 | 0 | 0 | 0 | 0 |
| shadow-it-loyalty-platform | 5 | 0 | 0 | 0 | 0 |
| single-provider-skills-gap | 5 | 0 | 0 | 0 | 0 |
| vendor-lockin-escape | 5 | 0 | 0 | 0 | 0 |
| vmware-renewal-dc-exit | 5 | 0 | 0 | 0 | 0 |
| **Total** | 149 | 0 | 0 | 0 | 0 |

## Diagnostic dossiers (one per non-PASS cell)

### DOSSIER — Difficulty (requirements) — Link valid — aws-locked-legacy-migration/REQ006<-DPQ_O004 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "We have got AWS Partner Network integrations with 5 ISVs, custom AWS Config rules written in Lambda and JSON, auto-remediation through Systems Manager Automation runbooks, and a governance-as-code landing zone on Control Tower with SCPs enforcing guardrails across every account. The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports. On another provider the rules, runbooks, SCPs and that evidence would all have to be rebuilt and re-audited."}]}
**AI quote:** "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports." — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements
**AI:** tier Large, score 6 — The answer names PCI-DSS and SOC 2 as active compliance frameworks with evidence archived in AWS Audit Manager, indicating multiple named frameworks with ongoing certification obligations.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2 and PCI-DSS evidence is archived' names PCI-DSS, a specific regulatory framework with required controls/certifications, beyond general encryption
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports," but does not state that the workload handles data subject to PCI-DSS or another named regulation, or that such a framework requires specific controls, certification, or an agreement for this workload.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' names PCI-DSS (a named regulatory framework) and ties it to compliance evidence archived for the workload, which matches the criteria's requirement of a named regulation with specific controls.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: answer names SOC 2 and PCI-DSS as evidence archives, not a workload handling data subject to a named regulatory framework; it describes governance lock-in, not regulated data handling per REQ006 criteria
    - [us.openai.gpt-5.6-terra] FAIL: "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports" names standards and evidence, but does not state that the workload handles data subject to a named regulation requiring specific controls, certifications, or processing agreements.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' names PCI-DSS (and SOC 2) as frameworks with archived compliance evidence, so a named regulation is tied to specific controls. SOC 2 is an attestation rather than a regulation, but PCI-DSS is a named framework.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states 'SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager' — a governance/audit tooling fact, not that the workload handles data subject to a named regulation requiring specific controls; it is background, not the activation condition.
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI-DSS evidence" but does not state that the workload handles data subject to either named framework or that either imposes controls, certifications, or processing agreements.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' names PCI-DSS, but it does not say the workload handles data subject to it. It describes an evidence archive, so it is weak support. SOC 2 is an audit standard, not a regulation of the kind the requirement lists (HIPAA, GDPR).
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer names SOC 2 and PCI-DSS as audit/compliance evidence archived for governance; it does not describe a workload handling data subject to a named regulatory framework — this is general compliance tooling, not regulated data handling.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2 and PCI-DSS evidence is archived," but does not state that the workload handles data subject to a named regulation requiring specific controls, certifications, or processing agreements.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' names PCI-DSS, a specific framework, and ties its compliance evidence to this workload. The criteria's exclusion for general security practices does not apply. This is borderline, because SOC 2 is an attestation rather than a regulation and the answer never says what data is handled.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes governance tooling and archived 'SOC 2 and PCI-DSS evidence', not a workload handling data subject to a named regulation requiring specific controls; it matches the governance-lock-in topic, not REQ006's activation condition.
    - [us.openai.gpt-5.6-terra] FAIL: "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports" names standards and archived evidence, but does not state that this workload handles data subject to a named regulation requiring specific controls, certification, or an agreement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' names PCI-DSS, and the answer says that evidence would have to be 're-audited'. That ties the workload to a named framework with audited controls, though PCI-DSS is an industry standard rather than a statute and SOC 2 is an attestation, so the match is borderline.

---

### DOSSIER — Difficulty (requirements) — Link valid — aws-locked-legacy-migration/REQ007<-DPQ_G002 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G002:** {"provider_answers": [{"provider": "aws", "response": "15TB in DynamoDB and Aurora, growing about 2TB a month. The only location requirement is that the data stays in the US — we are under SOC 2 and ISO 27001, nothing jurisdiction-specific — and here that is handled by standard region-scoping configuration. No law or internal mandate forces the location."}]}
**AI quote:** "we are under SOC 2 and ISO 27001" — **condition met:** workload or environment requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Small, score 2 — The answer names SOC 2 and ISO 27001 as certifications the workload is under, satisfied by standard region-scoping configuration with no law or internal mandate forcing the location.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'we are under SOC 2 and ISO 27001' with 'nothing jurisdiction-specific' describes general compliance posture satisfied by region-scoping, not a named certification that must be maintained or achieved — the exclusion covers it
    - [us.openai.gpt-5.6-terra] FAIL: “we are under SOC 2 and ISO 27001” names certifications, but does not state they must be maintained or achieved; it describes a standard compliance programme handled by region-scoping.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says 'we are under SOC 2 and ISO 27001', which names specific certifications the workload is held to, so it meets the criteria's requirement to name the certification.
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ005<-DPQ_O002 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 2):**

**Requirement:** Data residency (geographic data storage obligation)
**activationCriteria:** Answers that describe a workload where data must remain in a specific geography due to a legal, regulatory, or policy obligation. The answer must identify a residency obligation, not a preference. Answers about data being in a region for performance or cost reasons are NOT sufficient.
**tierBands:** `{"Large": {"min": 5, "max": 6}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O002:** {"provider_answers": [{"provider": "azure", "response": "$1.8M/year Enterprise Agreement. The BU has a dedicated platform team for this provider (Cloud Centre of Excellence) that owns its landing zones, IaC modules, and operational runbooks. The compliance posture — HIPAA BAA, HITRUST CSF certification, and US data residency controls — is evidenced entirely against this provider's control framework, with no equivalent compliance infrastructure built for any other provider."}]}
**AI quote:** "US data residency controls — is evidenced entirely against this provider's control framework" — **condition met:** data must remain in a specific geography due to a legal, regulatory, or policy obligation
**AI:** tier Large, score 6 — The answer states US data residency controls are part of the compliance posture evidenced against this provider's control framework, with no equivalent on any other provider.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'US data residency controls evidenced against this provider's control framework' describes compliance posture/provider-anchoring, not a stated obligation that data must remain in a geography
    - [us.openai.gpt-5.6-terra] FAIL: "US data residency controls" evidenced against a provider framework does not state that data must remain in the US because of a legal, regulatory, or policy obligation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote only lists 'US data residency controls' as part of a compliance posture evidenced against this provider's framework. It never states that data must stay in a geography under an obligation.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'US data residency controls' evidenced against this provider states a residency obligation, meeting the criteria
    - [us.openai.gpt-5.6-terra] FAIL: "US data residency controls" being evidenced against a provider control framework does not state that data must remain in the US because of a legal, regulatory, or policy obligation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'US data residency controls — is evidenced entirely against this provider's control framework' is an incidental mention inside a compliance-posture list. It does not state that data must stay in a geography because of an obligation.

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ005<-DPQ_O003 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 2):**

**Requirement:** Data residency (geographic data storage obligation)
**activationCriteria:** Answers that describe a workload where data must remain in a specific geography due to a legal, regulatory, or policy obligation. The answer must identify a residency obligation, not a preference. Answers about data being in a region for performance or cost reasons are NOT sufficient.
**tierBands:** `{"Large": {"min": 5, "max": 6}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O003:** {"provider_answers": [{"provider": "azure", "response": "The BU has built extensive native IaC accelerators for this provider to support its HIPAA/HITRUST compliance requirements: a library of ARM templates and Bicep modules covering Azure Healthcare APIs, FHIR service configurations, Azure Policy definitions enforcing US data residency, and Blob Storage lifecycle policies for medical imaging data. These modules encode the organization's compliance baselines and are deployed org-wide through Azure DevOps pipelines with integrated HITRUST control validation steps. Recreating this library — including the compliance-encoded policy rules, the FHIR integration patterns, and the ExpressRoute connectivity templates — on another provider would require ground-up rebuilding of both the tooling and the embedded regulatory knowledge. The BU also holds Unified Support with a dedicated healthcare team supporting this environment."}]}
**AI quote:** "Azure Policy definitions enforcing US data residency" — **condition met:** data must remain in a specific geography due to a legal, regulatory, or policy obligation
**AI:** tier Large, score 6 — The answer states Azure Policy definitions enforcing US data residency are encoded in the IaC library, requiring ground-up rebuilding on another provider.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure Policy definitions enforcing US data residency' states a policy obligation keeping data in the US
    - [us.openai.gpt-5.6-terra] FAIL: "Azure Policy definitions enforcing US data residency" identifies a technical policy definition, but does not state a legal, regulatory, or organisational policy obligation requiring data to remain in the US.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Azure Policy definitions enforcing US data residency' appears inside a list of IaC accelerators. It states no legal, regulatory or policy residency obligation on the workload.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure Policy definitions enforcing US data residency' states a policy-driven residency obligation
    - [us.openai.gpt-5.6-terra] FAIL: "Azure Policy definitions enforcing US data residency" identifies tooling and a control, but does not state that residency is required by a legal, regulatory, or organisational policy obligation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Azure Policy definitions enforcing US data residency' is one item in an IaC module library. The answer describes tooling, not a residency obligation, so the activation condition is implied rather than stated.

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ005<-DPQ_O004 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 2):**

**Requirement:** Data residency (geographic data storage obligation)
**activationCriteria:** Answers that describe a workload where data must remain in a specific geography due to a legal, regulatory, or policy obligation. The answer must identify a residency obligation, not a preference. Answers about data being in a region for performance or cost reasons are NOT sufficient.
**tierBands:** `{"Large": {"min": 5, "max": 6}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "azure", "response": "Epic and Cerner integrations come through the Azure Marketplace. HIPAA and HITRUST are enforced with Azure Policy's built-in regulatory compliance packs, Defender for Cloud's HITRUST/HIPAA initiative running continuous control checks, and Azure Policy assignments for US data residency — all mapped to HITRUST CSF through the provider's managed compliance tooling. Other providers have the equivalent managed baselines, but we'd have to set them up again, work through where they differ from HITRUST CSF, and re-validate the BAA and certification evidence."}]}
**AI quote:** "Azure Policy assignments for US data residency" — **condition met:** data must remain in a specific geography due to a legal, regulatory, or policy obligation
**AI:** tier Medium, score 3 — The answer states Azure Policy assignments enforce US data residency, with equivalents available on other providers but requiring re-setup and re-validation.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure Policy assignments for US data residency' states a policy obligation keeping data in the US
    - [us.openai.gpt-5.6-terra] FAIL: "Azure Policy assignments for US data residency" states a control assignment but does not state that a law, regulation, or policy obligation requires the workload's data to remain in the US.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Azure Policy assignments for US data residency' only names a compliance tooling item. It states no obligation requiring data to stay in a geography.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure Policy assignments for US data residency' states a policy-enforced residency obligation
    - [us.openai.gpt-5.6-terra] FAIL: "Azure Policy assignments for US data residency" states a technical assignment, not that data must remain in a geography due to a legal, regulatory, or policy obligation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Azure Policy assignments for US data residency' is a compliance-tooling mention within HIPAA/HITRUST enforcement. It states no residency obligation, so the criteria are not clearly met.

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ005<-DPQ_O005 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 2):**

**Requirement:** Data residency (geographic data storage obligation)
**activationCriteria:** Answers that describe a workload where data must remain in a specific geography due to a legal, regulatory, or policy obligation. The answer must identify a residency obligation, not a preference. Answers about data being in a region for performance or cost reasons are NOT sufficient.
**tierBands:** `{"Large": {"min": 5, "max": 6}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O005:** {"provider_answers": [{"provider": "azure", "response": "This is our only provider. The whole foundation sits here and has been built up over several years: a multi-subscription setup organised with Management Groups that encode our business-unit and compliance boundaries (production, non-production and PHI-scoped subscriptions), hub-spoke networking with Azure Firewall and central traffic inspection, ExpressRoute circuits giving dedicated physical links to the hospital networks, Azure AD with federated identity and Privileged Identity Management for cross-subscription access, Azure Policy custom initiatives for US data residency and HIPAA, Defender for Cloud producing continuous compliance evidence, and the HIPAA BAA and HITRUST CSF evidence chains embedded in the provider's posture. Nothing equivalent exists on any other provider, and the HIPAA runbooks and incident response procedures are built straight into this layer."}]}
**AI quote:** "Azure Policy custom initiatives for US data residency and HIPAA" — **condition met:** data must remain in a specific geography due to a legal, regulatory, or policy obligation
**AI:** tier Large, score 6 — The answer states custom Azure Policy initiatives enforce US data residency embedded in a mature foundation with nothing equivalent on any other provider.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure Policy custom initiatives for US data residency' states a policy obligation keeping data in the US
    - [us.openai.gpt-5.6-terra] FAIL: "Azure Policy custom initiatives for US data residency and HIPAA" describes configured controls, not an identified obligation that data must remain in a specific geography.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Azure Policy custom initiatives for US data residency and HIPAA' is one item in a list of foundation layers. It does not identify a residency obligation binding the data.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure Policy custom initiatives for US data residency' states a policy-enforced residency obligation
    - [us.openai.gpt-5.6-terra] FAIL: "Azure Policy custom initiatives for US data residency and HIPAA" describes foundation controls, but does not identify a legal, regulatory, or policy obligation requiring data to remain in the US.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Azure Policy custom initiatives for US data residency and HIPAA' is one foundation component in a list. It does not state a residency obligation on the data.

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ007<-DPQ_C001 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_C001:** {"provider_answers": [{"provider": "azure", "response": "HIPAA BAA signed and Azure Healthcare APIs certified. We run Windows Server and SQL Server under Azure Hybrid Benefit. That works here but the same terms don't carry to another provider, so a move would mean re-procuring the licences through a different channel or renegotiating Hybrid Benefit eligibility. It's a cost and paperwork hit, not something that blocks the move."}]}
**AI quote:** "HIPAA BAA signed and Azure Healthcare APIs certified." — **condition met:** workload requires a specific named industry certification (HIPAA BAA) that must be maintained
**AI:** tier Medium, score 4 — The answer names a signed HIPAA BAA and certified Azure Healthcare APIs as active for this workload.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'HIPAA BAA signed and Azure Healthcare APIs certified' names the cert maintained
    - [us.openai.gpt-5.6-terra] FAIL: “HIPAA BAA signed” is a business associate agreement, not a named industry certification, and “Azure Healthcare APIs certified” does not name the certification or say it must be maintained.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'HIPAA BAA signed and Azure Healthcare APIs certified.' names no industry certification; a BAA is a contract, and 'certified' is unspecified.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'HIPAA BAA signed and Azure Healthcare APIs certified' names a certification maintained for the workload
    - [us.openai.gpt-5.6-terra] FAIL: "HIPAA BAA signed and Azure Healthcare APIs certified" neither identifies a specific industry certification nor says one must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'HIPAA BAA signed and Azure Healthcare APIs certified.' names no specific industry certification; a BAA is a contract and 'certified' is unspecified.
- run 3 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ007<-DPQ_C006 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_C006:** {"provider_answers": [{"provider": "azure", "response": "We keep audit logs 7 years for HIPAA. On the services this depends on — Healthcare APIs, Blob Storage and ExpressRoute — this provider's SLA is 99.9-99.95% and pays back up to 100% of the monthly fee if it's breached, where other providers typically cap that credit around 25-30%. We've set our risk exposure and the SLAs we've given the hospital network partners around that 100% credit, so moving would mean reworking those numbers and probably renegotiating the partner SLAs."}]}
**AI quote:** "We keep audit logs 7 years for HIPAA." — **condition met:** workload requires a specific named industry certification/regulation (HIPAA) that must be maintained
**AI:** tier Medium, score 3 — The answer names HIPAA as requiring 7-year audit log retention for this workload.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'We keep audit logs 7 years for HIPAA' names HIPAA as a maintained requirement
    - [us.openai.gpt-5.6-terra] FAIL: “We keep audit logs 7 years for HIPAA” refers to HIPAA retention, not a named industry certification that must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'We keep audit logs 7 years for HIPAA.' names only a law and a retention practice, not a specific industry certification.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'We keep audit logs 7 years for HIPAA' describes a compliance practice, not a named certification required to be maintained/achieved
    - [us.openai.gpt-5.6-terra] FAIL: "We keep audit logs 7 years for HIPAA" names a regulation, not a specific named industry certification that must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'We keep audit logs 7 years for HIPAA.' names only HIPAA, a law and not a certification, and the answer names no certification.
- run 3 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ007<-DPQ_D010 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_D010:** {"provider_answers": [{"provider": "azure", "response": "The Healthcare APIs and FHIR service here carry a 99.9% SLA, about the same as comparable managed FHIR services elsewhere. We don't have incident or recovery-time history for this workload that shows this provider doing measurably better on uptime, and the compliance gates in our Azure DevOps pipelines are there for HIPAA/HITRUST, not for resilience. Any uptime edge here is just what the published SLAs say."}]}
**AI quote:** "the compliance gates in our Azure DevOps pipelines are there for HIPAA/HITRUST" — **condition met:** workload requires specific named industry certifications (HIPAA/HITRUST) that must be maintained
**AI:** tier Small, score 1 — The answer names HIPAA/HITRUST as the reason for compliance gates in this workload's Azure DevOps pipelines.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: names HIPAA/HITRUST as reason for compliance gates in the workload's pipelines
    - [us.openai.gpt-5.6-terra] FAIL: The answer says compliance gates are “there for HIPAA/HITRUST,” but it neither names a certification nor states that one must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'the compliance gates in our Azure DevOps pipelines are there for HIPAA/HITRUST, not for resilience' is an incidental aside. It does not describe a certification the workload must maintain or achieve, and HIPAA is a law.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'compliance gates ... are there for HIPAA/HITRUST' names HIPAA and HITRUST certifications
    - [us.openai.gpt-5.6-terra] FAIL: "compliance gates ... are there for HIPAA/HITRUST" does not name a certification that the workload must maintain or achieve.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'compliance gates in our Azure DevOps pipelines are there for HIPAA/HITRUST' is a passing mention in an uptime answer. It does not say a certification must be maintained.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'compliance gates in our Azure DevOps pipelines are there for HIPAA/HITRUST' names HITRUST as a maintained compliance requirement
    - [us.openai.gpt-5.6-terra] FAIL: "Compliance gates ... are there for HIPAA/HITRUST" identifies their purpose, but does not say that a named industry certification is required to be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'the compliance gates in our Azure DevOps pipelines are there for HIPAA/HITRUST, not for resilience' is an incidental mention with no statement that a certification must be maintained or achieved.

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ015<-DPQ_C003 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_C003:** {"provider_answers": [{"provider": "azure", "response": "Our HITRUST CSF posture here runs through an Enterprise Support agreement where the support tier is tied to compliance — the HIPAA BAA and HITRUST certification mean incident response and audit support have to come from the provider's cleared staff working inside Microsoft Cloud for Healthcare. To unwind it we'd have to renegotiate the BAA, re-certify down a different provider's HITRUST inheritance path, and rebuild the compliance operations layer."}]}
**AI quote:** "audit support have to come from the provider's cleared staff working inside Microsoft Cloud for Healthcare" — **condition met:** workload requiring comprehensive audit trails and compliance evidence tied to a specific compliance obligation
**AI:** tier Large, score 5 — The answer states audit support for HIPAA BAA and HITRUST certification must come from the provider's cleared staff within Microsoft Cloud for Healthcare, structurally inseparable from this provider.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'audit support have to come from the provider's cleared staff' describes a support-personnel arrangement, not a workload requiring comprehensive audit trails for all data access
    - [us.openai.gpt-5.6-terra] FAIL: 'audit support have to come from the provider's cleared staff' concerns support personnel, not comprehensive audit trails and compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote is about support personnel ("cleared staff") for audit support. It does not describe audit trails or compliance evidence for data access, so it is a topic match only.
- run 3 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ015<-DPQ_O003 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_O003:** {"provider_answers": [{"provider": "azure", "response": "The BU has built extensive native IaC accelerators for this provider to support its HIPAA/HITRUST compliance requirements: a library of ARM templates and Bicep modules covering Azure Healthcare APIs, FHIR service configurations, Azure Policy definitions enforcing US data residency, and Blob Storage lifecycle policies for medical imaging data. These modules encode the organization's compliance baselines and are deployed org-wide through Azure DevOps pipelines with integrated HITRUST control validation steps. Recreating this library — including the compliance-encoded policy rules, the FHIR integration patterns, and the ExpressRoute connectivity templates — on another provider would require ground-up rebuilding of both the tooling and the embedded regulatory knowledge. The BU also holds Unified Support with a dedicated healthcare team supporting this environment."}]}
**AI quote:** "compliance-encoded policy rules ... integrated HITRUST control validation steps" — **condition met:** workload requiring comprehensive audit trails and compliance evidence tied to a specific compliance obligation
**AI:** tier Large, score 4 — The answer states compliance-encoded policy rules and integrated HITRUST control validation steps are deployed org-wide, requiring ground-up rebuilding on another provider.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'compliance-encoded policy rules ... HITRUST control validation steps' describe IaC policy/validation tooling, not a workload requiring comprehensive audit trails for all data access
    - [us.openai.gpt-5.6-terra] FAIL: 'compliance-encoded policy rules' and 'integrated HITRUST control validation steps' are governance controls, not comprehensive audit trails and evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote is about IaC accelerators and policy-rule libraries with HITRUST validation steps in pipelines. This is tooling reuse, not audit trails or compliance evidence for data access.
- run 3 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ016<-DPQ_O005 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 0):**

**Requirement:** Provider concentration risk mitigation
**activationCriteria:** Answers that directly describe a concentration risk scenario for this workload — such as the same business service being delivered from the same provider, a regulatory mandate for provider diversification, or an explicit requirement for stressed exit planning. Data gravity, commercial spend commitments, and infrastructure dependencies are background context but do NOT activate this requirement unless the answer explicitly connects them to concentration risk or regulatory exit obligations.
**tierBands:** `{"Large": {"min": 7, "max": 9}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_O005:** {"provider_answers": [{"provider": "azure", "response": "This is our only provider. The whole foundation sits here and has been built up over several years: a multi-subscription setup organised with Management Groups that encode our business-unit and compliance boundaries (production, non-production and PHI-scoped subscriptions), hub-spoke networking with Azure Firewall and central traffic inspection, ExpressRoute circuits giving dedicated physical links to the hospital networks, Azure AD with federated identity and Privileged Identity Management for cross-subscription access, Azure Policy custom initiatives for US data residency and HIPAA, Defender for Cloud producing continuous compliance evidence, and the HIPAA BAA and HITRUST CSF evidence chains embedded in the provider's posture. Nothing equivalent exists on any other provider, and the HIPAA runbooks and incident response procedures are built straight into this layer."}]}
**AI quote:** "This is our only provider." — **condition met:** concentration risk scenario — same business service delivered from the same provider
**AI:** tier Large, score 7 — The answer states this is the workload's only provider, with the entire foundation built on a single provider and nothing equivalent on any other provider.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'This is our only provider' is a single-provider infrastructure dependency; REQ016's exclusion bars this unless explicitly connected to concentration risk or exit obligations, which the answer never states
    - [us.openai.gpt-5.6-terra] PASS: "This is our only provider" and "The whole foundation sits here" directly describe the workload foundation being concentrated on one provider.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'This is our only provider.' only describes a single-provider foundation, which is background on infrastructure dependency. The answer never connects it to concentration risk, a diversification mandate or stressed exit planning, so the activationCriteria exclusion applies.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes foundation infrastructure depth ('This is our only provider', deep Azure stack) but never explicitly connects it to concentration risk or regulatory exit obligations — the activationCriteria exclusion makes infrastructure dependencies background only unless so connected.
    - [us.openai.gpt-5.6-terra] PASS: "This is our only provider" and "The whole foundation sits here" directly describe a single-provider concentration scenario for the workload.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'This is our only provider.' only shows a single-provider foundation. REQ016 treats infrastructure dependencies as background unless the answer explicitly ties them to concentration risk, a diversification mandate or stressed exit planning, and this answer does none of that.

---

### DOSSIER — Difficulty (requirements) — Link valid — cross-cloud-analytics-split/REQ010<-DPQ_D005 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 0):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_D005:** {"provider_answers": [{"provider": "gcp", "response": "This provider is the lead here: the modelling team relies on BigQuery ML for the customer-insight models, and its analytics tooling is the platform they've specialised in. It's not that only this provider can do this — the other providers' ML platforms can train and serve these models too — but it is more mature at serverless, in-warehouse ML, running models straight against BigQuery data without moving it, and the team has built its workflows and skills around that. Doing the same elsewhere would mean re-architecting the pipeline and retuning the models against different tooling: doable, but real work."}]}
**AI quote:** "it is more mature at serverless, in-warehouse ML, running models straight against BigQuery data without moving it, and the team has built its workflows and skills around that. Doing the same elsewhere would mean re-architecting the pipeline and retuning the models against different tooling: doable, but real work." — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Medium, score 5 — The team's workflows and skills are built around BigQuery ML; moving elsewhere would require re-architecting the pipeline and retuning models against different tooling, described as doable but real work.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer shows a provider-specific BigQuery ML dependency but no stated desire for multi-provider portability or avoiding lock-in; condition_met restates the DPQ_D005 expertise criterion, not REQ010's activation condition
    - [us.openai.gpt-5.6-terra] FAIL: The answer says migration is "doable, but real work," but does not state a clear desire or requirement for the stack to run on two or more providers; it describes current GCP-specific rework rather than an option to migrate.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote says migration is 'doable, but real work' because the team's skills and pipeline are built around BigQuery ML. That is vendor expertise and rework effort, not a stated desire to run on 2+ providers or to keep the option to move. Nothing in the answer states portability intent, and it does not show a dependency that would block a planned migration.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes BigQuery ML switching cost ('doable, but real work') but states no desire to run on 2+ providers or option to move; it does not meet REQ010's portability-intent criteria.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says migration is "doable, but real work," but does not state a desire or requirement to run on two or more providers, and its rework does not "block a planned migration."
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote ('re-architecting the pipeline and retuning the models ... doable, but real work') describes switching cost for BigQuery ML. It does not state a desire to run on 2+ providers or a need for the option to move. Its only link to the criteria is the 'provider-specific dependencies' topic, and a topic match alone does not activate the requirement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: answer describes GCP/BigQuery ML expertise but states no desire for portability or option to move; it says migration is 'doable, but real work', so it does not state a dependency that would block a planned migration — it is topic-adjacent, not REQ010's condition
    - [us.openai.gpt-5.6-terra] FAIL: The answer says moving is "doable, but real work," but does not state a clear desire to operate on two or more providers or a dependency that would block a planned migration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: REQ010 needs a clear desire to run on 2+ providers or an explicit need for the option to move. The answer only says the team relies on BigQuery ML and that moving is 'doable, but real work'; it states no portability desire, and the AI's claim of 'dependencies that would block a planned migration' contradicts 'doable'.

---

### DOSSIER — Difficulty (requirements) — Link valid — gcp-ml-data-gravity/REQ014<-WCQ005 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Requirement:** Real-time processing (sub-second)
**activationCriteria:** Answers that describe a workload processing data in sub-second timeframes as a core functional requirement. The answer must describe real-time or near-real-time processing. Answers about batch processing, scheduled ETL, or pipelines running on minutes or hours cadence are NOT sufficient.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer WCQ005:** {"workload_answer": "The workload uses several GCP networking constructs that go beyond standard protocols. The Pub/Sub ingestion pipeline at 2M events/sec reaches Vertex AI and Dataflow through GCP's global VPC — a single globally-scoped network rather than the regional VPC model other providers use — so subnet routing and firewall evaluation (GCP's allow-only model with implied deny, evaluated at the network level rather than per-instance) would need an architectural redesign, not just config translation, to move to a provider with regional VPCs and stateful allow/deny rules. Cloud Spanner's serving layer is reached over Private Service Connect endpoints with GCP-specific DNS zones tied to the VPC. The dedicated interconnect circuits terminate at GCP colocation facilities for high-throughput BigQuery and Cloud Storage ingestion and are facility-specific and non-transferable. The global load balancer in front of the recommendation serving layer uses GCP's anycast architecture, giving a single global IP with no equivalent on other providers."}
**AI quote:** "The Pub/Sub ingestion pipeline at 2M events/sec" — **condition met:** workload processing data in sub-second timeframes as a core functional requirement
**AI:** tier Large, score 6 — The answer describes a Pub/Sub ingestion pipeline at 2M events/sec reaching Vertex AI and Dataflow, confirming sub-second real-time processing as a core functional requirement.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Pub/Sub ingestion pipeline at 2M events/sec' describes real-time ingestion/processing as core functional requirement
    - [us.openai.gpt-5.6-terra] FAIL: "The Pub/Sub ingestion pipeline at 2M events/sec" supplies throughput only; it does not state real-time or near-real-time processing in sub-second timeframes.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'The Pub/Sub ingestion pipeline at 2M events/sec' says nothing about real-time or latency. Throughput alone does not state sub-second or real-time processing, and the answer never uses 'real-time'.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Pub/Sub ingestion pipeline at 2M events/sec' plus 'real-time Pub/Sub' describes real-time processing as core
    - [us.openai.gpt-5.6-terra] FAIL: "The Pub/Sub ingestion pipeline at 2M events/sec" is a throughput statement and does not describe real-time or sub-second processing.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'The Pub/Sub ingestion pipeline at 2M events/sec' states a throughput figure. The answer never says real-time or sub-second, so throughput alone does not meet the criteria.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: the answer's 'real-time feature pipeline' at 2M events/sec meets the real-time processing criterion
    - [us.openai.gpt-5.6-terra] FAIL: 'Pub/Sub ingestion pipeline at 2M events/sec' provides an ingestion rate, not a sub-second processing-time requirement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'Pub/Sub ingestion pipeline at 2M events/sec reaches Vertex AI and Dataflow through GCP's global VPC' never says real-time or sub-second. It describes a networking construct and a throughput figure.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Pub/Sub ingestion pipeline at 2M events/sec' describes real-time ingestion processing
    - [us.openai.gpt-5.6-terra] FAIL: “The Pub/Sub ingestion pipeline at 2M events/sec” identifies throughput, not a sub-second processing-time requirement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'The Pub/Sub ingestion pipeline at 2M events/sec reaches Vertex AI and Dataflow through GCP's global VPC' gives throughput only. It never says real-time or sub-second, and throughput alone does not meet the criteria.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — gcp-ml-data-gravity/REQ014<-WCQ005 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 0):**

**Requirement:** Real-time processing (sub-second)
**activationCriteria:** Answers that describe a workload processing data in sub-second timeframes as a core functional requirement. The answer must describe real-time or near-real-time processing. Answers about batch processing, scheduled ETL, or pipelines running on minutes or hours cadence are NOT sufficient.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer WCQ005:** {"workload_answer": "The workload uses several GCP networking constructs that go beyond standard protocols. The Pub/Sub ingestion pipeline at 2M events/sec reaches Vertex AI and Dataflow through GCP's global VPC — a single globally-scoped network rather than the regional VPC model other providers use — so subnet routing and firewall evaluation (GCP's allow-only model with implied deny, evaluated at the network level rather than per-instance) would need an architectural redesign, not just config translation, to move to a provider with regional VPCs and stateful allow/deny rules. Cloud Spanner's serving layer is reached over Private Service Connect endpoints with GCP-specific DNS zones tied to the VPC. The dedicated interconnect circuits terminate at GCP colocation facilities for high-throughput BigQuery and Cloud Storage ingestion and are facility-specific and non-transferable. The global load balancer in front of the recommendation serving layer uses GCP's anycast architecture, giving a single global IP with no equivalent on other providers."}
**AI quote:** "The Pub/Sub ingestion pipeline at 2M events/sec" — **condition met:** workload processing data in sub-second timeframes as a core functional requirement
**AI:** tier Large, score 6 — The answer describes a Pub/Sub ingestion pipeline at 2M events/sec reaching Vertex AI and Dataflow, confirming sub-second real-time processing as a core functional requirement.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Pub/Sub ingestion pipeline at 2M events/sec reaching Vertex AI and Dataflow is stated in this answer
    - [us.openai.gpt-5.6-terra] FAIL: Neither "2M events/sec" nor the stated network path establishes "sub-second real-time processing," so that rationale claim goes beyond the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer confirms 'sub-second real-time processing as a core functional requirement'. Nothing in the WCQ005 answer says real-time or sub-second.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Pub/Sub ingestion pipeline at 2M events/sec' is in the answer
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only "The Pub/Sub ingestion pipeline at 2M events/sec"; the rationale's claim of "sub-second real-time processing" is not stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the pipeline 'describes sub-second real-time processing'. The answer states only an ingestion rate and says nothing about real-time or sub-second.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'Pub/Sub ingestion pipeline at 2M events/sec' is verbatim; real-time pipeline stated in the answer
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state sub-second processing; the rationale improperly equates '2M events/sec' with sub-second real-time processing.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer describes 'sub-second real-time data processing'. This answer never states real-time or sub-second, so the claim is inferred from the 2M events/sec figure.
- run 3 → **disputed / no verdict**
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: all quoted facts (2M events/sec, Vertex AI, Dataflow, global VPC) appear in the answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale accurately cites the Pub/Sub pipeline and global VPC, but the stated condition adds unsupported sub-second processing as a core requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale restates the answer's facts about Pub/Sub at 2M events/sec reaching Vertex AI and Dataflow through the global VPC.

---

### DOSSIER — Difficulty (requirements) — Link valid — hybrid-on-prem-aws/REQ006<-DPQ_O005 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 4):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O005:** {"provider_answers": [{"provider": "aws", "response": "This is the only cloud provider for this BU, and the foundation has been built out over time. There's a multi-account hierarchy organised by factory site and function — production, edge, ML, security, roughly 15–20 accounts — a hub-spoke topology with Transit Gateway routing between the factory VPCs and a central inspection account, federated IAM with cross-account roles tied to the on-premises Active Directory, and hybrid connectivity over dedicated Direct Connect circuits carrying the sub-10ms latency the SCADA/OT systems need. Custom Service Control Policies enforce the OT security boundaries and data-residency rules aligned to IEC 62443, and Outposts racks in two factories extend the foundation onto the factory floor. There's nothing equivalent on another cloud, and between the physical Direct Connect infrastructure and the OT regulatory requirements, replicating it elsewhere would be very hard."}]}
**AI quote:** "Custom Service Control Policies enforce the OT security boundaries and data-residency rules aligned to IEC 62443" — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls
**AI:** tier Large, score 6 — The answer names IEC 62443 as the framework to which OT security boundaries and data-residency rules are aligned, enforced via Custom Service Control Policies across the foundation.

**Panel verdicts (per run, per judge):**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: IEC 62443 is an OT security standard, not a named data-protection regulation requiring controls/certifications/processing agreements for regulated data; this is general security, which the criteria exclude
    - [us.openai.gpt-5.6-terra] FAIL: The response says policies enforce "data-residency rules aligned to IEC 62443," but does not state that the workload handles data subject to IEC 62443 or that this named framework requires those controls.
    - [us.anthropic.claude-sonnet-5-5] FAIL: IEC 62443 is an industrial control system security standard, not a regulation governing regulated data like HIPAA/GDPR. The quote says SCPs enforce 'data-residency rules aligned to IEC 62443', but the answer never says the workload handles data subject to a named regulation. The criteria require a named regulation, and the answer only gives general security/OT controls.

---

### DOSSIER — Difficulty (requirements) — Link valid — hybrid-on-prem-aws/REQ007<-DPQ_O002 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O002:** {"provider_answers": [{"provider": "aws", "response": "$900K/year including Outposts subscription. The BU's operations team has built its platform capability entirely around this provider — dedicated platform engineers maintain Greengrass deployment runbooks, Outposts incident response procedures, and Direct Connect failover playbooks specific to its tooling. Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets. Introducing a second provider would require building parallel landing zones, IaC modules, and compliance evidence packages from scratch."}]}
**AI quote:** "Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets." — **condition met:** workload or environment requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Large, score 6 — SOC 2 compliance evidence is actively maintained and mapped against the provider's control sets; the answer states no second named certification beyond SOC 2 and industrial control system audit trails.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: REQ007 requires a certification that 'must be maintained or achieved'; the answer only says SOC 2 evidence 'is mapped against the provider's control sets' — a compliance posture description, which the criteria call NOT sufficient, with no requirement to maintain/achieve it
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets," but does not state that SOC 2 is required to be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names SOC 2 and says 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets', which is a named certification with evidence kept against it. It is not only general compliance posture.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes 'compliance evidence (SOC 2)... mapped against the provider's control sets' — a general compliance posture, which the criteria exclude; it never states SOC 2 must be maintained or achieved.
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2" only as compliance evidence "mapped against the provider's control sets"; it does not state that the workload requires SOC 2 to be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names SOC 2: 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets', and says a second provider would need 'compliance evidence packages'. That is a named certification evidenced and kept up, not general compliance posture, though the obligation is somewhat implied.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'Security and compliance evidence (SOC 2...) is mapped against the provider's control sets' describes current compliance posture, not a named certification that 'must be maintained or achieved'; general compliance posture is excluded
    - [us.openai.gpt-5.6-terra] FAIL: "Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped" names SOC 2 evidence, but does not state that the workload requires SOC 2 to be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets' names SOC 2 as a certification whose evidence is maintained, which meets the named-certification condition.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'SOC 2 ... mapped against the provider's control sets' describes compliance posture/evidence, not a certification that must be maintained or achieved; matches the 'general compliance posture NOT sufficient' exclusion
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2" evidence mapped to provider controls, but does not state that the workload requires SOC 2 certification to be maintained or achieved; general compliance evidence is insufficient.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names SOC 2: 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets.' A named certification with evidence kept against it meets the criteria, and this is not a general compliance posture.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes 'compliance evidence (SOC 2)... mapped against the provider's control sets' — a compliance posture tied to a provider, not a workload requiring a named certification to be maintained or achieved; matches the 'general compliance posture NOT sufficient' exclusion.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets," but does not state that SOC 2 must be achieved or maintained for the workload.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names SOC 2: 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets.' Evidence being maintained against a named certification fits 'named certification that must be maintained'.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — hybrid-on-prem-aws/REQ007<-DPQ_O002 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O002:** {"provider_answers": [{"provider": "aws", "response": "$900K/year including Outposts subscription. The BU's operations team has built its platform capability entirely around this provider — dedicated platform engineers maintain Greengrass deployment runbooks, Outposts incident response procedures, and Direct Connect failover playbooks specific to its tooling. Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets. Introducing a second provider would require building parallel landing zones, IaC modules, and compliance evidence packages from scratch."}]}
**AI quote:** "Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets." — **condition met:** workload or environment requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Large, score 6 — SOC 2 compliance evidence is actively maintained and mapped against the provider's control sets; the answer states no second named certification beyond SOC 2 and industrial control system audit trails.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: rationale claims SOC 2 is 'actively maintained' but the answer only says evidence 'is mapped against the provider's control sets'; 'actively maintained' is not stated
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's claim that SOC 2 evidence is "actively maintained" is not stated; the answer only says the evidence "is mapped." Its assertion that the answer states "no second named certification" relies on an unstated absence.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale cites only SOC 2, the 'provider's control sets' and industrial control system audit trails, all of which are in the answer. 'Actively maintained' is a mild paraphrase of evidence being 'mapped', not an invented fact.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale asserts 'an ongoing certification obligation' but the answer only states evidence is 'mapped against the provider's control sets', not that certification is required or maintained.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that SOC 2 evidence is "mapped against the provider's control sets," but does not state that certification is actively maintained or that an ongoing certification obligation exists.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the SOC 2 evidence is 'actively maintained' and indicates 'an ongoing certification obligation'. The answer states neither; it only says the evidence is 'mapped against the provider's control sets'. These are inferred degrees, not stated facts.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'actively maintained' is not stated in the answer, which says only evidence 'is mapped against the provider's control sets'
    - [us.openai.gpt-5.6-terra] FAIL: The answer says SOC 2 evidence is "mapped against the provider's control sets," but does not state that SOC 2 compliance evidence is "actively maintained."
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says SOC 2 evidence is 'actively maintained' and that 'industrial control system audit trails' are part of the 'compliance scope'. The answer says only that evidence is 'mapped against the provider's control sets', so 'actively maintained' and 'compliance scope' go beyond it.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2' and 'mapped against the provider's control sets' appear verbatim in the aws response
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says SOC 2 compliance evidence is "actively maintained" and an "ongoing operational practice," but the answer only says the evidence "is mapped against the provider's control sets."
    - [us.anthropic.claude-sonnet-5-5] PASS: SOC 2 evidence mapped against the provider's control sets is in the answer. 'Actively maintained' and 'ongoing operational practice' are mild paraphrase of the BU's evidence mapping and the compliance evidence packages the answer says a second provider would need, but they add no invented names or figures.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'indicating an ongoing certification maintenance obligation' is inferred; the answer states only that SOC 2 evidence 'is mapped against the provider's control sets', never a maintenance obligation.
    - [us.openai.gpt-5.6-terra] FAIL: Although SOC 2 evidence is stated as mapped to provider controls, the rationale's claim of an "ongoing certification maintenance obligation" is not stated in the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says this indicates 'an ongoing certification maintenance obligation'. The answer only says evidence is mapped against the provider's control sets. It never says SOC 2 is held, maintained or ongoing, so this is an inference.

---

### DOSSIER — Difficulty (requirements) — Link valid — hybrid-on-prem-aws/REQ015<-DPQ_O002 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_O002:** {"provider_answers": [{"provider": "aws", "response": "$900K/year including Outposts subscription. The BU's operations team has built its platform capability entirely around this provider — dedicated platform engineers maintain Greengrass deployment runbooks, Outposts incident response procedures, and Direct Connect failover playbooks specific to its tooling. Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets. Introducing a second provider would require building parallel landing zones, IaC modules, and compliance evidence packages from scratch."}]}
**AI quote:** "Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets." — **condition met:** workload requiring comprehensive audit trails and compliance evidence tied to a specific audit or compliance obligation
**AI:** tier Large, score 4 — SOC 2 compliance evidence and industrial control system audit trails are actively maintained and mapped against the provider's control sets, tying audit trail requirements to a named compliance obligation.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes compliance evidence mapped to AWS for provider-gravity purposes, not a workload requiring comprehensive audit trails for all data access tied to a specific obligation; SOC 2/audit trails appear incidentally as lock-in evidence, matching topic not the activation condition.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2, industrial control system audit trails" are mapped to provider controls, but does not state comprehensive trails and compliance evidence for all data access or that the workload requires them.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'Security and compliance evidence (SOC 2, industrial control system audit trails)' ties audit trails and compliance evidence to a named obligation, SOC 2. It does not say 'all data access', so the match is on the loose side.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states compliance evidence is 'mapped against the provider's control sets' as provider lock-in, not a workload requiring comprehensive audit trails for all data access tied to an obligation; it is a topic match only.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "industrial control system audit trails" and "SOC 2" evidence are mapped to provider controls, but does not state comprehensive trails and compliance evidence for all data access or that they are required by a specific obligation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets' is about provider-anchored compliance posture. It does not say the workload requires comprehensive audit trails for all data access under a specific obligation. Naming SOC 2 on its own is not enough.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The quote describes compliance evidence 'mapped against the provider's control sets' as provider lock-in, not a workload requiring comprehensive audit trails for all data access tied to a specific audit/compliance obligation.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2, industrial control system audit trails" are mapped to provider controls, but does not state comprehensive trails and compliance evidence for all data access or that the workload requires them.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets' describes provider lock-in of the BU's compliance posture. It does not state a workload requirement for comprehensive audit trails covering all data access, so the criteria are not clearly met.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The quote describes compliance evidence 'mapped against the provider's control sets' (provider anchoring); it does not state a workload requiring comprehensive audit trails for all data access tied to a specific audit/compliance obligation — topic adjacency only.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2, industrial control system audit trails" are mapped to provider controls, but does not state comprehensive audit trails and compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'Security and compliance evidence (SOC 2, industrial control system audit trails) is mapped against the provider's control sets' ties audit-trail and compliance evidence to named obligations (SOC 2, ICS audit). It is not general logging, though it does not say 'all data access'. This is borderline.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: REQ015 requires a workload needing comprehensive audit trails for ALL data access tied to an audit/compliance obligation; the answer mentions 'SOC 2, industrial control system audit trails' only as provider-anchored compliance evidence (provider-coupling topic), not a requirement for comprehensive audit trails of all data access
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2, industrial control system audit trails" are mapped to provider controls, but does not state comprehensive trails and evidence for all data access or that the workload requires them.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote names "SOC 2, industrial control system audit trails" as compliance evidence, which ties audit trails to a named compliance obligation. "All data access" is not stated, so the match is borderline, but this is more than general logging.

---

### DOSSIER — Difficulty (requirements) — Link valid — mainframe-channels-lease-exit/REQ010<-DPQ_G004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 0):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G004:** {"provider_answers": [{"provider": "on-premises", "response": "The channel layer exchanges non-real-time work with the mainframe core (statement requests, standing-order updates, queued payment instructions) through an IBM MQ queue-manager tier and a CICS transaction gateway hosted on-premises next to the core. The business logic and message contracts are decoupled and owned by the application, but the routing and delivery layer (queue managers, channel and transmission queue definitions, mainframe-side adapters) is infrastructure that only exists on-premises. Moving the channels to a cloud would mean bridging and rebuilding this intermediary layer across the boundary, which is significant adaptation rather than a configuration change, but it does not require re-architecting the data layer or identity plane."}]}
**AI quote:** "Moving the channels to a cloud would mean bridging and rebuilding this intermediary layer across the boundary, which is significant adaptation rather than a configuration change" — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Medium, score 4 — The routing and delivery layer (IBM MQ queue managers, CICS transaction gateway, mainframe-side adapters) exists only on-premises; moving to cloud requires bridging and rebuilding this intermediary layer, described as significant adaptation rather than a configuration change.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'significant adaptation rather than a configuration change' to bridge on-prem intermediary blocks a planned migration; no DR/concentration exclusion
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes moving channels "to a cloud" and rebuilding the intermediary layer, but does not demonstrate a desire for the technology stack to run on two or more cloud providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is about coupling to the on-premises core and intermediary layer, and the quote speaks of cloud adaptation effort without stating a desire to run on 2+ providers or provider-specific dependencies blocking a planned multi-provider move; it is topic/background, not the activation condition.
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — migrate-to-azure-compliance/REQ010<-DPQ_O005 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 2):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O005:** {"provider_answers": [{"provider": "azure", "response": "We run a reference landing zone here: the standard management group and subscription structure, a handful of Azure Policy assignments for our compliance controls, a hub-spoke network with the provider's native transit routing, and Entra ID with federated access. It was set up to meet our regulatory obligations and follows the provider's reference architecture with only limited custom guardrails — no bespoke hybrid physical connectivity and no heavily customised hierarchy. No equivalent foundation exists on any other provider."}]}
**AI quote:** "No equivalent foundation exists on any other provider." — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Medium, score 4 — The answer describes a reference landing zone with Azure Policy, Entra ID, and hub-spoke networking with provider-native transit routing on Azure only, with no equivalent foundation on any other provider.

**Panel verdicts (per run, per judge):**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes a single Azure foundation and 'No equivalent foundation exists on any other provider' — it shows no desire/intent to run on 2+ providers or avoid lock-in, so it fails REQ010's activation condition
    - [us.openai.gpt-5.6-terra] FAIL: "No equivalent foundation exists on any other provider" does not state a desire or option to run the workload on two providers, nor that these components would block a planned migration; it only describes a single-provider foundation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'No equivalent foundation exists on any other provider.' only says the foundation exists on one provider. It does not state a desire to run on 2+ providers, a need for the option to move, or a dependency that would block a planned migration. Treating it as lock-in evidence is inference, and the answer is background about landing zone depth.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes a single-provider Azure foundation but states no desire for multi-provider portability or option to move; REQ010 requires a clear desire for 2+ providers, which the answer does not express
    - [us.openai.gpt-5.6-terra] FAIL: "No equivalent foundation exists on any other provider" shows a single-provider foundation, but does not state a desire or planned option to run the stack on two or more providers, nor that these components block a planned migration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'No equivalent foundation exists on any other provider.' only says the foundation is on one provider. It does not state a provider-specific dependency that would block a planned migration, or a desire or need to move, so it is background and a topic match only.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — payments-dora-exit-plan/REQ006<-DPQ_O004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 3):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "Here, governance for this path is just the account-level guardrails — Service Control Policies and a Config baseline. There is no custom compliance-rule library or auto-remediation sitting here, and the regulator-facing resilience evidence is not produced on this provider at all. It is standard, portable stuff, so there is not much provider-specific governance to carry over if the path moves."}, {"provider": "azure", "response": "The group Security Operations Centre and the compliance-as-code control library both run on this provider's security stack — Microsoft Sentinel, Defender for Cloud, and Azure Policy carrying a large set of custom definitions and automated remediation. The DORA operational-resilience evidence and the audit trails the regulator actually sees are generated in that stack and exported from it. Standing that governance and evidence chain back up on another provider would take months of build and re-validation."}]}
**AI quote:** "The DORA operational-resilience evidence and the audit trails the regulator actually sees are generated in that stack and exported from it" — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls
**AI:** tier Large, score 6 — DORA requires operational-resilience evidence and regulator-facing audit trails generated in the provider's security stack; the answer names the regulation and the specific controls it imposes on this workload.

**Panel verdicts (per run, per judge):**
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'DORA operational-resilience evidence' and regulator-facing audit trails are stated in the azure entry; rationale uses the answer's own words
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims "DORA requires" the evidence and audit trails and imposes controls, but the answer only says DORA evidence and regulator-facing audit trails are generated in the stack.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says DORA "requires" evidence "generated in the provider's security stack" and speaks of "the specific controls it imposes". The answer says only that DORA evidence is generated in and exported from the Azure stack. It never says what DORA requires, so this requirement is imported.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — post-merger-analytics-consolidation/REQ006<-DPQ_O004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 1):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "The group's mandatory security and governance baseline is built in code here: a Control Tower landing zone, a large library of in-house Config rules and CloudFormation Guard hooks, Security Hub FSBP conformance packs, and SSM runbooks that auto-remediate, with SOC 2 and PCI evidence collected through Audit Manager in this provider's formats. The CISO has given the acquired platform only a time-limited exception, and when it expires in six months the workload has to run inside this estate. Standing those custom rules, the remediation and the evidence chain back up on another cloud would take months."}]}
**AI quote:** "SOC 2 and PCI evidence collected through Audit Manager in this provider's formats" — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements
**AI:** tier Large, score 6 — PCI evidence is collected through Audit Manager in provider-native formats, and recreation on another provider would take months, indicating deep, mandatory compliance controls for this workload.

**Panel verdicts (per run, per judge):**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes governance tooling and evidence collection (SOC 2/PCI via Audit Manager), not a workload handling data subject to a named regulation requiring controls/certifications/processing agreements; this is the governance switching-cost topic, not regulated data handling.
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI evidence" but does not state that the workload handles data subject to PCI or another named regulation requiring controls, certification, or a processing agreement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'SOC 2 and PCI evidence collected through Audit Manager in this provider's formats' names SOC 2 and PCI, but only as evidence-collection tooling. It does not say the workload handles data subject to a regulation that requires specific controls, certifications or processing agreements. SOC 2 is an audit framework, not a data regulation, and the criteria's list is HIPAA/GDPR/NHS DSPT/PIPL/PDPA. The answer is about governance tooling lock-in.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — post-merger-analytics-consolidation/REQ006<-DPQ_O004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 1):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "The group's mandatory security and governance baseline is built in code here: a Control Tower landing zone, a large library of in-house Config rules and CloudFormation Guard hooks, Security Hub FSBP conformance packs, and SSM runbooks that auto-remediate, with SOC 2 and PCI evidence collected through Audit Manager in this provider's formats. The CISO has given the acquired platform only a time-limited exception, and when it expires in six months the workload has to run inside this estate. Standing those custom rules, the remediation and the evidence chain back up on another cloud would take months."}]}
**AI quote:** "SOC 2 and PCI evidence collected through Audit Manager in this provider's formats" — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements
**AI:** tier Large, score 6 — PCI evidence is collected through Audit Manager in provider-native formats, and recreation on another provider would take months, indicating deep, mandatory compliance controls for this workload.

**Panel verdicts (per run, per judge):**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI evidence collected through Audit Manager in this provider's formats' and 'would take months' are both stated in the aws answer.
    - [us.openai.gpt-5.6-terra] FAIL: The claimed condition says the workload is handling data subject to a named regulatory framework, but the answer states only that "SOC 2 and PCI evidence" is collected and does not state regulated-data handling or that PCI applies to this workload.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'indicating deep, mandatory compliance controls for this workload'. The answer says the baseline is the group's 'mandatory security and governance baseline', but it never says PCI controls are mandatory for this workload. The rationale also drops SOC 2 and treats PCI evidence as proof that the workload is regulated, which goes beyond the answer.

---

### DOSSIER — Difficulty (requirements) — Link valid — post-merger-analytics-consolidation/REQ007<-DPQ_O004 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "The group's mandatory security and governance baseline is built in code here: a Control Tower landing zone, a large library of in-house Config rules and CloudFormation Guard hooks, Security Hub FSBP conformance packs, and SSM runbooks that auto-remediate, with SOC 2 and PCI evidence collected through Audit Manager in this provider's formats. The CISO has given the acquired platform only a time-limited exception, and when it expires in six months the workload has to run inside this estate. Standing those custom rules, the remediation and the evidence chain back up on another cloud would take months."}]}
**AI quote:** "SOC 2 and PCI evidence collected through Audit Manager in this provider's formats" — **condition met:** workload or environment requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Large, score 7 — SOC 2 and PCI evidence is actively collected through Audit Manager; the CISO mandates the workload run inside this estate, and the answer states recreation would take months.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'SOC 2 and PCI evidence collected through Audit Manager' describes compliance-evidence tooling, not a workload requiring a named certification to be maintained/achieved; this is general compliance posture, which the exclusion bars
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2 and PCI evidence [is] collected," but does not state that a named industry certification must be maintained or achieved; evidence collection alone is not the required condition.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote "SOC 2 and PCI evidence collected through Audit Manager" names two certifications and says evidence is being collected for them, so they are maintained. It is not just a general compliance posture, though maintenance is implied rather than stated outright.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: the answer states SOC 2/PCI 'evidence collected through Audit Manager' — compliance posture/evidence governance, not a workload requiring a named certification to be maintained or achieved; matches the exclusion
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2 and PCI evidence [is] collected" but does not state that a named certification must be maintained or achieved; general evidence collection does not meet the activation criteria.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote names SOC 2 and PCI and says evidence is actively collected for them: 'SOC 2 and PCI evidence collected through Audit Manager'. That is a named certification being maintained, not general compliance posture.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes governance evidence collection ('SOC 2 and PCI evidence collected through Audit Manager'), not a workload requiring a named certification to be maintained or achieved; this is compliance posture, which the criteria exclude.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says “SOC 2 and PCI evidence [is] collected,” but does not state that a named certification must be maintained or achieved; evidence collection alone is not the activation condition.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'SOC 2 and PCI evidence collected through Audit Manager in this provider's formats' names SOC 2 and PCI as certifications whose evidence is actively collected, so a named certification is maintained. The exclusion for general compliance posture does not apply.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer names SOC 2 and PCI only as 'evidence collected through Audit Manager', i.e. general compliance posture; it never states the workload requires a named certification to be maintained or achieved, which the criteria exclude as not sufficient.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "SOC 2 and PCI evidence collected through Audit Manager," but does not state that a named certification must be maintained or achieved; evidence collection alone is not the activation condition.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote names "SOC 2 and PCI evidence collected through Audit Manager", so named certifications are being maintained with evidence. This is borderline because it implies maintenance rather than stating a requirement outright, but the criteria's named-certification condition is met and it is not mere general compliance posture.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes SOC 2/PCI 'evidence collected through Audit Manager' as governance tooling/posture, not a workload requiring a named certification to be maintained or achieved; this matches the excluded 'general compliance posture'.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says “SOC 2 and PCI evidence [is] collected through Audit Manager,” but does not state that a named certification must be maintained or achieved; evidence collection alone is not the required certification obligation.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'SOC 2 and PCI evidence collected through Audit Manager' names two certifications, and the evidence collection shows they are maintained under a baseline the workload 'has to run inside'. This is not just general compliance posture, though 'PCI' is not written as 'PCI-DSS'.

---

### DOSSIER — Difficulty (requirements) — Link valid — post-merger-aws-azure/REQ002<-DPQ_G005 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 0):**

**Requirement:** Latency sub-100ms at p99
**activationCriteria:** Answers that describe a workload with user-facing latency constraints below 100ms at the 99th percentile. The answer must describe a specific latency target or SLA for end-user interactions. Answers about general performance concerns or non-user-facing processing are NOT sufficient.
**tierBands:** `{"Large": {"min": 7, "max": 9}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_G005:** {"provider_answers": [{"provider": "aws", "response": "After the merger the order platform was wired into the acquirer's fulfilment and inventory services here over a synchronous API that's called on every order submission. It's latency-sensitive — the budget is sub-100ms, usually 50–80ms — and it sits in the critical path for order acceptance, so a cross-provider hop on that call would noticeably slow responses. Those fulfilment and inventory services only run here; there's no alternative."}]}
**AI quote:** "the budget is sub-100ms, usually 50–80ms — and it sits in the critical path for order acceptance, so a cross-provider hop on that call would noticeably slow responses" — **condition met:** a specific latency target for end-user interactions below 100ms at the 99th percentile
**AI:** tier Medium, score 5 — The answer states a sub-100ms budget (typically 50–80ms) for a synchronous API in the critical path for order acceptance; one integration pattern, no p99 SLA figure stated.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: the answer describes a non-user-facing synchronous API between fulfilment/inventory services, not user-facing end-user interactions, and states no 99th-percentile target, which REQ002 requires and whose exclusion bars non-user-facing processing
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a "sub-100ms" budget of "usually 50–80ms" for order acceptance, but does not state that this target applies at the 99th percentile (p99).
    - [us.anthropic.claude-sonnet-5-5] FAIL: The criteria require a user-facing latency target at the 99th percentile. The answer gives "the budget is sub-100ms, usually 50–80ms" for a service-to-service synchronous API with no p99 figure. It is an inter-service integration budget, not an end-user SLA, so it only matches the general-performance exclusion.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The quote describes a backend synchronous API for order acceptance, not a user-facing/end-user p99 latency SLA; it matches the non-user-facing processing exclusion and never states 99th percentile for end-user interactions
    - [us.openai.gpt-5.6-terra] FAIL: The answer states "the budget is sub-100ms, usually 50–80ms" for order acceptance, but it never states that this target is at the 99th percentile, which REQ002 requires.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives a sub-100ms budget ("usually 50–80ms") for a service-to-service call (order platform to fulfilment/inventory APIs), not a user-facing end-user latency target at p99. The criteria require a specific end-user latency target or SLA at p99, and the answer states no percentile. The claimed condition (end-user interactions at p99) is not stated.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The quote describes a backend synchronous API for order acceptance, not a user-facing end-user interaction with a p99 target; REQ002 excludes non-user-facing processing and requires a p99 SLA, which is absent.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states "the budget is sub-100ms, usually 50–80ms" for order acceptance, but never states that this is a p99 target, which REQ002 requires.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives a sub-100ms budget on an internal service-to-service API ('synchronous API that's called on every order submission'). It states no p99 target and no end-user latency SLA. The criteria require a specific latency target or SLA for end-user interactions, and general or non-user-facing concerns are excluded.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ004<-DPQ_O001 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Requirement:** Availability 99.999% with active-active cross-provider failover
**activationCriteria:** Answers that describe a workload operating in an active-active fashion across multiple providers to meet a very high SLA such as 99.999% or higher availability, where the workload serves live traffic from multiple providers simultaneously. Answers about active-passive failover, single-provider high availability, or general resilience are NOT sufficient.
**tierBands:** `{"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_O001:** {"provider_answers": [{"provider": "aws", "response": "Six engineers have run the production estate here for over three years and hold professional-level certifications on this provider; they handle incident response, performance tuning and the on-call rota using its native monitoring and deployment tooling. Two of them hold most of the knowledge of the networking and failover set-up."}, {"provider": "azure", "response": "Four engineers have been cross-trained on this provider and hold associate-level certifications. They run this half of the active-active deployment but have limited production troubleshooting experience here, so complex incidents are still escalated to the team on the other provider."}]}
**AI quote:** "They run this half of the active-active deployment" — **condition met:** workload operating in an active-active fashion across multiple providers, serving live traffic from multiple providers simultaneously
**AI:** tier Large, score 10 — The answer states six engineers on AWS have run the production estate for over three years with deep incident response skills, and two hold most networking/failover knowledge, indicating a large operational investment in the active-active setup.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'They run this half of the active-active deployment' confirms active-active serving across providers
    - [us.openai.gpt-5.6-terra] FAIL: "They run this half of the active-active deployment" establishes active-active deployment, but the answer does not state a 99.999% or higher availability SLA.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "They run this half of the active-active deployment" is background on team skills. It does not describe live traffic served from multiple providers or a very high SLA.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'run this half of the active-active deployment' confirms active-active across providers serving traffic
    - [us.openai.gpt-5.6-terra] FAIL: The answer says Azure runs "this half of the active-active deployment," but it does not state a 99.999% or higher SLA or that live traffic is served simultaneously from both providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'run this half of the active-active deployment but have limited production troubleshooting experience here' is about team skills. It states no 99.999% availability target and no live traffic served from both providers.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'They run this half of the active-active deployment' confirms active-active operation across providers
    - [us.openai.gpt-5.6-terra] FAIL: "They run this half of the active-active deployment" does not state simultaneous live traffic from both providers or a 99.999% or higher availability SLA.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "They run this half of the active-active deployment" is a passing mention in a team-skills answer. It does not state live traffic from multiple providers or a very high SLA, so it only matches the topic.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'They run this half of the active-active deployment' confirms active-active across providers
    - [us.openai.gpt-5.6-terra] FAIL: "They run this half of the active-active deployment" establishes an active-active deployment, but the answer states neither a 99.999% availability target nor live traffic being served simultaneously from both providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The Azure quote says 'run this half of the active-active deployment but have limited production troubleshooting experience'. That describes team skills, not an active-active workload meeting a 99.999% SLA while serving live traffic from both providers.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ004<-DPQ_O002 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Requirement:** Availability 99.999% with active-active cross-provider failover
**activationCriteria:** Answers that describe a workload operating in an active-active fashion across multiple providers to meet a very high SLA such as 99.999% or higher availability, where the workload serves live traffic from multiple providers simultaneously. Answers about active-passive failover, single-provider high availability, or general resilience are NOT sufficient.
**tierBands:** `{"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_O002:** {"provider_answers": [{"provider": "aws", "response": "$1.5M/year commitment here (one of the BU's dual commitments). The 6 engineers of the BU's cross-trained platform team who work on this provider run this side of the active-active platform with provider-specific runbooks and incident response procedures for the Aurora, Direct Connect and landing-zone estate. The PCI-DSS and SOX compliance posture for this side is evidenced against this provider's controls, using provider-specific landing zones, IaC modules and compliance evidence that the BU built here as a regulatory requirement and that would not carry over to any other provider."}, {"provider": "azure", "response": "$1.2M/year commitment here (one of the BU's dual commitments). The 4 engineers of the BU's cross-trained platform team who work on this provider run this side of the active-active platform with provider-specific runbooks and incident response procedures for the Cosmos DB, ExpressRoute and landing-zone estate. The PCI-DSS and SOX compliance posture for this side is evidenced against this provider's controls, using provider-specific landing zones, IaC modules and compliance evidence that the BU built here as a regulatory requirement and that would not carry over to any other provider."}]}
**AI quote:** "run this side of the active-active platform with provider-specific runbooks and incident response procedures" — **condition met:** workload operating in an active-active fashion across multiple providers, serving live traffic from multiple providers simultaneously
**AI:** tier Large, score 10 — Both providers have provider-specific runbooks, incident response procedures, and PCI-DSS/SOX compliance posture evidenced against each provider's controls, indicating a deeply embedded active-active operational model.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'run this side of the active-active platform' confirms live active-active across providers
    - [us.openai.gpt-5.6-terra] FAIL: The answer states each team runs "this side of the active-active platform," but it provides no statement of 99.999% or higher availability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote is about provider-specific runbooks and incident response procedures. It mentions 'active-active platform' only in passing and does not state simultaneous live traffic or an SLA.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'run this side of the active-active platform' states active-active operation across the two providers
    - [us.openai.gpt-5.6-terra] FAIL: It states teams "run this side of the active-active platform," but provides neither a 99.999% or higher availability target nor a statement that live traffic is served simultaneously from both providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote mentions 'this side of the active-active platform' only in passing. It is about runbooks and compliance, with no SLA or live-traffic statement, so it does not meet the criteria.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'run this side of the active-active platform' confirms active-active across both providers serving live
    - [us.openai.gpt-5.6-terra] FAIL: "run this side of the active-active platform" does not establish that live traffic is served simultaneously from both providers, and no 99.999% availability SLA is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "run this side of the active-active platform" only labels the platform in an answer about BU operating model and compliance. It states no live traffic from multiple providers and no SLA.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'run this side of the active-active platform' confirms active-active across both providers
    - [us.openai.gpt-5.6-terra] FAIL: The answer states each provider runs a side of an "active-active platform," but it does not state a 99.999% or higher SLA or that the workload serves live traffic simultaneously from both providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'run this side of the active-active platform with provider-specific runbooks' is about BU operational anchoring. It does not describe serving live traffic from multiple providers to meet a very high SLA; the answer mentions no availability target.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ004<-DPQ_O005 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Requirement:** Availability 99.999% with active-active cross-provider failover
**activationCriteria:** Answers that describe a workload operating in an active-active fashion across multiple providers to meet a very high SLA such as 99.999% or higher availability, where the workload serves live traffic from multiple providers simultaneously. Answers about active-passive failover, single-provider high availability, or general resilience are NOT sufficient.
**tierBands:** `{"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_O005:** {"provider_answers": [{"provider": "aws", "response": "This provider hosts a fully operational landing zone with a multi-account structure, hub-spoke networking over Direct Connect, centralised logging, federated IAM, and PCI-DSS/SOX governance controls. It is no more mature than our other provider's foundation; both were built in parallel to satisfy the regulatory active-active mandate, and the DR runbooks mirror the two symmetric foundations."}, {"provider": "azure", "response": "This provider hosts a fully operational landing zone with a multi-subscription structure, hub-spoke networking over ExpressRoute, centralised logging, federated IAM, and PCI-DSS/SOX governance controls. It is no more mature than our other provider's foundation; both were built in parallel to satisfy the regulatory active-active mandate, and the DR runbooks mirror the two symmetric foundations."}]}
**AI quote:** "both were built in parallel to satisfy the regulatory active-active mandate" — **condition met:** workload operating in an active-active fashion across multiple providers, serving live traffic from multiple providers simultaneously
**AI:** tier Small, score 2 — The answer states both foundations were built in parallel with comparable maturity and symmetric DR runbooks, indicating the active-active mandate is met with equivalent foundations on both sides.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'built in parallel to satisfy the regulatory active-active mandate' confirms active-active across providers
    - [us.openai.gpt-5.6-terra] FAIL: "Both were built in parallel to satisfy the regulatory active-active mandate" states multi-provider active-active foundations, but not a 99.999% or higher SLA or simultaneous live-traffic serving.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "both were built in parallel to satisfy the regulatory active-active mandate" describes landing-zone foundations built for a mandate. It does not describe live traffic served from multiple providers or a 99.999% SLA.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'built in parallel to satisfy the regulatory active-active mandate' confirms active-active across two providers
    - [us.openai.gpt-5.6-terra] FAIL: The phrase "regulatory active-active mandate" does not state a 99.999% or higher SLA or that the workload serves live traffic from multiple providers simultaneously.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'both were built in parallel to satisfy the regulatory active-active mandate' describes a landing-zone build driven by a mandate. It states no 99.999% SLA and no live traffic served from both providers.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'built in parallel to satisfy the regulatory active-active mandate' describes the active-active cross-provider workload
    - [us.openai.gpt-5.6-terra] FAIL: "both were built in parallel to satisfy the regulatory active-active mandate" describes a mandate and symmetric foundations, not simultaneous live traffic or a 99.999% or higher SLA.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "both were built in parallel to satisfy the regulatory active-active mandate" concerns landing-zone foundations. It does not state serving live traffic from both providers or a 99.999% SLA, so it only matches the topic.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'built in parallel to satisfy the regulatory active-active mandate' with symmetric foundations supports active-active across providers
    - [us.openai.gpt-5.6-terra] FAIL: "Built in parallel to satisfy the regulatory active-active mandate" describes foundations and a mandate, not a 99.999% availability SLA or simultaneous live-traffic serving from multiple providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote says both foundations were built in parallel for the 'regulatory active-active mandate' with symmetric DR runbooks. That only mentions an active-active mandate and implies DR; it does not state live traffic served from both providers or a 99.999% SLA.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ007<-DPQ_O005 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O005:** {"provider_answers": [{"provider": "aws", "response": "This provider hosts a fully operational landing zone with a multi-account structure, hub-spoke networking over Direct Connect, centralised logging, federated IAM, and PCI-DSS/SOX governance controls. It is no more mature than our other provider's foundation; both were built in parallel to satisfy the regulatory active-active mandate, and the DR runbooks mirror the two symmetric foundations."}, {"provider": "azure", "response": "This provider hosts a fully operational landing zone with a multi-subscription structure, hub-spoke networking over ExpressRoute, centralised logging, federated IAM, and PCI-DSS/SOX governance controls. It is no more mature than our other provider's foundation; both were built in parallel to satisfy the regulatory active-active mandate, and the DR runbooks mirror the two symmetric foundations."}]}
**AI quote:** "PCI-DSS/SOX governance controls" — **condition met:** workload requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Small, score 2 — PCI-DSS/SOX governance controls are named as part of both landing zones built in parallel with comparable maturity.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS/SOX governance controls' names PCI-DSS as controls within the landing zones, meeting the named-certification criterion
    - [us.openai.gpt-5.6-terra] FAIL: “PCI-DSS/SOX governance controls” merely names governance controls and does not state that PCI-DSS certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'PCI-DSS/SOX governance controls' is a bare mention in a list of landing-zone features. It does not state that a certification must be maintained or achieved, only a general 'regulatory active-active mandate'.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS/SOX governance controls' names PCI-DSS as part of the regulatory active-active mandate
    - [us.openai.gpt-5.6-terra] FAIL: “PCI-DSS/SOX governance controls” names governance controls only; it does not say that a named industry certification is required to be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "PCI-DSS/SOX governance controls" is only a listed component of the landing zone. The answer does not say a named certification must be maintained or achieved, so this is closer to general compliance posture.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'PCI-DSS/SOX governance controls' names the cert but describes general governance/compliance posture, matching the exclusion; no stated need to maintain/achieve it
    - [us.openai.gpt-5.6-terra] FAIL: "PCI-DSS/SOX governance controls" identifies governance controls only; it does not state a requirement to maintain or achieve a specific named industry certification.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS/SOX governance controls' are stated as part of a fully operational landing zone on each provider, built to satisfy a regulatory mandate. The requirement to maintain is only weakly stated, but PCI-DSS is named.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS/SOX governance controls' names the specific certification required by the regulatory active-active mandate
    - [us.openai.gpt-5.6-terra] FAIL: "PCI-DSS/SOX governance controls" identifies governance controls only; it does not say a specific named industry certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS/SOX governance controls' names PCI-DSS as a governance control set maintained in the landing zone. The evidence is thin but sufficient.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'PCI-DSS/SOX governance controls' in a landing zone is general compliance posture, not a workload requiring a named certification to be maintained/achieved; excluded
    - [us.openai.gpt-5.6-terra] FAIL: 'PCI-DSS/SOX governance controls' names governance controls but does not say that PCI-DSS certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS/SOX governance controls' in the landing zone, built 'to satisfy the regulatory active-active mandate', names PCI-DSS as a framework the environment must meet. This is the weakest of the four links.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ015<-DPQ_O002 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 1):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_O002:** {"provider_answers": [{"provider": "aws", "response": "$1.5M/year commitment here (one of the BU's dual commitments). The 6 engineers of the BU's cross-trained platform team who work on this provider run this side of the active-active platform with provider-specific runbooks and incident response procedures for the Aurora, Direct Connect and landing-zone estate. The PCI-DSS and SOX compliance posture for this side is evidenced against this provider's controls, using provider-specific landing zones, IaC modules and compliance evidence that the BU built here as a regulatory requirement and that would not carry over to any other provider."}, {"provider": "azure", "response": "$1.2M/year commitment here (one of the BU's dual commitments). The 4 engineers of the BU's cross-trained platform team who work on this provider run this side of the active-active platform with provider-specific runbooks and incident response procedures for the Cosmos DB, ExpressRoute and landing-zone estate. The PCI-DSS and SOX compliance posture for this side is evidenced against this provider's controls, using provider-specific landing zones, IaC modules and compliance evidence that the BU built here as a regulatory requirement and that would not carry over to any other provider."}]}
**AI quote:** "The PCI-DSS and SOX compliance posture for this side is evidenced against this provider's controls, using provider-specific landing zones, IaC modules and compliance evidence that the BU built here as a regulatory requirement" — **condition met:** comprehensive audit trails and compliance evidence for all data access tied to a specific audit or compliance obligation
**AI:** tier Large, score 5 — PCI-DSS and SOX compliance evidence built as a regulatory requirement against each provider's controls via provider-specific landing zones and IaC modules; the answer states this would not carry over to any other provider.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states a compliance posture 'evidenced against this provider's controls' — organisational/governance coupling, not comprehensive audit trails and compliance evidence for all data access as REQ015 requires
    - [us.openai.gpt-5.6-terra] FAIL: The answer states PCI-DSS and SOX evidence is a "regulatory requirement," but does not describe comprehensive audit trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote ties PCI-DSS/SOX compliance evidence to a regulatory requirement. But it speaks of a compliance posture and evidence against provider controls, not comprehensive audit trails for all data access. No audit trail or data-access logging is mentioned, so only the topic matches.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: the answer describes a per-provider compliance posture built 'as a regulatory requirement' but never describes comprehensive audit trails for all data access; it matches the compliance topic, not the criteria
    - [us.openai.gpt-5.6-terra] FAIL: The answer states PCI-DSS and SOX compliance evidence is a "regulatory requirement," but does not state comprehensive audit trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS and SOX compliance posture ... evidenced against this provider's controls ... compliance evidence that the BU built here as a regulatory requirement' ties compliance evidence to a named obligation. 'All data access' and audit trails are not stated, so the match is borderline.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states PCI-DSS/SOX compliance evidence against provider controls as a regulatory requirement but does not describe comprehensive audit trails or compliance evidence for ALL data access; topic match only
    - [us.openai.gpt-5.6-terra] FAIL: The answer states PCI-DSS and SOX compliance evidence is a "regulatory requirement," but does not state comprehensive audit trails or evidence covering all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS and SOX compliance posture ... evidenced against this provider's controls ... compliance evidence that the BU built here as a regulatory requirement' ties compliance evidence to named obligations. It does not mention data-access audit trails, so the match is borderline.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ015<-WCQ006 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 0):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer WCQ006:** {"workload_answer": "Security is built on open standards on both providers. Identity federation is OIDC and SAML, with the trust set up on each side in AWS IAM Identity Center and Azure Entra ID. Encryption is AES-256 with customer-managed keys kept in a Thales HSM rather than either provider's KMS, so the ciphertext isn't tied to a provider. TLS certificates come from ACME-compatible CAs and can be re-issued on either side. Audit logs from AWS CloudTrail and Azure Monitor are normalised into Splunk in OCSF, so nothing downstream depends on a provider's native log format. PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments. The only provider-specific pieces are the federation trust setup and certificate management on each side."}
**AI quote:** "Audit logs from AWS CloudTrail and Azure Monitor are normalised into Splunk in OCSF ... PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments." — **condition met:** comprehensive audit trails and compliance evidence tied to a specific audit or compliance obligation
**AI:** tier Small, score 1 — Audit logs from AWS CloudTrail and Azure Monitor are normalised into Splunk in OCSF; PCI-DSS and SOX controls are mapped onto both environments as provider-agnostic policy definitions.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes audit-log normalisation for portability (OCSF) and PCI-DSS/SOX controls as provider-agnostic policy definitions; it never states the workload requires comprehensive audit trails/compliance evidence for all data access — a topic match on logging, not REQ015's condition.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that audit logs are normalised and that "PCI-DSS and SOX controls" are mapped onto both environments, but does not state comprehensive trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote says audit logs are normalised into Splunk in OCSF and that PCI-DSS and SOX controls are provider-agnostic policy definitions. It does not say the workload needs comprehensive audit trails or compliance evidence for all data access; it describes log normalisation and portability, which is general logging background.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes audit-log normalisation (OCSF/Splunk) for portability and PCI/SOX policy definitions — general observability/log-format handling, not comprehensive audit trails for all data access tied to an obligation
    - [us.openai.gpt-5.6-terra] FAIL: The answer states "Audit logs" are normalised and names "PCI-DSS and SOX controls," but does not state comprehensive trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote says audit logs are normalised into Splunk in OCSF and PCI-DSS/SOX controls are provider-agnostic policy definitions. It does not state a requirement for comprehensive audit trails of all data access; this is a portability description and closer to general logging.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: the answer states 'Audit logs from AWS CloudTrail and Azure Monitor are normalised into Splunk in OCSF' tied to 'PCI-DSS and SOX controls', meeting audit trail + specific compliance obligation
    - [us.openai.gpt-5.6-terra] FAIL: The answer states audit logs are "normalised into Splunk in OCSF" and names "PCI-DSS and SOX controls," but does not state comprehensive trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: Audit logs from 'AWS CloudTrail and Azure Monitor' go into Splunk, and 'PCI-DSS and SOX controls' are named as obligations. This is more than general logging, though 'all data access' is not stated, so the match is borderline.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes OCSF log normalisation for portability and PCI-DSS/SOX as provider-agnostic policy, not a workload requirement for comprehensive audit trails of all data access; closer to the excluded logging/monitoring topic
    - [us.openai.gpt-5.6-terra] FAIL: The answer states "Audit logs" are normalised and names "PCI-DSS and SOX controls," but does not state comprehensive trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote says logs are 'normalised into Splunk in OCSF' and PCI-DSS/SOX controls are 'provider-agnostic policy definitions'. That is log portability and policy abstraction, not comprehensive audit trails of all data access tied to an obligation, so it is closer to the excluded general logging.

---

### DOSSIER — Difficulty (requirements) — Link valid — vendor-lockin-escape/REQ007<-DPQ_D009 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_D009:** {"provider_answers": [{"provider": "aws", "response": "Compliance here is SOC 2 and PCI-DSS — standard frameworks that all the major providers are certified against. The services in use (MediaConvert, Step Functions, Rekognition) sit within this provider's certification scope, and the equivalent services on other providers carry the same frameworks. There's nothing provider-exclusive about it, so on migration the work is operational: re-executing BAAs, reconfiguring the compliance-monitoring dashboards, and re-checking which specific services fall in scope for the new provider's attestations."}]}
**AI quote:** "Compliance here is SOC 2 and PCI-DSS — standard frameworks that all the major providers are certified against. The services in use (MediaConvert, Step Functions, Rekognition) sit within this provider's certification scope" — **condition met:** a specific named industry certification that must be maintained or achieved
**AI:** tier Small, score 2 — SOC 2 and PCI-DSS are named and services are in scope, but the answer states these are standard frameworks all major providers hold and migration work is operational (re-scoping, reconfiguring dashboards).

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes general compliance posture ('standard frameworks all major providers hold', 'nothing provider-exclusive'), not a workload requiring a named certification to be maintained or achieved — matches the 'general compliance posture NOT sufficient' exclusion
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI-DSS" but never states that either certification "must be maintained or achieved" for the workload; that requirement is only implied.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names SOC 2 and PCI-DSS as the workload's compliance frameworks: 'Compliance here is SOC 2 and PCI-DSS'. That meets the 'must name the certification' criterion, and the answer is not just general compliance posture.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer names SOC 2 and PCI-DSS only as general compliance posture ('standard frameworks that all the major providers are certified against'), which the criteria exclude as NOT sufficient; it does not describe a certification that must be maintained or achieved for this workload
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI-DSS" and says they are broadly held, but never states that either certification "must be maintained or achieved" for the workload.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names SOC 2 and PCI-DSS as the workload's compliance ('Compliance here is SOC 2 and PCI-DSS'), which meets the named-certification requirement. It is not just general posture.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes SOC 2/PCI-DSS as portable 'standard frameworks' with 'nothing provider-exclusive' — general compliance posture, not a certification the workload must maintain/achieve; matches REQ007's NOT-sufficient exclusion
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI-DSS" but does not state that either certification "must be maintained or achieved" for the workload; it describes broadly held frameworks and operational migration work.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names the certifications: "Compliance here is SOC 2 and PCI-DSS". These are the workload's compliance frameworks, so it is not just general posture, and the activation quote states the named-certification condition.

---

### DOSSIER — Difficulty (requirements) — Link valid — vendor-lockin-escape/REQ015<-DPQ_O004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 1):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "Compliance runs on AWS Security Hub with the managed compliance packs turned on (CIS AWS Foundations, NIST 800-53) plus AWS Config managed rules checking the media pipeline. These are the built-in baselines, not anything custom-written and not a governance-as-code landing zone. Other providers have their own equivalents, but we'd have to re-implement them, run a gap analysis and re-validate to get the same coverage — and there are regulatory and audit obligations around media content handling driving it."}]}
**AI quote:** "there are regulatory and audit obligations around media content handling driving it" — **condition met:** a stated audit or compliance obligation requiring comprehensive audit trails and compliance evidence for data access
**AI:** tier Medium, score 3 — Regulatory and audit obligations around media content handling drive AWS Security Hub managed compliance packs (CIS AWS Foundations, NIST 800-53) and AWS Config managed rules; the answer states these are built-in baselines, not custom-written.

**Panel verdicts (per run, per judge):**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes compliance baselines (Security Hub/Config); it never describes comprehensive audit trails or compliance evidence for ALL data access — the 'regulatory and audit obligations' phrase is generic and does not meet REQ015's activation condition.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states "regulatory and audit obligations around media content handling," but does not state comprehensive audit trails or compliance evidence for all data access; managed compliance packs and Config rules are not sufficient.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'regulatory and audit obligations around media content handling driving it' names an obligation but says nothing about comprehensive audit trails or compliance evidence for all data access. The answer covers Security Hub compliance packs and Config rules, which are baseline compliance tooling, so the AI's claimed condition ('requiring comprehensive audit trails and compliance evidence for data access') is not stated.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — vendor-lockin-escape/REQ015<-DPQ_O004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 1):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "Compliance runs on AWS Security Hub with the managed compliance packs turned on (CIS AWS Foundations, NIST 800-53) plus AWS Config managed rules checking the media pipeline. These are the built-in baselines, not anything custom-written and not a governance-as-code landing zone. Other providers have their own equivalents, but we'd have to re-implement them, run a gap analysis and re-validate to get the same coverage — and there are regulatory and audit obligations around media content handling driving it."}]}
**AI quote:** "there are regulatory and audit obligations around media content handling driving it" — **condition met:** a stated audit or compliance obligation requiring comprehensive audit trails and compliance evidence for data access
**AI:** tier Medium, score 3 — Regulatory and audit obligations around media content handling drive AWS Security Hub managed compliance packs (CIS AWS Foundations, NIST 800-53) and AWS Config managed rules; the answer states these are built-in baselines, not custom-written.

**Panel verdicts (per run, per judge):**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All facts (Security Hub, CIS AWS Foundations, NIST 800-53, Config rules, built-in baselines not custom, regulatory/audit obligations) appear in the aws answer.
    - [us.openai.gpt-5.6-terra] FAIL: The claimed condition adds a requirement for "comprehensive audit trails and compliance evidence for data access," which is not stated in the answer; it states only regulatory and audit obligations around media content handling.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The condition claims 'comprehensive audit trails and compliance evidence for data access', which the answer never states. The rationale facts (Security Hub, CIS AWS Foundations, NIST 800-53, Config managed rules, built-in baselines, not custom-written) are present in the answer.

---

### DOSSIER — Difficulty (requirements) — Link valid — aws-gcp-azure-concentration-risk/REQ010<-DPQ_O003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O003:** {"provider_answers": [{"provider": "aws", "response": "Our existing infrastructure code is written for this provider, but it is based on Terraform."}]}
**AI quote:** "Our existing infrastructure code is written for this provider, but it is based on Terraform." — **condition met:** infrastructure code tied to one provider
**AI:** tier Small, score 2 — Infrastructure code targets one provider (AWS) but uses Terraform; only resource-level definitions would need rewriting for another provider.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer only describes IaC being provider-specific but based on Terraform; it states no desire or option to run on 2+ providers or avoid lock-in — it is background about tooling, not meeting REQ010's activation condition about architectural freedom/portability intent.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says infrastructure code is "written for this provider" and "based on Terraform," but does not state a clear desire or option to run the stack on two or more providers through a planned migration.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'Our existing infrastructure code is written for this provider' is infrastructure code tied to one provider, which the criteria list as a thing to look for. The Terraform base makes it a weak, mitigated dependency, but it still counts. No failover or concentration-risk exclusion applies.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'infrastructure code is written for this provider' is infra code tied to one provider, an activation signal; no exclusion applies
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "Our existing infrastructure code is written for this provider" and "it is based on Terraform," but does not state a desire or option to run the stack on two or more providers through a planned migration.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'Our existing infrastructure code is written for this provider' is infrastructure code tied to one provider, which the criteria list as a signal for planned-migration lock-in; no exclusion (failover, concentration risk) applies.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'infrastructure code is written for this provider' is infrastructure code tied to one provider, a listed REQ010 activation signal
    - [us.openai.gpt-5.6-terra] FAIL: The answer says infrastructure code is "written for this provider" and "based on Terraform," but does not state a desire or requirement to move the stack through a planned migration to two or more providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'Our existing infrastructure code is written for this provider, but it is based on Terraform' matches the look-for item 'infrastructure code tied to one provider'. It is a planned-migration lock-in concern, not a failover or concentration-risk one.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'infrastructure code is written for this provider' matches the 'infrastructure code tied to one provider' activation signal listed in the criteria
    - [us.openai.gpt-5.6-terra] FAIL: The answer says only "Our existing infrastructure code is written for this provider, but it is based on Terraform"; it does not state a desire or option for the stack to run on two or more providers through a planned migration.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'Our existing infrastructure code is written for this provider, but it is based on Terraform' matches the criteria's 'infrastructure code tied to one provider' signal, and the Terraform mention fits a planned-migration portability concern, not failover or concentration risk.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'infrastructure code is written for this provider' is infrastructure code tied to one provider, a REQ010 'look for' item
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "Our existing infrastructure code is written for this provider, but it is based on Terraform," but does not state a clear desire or option to move this workload to two or more providers through a planned migration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says "Our existing infrastructure code is written for this provider, but it is based on Terraform." That shows infrastructure code tied to AWS, but it does not show a desire or need to run on two or more providers, or any option to move. The criteria require a clear desire for portability or a blocking provider-specific dependency, and Terraform use makes the code more portable, not less.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — aws-locked-legacy-migration/REQ006<-DPQ_O004 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "We have got AWS Partner Network integrations with 5 ISVs, custom AWS Config rules written in Lambda and JSON, auto-remediation through Systems Manager Automation runbooks, and a governance-as-code landing zone on Control Tower with SCPs enforcing guardrails across every account. The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports. On another provider the rules, runbooks, SCPs and that evidence would all have to be rebuilt and re-audited."}]}
**AI quote:** "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports." — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements
**AI:** tier Large, score 6 — The answer names PCI-DSS and SOC 2 as active compliance frameworks with evidence archived in AWS Audit Manager, indicating multiple named frameworks with ongoing certification obligations.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS', 'SOC 2' and 'AWS Audit Manager' all appear verbatim in the aws response
    - [us.openai.gpt-5.6-terra] FAIL: Although the archive of "SOC 2 and PCI-DSS evidence" is stated, the rationale's claim of "active maintenance" of "named regulatory compliance obligations" is not expressly stated in the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's facts (PCI-DSS and SOC 2 named, evidence archived in AWS Audit Manager) are all in the answer; nothing is invented. 'Active maintenance' is a mild paraphrase but not a false fact.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' appears verbatim in the aws entry
    - [us.openai.gpt-5.6-terra] FAIL: The answer states SOC 2 and PCI-DSS evidence is archived, but does not state these are "active compliance frameworks" or that they create "ongoing certification obligations."
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'ongoing certification obligations', which the answer never states. It only says evidence is archived in AWS Audit Manager reports. The claim that these are 'active compliance frameworks' is also inferred.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS', 'SOC 2' and 'archived in AWS Audit Manager' all appear verbatim in the AWS answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although the answer states that evidence is archived, it does not state that PCI-DSS or SOC 2 creates "specific controls and evidence obligations" for this workload.
    - [us.anthropic.claude-sonnet-5-5] PASS: PCI-DSS, SOC 2 and AWS Audit Manager all appear in the answer. The claim of 'specific controls and evidence obligations' is a mild inference but stays close to the text.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: PCI-DSS, SOC 2 and AWS Audit Manager all appear verbatim in the aws entry; no invented or misattributed fact.
    - [us.openai.gpt-5.6-terra] FAIL: Although "SOC 2 and PCI-DSS evidence" and AWS Audit Manager are stated, the rationale's claim of "ongoing compliance obligations" is not stated in the answer; it only says the evidence is archived.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts in the rationale (PCI-DSS, SOC 2, AWS Audit Manager archive, no scope or control detail) are in the answer. 'Indicating ongoing compliance obligations' is a mild inference but does not invent a fact.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'indicating active compliance obligations requiring specific controls for this workload' goes beyond the answer, which only states evidence 'is archived in AWS Audit Manager reports'.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that SOC 2 and PCI-DSS evidence is archived, but it does not state "active compliance obligations" or that the frameworks require specific controls for this workload.
    - [us.anthropic.claude-sonnet-5-5] PASS: PCI-DSS, SOC 2 and AWS Audit Manager all appear in the answer. 'Active compliance obligations' is a mild inference from the audit language but adds no invented facts or figures.

---

### DOSSIER — Difficulty (requirements) — Link valid — aws-locked-legacy-migration/REQ007<-DPQ_O004 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "We have got AWS Partner Network integrations with 5 ISVs, custom AWS Config rules written in Lambda and JSON, auto-remediation through Systems Manager Automation runbooks, and a governance-as-code landing zone on Control Tower with SCPs enforcing guardrails across every account. The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports. On another provider the rules, runbooks, SCPs and that evidence would all have to be rebuilt and re-audited."}]}
**AI quote:** "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports." — **condition met:** workload or environment requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Large, score 8 — The answer names SOC 2 and PCI-DSS as certifications whose evidence is archived in AWS Audit Manager, with the answer stating all evidence would have to be rebuilt and re-audited on another provider.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: the answer names SOC 2/PCI-DSS only as evidence archived in governance tooling, not as a certification the workload requires to be maintained or achieved — general compliance posture, not the activation condition
    - [us.openai.gpt-5.6-terra] FAIL: “The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports” names certification-related evidence, but does not state that either certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' names specific certifications that the environment maintains evidence for, which meets the criteria.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2 and PCI-DSS evidence ... re-audited' names specific certifications with an ongoing maintenance/re-audit obligation, meeting the named-certification criterion
    - [us.openai.gpt-5.6-terra] FAIL: “The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports” names certifications but does not state that the workload requires either certification to be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote names two certifications: 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports', with 'would all have to be rebuilt and re-audited'. That shows named certifications being maintained, not just general compliance posture. It is borderline because the answer never says the certifications are required.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer names 'SOC 2 and PCI-DSS', specific industry certifications whose evidence is archived and that must be 're-audited' — a maintained named certification, not generic compliance
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI-DSS evidence" but does not state that either certification must be maintained or achieved; archived evidence and future re-auditing do not expressly meet the activation condition.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names certifications: 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' and says it 'would all have to be rebuilt and re-audited'. This shows named certifications that are maintained, not just general compliance posture.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer names SOC 2/PCI-DSS as archived evidence in a lock-in/governance context, not as a certification the workload requires to be maintained or achieved; it reads as compliance posture, which the criteria exclude.
    - [us.openai.gpt-5.6-terra] FAIL: "SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports" names certifications and evidence, but does not state that the workload requires them to be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names two certifications: 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports', and adds that on another provider the evidence would have to be 'rebuilt and re-audited'. That points to certifications being maintained. It is a named-certification requirement, not general compliance posture.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: answer names SOC 2 and PCI-DSS certifications and 're-audited' implies maintenance, satisfying the named-certification criterion
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI-DSS evidence" but does not state that either certification is required to be maintained or achieved; archived evidence alone is insufficient.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports" names two specific certifications and shows evidence being kept for them. "re-audited" supports that they are maintained. It is not just general compliance posture.

---

### DOSSIER — Difficulty (requirements) — Link valid — aws-locked-legacy-migration/REQ015<-DPQ_D009 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 0):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_D009:** {"provider_answers": [{"provider": "aws", "response": "The workload runs on ECS Fargate. After 8+ years the whole compliance posture sits on this provider's native tooling — Config conformance packs of hundreds of custom rules written against the provider's resource types and ARN-based policy logic, Security Hub controls, CloudTrail trails and AWS Artifact attestations — and the accredited evidence chain our auditors signed off is native to this provider. Moving would mean standing that evidence chain up again on different tooling and going through a fresh certification round across all our frameworks, effectively from scratch."}]}
**AI quote:** "the whole compliance posture sits on this provider's native tooling — Config conformance packs of hundreds of custom rules written against the provider's resource types and ARN-based policy logic, Security Hub controls, CloudTrail trails and AWS Artifact attestations — and the accredited evidence chain our auditors signed off is native to this provider" — **condition met:** workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation
**AI:** tier Large, score 5 — The answer states CloudTrail trails and an accredited evidence chain signed off by auditors, with hundreds of custom Config rules and AWS Artifact attestations, all native to this provider and requiring full re-certification to move.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'accredited evidence chain our auditors signed off' plus CloudTrail trails and frameworks describes comprehensive compliance evidence tied to a certification obligation, beyond operational logging
    - [us.openai.gpt-5.6-terra] FAIL: The answer states "CloudTrail trails" and an "accredited evidence chain our auditors signed off," but does not state comprehensive audit trails and compliance evidence for all data access tied to a specific obligation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes compliance tooling lock-in (Config packs, Security Hub, CloudTrail trails, Artifact attestations, an accredited evidence chain). It never states a requirement for comprehensive audit trails of all data access tied to a specific audit obligation, so it only matches the topic.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'CloudTrail trails' and 'accredited evidence chain our auditors signed off' tie comprehensive audit trails/evidence to a compliance certification obligation across frameworks
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "CloudTrail trails" and an "accredited evidence chain," but does not state comprehensive trails and compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote 'CloudTrail trails and AWS Artifact attestations — and the accredited evidence chain our auditors signed off is native to this provider' describes audit trails and compliance evidence tied to auditor sign-off and certification across 'all our frameworks'.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'CloudTrail trails ... accredited evidence chain our auditors signed off' is comprehensive audit evidence tied to a specific audit obligation, beyond operational logging
    - [us.openai.gpt-5.6-terra] FAIL: "CloudTrail trails" and an "accredited evidence chain" do not state comprehensive audit trails and compliance evidence for all data access; no specific audit or compliance obligation is named.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'CloudTrail trails and AWS Artifact attestations — and the accredited evidence chain our auditors signed off is native to this provider' describes audit trail and compliance evidence tied to an auditor-signed-off obligation, beyond general logging.

---

### DOSSIER — Difficulty (requirements) — Link valid — aws-locked-legacy-migration/REQ015<-DPQ_O004 — **CHECK (33% pass, 1/3 runs)**

**What was judged (run 0):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "We have got AWS Partner Network integrations with 5 ISVs, custom AWS Config rules written in Lambda and JSON, auto-remediation through Systems Manager Automation runbooks, and a governance-as-code landing zone on Control Tower with SCPs enforcing guardrails across every account. The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports. On another provider the rules, runbooks, SCPs and that evidence would all have to be rebuilt and re-audited."}]}
**AI quote:** "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports." — **condition met:** workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation
**AI:** tier Large, score 4 — The answer names SOC 2 and PCI-DSS as specific compliance obligations and states their evidence is archived in AWS Audit Manager reports, with all evidence requiring rebuilding and re-auditing on another provider.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' names specific compliance obligations and a compliance evidence archive, meeting the criteria
    - [us.openai.gpt-5.6-terra] FAIL: "The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports" identifies obligations and evidence, but does not state comprehensive audit trails or evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote says SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports. That names compliance evidence storage, but not comprehensive audit trails of all data access, so it fits a governance lock-in topic rather than this criteria.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: answer describes governance rules/runbooks/SCPs and archived SOC2/PCI-DSS evidence, but states no comprehensive audit trail for all data access as REQ015 requires
    - [us.openai.gpt-5.6-terra] FAIL: "SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports" states archived compliance evidence, not comprehensive audit trails and evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' ties compliance evidence to named audit obligations. It is not general logging, though it does not say the trail covers all data access.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' ties compliance evidence to specific obligations, not mere operational logging
    - [us.openai.gpt-5.6-terra] FAIL: "SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports" identifies compliance evidence, but does not state comprehensive audit trails and evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'The SOC 2 and PCI-DSS evidence is archived in AWS Audit Manager reports' ties compliance evidence to named audit obligations, and the answer adds 're-audited'. This is borderline, since the focus is governance rather than all-data-access trails, but it is acceptable.

---

### DOSSIER — Difficulty (requirements) — Score justified — azure-regulatory-mandate/REQ007<-DPQ_C006 — **CHECK (50% pass, 1/2 runs)**

**What was judged (run 0):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_C006:** {"provider_answers": [{"provider": "azure", "response": "We keep audit logs 7 years for HIPAA. On the services this depends on — Healthcare APIs, Blob Storage and ExpressRoute — this provider's SLA is 99.9-99.95% and pays back up to 100% of the monthly fee if it's breached, where other providers typically cap that credit around 25-30%. We've set our risk exposure and the SLAs we've given the hospital network partners around that 100% credit, so moving would mean reworking those numbers and probably renegotiating the partner SLAs."}]}
**AI quote:** "We keep audit logs 7 years for HIPAA." — **condition met:** workload requires a specific named industry certification/regulation (HIPAA) that must be maintained
**AI:** tier Medium, score 3 — The answer names HIPAA as requiring 7-year audit log retention for this workload.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 3 is within REQ007 Medium band 3-5; a retention requirement supports lower-mid
    - [us.openai.gpt-5.6-terra] FAIL: The Medium row has both a concrete 100% versus 25–30% credit-cap difference and partner SLAs tied to that credit across Healthcare APIs, Blob Storage, and ExpressRoute; 3 is at least two points below a high-Medium placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium row: 100% vs 25-30% credit cap, several services, and partner SLAs written against the credit are all Stronger facts, placing this high (about 5); score 3 is 2 away and its rationale gives no SLA facts.
- run 1 → **disputed / no verdict**
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: score 3 at low edge of Medium band; SLA credit-cap difference sits in lower-Medium
    - [us.openai.gpt-5.6-terra] FAIL: The Medium row is fully supported by the 100% versus "25-30%" credit difference and partner SLAs built around that credit; score 3 is too low.
    - [us.anthropic.claude-sonnet-5-5] PASS: Medium tier from the SLA credit cap difference; 3 is within the band and within 1 of the weak facts here.
- run 3 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ015<-DPQ_C006 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_C006:** {"provider_answers": [{"provider": "azure", "response": "We keep audit logs 7 years for HIPAA. On the services this depends on — Healthcare APIs, Blob Storage and ExpressRoute — this provider's SLA is 99.9-99.95% and pays back up to 100% of the monthly fee if it's breached, where other providers typically cap that credit around 25-30%. We've set our risk exposure and the SLAs we've given the hospital network partners around that 100% credit, so moving would mean reworking those numbers and probably renegotiating the partner SLAs."}]}
**AI quote:** "We keep audit logs 7 years for HIPAA." — **condition met:** workload requiring comprehensive audit trails and compliance evidence tied to a specific audit or compliance obligation
**AI:** tier Medium, score 3 — The answer states a 7-year audit log retention requirement tied to HIPAA for this workload.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'We keep audit logs 7 years for HIPAA' states an audit-retention obligation tied to the specific HIPAA compliance obligation
    - [us.openai.gpt-5.6-terra] FAIL: "We keep audit logs 7 years for HIPAA" gives a HIPAA-linked retention period, but does not state comprehensive audit trails and compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'We keep audit logs 7 years for HIPAA' does state a retention obligation, but it is a passing remark. It does not describe comprehensive audit trails or compliance evidence for all data access, so the criteria are only partly met.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'We keep audit logs 7 years for HIPAA' ties audit log retention to the HIPAA compliance obligation
    - [us.openai.gpt-5.6-terra] FAIL: "We keep audit logs 7 years for HIPAA" identifies a HIPAA retention obligation, but does not state that the logs are comprehensive trails and evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'We keep audit logs 7 years for HIPAA.' names an audit log retention obligation tied to HIPAA, which is a specific compliance obligation. It is thin on comprehensive coverage of all data access but is more than general logging.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'We keep audit logs 7 years for HIPAA' states a comprehensive audit-trail retention requirement tied to a specific compliance obligation (HIPAA)
    - [us.openai.gpt-5.6-terra] FAIL: 'We keep audit logs 7 years for HIPAA' states retention associated with HIPAA, but does not state a comprehensive audit trail or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: "We keep audit logs 7 years for HIPAA" states an audit-log retention practice tied to a named compliance obligation.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'We keep audit logs 7 years for HIPAA' states audit-log retention tied to the specific HIPAA obligation
    - [us.openai.gpt-5.6-terra] FAIL: "We keep audit logs 7 years for HIPAA" names a retention obligation but does not say the logs provide comprehensive audit trails and evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'We keep audit logs 7 years for HIPAA' is only a retention statement. It does not describe comprehensive audit trails for all data access, and the rest of the answer is about SLA credits.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — azure-regulatory-mandate/REQ015<-DPQ_C006 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 3):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer DPQ_C006:** {"provider_answers": [{"provider": "azure", "response": "We keep audit logs 7 years for HIPAA. On the services this depends on — Healthcare APIs, Blob Storage and ExpressRoute — this provider's SLA is 99.9-99.95% and pays back up to 100% of the monthly fee if it's breached, where other providers typically cap that credit around 25-30%. We've set our risk exposure and the SLAs we've given the hospital network partners around that 100% credit, so moving would mean reworking those numbers and probably renegotiating the partner SLAs."}]}
**AI quote:** "We keep audit logs 7 years for HIPAA." — **condition met:** workload requiring comprehensive audit trails and compliance evidence tied to a specific audit or compliance obligation
**AI:** tier Medium, score 3 — HIPAA is named as the compliance obligation requiring 7-year audit log retention; the answer states this drives SLA and partner commitments.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 7-year audit log retention for HIPAA is stated verbatim in the azure entry
    - [us.openai.gpt-5.6-terra] FAIL: The 7-year HIPAA retention statement is faithful, but the claimed condition adds a comprehensive all-data-access audit-trail requirement not present in the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's '7-year audit log retention requirement tied to HIPAA' matches the answer's words, 'We keep audit logs 7 years for HIPAA'.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: HIPAA and 7-year audit log retention are both stated in the azure answer
    - [us.openai.gpt-5.6-terra] FAIL: Although the rationale faithfully states HIPAA and seven-year retention, the claimed condition adds comprehensive audit trails and compliance evidence for all data access, which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: HIPAA and 7-year audit log retention are stated in the answer. 'For this workload's services' is a minor stretch, since the answer ties the retention to the workload generally.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'audit logs 7 years for HIPAA' is verbatim in the answer
    - [us.openai.gpt-5.6-terra] FAIL: The response says logs are kept '7 years for HIPAA,' but does not state that HIPAA requires that retention period as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale says HIPAA "requires" 7-year retention, a slight stretch of the answer's "for HIPAA", but the 7-year audit log fact is stated.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: HIPAA, 7-year retention and partner SLA commitments are all stated in the azure answer
    - [us.openai.gpt-5.6-terra] FAIL: The answer says risk exposure and hospital-partner SLAs are set around the "100% credit," not that HIPAA's 7-year audit-log retention drives those SLA and partner commitments.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'the answer states this drives SLA and partner commitments'. The answer does not link audit-log retention to the SLA; it ties the SLAs to the 100% credit.

---

### DOSSIER — Difficulty (requirements) — Link valid — azure-regulatory-mandate/REQ015<-WCQ002 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Requirement:** Audit and compliance reporting (full trail)
**activationCriteria:** Answers that describe a workload requiring comprehensive audit trails and compliance evidence for all data access, tied to a specific audit or compliance obligation. Answers about general application logging, monitoring, or operational observability are NOT sufficient.
**tierBands:** `{"Large": {"min": 4, "max": 5}, "Medium": {"min": 2, "max": 3}, "Small": {"min": 1, "max": 1}}`
**Answer WCQ002:** {"workload_answer": "We use Azure SQL Database with the business logic in the app through Entity Framework Core, not in the database — the logic isn't held in stored procedures or triggers. What we do lean on is several Azure SQL features: Transparent Data Encryption with customer-managed keys in Key Vault for PHI, Azure SQL Auditing set up for our HITRUST log-retention policy, and row-level security policies written in engine-specific DDL to control which staff see which patient records. The FHIR data goes through Azure API for FHIR, which runs on Cosmos DB underneath, and our code relies on its consistency and partitioning behaviour via that service. Moving would mean re-doing those features and the RLS policies."}
**AI quote:** "Azure SQL Auditing set up for our HITRUST log-retention policy" — **condition met:** workload requiring comprehensive audit trails and compliance evidence tied to a specific compliance obligation
**AI:** tier Medium, score 2 — The answer states Azure SQL Auditing is configured for the HITRUST log-retention policy, a named compliance obligation, with engine-specific dependencies requiring rework to migrate.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure SQL Auditing set up for our HITRUST log-retention policy' ties audit logging to a specific HITRUST compliance obligation
    - [us.openai.gpt-5.6-terra] FAIL: "Azure SQL Auditing set up for our HITRUST log-retention policy" ties auditing to HITRUST, but it does not state comprehensive audit trails and compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'Azure SQL Auditing set up for our HITRUST log-retention policy' ties auditing to a named compliance obligation (HITRUST), not general logging.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure SQL Auditing set up for our HITRUST log-retention policy' ties audit trails to the HITRUST compliance obligation, not general logging
    - [us.openai.gpt-5.6-terra] FAIL: "Azure SQL Auditing set up for our HITRUST log-retention policy" ties auditing to HITRUST, but does not state comprehensive trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'Azure SQL Auditing set up for our HITRUST log-retention policy' states an audit capability tied to a named compliance obligation (HITRUST), not general logging.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'Azure SQL Auditing set up for our HITRUST log-retention policy' is audit logging/retention configuration, matching the 'general application logging' exclusion rather than a workload requiring comprehensive audit trails for all data access
    - [us.openai.gpt-5.6-terra] FAIL: 'Azure SQL Auditing set up for our HITRUST log-retention policy' ties auditing to HITRUST, but does not state comprehensive audit trails and compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: "Azure SQL Auditing set up for our HITRUST log-retention policy" is an audit trail tied to a named compliance obligation, not general logging.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'Azure SQL Auditing set up for our HITRUST log-retention policy' ties a compliance audit control to the specific HITRUST obligation, beyond general logging
    - [us.openai.gpt-5.6-terra] FAIL: "Azure SQL Auditing set up for our HITRUST log-retention policy" names an audit-retention policy but does not state comprehensive trails or compliance evidence for all data access.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'Azure SQL Auditing set up for our HITRUST log-retention policy' ties database auditing to a named compliance obligation, which goes beyond general logging.

---

### DOSSIER — Difficulty (requirements) — Link valid — gcp-ml-data-gravity/REQ009<-DPQ_O003 — **CHECK (33% pass, 1/3 runs)**

**What was judged (run 0):**

**Requirement:** Specialised compute (GPU, TPU, FPGA, custom silicon)
**activationCriteria:** Answers that describe a workload dependent on specialised compute hardware for its core function. The answer must describe a hardware dependency beyond standard CPUs. Answers about standard CPU workloads on commodity instances are NOT sufficient even if they name a specific CPU vendor or instance type.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O003:** {"provider_answers": [{"provider": "gcp", "response": "The team has built a lot of native tooling for this provider: a big library of Terraform modules for its resources (Vertex AI pipelines, BigQuery datasets, Cloud Spanner instances, Dataflow jobs, TPU node pools), internal Python wrapper libraries around the AI Platform and Vertex AI SDKs, and custom Cloud Build pipeline templates for ML training and deployment. All of it bakes in how the team does things — feature engineering patterns, TPU training job configs, BigQuery ML integration — and it's written straight against the provider's resource schemas and APIs. Standing up the equivalent on another provider would mean rebuilding both the IaC module library and the SDK wrappers more or less from scratch, since the Vertex AI abstractions and TPU-specific configs have no direct analogue elsewhere. The team also has Premium Support with a dedicated ML specialist team."}]}
**AI quote:** "TPU training job configs ... TPU-specific configs have no direct analogue elsewhere" — **condition met:** workload dependent on specialised compute hardware for its core function, describing a hardware dependency beyond standard CPUs
**AI:** tier Large, score 7 — The answer states the team's tooling encodes TPU training job configs and TPU-specific configs with no direct analogue elsewhere, confirming a core TPU hardware dependency.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'TPU training job configs ... TPU-specific configs have no direct analogue elsewhere' references a TPU hardware dependency beyond CPUs
    - [us.openai.gpt-5.6-terra] FAIL: The quoted "TPU training job configs" and "TPU-specific configs" concern provider-specific tooling, but the answer does not state that specialised compute hardware is depended on for the workload's core function.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is about IaC and SDK-wrapper tooling; 'TPU training job configs' are mentioned only as encoded in that tooling, so this is a tooling-lock-in answer, not a statement of specialised compute dependency as a core function.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'TPU training job configs ... TPU-specific configs have no direct analogue elsewhere' names a beyond-CPU hardware dependency the workload uses
    - [us.openai.gpt-5.6-terra] PASS: The answer describes "TPU training job configs" and says "TPU-specific configs have no direct analogue elsewhere," which identifies a specialised-compute dependency rather than a standard CPU workload.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'TPU training job configs ... TPU-specific configs have no direct analogue elsewhere' states a TPU-specific dependency, though the answer's focus is tooling; this is borderline.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'TPU training job configs ... TPU-specific configs have no direct analogue elsewhere' establishes TPU hardware dependency beyond CPUs
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes reusable tooling and "TPU training job configs," but does not expressly state that the workload's core function depends on specialised TPU hardware; configuration tooling alone is not the required hardware dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote is about tooling and configs: 'TPU training job configs ... TPU-specific configs have no direct analogue elsewhere'. That is IaC/config lock-in, not a description of core-function dependence on specialised hardware, and it matches the tooling requirement instead.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — gcp-ml-data-gravity/REQ009<-DPQ_O003 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 0):**

**Requirement:** Specialised compute (GPU, TPU, FPGA, custom silicon)
**activationCriteria:** Answers that describe a workload dependent on specialised compute hardware for its core function. The answer must describe a hardware dependency beyond standard CPUs. Answers about standard CPU workloads on commodity instances are NOT sufficient even if they name a specific CPU vendor or instance type.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O003:** {"provider_answers": [{"provider": "gcp", "response": "The team has built a lot of native tooling for this provider: a big library of Terraform modules for its resources (Vertex AI pipelines, BigQuery datasets, Cloud Spanner instances, Dataflow jobs, TPU node pools), internal Python wrapper libraries around the AI Platform and Vertex AI SDKs, and custom Cloud Build pipeline templates for ML training and deployment. All of it bakes in how the team does things — feature engineering patterns, TPU training job configs, BigQuery ML integration — and it's written straight against the provider's resource schemas and APIs. Standing up the equivalent on another provider would mean rebuilding both the IaC module library and the SDK wrappers more or less from scratch, since the Vertex AI abstractions and TPU-specific configs have no direct analogue elsewhere. The team also has Premium Support with a dedicated ML specialist team."}]}
**AI quote:** "TPU training job configs ... TPU-specific configs have no direct analogue elsewhere" — **condition met:** workload dependent on specialised compute hardware for its core function, describing a hardware dependency beyond standard CPUs
**AI:** tier Large, score 7 — The answer states the team's tooling encodes TPU training job configs and TPU-specific configs with no direct analogue elsewhere, confirming a core TPU hardware dependency.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'TPU training job configs' and 'TPU-specific configs ... no direct analogue elsewhere' are both in the gcp entry
    - [us.openai.gpt-5.6-terra] FAIL: The rationale concludes that the configs confirm a "core TPU hardware dependency," but the answer describes reusable tooling and configurations rather than stating that TPU hardware is core to the workload.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims 'confirming a core TPU hardware dependency', but the answer never says that; it only mentions TPU configs as part of the tooling.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'TPU training job configs' and 'no direct analogue elsewhere' both appear in the gcp entry
    - [us.openai.gpt-5.6-terra] PASS: The response states that the tooling includes TPU training job configurations and that TPU-specific configurations have no direct analogue elsewhere.
    - [us.anthropic.claude-sonnet-5-5] PASS: TPU training job configs and 'no direct analogue elsewhere' are both quoted from the answer.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: TPU training job configs and 'no direct analogue elsewhere' are stated in the gcp entry
    - [us.openai.gpt-5.6-terra] FAIL: Although the answer states TPU-specific configs have no direct analogue, it does not state that this confirms the workload itself is dependent on specialised TPU compute; that conclusion goes beyond the response.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'TPU training job configs' and 'no direct analogue elsewhere' are in the answer; the rationale adds nothing invented.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — gcp-ml-data-gravity/REQ009<-WCQ010 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Requirement:** Specialised compute (GPU, TPU, FPGA, custom silicon)
**activationCriteria:** Answers that describe a workload dependent on specialised compute hardware for its core function. The answer must describe a hardware dependency beyond standard CPUs. Answers about standard CPU workloads on commodity instances are NOT sufficient even if they name a specific CPU vendor or instance type.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer WCQ010:** {"workload_answer": "There's no legal or licensing barrier that blocks changing the workload, but there is real overhead. The 10 ML engineers are certified on GCP and have no hands-on experience on another platform, so any re-platforming would need a structured retraining programme first. The $3.5M/year committed use discount on TPU and compute keeps billing whatever we do, so moving compute off-platform during the term means paying on both sides. And the TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere. None of it stops a change outright; it adds months of training and remediation and a period of double spend."}
**AI quote:** "the TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere" — **condition met:** workload dependent on specialised compute hardware for its core function, describing a hardware dependency beyond standard CPUs
**AI:** tier Medium, score 4 — The answer states TPU v4 training jobs are core to the workload and would need reworking to run elsewhere; the answer states no legal barrier blocks change, placing this in the middle of the Medium band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'no legal or licensing barrier that blocks changing' and TPU v4 reworking are both stated in this answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says TPU v4 training jobs "are core to the workload," but the answer only says those jobs and configurations would need reworking; it never calls them core.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'TPU v4 training jobs are core to the workload', but the answer never says they are core; it only says they would need reworking.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: TPU v4 jobs in Vertex AI pipelines and 'no legal or licensing barrier' both stated in the answer
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately states that TPU v4 jobs and pod configurations in Vertex AI need reworking and that "no legal or licensing barrier" blocks change.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's TPU v4 jobs, Vertex AI pipelines, reworking and absence of a legal barrier ('no legal or licensing barrier') are all in the answer.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: TPU v4 training jobs/pod configs in Vertex AI and 'no legal barrier' both stated in the answer
    - [us.openai.gpt-5.6-terra] PASS: The answer states that TPU v4 jobs and pod configurations inside Vertex AI pipelines need reworking, and explicitly states "There's no legal or licensing barrier" blocking change.
    - [us.anthropic.claude-sonnet-5-5] PASS: TPU v4 jobs, Vertex AI pipelines and 'no legal or licensing barrier' all appear in the answer.
- run 3 → **disputed / no verdict**
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'no legal barrier' and TPU/Vertex rework are stated in WCQ010's answer
    - [us.openai.gpt-5.6-terra] PASS: The answer states both that there is "no legal or licensing barrier" and that TPU training jobs and Vertex AI pod configurations need reworking.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale (TPU v4 jobs and pod configs in Vertex AI pipelines, no legal barrier, material rework) is in the answer; the quote and 'no legal or licensing barrier' are both stated.

---

### DOSSIER — Difficulty (requirements) — Link valid — hybrid-on-prem-aws/REQ010<-DPQ_G002 — **CHECK (50% pass, 1/2 runs)**

**What was judged (run 4):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G002:** {"provider_answers": [{"provider": "aws", "response": "We ingest about 2TB/month of IoT telemetry across the four factories. There's no data-residency rule or jurisdiction we have to meet — we just run in this provider's standard regions, scoped for SOC 2 and ISO 27001, which the other majors cover equally. What keeps it here is the operational tie to IoT Core and Outposts, not any residency or sovereignty requirement."}]}
**AI quote:** "What keeps it here is the operational tie to IoT Core and Outposts, not any residency or sovereignty requirement" — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Small, score 2 — The answer states the workload is kept on this provider by operational ties to IoT Core and Outposts, naming provider-specific dependencies as the retention reason rather than any regulatory obligation.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'operational tie to IoT Core and Outposts' is a provider-specific dependency keeping the workload on the provider
    - [us.openai.gpt-5.6-terra] PASS: The answer says the workload is kept on the provider by an "operational tie to IoT Core and Outposts," identifying provider-specific operational dependencies rather than residency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says 'no data-residency rule' and that the 'other majors cover equally'; 'operational tie to IoT Core and Outposts' is a passing remark, not a stated dependency blocking a planned migration.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: answer states 'no data-residency rule or jurisdiction we have to meet' and only a loose operational preference — this is data-residency context, not a stated desire for multi-provider portability or a migration-blocking dependency
    - [us.openai.gpt-5.6-terra] PASS: The answer says, "What keeps it here is the operational tie to IoT Core and Outposts," identifying provider-specific dependencies retaining the workload.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says 'no data-residency rule' and gives only 'operational tie to IoT Core and Outposts', with no migration blocker described; this is background rather than the activation condition.

---

### DOSSIER — Difficulty (requirements) — Link valid — hybrid-on-prem-aws/REQ010<-DPQ_G005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G005:** {"provider_answers": [{"provider": "aws", "response": "The Outposts racks in two factories give local compute with a sub-10ms latency requirement to the factory-floor SCADA and OT systems, which run on-premises in each factory and cannot move to a cloud region. It's synchronous and on the critical path: edge devices running IoT Greengrass stream real-time telemetry to Outposts for local processing before forwarding to IoT Core, and placing any of it on a different provider would blow the hard sub-10ms SLA the industrial control loop needs."}]}
**AI quote:** "placing any of it on a different provider would blow the hard sub-10ms SLA the industrial control loop needs" — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Large, score 8 — The hard sub-10ms SLA for the industrial control loop is met by Outposts local compute; placing any component on a different provider would violate this SLA, blocking a planned migration.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'placing any of it on a different provider would blow the hard sub-10ms SLA' — a provider-specific latency dependency blocking planned migration, not resilience/failover
    - [us.openai.gpt-5.6-terra] PASS: The answer states placing the synchronous critical-path integration on another provider would violate the hard sub-10ms SLA, demonstrating a dependency obstructing provider movement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote says placing the Outposts-based compute on another provider would blow the hard sub-10ms SLA, a (borderline) statement that migration is blocked.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: answer describes a hard sub-10ms SLA and functional failure ('blow the hard sub-10ms SLA the industrial control loop needs') — a resilience/latency constraint, not an architectural portability dependency; closer to the excluded framing than architectural freedom
    - [us.openai.gpt-5.6-terra] PASS: The answer explicitly states that placing components on another provider would violate the hard sub-10ms SLA, demonstrating a dependency that blocks a planned move.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote is a sub-10ms latency/placement constraint to on-prem SCADA, which is co-location pull rather than provider-specific lock-in or a desire for portability.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'placing any of it on a different provider would blow the hard sub-10ms SLA' blocks a planned migration
    - [us.openai.gpt-5.6-terra] PASS: The answer states that placing the workload on another provider would violate the hard sub-10ms SLA, demonstrating a dependency that prevents a planned move.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'placing any of it on a different provider would blow the hard sub-10ms SLA' ties the workload to the Outposts hardware on AWS, a dependency blocking relocation.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: sub-10ms synchronous critical-path latency SLA describes a co-location/resilience constraint, not a desire for planned portability; closer to failover/active-active exclusion than architectural freedom
    - [us.openai.gpt-5.6-terra] PASS: The answer says placing the synchronous critical-path integration on another provider would violate the hard sub-10ms SLA, directly blocking a planned provider move.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote is a sub-10ms latency and co-location constraint tied to on-premises SCADA; it states no provider-specific technology dependency or desire to move, so it is a different gravity concern.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: 'blow the hard sub-10ms SLA the industrial control loop needs' describes a latency SLA/resilience constraint; this is about functional failure on move, closer to stressed-exit framing, not architectural freedom to migrate
    - [us.openai.gpt-5.6-terra] PASS: The answer states that placing the workload on a different provider would violate the hard sub-10ms SLA required by the industrial control loop.
    - [us.anthropic.claude-sonnet-5-5] PASS: A hard sub-10ms SLA tied to Outposts and on-premises SCADA, which 'a different provider would blow', is a constraint on migration; borderline but accepted.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — hybrid-on-prem-aws/REQ010<-DPQ_G005 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G005:** {"provider_answers": [{"provider": "aws", "response": "The Outposts racks in two factories give local compute with a sub-10ms latency requirement to the factory-floor SCADA and OT systems, which run on-premises in each factory and cannot move to a cloud region. It's synchronous and on the critical path: edge devices running IoT Greengrass stream real-time telemetry to Outposts for local processing before forwarding to IoT Core, and placing any of it on a different provider would blow the hard sub-10ms SLA the industrial control loop needs."}]}
**AI quote:** "placing any of it on a different provider would blow the hard sub-10ms SLA the industrial control loop needs" — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Large, score 7 — The sub-10ms SLA for the industrial control loop is tied to Outposts local compute and Direct Connect; the answer states placing any of it on a different provider would violate this hard SLA.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: sub-10ms SLA, industrial control loop, Outposts local compute all in the answer; Direct Connect appears in related context, mentioned in answer elsewhere though not this entry — but Outposts/latency is the core and stated
    - [us.openai.gpt-5.6-terra] FAIL: The rationale adds "Direct Connect," but this answer mentions Outposts, IoT Greengrass, and IoT Core only; it does not mention Direct Connect.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale cites 'Direct Connect', which this answer never mentions; it mentions only Outposts, IoT Greengrass, IoT Core and the SCADA/OT systems.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: sub-10ms SLA, Outposts local compute, industrial control loop all stated in the aws entry
    - [us.openai.gpt-5.6-terra] PASS: Outposts local compute, the hard sub-10ms industrial-control SLA, and the stated cross-provider SLA violation are all in the AWS response.
    - [us.anthropic.claude-sonnet-5-5] PASS: The hard sub-10ms SLA, the industrial control loop and Outposts local compute are all stated in the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'Direct Connect circuits' appears nowhere in this answer, which names only Outposts and sub-10ms
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces "Direct Connect circuits," but this answer mentions Outposts, IoT Greengrass, IoT Core, and the SLA without mentioning Direct Connect.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale cites 'Direct Connect circuits', which this answer never mentions; only Outposts, Greengrass, IoT Core and SCADA appear.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: sub-10ms SLA, Outposts local compute, SCADA/OT, synchronous critical path all stated in the aws entry
    - [us.openai.gpt-5.6-terra] PASS: Outposts local compute, the sub-10ms SLA, SCADA/OT systems, synchronous critical-path operation, and cross-provider SLA failure are all stated.
    - [us.anthropic.claude-sonnet-5-5] PASS: Outposts, sub-10ms SLA, SCADA/OT, synchronous and critical path are all stated in the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: sub-10ms SLA, industrial control loop, Outposts racks and Direct Connect all stated in the answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale attributes the constraint to "Outposts racks and Direct Connect circuits," but this answer mentions Outposts only and does not mention Direct Connect.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale cites 'Direct Connect circuits', but this answer mentions only Outposts, Greengrass and IoT Core; Direct Connect comes from other answers.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — mainframe-channels-lease-exit/REQ006<-DPQ_D001 — **CHECK (33% pass, 1/3 runs)**

**What was judged (run 1):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_D001:** {"provider_answers": [{"provider": "aws", "response": "The digital channels must meet the financial regulator's outsourcing and operational-resilience requirements under the EBA Guidelines on Outsourcing Arrangements (EBA/GL/2019/02) and PRA SS2/21. Those requirements are provider-neutral and do not name any provider, but today the channel services are certified within this provider's financial-services compliance scope — specifically the SOC 2 Type II and ISO 27001 certification frameworks, where the in-scope services, the provider's Artifact attestations, and the control mappings and outsourcing register entries the bank has filed with the supervisor are all built on this provider's specific services and their certified scope. Moving to another cloud would require re-verifying that the equivalent services fall within the target provider's SOC 2 and ISO 27001 scope and rebuilding the control mappings and filed evidence chain on the new provider. The requirement is met on the current certified implementation here; no law forces this provider."}]}
**AI quote:** "The digital channels must meet the financial regulator's outsourcing and operational-resilience requirements under the EBA Guidelines on Outsourcing Arrangements (EBA/GL/2019/02) and PRA SS2/21" — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements
**AI:** tier Medium, score 4 — Two named regulatory frameworks (EBA/GL/2019/02 and PRA SS2/21) require specific certifications (SOC 2 Type II, ISO 27001) and control mappings filed with the supervisor, with re-verification needed on migration.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: EBA/GL/2019/02, PRA SS2/21, SOC 2 Type II, ISO 27001 and the re-verify/rebuild facts all appear in the aws response
    - [us.openai.gpt-5.6-terra] FAIL: The claimed condition says the workload is "handling data subject to" a regulatory framework, but the answer never states that it handles data; the rationale's named frameworks and migration evidence are otherwise stated.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale appears in the answer: EBA/GL/2019/02, PRA SS2/21, SOC 2 Type II, ISO 27001, 'built on this provider's specific services', and 're-verifying' plus 'rebuilding the control mappings and filed evidence chain'.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: all named frameworks, certifications, control mappings and re-verification facts appear verbatim in the aws response
    - [us.openai.gpt-5.6-terra] FAIL: The answer says the channels must meet EBA/PRA requirements and separately identifies SOC 2 Type II and ISO 27001 scope, but it does not state that EBA/GL/2019/02 and PRA SS2/21 themselves "require specific certifications".
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the two frameworks 'require specific certifications (SOC 2 Type II, ISO 27001)'. The answer says the requirements are 'provider-neutral' and that SOC 2 and ISO 27001 are the current certified implementation, not what EBA or PRA require. This misattributes the source of those certifications.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'EBA/GL/2019/02', 'PRA SS2/21', 'SOC 2 Type II', 'ISO 27001' and 'no external law forces this provider' all appear in the answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's assertion that EBA/GL/2019/02 and PRA SS2/21 "require SOC 2 Type II and ISO 27001 certifications" is not stated in the answer; it says only that the services are certified within the provider's compliance scope.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says EBA/GL/2019/02 and PRA SS2/21 'require SOC 2 Type II and ISO 27001 certifications'. The answer never says the regulations require those certifications. It says the services are currently certified within that scope, so the rationale misattributes the link between them.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — media-analytics-colo-exit/REQ010<-DPQ_G003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G003:** {"provider_answers": [{"provider": "gcp", "response": "About 3 TB a day of advertising-platform event and revenue data, the basis of all audience and ad-sales reporting, arrives through the ad platform's first-party data transfer, which delivers hourly and unsampled only into BigQuery. The only route to any other cloud is a third-party connector that delivers sampled data with a 24 to 48 hour delay, which breaks the daily ad-sales pacing reports. Audience segmentation and propensity models are trained and served in BigQuery ML next to that data, so leaving would mean losing the native feed and rebuilding ingestion and models."}]}
**AI quote:** "The only route to any other cloud is a third-party connector that delivers sampled data with a 24 to 48 hour delay ... leaving would mean losing the native feed and rebuilding ingestion and models." — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Large, score 8 — The answer states the only alternative route delivers sampled data with a 24–48 hour delay and that leaving would mean losing the native feed and rebuilding ingestion and models — non-exportable artefacts on a GCP-exclusive service.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'hourly and unsampled only into BigQuery', '24 to 48 hour delay', 'rebuilding ingestion and models' all appear verbatim in the gcp response
    - [us.openai.gpt-5.6-terra] FAIL: The rationale changes the answer’s stated "24 to 48 hour delay" to "24–48 hour delay" and adds "from scratch," which the answer itself does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale is in the answer: 'hourly and unsampled only into BigQuery', the sampled feed with a '24 to 48 hour delay', and 'rebuilding ingestion and models'. The validation evidence also describes the rebuild as from scratch.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'sampled data with a 24 to 48 hour delay', 'losing the native feed and rebuilding ingestion and models' all appear in the gcp answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale changes the stated figure "24 to 48 hour delay" to "24–48 hour delay" and calls the artefacts "non-exportable" and the service "GCP-exclusive," wording not stated verbatim in the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the artefacts 'non-exportable artefacts on a GCP-exclusive service', but the answer never says GCP-exclusive or non-exportable; this comes from the validation evidence's criterion wording. It also does not name BigQuery ML.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'sampled data with a 24–48 hour delay', 'losing the native feed and rebuilding ingestion and models' all appear verbatim in the gcp answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale changes the answer’s stated figure "24 to 48 hour delay" to "24–48 hour delay," rather than quoting the figure exactly as stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'leaving GCP' and 'deep provider-specific dependencies'. The answer says only 'leaving'. The rationale also leaves out the models and BigQuery ML, which the answer states and which set the tier. 'Deep' is the AI's characterization, not the answer's wording. Together these go beyond the answer's own words.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's facts — 'sampled data with a 24 to 48 hour delay', breaking daily reports, 'losing the native feed and rebuilding ingestion and models' — all appear verbatim in the gcp response.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale changes the answer's "24 to 48 hour delay" to "24–48 hour delay" and adds "from scratch"; the answer says only that leaving would mean "rebuilding ingestion and models."
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale facts ('sampled data with a 24 to 48 hour delay', breaks daily reports, 'losing the native feed and rebuilding ingestion and models') are in the answer. 'From scratch' comes from the validation evidence, which is permitted.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'sampled data with a 24 to 48 hour delay', 'losing the native feed and rebuilding ingestion and models' all appear verbatim in the gcp response
    - [us.openai.gpt-5.6-terra] PASS: The rationale’s facts are supported by the answer: the other-cloud route has a "24 to 48 hour delay," breaks daily reports, and leaving means rebuilding ingestion and models; validation evidence identifies the non-exportable artefacts.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the "non-exportable artefacts on GCP", which is the Severity Test's wording and not the answer's own. It also calls the 24–48 hour delay "breaking daily reports", while the answer says it "breaks the daily ad-sales pacing reports". This is a minor paraphrase but is reasonably faithful. The quote omits the BigQuery ML models, yet the rationale does not claim them. The rationale claim of "non-exportable artefacts" is not stated in the answer and is borrowed from the criteria.

---

### DOSSIER — Difficulty (requirements) — Link valid — payments-dora-exit-plan/REQ006<-DPQ_D001 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 2):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_D001:** {"provider_answers": [{"provider": "azure", "response": "Card authorisation is logged as a critical or important function in the firm's DORA register, and the board-approved exit strategy names this provider as the alternative for the standby path; the supervisor was told about that arrangement at the annual ICT third-party review. We are building the exit's resilience evidence — control mapping, exit-test plans, attestation scope — against this provider's control set because it is the named target. None of this is because the rules force this provider, though: the attestations the standby leans on (ISO 27001, SOC 2 Type II, PCI DSS Level 1) are held to the same scope on our other provider too for the services we use, so either one could be the exit target."}]}
**AI quote:** "the attestations the standby leans on (ISO 27001, SOC 2 Type II, PCI DSS Level 1) are held to the same scope on our other provider too for the services we use, so either one could be the exit target" — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls or certifications
**AI:** tier Small, score 1 — The answer names PCI DSS Level 1, ISO 27001, and SOC 2 Type II as certifications the standby leans on, and states equivalent certification is held on both providers at the same scope.

**Panel verdicts (per run, per judge):**
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI DSS Level 1' is a named regulatory framework requiring specific controls, tied to 'card authorisation', meeting the criteria
    - [us.openai.gpt-5.6-terra] FAIL: The answer names certifications and says they are equivalent on another provider, but it does not state that the workload's data are subject to a named regulatory framework requiring those controls or certifications.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names DORA ("critical or important function in the firm's DORA register") and PCI DSS Level 1 for card authorisation, which is a named framework with specific controls and attestations. The quote itself names only certifications, so this is a borderline match.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: PCI DSS Level 1 is a named regulatory framework tied to the card authorisation workload; meets the named-regulation criterion
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "ISO 27001, SOC 2 Type II, PCI DSS Level 1" as attestations, but does not state that workload data are subject to a named regulatory framework requiring those controls or certifications.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote names ISO 27001, SOC 2 Type II and PCI DSS Level 1 as attestations the standby leans on. It does not say the workload handles data subject to a named regulation, and these are certifications, not regulations. The only regulation named, DORA, concerns the ICT register and exit strategy, not regulated data handling.
- run 3 → **disputed / no verdict**
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: answer names PCI DSS Level 1, ISO 27001, SOC 2 Type II — specific named certifications/frameworks tied to card authorisation, meeting the activation condition
    - [us.openai.gpt-5.6-terra] FAIL: The answer names ISO 27001, SOC 2 Type II, and PCI DSS Level 1 as attestations, but does not state that the workload's data are subject to a named regulatory framework requiring those controls or certifications.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names DORA ('firm's DORA register') for card authorisation, and the quote names PCI DSS Level 1, ISO 27001 and SOC 2 Type II. This is borderline, since the quote is about certifications and the regulation sits elsewhere in the answer, but the answer does name a framework tied to a regulated function.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — post-merger-aws-azure/REQ002<-DPQ_G005 — **CHECK (33% pass, 1/3 runs)**

**What was judged (run 0):**

**Requirement:** Latency sub-100ms at p99
**activationCriteria:** Answers that describe a workload with user-facing latency constraints below 100ms at the 99th percentile. The answer must describe a specific latency target or SLA for end-user interactions. Answers about general performance concerns or non-user-facing processing are NOT sufficient.
**tierBands:** `{"Large": {"min": 7, "max": 9}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_G005:** {"provider_answers": [{"provider": "aws", "response": "After the merger the order platform was wired into the acquirer's fulfilment and inventory services here over a synchronous API that's called on every order submission. It's latency-sensitive — the budget is sub-100ms, usually 50–80ms — and it sits in the critical path for order acceptance, so a cross-provider hop on that call would noticeably slow responses. Those fulfilment and inventory services only run here; there's no alternative."}]}
**AI quote:** "the budget is sub-100ms, usually 50–80ms — and it sits in the critical path for order acceptance, so a cross-provider hop on that call would noticeably slow responses" — **condition met:** a specific latency target for end-user interactions below 100ms at the 99th percentile
**AI:** tier Medium, score 5 — The answer states a sub-100ms budget (typically 50–80ms) for a synchronous API in the critical path for order acceptance; one integration pattern, no p99 SLA figure stated.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'sub-100ms', '50-80ms', 'synchronous API', 'critical path for order acceptance' all appear in the AWS response; no p99 noted honestly
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's "no p99 SLA figure stated" is an absence assertion rather than a fact stated in the answer; the answer does state the sub-100ms budget, 50–80ms range, synchronous API, and critical path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claimed condition says "end-user interactions ... at the 99th percentile", but the answer states neither. It describes a call from the order platform to fulfilment and inventory services and gives no p99 figure. The rationale does itself say "no p99 SLA figure stated", but the condition imports facts the answer does not state.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'sub-100ms', '50-80ms', 'synchronous API', 'critical path for order acceptance' all appear in the aws answer
    - [us.openai.gpt-5.6-terra] FAIL: The claimed condition says the target is "at the 99th percentile," but neither the response nor validation evidence states p99; the response only says "sub-100ms, usually 50–80ms."
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale's facts ("sub-100ms budget (typically 50–80ms)", synchronous API, critical path for order acceptance) are in the answer. But the condition says "end-user interactions ... at the 99th percentile", which the answer never states. The rationale also changes "usually" to "typically", a minor wording shift.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'sub-100ms', '50-80ms', 'synchronous API', 'critical path for order acceptance' are all in the answer; the missing p99 figure is attributed to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The claimed condition says the target is "at the 99th percentile," but neither the answer nor validation evidence states p99.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale uses only facts in the answer: 'sub-100ms, usually 50–80ms', a synchronous API, the critical path for order acceptance. It also attributes the missing p99 figure to the answer.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — public-sector-sovereign-case-management/REQ017<-DPQ_G002 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Requirement:** Sovereign cloud (isolated infrastructure, local operation)
**activationCriteria:** Answers that describe a workload requiring sovereign cloud infrastructure — isolated environments operated by a local entity, government-cleared personnel, or jurisdiction-specific cloud regions with enhanced security controls. Answers about standard data residency, general compliance, or region selection for latency are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G002:** {"provider_answers": [{"provider": "gcp", "response": "The national procurement framework, a law that applies to this agency's case data from the next contract award, requires the data to be stored and processed under the country's highest data-sovereignty label. For the services this workload needs, this provider's partner-operated sovereign cloud, run by an in-country operator, holds that label, and moving the data off it would breach the framework."}, {"provider": "azure", "response": "An in-country region here can store and process the case data within national borders, satisfying data residency through standard region configuration and the usual compliance programmes (ISO 27001, SOC 2, and the national baseline cloud certification). Pinning the region handles residency on its own, and no law or internal mandate forces the location."}]}
**AI quote:** "national procurement framework, a law ... requires the data to be stored and processed under the country's highest data-sovereignty label. For the services this workload needs, this provider's partner-operated sovereign cloud, run by an in-country operator, holds that label" — **condition met:** workload requiring sovereign cloud infrastructure — isolated environments operated by a local entity, with jurisdiction-specific enhanced security controls
**AI:** tier Large, score 8 — A national law mandates the highest data-sovereignty label, satisfied only by GCP's partner-operated sovereign cloud run by an in-country operator — sovereign infrastructure with local operation and jurisdiction-specific controls.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: national law, highest data-sovereignty label, in-country operator, partner-operated sovereign cloud all in the GCP entry
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the requirement is “satisfied only by GCP,” but the answer says only that this provider's sovereign cloud holds the label; it does not state that no other provider can satisfy it.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the label is 'satisfied only by GCP's' sovereign cloud. The GCP entry says only that GCP's offering 'holds that label' and never says no other provider can meet it.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: national law, highest data-sovereignty label and partner-operated in-country sovereign cloud all stated in the gcp entry
    - [us.openai.gpt-5.6-terra] PASS: The rationale's national-law mandate, highest sovereignty label, in-country partner operation, and breach on moving are all stated in the GCP response.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale (national law, highest label, partner-operated cloud run by an in-country operator, 'would breach the framework') is in the GCP entry. 'Only' is a mild inference from the breach wording, not an invented fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: national law, highest data-sovereignty label, partner-operated sovereign cloud, in-country operator, breach all stated in gcp entry
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the label is "satisfied only by" this cloud, but the answer says only that this provider's cloud holds it; it does not state that no other offering qualifies.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the label is 'satisfied only by a partner-operated sovereign cloud'. The answer says only that this provider's cloud 'holds that label'; it never says no other provider qualifies, so the exclusivity is invented.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'highest data-sovereignty label', 'partner-operated sovereign cloud', 'in-country operator', 'next contract award' all appear in the gcp entry
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the label is "fulfilled only by" this cloud, but the answer says only that this provider's cloud holds the label and does not state that no other provider can fulfil it.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's facts are in the GCP entry: national law, highest sovereignty label, partner-operated cloud with an in-country operator, and 'from the next contract award'. The word 'only' is a mild inference but is not decisive.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: national law, highest data-sovereignty label, partner-operated sovereign cloud, in-country operator and breach all in gcp's response
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the sovereign cloud is "satisfied only by" this offering, but the response says only that this provider's offering "holds that label" and does not state that no other offering can satisfy it.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale (national law, highest label, partner-operated sovereign cloud, in-country operator, breach if moved) is in the GCP response. 'Only' is mild paraphrase.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ004<-DPQ_G001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Requirement:** Availability 99.999% with active-active cross-provider failover
**activationCriteria:** Answers that describe a workload operating in an active-active fashion across multiple providers to meet a very high SLA such as 99.999% or higher availability, where the workload serves live traffic from multiple providers simultaneously. Answers about active-passive failover, single-provider high availability, or general resilience are NOT sufficient.
**tierBands:** `{"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_G001:** {"provider_answers": [{"provider": "aws", "response": "10TB in Aurora here — an active replica kept continuously in sync with the replica on our other provider to meet the FCA/SEC operational-resilience mandates; the replication is there for compliance and resilience, not performance or cost. It's active-active, so neither side is the primary: data is written and read on both at once over the dedicated interconnect here, with lifecycle and replication policies configured on this provider's storage layer."}, {"provider": "azure", "response": "10TB in Cosmos DB here — an active replica kept continuously in sync with the replica on our other provider to meet the FCA/SEC operational-resilience mandates; the replication is there for compliance and resilience, not performance or cost. It's active-active, so neither side is the primary: data is written and read on both at once over the dedicated interconnect here, with lifecycle and replication policies configured on this provider's storage layer."}]}
**AI quote:** "It's active-active, so neither side is the primary: data is written and read on both at once over the dedicated interconnect here" — **condition met:** workload operating in an active-active fashion across multiple providers where the workload serves live traffic from multiple providers simultaneously
**AI:** tier Medium, score 5 — Active-active across two providers with simultaneous reads and writes on both; 10TB replicated continuously in sync; lifecycle and replication policies on each provider's storage layer.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'active-active, so neither side is the primary: data is written and read on both at once' states live serving from both providers
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "It's active-active" and that data is "written and read on both at once," but never states a 99.999% or higher availability SLA.
    - [us.anthropic.claude-sonnet-5-5] PASS: "It's active-active, so neither side is the primary: data is written and read on both at once" states active-active across two providers with simultaneous live read/write. No 99.999% figure is given, but the criteria say 'such as'.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes active-active data replication for 'compliance and resilience' under 'FCA/SEC operational-resilience mandates' — no 99.999% SLA and no live traffic served from multiple providers; matches the 'general resilience' exclusion.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says data is "written and read on both at once," but does not state a 99.999% SLA or that the workload serves live traffic from multiple providers simultaneously.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quote 'It's active-active, so neither side is the primary: data is written and read on both at once' describes active-active data replication across providers. It states no 99.999% or very-high-SLA availability target. The answer cites FCA/SEC resilience mandates, which is general resilience and is excluded. It also does not say the workload serves live traffic from both providers.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'active-active, so neither side is the primary: data is written and read on both at once' states live simultaneous traffic across two providers
    - [us.openai.gpt-5.6-terra] FAIL: Although it says "It's active-active" and data is "written and read on both at once," it never states a 99.999% or higher availability SLA or that live traffic is served from both providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says 'It's active-active... data is written and read on both at once', but gives no very high SLA such as 99.999% and says replication is 'for compliance and resilience'. That is general resilience, which the criteria exclude.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'active-active, so neither side is the primary: data is written and read on both at once' states active-active serving simultaneously across two providers
    - [us.openai.gpt-5.6-terra] FAIL: The answer says data is "written and read on both at once," but does not state that the workload serves live traffic from both providers or that it must meet a 99.999% (or higher) SLA.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote "It's active-active, so neither side is the primary: data is written and read on both at once over the dedicated interconnect" describes live, simultaneous use of both providers. This is not active-passive or single-provider HA. No 99.999% figure is stated, only resilience mandates, so this is borderline.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'active-active, so neither side is the primary: data is written and read on both at once' meets active-active across two providers serving simultaneously
    - [us.openai.gpt-5.6-terra] FAIL: The answer says "It's active-active" and that data is "written and read on both at once," but it does not state a 99.999% or higher availability SLA or that live traffic is served from both providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: Quote 'It's active-active, so neither side is the primary: data is written and read on both at once' states active-active across two providers with simultaneous use; the FCA/SEC resilience mandate is context, though no 99.999% figure appears.

---

### DOSSIER — Difficulty (requirements) — Score justified — resilience-active-active/REQ004<-DPQ_O001 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 4):**

**Requirement:** Availability 99.999% with active-active cross-provider failover
**activationCriteria:** Answers that describe a workload operating in an active-active fashion across multiple providers to meet a very high SLA such as 99.999% or higher availability, where the workload serves live traffic from multiple providers simultaneously. Answers about active-passive failover, single-provider high availability, or general resilience are NOT sufficient.
**tierBands:** `{"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}`
**Answer DPQ_O001:** {"provider_answers": [{"provider": "aws", "response": "Six engineers have run the production estate here for over three years and hold professional-level certifications on this provider; they handle incident response, performance tuning and the on-call rota using its native monitoring and deployment tooling. Two of them hold most of the knowledge of the networking and failover set-up."}, {"provider": "azure", "response": "Four engineers have been cross-trained on this provider and hold associate-level certifications. They run this half of the active-active deployment but have limited production troubleshooting experience here, so complex incidents are still escalated to the team on the other provider."}]}
**AI quote:** "They run this half of the active-active deployment but have limited production troubleshooting experience here" — **condition met:** workload operating in an active-active fashion across multiple providers where the workload serves live traffic from multiple providers simultaneously
**AI:** tier Large, score 7 — The answer states four engineers run the Azure half of the active-active deployment with limited production troubleshooting experience and complex incidents escalated to the other provider's team.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Large band 7-10; three Large conditions plus key-person concentration (Stronger) place at top; 10 matches
    - [us.openai.gpt-5.6-terra] PASS: The Large row is strongly supported by "over three years," incident response and performance tuning, plus "Two of them hold most" of networking/failover knowledge; score 10 is within the high Large range.
    - [us.anthropic.claude-sonnet-5-5] PASS: The Large tier is set by the AWS entry: over three years of production experience, incident response skills, and two people holding most of the networking/failover knowledge. That is the top of the row, so 10 fits.
- run 1 → **disputed / no verdict**
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Large band 7-10; 3+ yrs production plus two holding most networking/failover knowledge is stronger; 8 is upper Large, within range
    - [us.openai.gpt-5.6-terra] PASS: The Large row is supported by AWS staff having run production "for over three years," handling incident response and tuning, with two people holding most networking and failover knowledge; 8 is within one point of a high Large placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The AWS entry sets Large (7-10): over three years of production, incident response, and two people holding most failover knowledge. A score of 8 is within 1 of high placement.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Large row met on all three (multi-year, incident response, key-person) → high; 8 within Large 7-10
    - [us.openai.gpt-5.6-terra] PASS: The Large row is strongly supported by "over three years," incident response and performance tuning, and "Two of them hold most" of failover knowledge; score 8 is within one point of a high-Large placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: Large (7-10) is set by the AWS entry: over three years of production experience, incident response, and "Two of them hold most of the knowledge". Both deep expertise and key-person concentration sit at middle-to-high, and 8 is within 1 of that.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Large set by AWS entry (3 years, incident response, key-person = high-Large 8-10); score 7 and rationale rest on the weaker Azure entry, 2+ below the tier-setting facts
    - [us.openai.gpt-5.6-terra] FAIL: Large is set by the AWS facts—"over three years," "incident response, performance tuning," and two people holding most networking/failover knowledge—but the rationale relies only on the Azure team's limited experience; it does not give the Large-tier scoring facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: Large (7-10): the tier is set by the AWS entry (3+ years, key-person concentration), so 7 is the low end; the score is within 1 point of a reasonable placement.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ007<-DPQ_G003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_G003:** {"provider_answers": [{"provider": "aws", "response": "Direct Connect gives dedicated private connectivity to this provider — FCA/SEC operational-resilience and PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path to it at all times. It runs on standard networking protocols (BGP, private VLANs); what's specific to this provider is just the circuit provisioning and routing configuration on this side."}, {"provider": "azure", "response": "ExpressRoute gives dedicated private connectivity to this provider — FCA/SEC operational-resilience and PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path to it at all times. It runs on standard networking protocols (BGP, private VLANs); what's specific to this provider is just the circuit provisioning and routing configuration on this side."}]}
**AI quote:** "PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path to it at all times." — **condition met:** workload requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Small, score 2 — The answer names PCI-DSS as requiring a guaranteed low-latency, isolated network path; provider specificity is limited to circuit provisioning and routing configuration on each side.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path' names PCI-DSS as a maintained requirement
    - [us.openai.gpt-5.6-terra] FAIL: “PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path” states a rule-driven network requirement, not that a named certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path' names PCI-DSS as a standard the workload must meet.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path' names PCI-DSS as a requirement on the workload
    - [us.openai.gpt-5.6-terra] FAIL: “PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path” states network rules, not that a specific named industry certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote "PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path" names PCI-DSS as a rule the workload is subject to. It is a weak match but states a named requirement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'PCI-DSS/SOX rules require a...network path' describes a networking requirement/compliance posture, not a workload requiring the named certification be maintained or achieved
    - [us.openai.gpt-5.6-terra] FAIL: "PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path" states a network-path requirement, not that a named industry certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path to it at all times' explicitly names PCI-DSS as a requirement on the workload.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path' names PCI-DSS as a requirement
    - [us.openai.gpt-5.6-terra] FAIL: "PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path" states rules requiring connectivity, not a named industry certification that must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path to it at all times' names PCI-DSS as a requirement the environment must meet.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'PCI-DSS/SOX rules require a guaranteed low-latency path' uses the certification as compliance-posture background, not a workload requiring a named certification maintained/achieved; excluded
    - [us.openai.gpt-5.6-terra] FAIL: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path' does not state that the workload must maintain or achieve a named industry certification.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path' names PCI-DSS as a requirement the environment must satisfy.

---

### DOSSIER — Difficulty (requirements) — Link valid — resilience-active-active/REQ007<-WCQ006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer WCQ006:** {"workload_answer": "Security is built on open standards on both providers. Identity federation is OIDC and SAML, with the trust set up on each side in AWS IAM Identity Center and Azure Entra ID. Encryption is AES-256 with customer-managed keys kept in a Thales HSM rather than either provider's KMS, so the ciphertext isn't tied to a provider. TLS certificates come from ACME-compatible CAs and can be re-issued on either side. Audit logs from AWS CloudTrail and Azure Monitor are normalised into Splunk in OCSF, so nothing downstream depends on a provider's native log format. PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments. The only provider-specific pieces are the federation trust setup and certificate management on each side."}
**AI quote:** "PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments." — **condition met:** workload requiring a specific named industry certification that must be maintained or achieved
**AI:** tier Small, score 2 — The answer names PCI-DSS controls mapped onto both environments as provider-agnostic policy definitions; provider-specific items are limited to federation trust setup and certificate management.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS and SOX controls' names a specific certification mapped onto both environments, meeting the named-certification criterion
    - [us.openai.gpt-5.6-terra] FAIL: “PCI-DSS and SOX controls are written as provider-agnostic policy definitions” names controls but does not state that PCI-DSS certification must be achieved or maintained.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments' names the standards and shows the workload implements their controls. Borderline, since it does not say a certification must be kept.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions' names PCI-DSS as a maintained certification
    - [us.openai.gpt-5.6-terra] FAIL: “PCI-DSS and SOX controls are written as provider-agnostic policy definitions” names controls, but does not state that a named certification must be achieved or maintained.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote "PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments" names PCI-DSS and shows its controls are implemented and kept in both environments. This is borderline, since it could be read as general compliance posture.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'controls are written as provider-agnostic policy definitions' is general compliance posture, matching the exclusion; no stated need to maintain/achieve the named certification
    - [us.openai.gpt-5.6-terra] FAIL: "PCI-DSS and SOX controls are written as provider-agnostic policy definitions" names controls, but does not state that PCI-DSS certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments' names PCI-DSS and shows its controls are maintained in the environment. The wording is thin on an explicit requirement.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions' names a specific certification treated as a maintained requirement
    - [us.openai.gpt-5.6-terra] FAIL: "PCI-DSS and SOX controls are written as provider-agnostic policy definitions" names PCI-DSS controls but does not state that a PCI-DSS certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments' names PCI-DSS and says its controls are implemented and maintained in the workload.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions' is general compliance posture, excluded as NOT sufficient; no requirement to maintain/achieve a named certification
    - [us.openai.gpt-5.6-terra] FAIL: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions' names controls but does not state that a PCI-DSS certification must be maintained or achieved.
    - [us.anthropic.claude-sonnet-5-5] PASS: 'PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments' names PCI-DSS and shows the workload implements its controls. This is borderline, since it does not say a certification must be held.

---

### DOSSIER — Difficulty (requirements) — Link valid — shadow-it-loyalty-platform/REQ006<-DPQ_O004 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Requirement:** Regulated data handling (HIPAA, GDPR, NHS DSPT, PIPL, PDPA)
**activationCriteria:** Answers that describe a workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements. The answer must name the regulation. Answers about general security practices or encryption are NOT sufficient unless tied to a specific named regulation.
**tierBands:** `{"Large": {"min": 5, "max": 7}, "Medium": {"min": 3, "max": 4}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O004:** {"provider_answers": [{"provider": "aws", "response": "Central IT's security and compliance function operates entirely here: a large library of custom AWS Config rules and CloudFormation Guard policies, automated remediation runbooks driven by Systems Manager Automation, and continuous SOC 2 and PCI DSS compliance evidence collected through Security Hub and Audit Manager in provider-native formats. The internal audit that flagged the loyalty platform requires it to be brought under this governance and audit-evidence coverage, which exists only on this provider. Recreating these custom rule libraries, remediation pipelines and evidence chains on another provider would take months."}]}
**AI quote:** "continuous SOC 2 and PCI DSS compliance evidence collected through Security Hub and Audit Manager ... The internal audit that flagged the loyalty platform requires it to be brought under this governance and audit-evidence coverage" — **condition met:** workload handling data subject to a named regulatory framework requiring specific controls, certifications, or processing agreements
**AI:** tier Large, score 6 — The answer names PCI DSS and SOC 2 and states the loyalty platform must be brought under their compliance evidence coverage per an internal audit requirement, with evidence collected in provider-native formats.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer names 'PCI DSS' and 'SOC 2' and states the loyalty platform must be brought under their compliance evidence coverage — a named regulatory framework requiring specific controls, not general security
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI DSS compliance evidence," but does not state that the loyalty platform handles data subject to either named regulatory framework or that either framework requires its coverage; the stated requirement is from "The internal audit."
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names SOC 2 and PCI DSS only as what Central IT's tooling collects evidence for ('continuous SOC 2 and PCI DSS compliance evidence collected through Security Hub and Audit Manager'). It never says the loyalty platform handles data subject to either framework; the internal audit only requires it to be brought 'under this governance and audit-evidence coverage'. That the workload is regulated is implied, not stated, and the criteria exclude mere governance tooling without a stated regulatory tie to this workload.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: answer names 'SOC 2 and PCI DSS' frameworks requiring specific controls, tied to the loyalty platform being brought under compliance coverage, meeting the named-regulation condition
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI DSS compliance evidence" and an internal audit requirement, but does not state that the workload handles data subject to either named regulatory framework or that either framework requires the stated controls.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote names SOC 2 and PCI DSS and says the loyalty platform must be brought under their compliance evidence coverage. That is a named framework requiring specific controls. SOC 2 is an attestation framework rather than a regulation, but PCI DSS is a named standard, so the match is acceptable.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: SOC 2 and PCI DSS are security/audit compliance standards, not a named data-subject regulatory framework (HIPAA/GDPR/etc.); answer describes governance evidence, not regulated data handling — criteria excludes general security practices
    - [us.openai.gpt-5.6-terra] FAIL: The answer names "SOC 2 and PCI DSS compliance evidence," but it does not state that the workload handles data subject to either named framework or that either framework requires specific controls or agreements for this workload.
    - [us.anthropic.claude-sonnet-5-5] FAIL: SOC 2 and PCI DSS appear only as compliance evidence that Central IT collects ('continuous SOC 2 and PCI DSS compliance evidence collected through Security Hub and Audit Manager'). The answer never says the loyalty platform handles data subject to either framework. It says only that it must be brought under 'governance and audit-evidence coverage'. That implies the activation condition rather than stating it.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2 and PCI DSS compliance evidence' names specific regulatory frameworks tied to the loyalty platform, meeting the activation condition beyond general security
    - [us.openai.gpt-5.6-terra] PASS: The answer names "PCI DSS" and "SOC 2" compliance evidence and states an internal audit "requires" the loyalty platform to be brought under that coverage.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names 'SOC 2 and PCI DSS compliance evidence' but never says the workload handles data subject to a regulation that requires specific controls. SOC 2 is an audit framework, not a regulation. The text is about governance tooling lock-in, which is only a topic match.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — single-provider-skills-gap/REQ010<-DPQ_O005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_O005:** {"provider_answers": [{"provider": "azure", "response": "It's a standard landing zone here — hub-and-spoke networking, centralised logging, and Azure AD/Entra for identity — built straight off the provider's reference architecture, not heavily customised and with no custom guardrails layered on. There's no equivalent foundation on any other provider."}]}
**AI quote:** "There's no equivalent foundation on any other provider" — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Medium, score 4 — The answer states a standard hub-and-spoke landing zone with Azure AD/Entra built off the provider's reference architecture, with no equivalent foundation on any other provider, requiring one to be built from scratch.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: hub-and-spoke, centralised logging, Azure AD/Entra and 'no equivalent foundation' are in the response
    - [us.openai.gpt-5.6-terra] PASS: Every rationale fact appears in the answer: no equivalent foundation, provider reference architecture, hub-and-spoke networking, centralised logging, and Azure AD/Entra.
    - [us.anthropic.claude-sonnet-5-5] PASS: Hub-and-spoke networking, centralised logging, Azure AD/Entra, the reference architecture and no equivalent foundation elsewhere are all in the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: hub-and-spoke, Azure AD/Entra, reference architecture and no equivalent elsewhere are all in the azure response
    - [us.openai.gpt-5.6-terra] FAIL: The response states that no equivalent foundation exists elsewhere, but it does not state that a foundation would be "built from scratch"; that phrase is an unsupported inference in the rationale.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the other foundation would have to be "built from scratch". The answer does not say this and only states that no equivalent foundation exists on another provider, so this is an inference.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: hub-and-spoke, centralised logging, Azure AD/Entra, reference architecture and no equivalent elsewhere are all in the answer
    - [us.openai.gpt-5.6-terra] PASS: Hub-and-spoke networking, centralised logging, Azure AD/Entra, the provider reference architecture, and no equivalent other-provider foundation are all stated in the response.
    - [us.anthropic.claude-sonnet-5-5] PASS: Hub-and-spoke, centralised logging, Azure AD/Entra, the reference architecture and no equivalent foundation elsewhere are all stated in the answer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: hub-and-spoke, centralised logging, Azure AD/Entra and no equivalent elsewhere all appear verbatim in the answer
    - [us.openai.gpt-5.6-terra] FAIL: The response states there is “no equivalent foundation on any other provider,” but never states that migration would require “a foundation build from scratch.”
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the situation requires "a foundation build from scratch". The answer never states this, so it is an inferred fact. The other details (hub-and-spoke, centralised logging, Azure AD/Entra) are in the answer.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: hub-and-spoke networking, centralised logging, Azure AD/Entra, reference architecture, no equivalent foundation all appear in the azure response
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites the answer's lack of an equivalent foundation and its hub-and-spoke networking, centralised logging, Azure AD/Entra, and provider reference architecture.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's facts (no equivalent foundation on any other provider, hub-and-spoke networking, centralised logging, Azure AD/Entra, the provider's reference architecture) are all in the answer.

---

### DOSSIER — Difficulty (requirements) — Reasoning faithful — vendor-lockin-escape/REQ007<-DPQ_D009 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 1):**

**Requirement:** Industry certification (PCI-DSS, SOC2, FedRAMP, ISO 27001)
**activationCriteria:** Answers that describe a workload or environment requiring a specific named industry certification that must be maintained or achieved. The answer must name the certification. Answers about general compliance posture or security best practices are NOT sufficient.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer DPQ_D009:** {"provider_answers": [{"provider": "aws", "response": "Compliance here is SOC 2 and PCI-DSS — standard frameworks that all the major providers are certified against. The services in use (MediaConvert, Step Functions, Rekognition) sit within this provider's certification scope, and the equivalent services on other providers carry the same frameworks. There's nothing provider-exclusive about it, so on migration the work is operational: re-executing BAAs, reconfiguring the compliance-monitoring dashboards, and re-checking which specific services fall in scope for the new provider's attestations."}]}
**AI quote:** "Compliance here is SOC 2 and PCI-DSS — standard frameworks that all the major providers are certified against. The services in use (MediaConvert, Step Functions, Rekognition) sit within this provider's certification scope" — **condition met:** a specific named industry certification that must be maintained or achieved
**AI:** tier Small, score 2 — Two named certifications (SOC 2 and PCI-DSS) are in scope; the answer states they are standard frameworks held broadly and migration work is purely operational, indicating minimal certification difficulty.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SOC 2, PCI-DSS, services in scope, standard frameworks and operational migration are all stated in the AWS answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale is supported by the answer, but the claimed condition adds that a certification "must be maintained or achieved," which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale facts all appear in the answer: SOC 2 and PCI-DSS, 'all the major providers', services in scope, and operational migration work (re-executing BAAs, reconfiguring dashboards, re-checking service scope). 're-scoping' loosely paraphrases 're-checking which specific services fall in scope', which is acceptable.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SOC 2, PCI-DSS, 'standard frameworks' and operational migration work are all in the aws answer
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says migration work is "purely operational," while the answer says only that "the work is operational"; it does not state the stronger "purely" characterization.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'migration work is purely operational', but the answer says only 'the work is operational'. 'Purely' comes from the validation evidence wording, not the answer. 'Minimal certification difficulty' is the AI's inference and not stated in the answer.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'SOC 2 and PCI-DSS', 'standard frameworks', 'all the major providers' and operational migration all appear verbatim in the aws answer
    - [us.openai.gpt-5.6-terra] FAIL: The claimed condition says a certification "must be maintained or achieved," but the answer states no such requirement; it only says "Compliance here is SOC 2 and PCI-DSS".
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's facts are all in the answer: SOC 2 and PCI-DSS, "standard frameworks that all the major providers are certified against", and operational migration work. Nothing is invented.

---

### DOSSIER — Difficulty (requirements) — Link valid — vmware-renewal-dc-exit/REQ010<-WCQ004 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Requirement:** Multi-provider portability (2+ providers)
**activationCriteria:** Answers that collectively demonstrate a clear desire for this workload's technology stack to be able to run on two or more cloud providers — meaning it can be moved to another provider through a planned, non-stressed migration if the organisation chooses to. This is about architectural freedom and avoiding lock-in, NOT about failover or disaster recovery. Answers describing stressed exit, automated failover, or active-active resilience requirements activate REQ003 or REQ004, not this requirement. Answers describing concentration risk alone — spreading workloads or business services across providers — activate REQ016, not this requirement. Look for: provider-specific dependencies that would block a planned migration, infrastructure code tied to one provider, or explicit statements about needing the option to move.
**tierBands:** `{"Large": {"min": 6, "max": 8}, "Medium": {"min": 3, "max": 5}, "Small": {"min": 1, "max": 2}}`
**Answer WCQ004:** {"workload_answer": "The contact-centre and back-office applications are wired together with direct point-to-point connections rather than through an abstraction layer: application servers call the PBX, the CRM, the billing system and several back-office systems over hard-coded hostnames and IP addresses, with synchronous dependencies and no message broker or API gateway between them. Because each integration embeds the endpoint, protocol and credentials of a specific counterpart, every one of these links is a coupling point that breaks when an endpoint moves. Moving the estate to a cloud provider would require introducing an integration layer, re-pointing and re-testing dozens of these connections, and adapting authentication for each. This is meaningful refactoring across the whole estate, on the order of several months of integration work before the workload is cleanly portable."}
**AI quote:** "Moving the estate to a cloud provider would require introducing an integration layer, re-pointing and re-testing dozens of these connections, and adapting authentication for each. This is meaningful refactoring across the whole estate, on the order of several months of integration work before the workload is cleanly portable." — **condition met:** provider-specific dependencies that would block a planned migration
**AI:** tier Small, score 2 — Hard-coded hostnames, IP addresses and embedded credentials across dozens of connections require an integration layer and several months of refactoring before the workload is cleanly portable.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: hard-coded point-to-point connections requiring an integration layer are provider-specific dependencies blocking a planned migration
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes hard-coded connections and work needed to move "to a cloud provider," but never states a desire or option to run the stack on two or more providers; these are counterpart endpoints, not provider-specific dependencies.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The coupling is to on-premises systems: 'hard-coded hostnames and IP addresses' between the PBX, CRM and billing system. The validation evidence itself says it is 'not to provider-proprietary cloud services', so this is not a provider-specific dependency that blocks a planned multi-provider migration.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: hard-coded point-to-point connections require an integration layer to move to a cloud provider — a provider-migration blocker per 'look for'
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes hard-coded counterpart endpoints and a move "to a cloud provider," but does not state provider-specific dependencies or a desire to run on two or more cloud providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote says moving to a cloud provider needs re-pointing dozens of hard-coded connections 'before the workload is cleanly portable'. That is a dependency blocking a planned migration, though the coupling is to on-prem endpoints, so the match is on the weak side.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes coupling to on-prem systems via hard-coded hostnames/IPs, not a provider-specific dependency blocking a move between cloud providers, nor any desire for multi-provider portability.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes hard-coded hostnames, IP addresses, and counterpart credentials, but does not state provider-specific dependencies or an explicit need to run on two or more cloud providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote says moving to a cloud provider needs an integration layer and re-pointing dozens of connections 'before the workload is cleanly portable', which is a migration blocker. The hard-coded hostnames and IPs are not provider-specific, so this is a weaker match.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'Moving the estate to a cloud provider would require introducing an integration layer, re-pointing...dozens of these connections' is a provider-specific dependency blocking planned migration
    - [us.openai.gpt-5.6-terra] PASS: The answer says migration requires refactoring before the workload is "cleanly portable," and identifies embedded endpoint, protocol and credential coupling that breaks when endpoints move.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quote says moving to a cloud provider needs 'an integration layer, re-pointing and re-testing dozens of these connections' before the workload is 'cleanly portable'. That is a dependency blocking a planned migration, not failover or concentration risk.
- run 4 → **disputed / no verdict**

---
