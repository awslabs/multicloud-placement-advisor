# Analysis Eval — Gravity (provider scores)

**Generated**: 2026-11-25T10:34:55.833277+00:00  
**Gate model**: `us.anthropic.claude-sonnet-4-6`  
**Judge panel**: us.anthropic.claude-opus-4-8, us.openai.gpt-5.6-terra, us.anthropic.claude-sonnet-5-5  
**Runs per scenario (N)**: 5  
**Commit**: `0ac0feac`  

> Every analysis-AI decision is tested twice: guardrails (mechanical, every live run) and decision quality (blind judge panel, majority per run, then fail-fraction across runs → PASS ≤20% fail / FAIL ≥70% / CHECK between). A disputed run (tie or no verdict) is not counted. A non-live run is a failure.

[Back to the overview](consolidated_report.md)

## Per-test predominance (column totals)

| Stage | Test | Band | Pass% | Judged runs |
|---|---|---|---|---|
| Gravity (provider scores) | Gravity score justified | **PASS** | 98% | 1366 |
| Gravity (provider scores) | Own-provider facts only | **PASS** | 98% | 1366 |
| Gravity (provider scores) | Reasoning faithful | **PASS** | 91% | 1366 |

## Gravity (provider scores) — per-gravity question grid (band + pass% across N runs)

| Scenario / unit | Gravity score justified | Own-provider facts only | Reasoning faithful | **Row** |
|---|---|---|---|---|
| aws-gcp-azure-concentration-risk/DPQ_C004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_C007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_C007@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_D002@aws | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| aws-gcp-azure-concentration-risk/DPQ_G001@aws | FAIL 20% | PASS 100% | PASS 100% | **CHECK 73%** |
| aws-gcp-azure-concentration-risk/DPQ_G006@gcp | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| aws-gcp-azure-concentration-risk/DPQ_O003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_C003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D006@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D007@aws | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| aws-locked-legacy-migration/DPQ_D008@aws | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| aws-locked-legacy-migration/DPQ_D009@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D010@aws | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| aws-locked-legacy-migration/DPQ_G001@aws | PASS 100% | CHECK 40% | FAIL 0% | **CHECK 47%** |
| aws-locked-legacy-migration/DPQ_G002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G006@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O001@aws | FAIL 0% | PASS 100% | PASS 100% | **CHECK 67%** |
| aws-locked-legacy-migration/DPQ_O002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O003@aws | PASS 100% | PASS 100% | FAIL 20% | **CHECK 73%** |
| aws-locked-legacy-migration/DPQ_O004@aws | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| aws-locked-legacy-migration/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C003@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C006@azure | PASS 100% | PASS 100% | CHECK 50% | **PASS 83%** |
| azure-regulatory-mandate/DPQ_D001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D010@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D012@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G003@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G006@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O001@azure | PASS 100% | PASS 100% | CHECK 75% | **PASS 92%** |
| azure-regulatory-mandate/DPQ_O002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O003@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_C007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_D005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_G001@gcp | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| best-of-breed-manufacturing/DPQ_G005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| claims-sql-estate-ea-renewal/DPQ_C007@azure | PASS 100% | PASS 80% | PASS 80% | **PASS 87%** |
| claims-sql-estate-ea-renewal/DPQ_G001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cost-arbitrage-portable/DPQ_C004@gcp | FAIL 20% | PASS 100% | PASS 80% | **CHECK 67%** |
| cost-arbitrage-portable/DPQ_C007@aws | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| cost-arbitrage-portable/DPQ_C008@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_C007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_C007@gcp | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| cost-driven-multi-commit/DPQ_G001@aws | FAIL 0% | PASS 100% | PASS 100% | **CHECK 67%** |
| cost-driven-multi-commit/DPQ_G001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_G001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_D005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G006@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C004@azure | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| dc-exit-microsoft-estate/DPQ_C007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C007@on-premises | PASS 100% | PASS 80% | PASS 80% | **PASS 87%** |
| dc-exit-microsoft-estate/DPQ_G001@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O001@aws | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| dc-exit-microsoft-estate/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O001@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O004@on-premises | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| dc-exit-microsoft-estate/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O005@on-premises | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| gcp-ml-data-gravity/DPQ_D004@gcp | PASS 100% | PASS 80% | PASS 80% | **PASS 87%** |
| gcp-ml-data-gravity/DPQ_D005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D006@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D007@gcp | PASS 100% | PASS 80% | FAIL 0% | **CHECK 60%** |
| gcp-ml-data-gravity/DPQ_G001@gcp | PASS 80% | PASS 100% | FAIL 0% | **CHECK 60%** |
| gcp-ml-data-gravity/DPQ_G002@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G003@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G004@gcp | PASS 80% | PASS 100% | CHECK 60% | **PASS 80%** |
| gcp-ml-data-gravity/DPQ_G005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G006@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O002@gcp | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| gcp-ml-data-gravity/DPQ_O003@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D004@aws | FAIL 0% | PASS 100% | PASS 100% | **CHECK 67%** |
| hybrid-on-prem-aws/DPQ_D006@aws | PASS 100% | PASS 80% | CHECK 60% | **PASS 80%** |
| hybrid-on-prem-aws/DPQ_G001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G002@aws | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| hybrid-on-prem-aws/DPQ_G003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G006@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_C004@gcp | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| mainframe-channels-lease-exit/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_C007@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D009@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G001@on-premises | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| mainframe-channels-lease-exit/DPQ_G004@on-premises | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| mainframe-channels-lease-exit/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O001@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O005@on-premises | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| media-analytics-colo-exit/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_C004@gcp | PASS 100% | FAIL 20% | FAIL 0% | **CHECK 40%** |
| media-analytics-colo-exit/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_C007@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_D005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_D005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G001@on-premises | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| media-analytics-colo-exit/DPQ_G003@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G006@gcp | PASS 100% | PASS 80% | PASS 80% | **PASS 87%** |
| media-analytics-colo-exit/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_O001@gcp | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| media-analytics-colo-exit/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G001@gcp | PASS 80% | PASS 100% | PASS 80% | **PASS 87%** |
| migrate-to-gcp-analytics/DPQ_G002@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_O001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_C001@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G001@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G004@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G006@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O001@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O003@on-premises | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| on-prem-legacy-migration/DPQ_O005@on-premises | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| payments-dora-exit-plan/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_C004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_C007@aws | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| payments-dora-exit-plan/DPQ_C007@azure | PASS 100% | PASS 100% | CHECK 40% | **PASS 80%** |
| payments-dora-exit-plan/DPQ_D001@azure | PASS 100% | PASS 100% | FAIL 20% | **CHECK 73%** |
| payments-dora-exit-plan/DPQ_D002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_G001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| post-merger-analytics-consolidation/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_C007@gcp | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| post-merger-analytics-consolidation/DPQ_G001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G001@gcp | PASS 100% | CHECK 60% | CHECK 40% | **CHECK 67%** |
| post-merger-analytics-consolidation/DPQ_G003@gcp | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| post-merger-analytics-consolidation/DPQ_G006@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G006@gcp | PASS 100% | PASS 80% | CHECK 60% | **PASS 80%** |
| post-merger-analytics-consolidation/DPQ_O001@aws | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| post-merger-analytics-consolidation/DPQ_O001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_C007@azure | PASS 100% | PASS 100% | FAIL 20% | **CHECK 73%** |
| post-merger-aws-azure/DPQ_G001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_C004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D009@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D009@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D011@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G001@on-premises | PASS 100% | PASS 100% | FAIL 20% | **CHECK 73%** |
| public-sector-sovereign-case-management/DPQ_G002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G002@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| regulated-bank-concentration-exit/DPQ_D002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G003@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O003@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_C004@azure | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| retail-personalisation-on-bigquery/DPQ_C004@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_C007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_C007@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_D005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G001@gcp | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| retail-personalisation-on-bigquery/DPQ_G003@gcp | PASS 100% | PASS 100% | CHECK 40% | **PASS 80%** |
| retail-personalisation-on-bigquery/DPQ_G005@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G006@azure | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| retail-personalisation-on-bigquery/DPQ_G006@gcp | PASS 100% | CHECK 60% | CHECK 60% | **CHECK 73%** |
| retail-personalisation-on-bigquery/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O004@azure | PASS 100% | PASS 100% | FAIL 20% | **CHECK 73%** |
| shadow-it-loyalty-platform/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_C007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G001@azure | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| shadow-it-loyalty-platform/DPQ_G004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| single-provider-skills-gap/DPQ_G006@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O001@azure | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| single-provider-skills-gap/DPQ_O002@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O003@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O004@azure | PASS 100% | PASS 80% | CHECK 40% | **CHECK 73%** |
| single-provider-skills-gap/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_C004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_C007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D006@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D007@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D008@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D009@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D010@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D012@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G006@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O001@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O002@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O003@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O004@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O005@aws | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C001@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C004@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C007@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C007@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D004@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D004@gcp | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D009@on-premises | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| vmware-renewal-dc-exit/DPQ_G001@on-premises | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O001@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O001@on-premises | PASS 100% | PASS 80% | PASS 80% | **PASS 87%** |
| vmware-renewal-dc-exit/DPQ_O005@azure | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| **Column total** | **PASS 98%** | **PASS 98%** | **PASS 91%** | — |

## Guardrails (mechanical, every live run) — runs with a violation / live runs

| Scenario | Gravity: tier kept | Gravity: score in band | Gravity: rationale within hard limit | Gravity: every link AI-scored |
|---|---|---|---|---|
| aws-gcp-azure-concentration-risk | ok | ok | ok | ok |
| aws-locked-legacy-migration | ok | ok | ok | ok |
| azure-regulatory-mandate | ok | ok | ok | ok |
| balanced-no-preference | ok | ok | ok | ok |
| best-of-breed-manufacturing | ok | ok | ok | ok |
| claims-sql-estate-ea-renewal | ok | ok | ok | ok |
| cloud-native-portable | ok | ok | ok | ok |
| cost-arbitrage-portable | ok | ok | ok | ok |
| cost-driven-multi-commit | ok | ok | ok | ok |
| cross-cloud-analytics-split | ok | ok | ok | ok |
| dc-exit-microsoft-estate | ok | ok | ok | ok |
| gcp-ml-data-gravity | ok | ok | ok | ok |
| hybrid-on-prem-aws | ok | ok | ok | ok |
| mainframe-channels-lease-exit | ok | ok | ok | ok |
| media-analytics-colo-exit | ok | ok | ok | ok |
| migrate-to-azure-compliance | ok | ok | ok | ok |
| migrate-to-gcp-analytics | ok | ok | ok | ok |
| minimal-simple-webapp | ok | ok | ok | ok |
| on-prem-legacy-migration | ok | ok | ok | ok |
| payments-dora-exit-plan | ok | ok | ok | ok |
| post-merger-analytics-consolidation | ok | ok | ok | ok |
| post-merger-aws-azure | ok | ok | ok | ok |
| public-sector-sovereign-case-management | ok | ok | ok | ok |
| regulated-bank-concentration-exit | ok | ok | ok | ok |
| resilience-active-active | ok | ok | ok | ok |
| retail-personalisation-on-bigquery | ok | ok | ok | ok |
| shadow-it-loyalty-platform | ok | ok | ok | ok |
| single-provider-skills-gap | ok | ok | ok | ok |
| vendor-lockin-escape | ok | ok | ok | ok |
| vmware-renewal-dc-exit | ok | ok | ok | ok |

## Verify drops (code checks of the AI's evidence fields) — total over live runs

| Scenario | Live runs | provider_scoring.verify_dropped |
|---|---|---|
| aws-gcp-azure-concentration-risk | 5 | 0 |
| aws-locked-legacy-migration | 5 | 0 |
| azure-regulatory-mandate | 4 | 0 |
| balanced-no-preference | 5 | 0 |
| best-of-breed-manufacturing | 5 | 0 |
| claims-sql-estate-ea-renewal | 5 | 0 |
| cloud-native-portable | 5 | 0 |
| cost-arbitrage-portable | 5 | 0 |
| cost-driven-multi-commit | 5 | 0 |
| cross-cloud-analytics-split | 5 | 0 |
| dc-exit-microsoft-estate | 5 | 0 |
| gcp-ml-data-gravity | 5 | 0 |
| hybrid-on-prem-aws | 5 | 0 |
| mainframe-channels-lease-exit | 5 | 0 |
| media-analytics-colo-exit | 5 | 0 |
| migrate-to-azure-compliance | 5 | 0 |
| migrate-to-gcp-analytics | 5 | 0 |
| minimal-simple-webapp | 5 | 0 |
| on-prem-legacy-migration | 5 | 0 |
| payments-dora-exit-plan | 5 | 0 |
| post-merger-analytics-consolidation | 5 | 0 |
| post-merger-aws-azure | 5 | 0 |
| public-sector-sovereign-case-management | 5 | 0 |
| regulated-bank-concentration-exit | 5 | 0 |
| resilience-active-active | 5 | 0 |
| retail-personalisation-on-bigquery | 5 | 0 |
| shadow-it-loyalty-platform | 5 | 0 |
| single-provider-skills-gap | 5 | 0 |
| vendor-lockin-escape | 5 | 0 |
| vmware-renewal-dc-exit | 5 | 0 |
| **Total** | 149 | 0 |

## Drift from the oracle highest gravity provider / lead vs the judges' verdict (per scenario)

EXPECTED is whether the scenario's highest gravity provider / lead matches its oracle.md (code); JUDGES is this stage's pooled verdict for the scenario. A miss the judges PASS is a TEST QUALITY issue: the oracle or the scoring maths, not this stage's AI.

| CLASS | SCENARIOS |
|---|---|
| WORKING | 26 |
| STAGE FAILURE | 0 |
| TEST QUALITY: ORACLE OR SCORING | 0 |
| TEST QUALITY: CRITERIA | 0 |
| MIXED | 1 |

| SCENARIO | HIGHEST GRAVITY PROVIDER / LEAD MATCHES ORACLE | JUDGES | CLASS |
|---|---|---|---|
| cost-arbitrage-portable | NO | CHECK | **MIXED** |

## Diagnostic dossiers (one per non-PASS cell)

### DOSSIER — Gravity (provider scores) — Gravity score justified — aws-gcp-azure-concentration-risk/DPQ_G001@aws — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider aws answer:** accesses customer metadata in an S3 bucket — about 60TB including account history — replicated across two regions, with hourly sync jobs reading and writing it.
**AI:** tier Medium, score 6.0 — The answer states about 60 TB in S3 replicated across two regions with hourly read/write sync jobs, meeting multiple Medium-tier elements and sitting toward the stronger end of the band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 60TB is 'tens of TB' (a Weaker condition) and only two regions, placing facts low-to-mid (4-5); the 6.0 top-of-band 'stronger end' score sits in the opposite half.
    - [us.openai.gpt-5.6-terra] PASS: The 60 TB dataset and two-region replication support a middle-to-upper Medium placement; 6.0 is within one point of that placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Two Medium elements are met (about 60TB, two-region replication), so placement starts at middle. The answer's 'tens of TB' volume matches the Weaker condition, which moves placement toward low (about 4-5). A score of 6 is the band top and sits 2 points from the low placement, with no Stronger condition stated (not hundreds of TB, only two regions).
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Two Medium signals hold (60TB, two regions) with Weaker 'tens of TB' nudging toward low (~4); AI's 5.0 is within 1 point and in the same half.
    - [us.openai.gpt-5.6-terra] PASS: The 60 TB dataset and two-region replication support Medium gravity; 5.0 is within one point of a lower-to-middle Medium placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer gives about 60 TB (tens of TB) replicated across two regions, which is a middle placement, possibly nudged low by the 'tens of TB' weaker condition. A score of 5 is within 1 point of either.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 60TB is tens-of-TB (a Weaker condition), pushing placement toward the low end, yet 6.0 sits at the band top in the opposite half.
    - [us.openai.gpt-5.6-terra] PASS: The 60 TB dataset and replication across two regions support a middle-to-upper Medium placement; 6.0 is within one point of that placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states about 60 TB (tens of TB, a Weaker condition) across only two regions, and no tiering or hardcoded paths. Middle moved toward low gives about 4-5, so a 6 is 2 points too high.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 60TB is 'tens of TB' (a Weaker condition) and only two regions, so facts sit low/lower-middle; score 6.0 is the band top, opposite half from the facts.
    - [us.openai.gpt-5.6-terra] PASS: The 60TB dataset and replication across two regions support a mid-to-upper Medium placement; 6.0 is within one point of that placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Only two Medium elements are met (tens of TB, two-region replication), so the row is not fully met and placement is at best middle. About 60 TB is 'tens of TB', a stated Weaker condition, so placement moves toward low (about 4). A 6 is 2 points away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 60TB is 'tens of TB' (a Weaker condition) and only two regions, placing facts low-to-middle; score 6.0 is the band top, opposite half from where the facts sit.
    - [us.openai.gpt-5.6-terra] PASS: The 60TB dataset and replication across two regions support a middle-to-upper Medium placement; 6.0 is within one point of that placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives about 60 TB (tens of TB, a Weaker condition) and two-region replication. That meets only some Medium elements, so placement is middle moved toward low, about 4-5. A score of 6 is the top of the band and 2 points from 4.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — aws-locked-legacy-migration/DPQ_G001@aws — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider aws answer:** 50TB in S3 and RDS across us-east-1 and us-west-2
**AI:** tier Medium, score 5.0 — The answer states 50TB across two AWS regions in S3 and RDS, placing it in the tens-to-hundreds-of-TB range with multi-region replication, meeting multiple Medium-tier signals.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer says data is 'across' us-east-1 and us-west-2 but never states 'replication'; rationale invents 'multi-region replication'.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not state that the regional distribution is replication, so the rationale invents that fact.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the data sits 'across us-east-1 and us-west-2' but never says it is replicated. The rationale's 'multi-region replication' is inferred, and 'tens-to-hundreds-of-TB range' and 'multiple Medium-tier signals' borrow the Severity Test's wording.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer says data is 'across us-east-1 and us-west-2' but never states replication; 'multi-region replication' is invented.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state multi-region replication or that multiple Medium-tier signals are met; it only states 50TB in S3 and RDS across two regions.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims "multi-region replication", but the answer only says the data sits "across us-east-1 and us-west-2" and never mentions replication. It also borrows the Severity Test's "tens-to-hundreds-of-TB" and "multiple Medium-tier signals" wording.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 50TB and the two regions are in the answer; 'multi-region' tracks 'across us-east-1 and us-west-2' with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states "50TB" and two named regions, but it never states that replication occurs between them.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale turns 'across' two regions into 'multi-region replication', a fact the answer does not state. It also borrows the tier's 'tens-to-hundreds-of-TB range' phrase, which the answer does not use.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states data 'across us-east-1 and us-west-2' but never 'replication'; 'multi-region replication' borrows a Severity Test label the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: “multi-region replication” is not stated in the provider response and cannot be inferred from data being across two regions.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'multi-region replication', but the answer only says the data sits 'across us-east-1 and us-west-2' and never mentions replication. The phrase comes from the Severity Test.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer says '50TB in S3 and RDS across us-east-1 and us-west-2' but never says replication; 'multi-region replication' is invented.
    - [us.openai.gpt-5.6-terra] FAIL: "multi-region replication" is an inferred claim not stated verbatim in the provider response.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'multi-region replication', but the answer only says the data is across us-east-1 and us-west-2 and never mentions replication. It also borrows the Severity Test phrase 'tens-to-hundreds-of-TB range'.

---

### DOSSIER — Gravity (provider scores) — Gravity score justified — aws-locked-legacy-migration/DPQ_O001@aws — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider? (concentration risk: False)
**Provider aws answer:** 12 engineers certified here, with expertise spread across the full team rather than concentrated in a few individuals. All CI/CD, monitoring, and security tooling is provider-native, so retraining would be a structured effort but the underlying skills are held broadly across the group.
**AI:** tier Medium, score 4.0 — The answer states 12 engineers certified and all CI/CD, monitoring, and security tooling is provider-native, meeting the Medium tier; expertise spread broadly across the team weakens placement within the band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: All tooling provider-native is a Medium Stronger condition pushing toward the upper band (~5-6); 4.0 sits at the bottom, opposite half from where facts sit, and the 'spread broadly' weakener is a Large-tier condition misapplied to Medium.
    - [us.openai.gpt-5.6-terra] FAIL: Certification, all provider-native operational tooling, and structured retraining support an upper-band Medium placement; 4.0 is too low.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states certification investment (12 engineers) and that all CI/CD, monitoring and security tooling is provider-native. The Medium row's 'stronger' column names all-native tooling, so placement should be middle moved up to high (about 6). A score of 4 is 2 points below that. The AI lowered it using 'spread across the team', which is a Large-tier weaker condition, not a Medium one, and the answer states no vendor-neutral tooling.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The stated Medium Stronger condition (all tooling provider-native) pushes toward high, but the AI placed at band bottom 4.0 citing a weaker that is not a Medium-tier Weaker condition.
    - [us.openai.gpt-5.6-terra] PASS: Provider-native tooling supports movement above the threshold, and 4.0 is within one point of a middle-of-band placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states certification investment (12 engineers certified) and that all CI/CD, monitoring and security tooling is provider-native. That meets two of the row's three criteria, so the base placement is middle. The stated 'all operational tooling is provider-native' is a Stronger condition and moves it toward high, giving about 5-6. Spread-out expertise is not a listed Weaker condition for Medium. A score of 4 is 2 points from 6, and it sits in the low part of the band.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states all tooling provider-native (Medium stronger condition) moving placement toward high (~5-6), but AI put 4.0 at band bottom, citing broadly-spread expertise which is a Large-tier weaker condition, not Medium's; opposite half.
    - [us.openai.gpt-5.6-terra] FAIL: The answer has certifications and all listed operational tooling provider-native; that explicitly strengthens placement within Medium, so 4.0 is too low in the band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states certification investment and that all CI/CD, monitoring and security tooling is provider-native, so two of the row's elements are met and placement starts at middle. The 'all operational tooling is provider-native' Stronger condition then moves it to high (about 6). The AI's 4 is the band's bottom edge and 2 points away. Spread expertise is a Large-tier Weaker condition, not a Medium one, so it should not lower the score.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states all tooling provider-native (a Medium Stronger condition) and no stated Weaker condition, so placement should sit in the band's upper half (~5-6); 4.0 is in the opposite half and 2+ points from justified placement.
    - [us.openai.gpt-5.6-terra] FAIL: The certifications plus all operational tooling being provider-native support an upper-band Medium placement after the stated stronger condition, rather than the low-band score of 4.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states two Medium elements (12 engineers certified, and all CI/CD, monitoring and security tooling provider-native). That puts it at middle, and the stated 'all tooling provider-native' Stronger condition moves it toward high (5-6). The score of 4 is the low edge, 2 points from 6. The 'spread across the team' point is a Large-tier Weaker condition, not a Medium one, so it should not pull the score down.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states all tooling provider-native (a Medium Stronger condition) pushing toward high; 'expertise spread broadly' is a Large-row condition, not a Medium Weaker one, so facts sit in the upper band yet AI placed 4.0 at the floor — opposite half.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states all CI/CD, monitoring, and security tooling is provider-native, a stronger-within-tier condition that supports upper-band Medium placement rather than 4.0.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states certification (12 engineers) and that all CI/CD, monitoring and security tooling is provider-native. 'All tooling provider-native' is a stated Stronger condition, so placement should be middle moved up to high (about 5.5-6). A score of 4 is low and 2 points away. Broad expertise spread is a Large-row Weaker condition, not a Medium one.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — aws-locked-legacy-migration/DPQ_O003@aws — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider? (concentration risk: False)
**Provider aws answer:** The BU keeps a big internal library of CloudFormation modules and reusable stack templates — networking, compute, security baselines, data-pipeline patterns — and all 12 engineers use them. They have got years of deployment know-how baked in using CloudFormation-native bits like nested stacks, custom resources and macros, all tied to the provider's resource schemas, so none of it would carry over to another provider — the modules would have to be written again.
**AI:** tier Large, score 9.0 — The answer states a large internal CloudFormation module library with org-wide adoption by all 12 engineers, using nested stacks, custom resources and macros tied to provider resource schemas, none of which would carry over.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every rationale fact appears verbatim in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: “Org-wide adoption” is an unstated characterization; the answer says only that all 12 engineers use the library.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'org-wide adoption', a phrase borrowed from the Severity Test. The answer only says all 12 engineers use the modules, so the rationale inflates the scope and also swaps 'big' for 'large'.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact in the rationale (library, 12 engineers, nested stacks, custom resources, macros, resource schemas, ground-up recreation) is present in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: “Ground-up recreation” is not stated verbatim in the AWS answer; the answer says the modules “would have to be written again.”
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says "org-wide adoption" and "ground-up recreation", phrases taken from the Severity Test. The answer says only that all 12 engineers use the modules and that they "would have to be written again". "Org-wide" inflates a 12-engineer team.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every rationale claim is in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces "ground-up recreation" although the answer does not use that phrase; it states only that the modules would have to be written again.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the adoption "org-wide" and cites "ground-up recreation", both phrases borrowed from the Severity Test. The answer only says all 12 engineers use the modules and that they would have to be written again, so "org-wide" inflates the degree.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's facts — library, all 12 engineers, nested stacks, custom resources, macros, tied to resource schemas, non-portable — all appear verbatim in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated internal library, all 12 engineers' use, years of know-how, CloudFormation-native features, provider schemas, and lack of portability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says "org-wide adoption", a phrase borrowed from the Severity Test. The answer only says all 12 engineers use the modules, so the phrase inflates the scope. It also calls the library "large" where the answer says "big".
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every rationale fact appears in the answer; 'org-wide adoption' fairly restates 'all 12 engineers use them', no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: "Org-wide adoption" is not stated in the provider answer; it says all 12 engineers use the library.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says "org-wide adoption", a phrase from the Severity Test. The answer only says all 12 engineers use the modules, so the phrase inflates the scope. It also writes "large" where the answer says "big".

---

### DOSSIER — Gravity (provider scores) — Gravity score justified — cost-arbitrage-portable/DPQ_C004@gcp — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include components which qualify for discount programs which a provider offers? (concentration risk: False)
**Provider gcp answer:** the burst rendering tier qualifies for this provider's preemptible/spot and sustained-use discount model, which materially lowers unit cost for this interruptible batch compute compared with on-demand elsewhere; this discount program is the specific pricing advantage the FinOps team wants to exploit.
**AI:** tier Small, score 3.0 — The answer states spot/preemptible and sustained-use discounts apply with no contractual obligation mentioned, meeting the Small threshold; the FinOps team actively targets this advantage, strengthening placement within the band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Facts meet only the Small threshold (spot/preemptible, usage-based discounts) with no Stronger condition stated; placement is low, so 3.0 (top of 1-3) sits in the opposite half of the band.
    - [us.openai.gpt-5.6-terra] FAIL: Spot/preemptible and sustained-use discounts meet only the Small threshold, with no stated return-window condition to move placement upward; 3.0 is in the opposite half of the band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer only shows spot/preemptible and sustained-use discounts, which meets the Small threshold and nothing more. That is low placement (about 1). The FinOps team's interest is not a Stronger condition, so 3 at the top of the band is 2 points too high.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Facts meet only the Small threshold with no stated Stronger condition; score 3.0 is the top (high) of the 1-3 band, opposite half from the low/middle placement the facts warrant.
    - [us.openai.gpt-5.6-terra] FAIL: Spot/preemptible and sustained-use discounts meet the Small threshold, but no stated stronger-within-tier condition supports a high-end score of 3.0.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spot/preemptible and sustained-use discounts, which is the bare Small threshold, so placement is low (about 1, at most 2). A score of 3 is the top of the band. The FinOps team's wish to exploit the discount is not a Stronger condition for Small, so it cannot raise the placement.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Spot/preemptible and sustained-use discounts with no commitment sit low-to-mid in Small; 2.0 is within one point of the placement.
    - [us.openai.gpt-5.6-terra] PASS: Spot/preemptible pricing supports Small; score 2.0 is at most one point above the low-end placement and remains reasonable within the band.
    - [us.anthropic.claude-sonnet-5-5] PASS: Spot/preemptible and sustained-use discounts meet only the Small threshold, so placement is low (about 1) or at most middle (2). The score of 2 is within 1 point of that placement.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states spot/preemptible with no contract (meets Small threshold, no commitments) which sits low; 'FinOps wants to exploit' is not a Stronger condition, so a top-of-band 3.0 is 2+ points above a low placement.
    - [us.openai.gpt-5.6-terra] FAIL: Spot/preemptible and sustained-use discounts meet the Small threshold, but no stated stronger-within-tier condition supports the upper-band score of 3.0.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer meets only the Small threshold (spot/preemptible and sustained-use discounts). It states no Stronger condition such as a closing return window, so placement is low (about 1). A score of 3 is the band top and 2 points away. The FinOps team's interest is not a Stronger condition.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Spot/preemptible and sustained-use discounts have no contractual obligation and 'no commitments at all' is a Weaker condition pushing toward the band's low end, yet the AI picked 3.0 (top); facts sit at or below the middle, so 3.0 is in the opposite half.
    - [us.openai.gpt-5.6-terra] FAIL: Spot/preemptible pricing meets the Small threshold, but no stated stronger-within-tier condition supports the upper-band score of 3.0.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spot/preemptible and sustained-use discounts, which meet the Small threshold and nothing more. That places it low (about 1, at most 2). It states no Stronger condition such as a closing return window, and the FinOps team's interest is not one. A 3 is the top of the band and is 2 points above low placement.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — cost-arbitrage-portable/DPQ_C007@aws — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components? (concentration risk: False)
**Provider aws answer:** the organisation currently holds an AWS Compute Savings Plan commitment that this workload's steady-state transcoding tier consumes; there is roughly 14 months left on the commitment.
**AI:** tier Large, score 8.0 — The answer names AWS, identifies an active Compute Savings Plan consumed by this workload, and states roughly 14 months remaining, satisfying all three Large-tier resolution criteria.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale claims all three Large criteria met, but the answer states no commitment value (criterion 2 requires value and term), asserting a fact absent from the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that the answer satisfies all three Large-tier resolution criteria is unsupported because the response does not state the remaining obligation's value.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer satisfies "all three Large-tier resolution criteria", a phrase borrowed from the Severity Test. The answer states no remaining obligation value, so the claim overstates it.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale claims the answer satisfies all three Large criteria, but criterion 2 requires the obligation's value and the answer states no value, only the ~14 month term.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims all three Large resolution criteria are met, but the answer gives no remaining obligation value and does not explicitly describe the commitment as irrevocable.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer satisfies 'all three Large resolution criteria'. That phrase comes from the Severity Test, and the answer states no commitment value, so criterion 2 is not fully met. This is a borrowed label and an overstatement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale claims 'all three Large resolution criteria' met, but criterion 2 requires value AND term and the answer states no dollar value, overstating the answer by borrowing the criteria label.
    - [us.openai.gpt-5.6-terra] FAIL: Although the cited commitment and 14-month term appear in the response, the rationale incorrectly says all three Large resolution criteria are satisfied when no remaining obligation value is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer satisfies "all three Large resolution criteria", a phrase borrowed from the Severity Test. The answer states no value for the remaining obligation, so that claim overstates what the answer says.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale claims 'all three Large-tier resolution criteria' are satisfied, but the answer states no dollar value for the obligation, so criterion (2) is not met.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says all three Large-tier resolution criteria are satisfied, but the response does not provide a remaining commitment value.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer satisfies all three Large-tier resolution criteria, a phrase borrowed from the tier criteria. The answer gives no value for the remaining obligation, so this overstates what it states.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Claims 'all three Large resolution criteria' met, but criterion (2) requires a dollar value and the answer states only the remaining term, no value.
    - [us.openai.gpt-5.6-terra] FAIL: Although the cited AWS plan and 14-month term are stated, the rationale claims all three Large criteria are met despite no commitment value being stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer satisfies 'all three Large resolution criteria', a phrase borrowed from the Severity Test. The answer states no remaining obligation value, so the claim overstates it.

---

### DOSSIER — Gravity (provider scores) — Gravity score justified — cost-driven-multi-commit/DPQ_G001@aws — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider aws answer:** 5TB in RDS
**AI:** tier Small, score 3.0 — The answer states 5TB in RDS, a modest volume at the upper end of the Small tier; larger than Azure's 3TB and GCP's 2TB, placing it higher within the band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 5TB is the largest among same-tier peers, justifying the upper end of the 1-3 Small band at 3.0.
    - [us.openai.gpt-5.6-terra] FAIL: 5TB meets only the Small-tier under-10TB threshold, with no stated ongoing cross-provider reads or other stronger condition, so it sits low rather than at 3.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives only 5TB in RDS, which meets just the under-~10TB threshold with no stronger condition stated. That places it low (about 1), so a score of 3 is two points too high.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 5TB is largest among same-tier; upper band score 3.0 fits within-band placement.
    - [us.openai.gpt-5.6-terra] FAIL: 5TB meets only the Small-tier under-10TB threshold, with no stated stronger condition, so it sits low rather than at score 3.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only 5TB in RDS, which meets just the Small threshold (under ~10TB) and no Stronger condition. That places it low, near 1. A score of 3 is two points away and sits in the top of the band.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 5TB is largest among same-tier providers, so upper end (3.0) is sensibly placed within Small band 1-3.
    - [us.openai.gpt-5.6-terra] FAIL: 5TB meets only the Small-tier under-10TB threshold, with no stated ongoing cross-provider reads or other stronger condition, so it sits low rather than at 3.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only 5TB in RDS, which meets just the Small threshold (under ~10TB). It names no Stronger condition, so placement is low (about 1). A score of 3 is 2 points away.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 5TB is the largest volume among same-tier providers, so upper band score 3.0 is well placed.
    - [us.openai.gpt-5.6-terra] FAIL: 5TB meets only the Small-tier volume threshold, with no stated stronger condition, so it sits at the low end rather than score 3.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives only 5TB in RDS, which meets just the Small threshold (under ~10TB). It states no Stronger condition, so placement is low (about 1). A score of 3 is the band top, 2 points away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Only the volume threshold holds (one signal, no stated Stronger condition), so placement is low per 2.14; score 3.0 sits at the band top, 2 points from a low placement.
    - [us.openai.gpt-5.6-terra] FAIL: 5TB meets only the Small-tier volume threshold, with no stated ongoing cross-provider reads or other stronger condition, so it sits low rather than at 3.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives only 5TB in RDS, which meets just the Small threshold (under ~10TB). It states no Stronger condition such as ongoing cross-provider reads. Placement should be low to middle (1-2), so a 3 is 2 points high.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — gcp-ml-data-gravity/DPQ_D007@gcp — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does a provider offer unique marketplace capabilities that align with the workload's goals? (concentration risk: False)
**Provider gcp answer:** We use Cloud Endpoints for the model-serving APIs, and it's deployed straight as a native service — we didn't procure it through the marketplace, and the workload doesn't really lean on the marketplace at all. Cloud Endpoints is just the built-in API management layer, so any marketplace line item would be a billing convenience if anything. The same API-gateway function could be stood up through the provider's direct services or other tooling without having to renegotiate anything with the marketplace or an ISV.
**AI:** tier Small, score 1.0 — The answer states the workload does not lean on the marketplace at all, Cloud Endpoints was not procured through it, and any marketplace line item would be billing convenience only, with no ISV or committed-spend coupling.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Each rationale claim (no lean on marketplace, not procured through it, billing convenience, no ISV/renegotiation) is in GCP's answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports the statements about Cloud Endpoints, marketplace non-procurement, and billing convenience, but does not explicitly state that committed-spend coupling is absent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'no ISV or committed-spend coupling'. The answer never mentions committed spend, so that term is borrowed from the Severity Test. The rationale also states an absence as a fact rather than attributing it to the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's facts (not procured via marketplace, doesn't lean on it, billing convenience, no renegotiation) all appear in gcp's answer.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that there is no committed-spend coupling is not stated in the answer; it is inferred from the absence of marketplace reliance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says there is no 'committed-spend coupling', but the answer never mentions committed spend. That wording comes from the Severity Test, and the rationale asserts the absence as a fact. The other claims (not procured through the marketplace, billing convenience, no ISV renegotiation) are in the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Each claim (no lean on marketplace, not procured, billing convenience, no renegotiation with ISV) tracks the answer's own wording.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's claim of no committed-spend coupling is not stated in the provider response.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer shows no 'committed-spend' coupling, but the answer never mentions committed spend; the phrase comes from the Severity Test. It also hardens 'billing convenience if anything' into 'billing convenience only'.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every claim (not procured, billing convenience, no ISV/renegotiation) is grounded in GCP's answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The claim of no committed-spend coupling is not stated in the provider's answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Committed-spend' is not in the answer, and the rationale asserts the absence of coupling as a fact about the workload. The answer only says nothing needs renegotiating with the marketplace or an ISV. The rationale also adds 'only' to 'billing convenience'.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every claim — no lean on marketplace, not procured through it, billing convenience — appears verbatim in gcp's answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's claim of "no ISV or committed-spend coupling" is not fully stated in the answer, which does not mention committed spend.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says there is 'no ISV or committed-spend coupling'. The answer never mentions committed spend; that phrase comes from the Severity Test. It also hardens 'billing convenience if anything' into 'billing convenience only'.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — gcp-ml-data-gravity/DPQ_G001@gcp — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** 2PB in BigQuery, 500TB in Cloud Storage for training data
**AI:** tier Large, score 10.0 — The answer states 2PB in BigQuery and 500TB in Cloud Storage — petabyte-scale data with a data warehouse (BigQuery) querying it, meeting multiple Large-tier elements together.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 2PB in BigQuery and 500TB in Cloud Storage appear verbatim; BigQuery-as-warehouse and petabyte-scale are fairly drawn from the answer's own words.
    - [us.openai.gpt-5.6-terra] FAIL: The response says only "2PB in BigQuery, 500TB in Cloud Storage for training data"; it does not state that BigQuery is querying the data or that multiple Large-tier elements are met.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says BigQuery is a data warehouse 'querying it', but the answer never states continuous querying. It also claims 'multiple Large-tier elements together', which is inferred, and it borrows the label 'petabyte-scale' from the Severity Test instead of using the answer's own '2PB'.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites 2PB in BigQuery and 500TB in Cloud Storage, both verbatim in the answer; 'petabyte-scale' is accurate for 2PB.
    - [us.openai.gpt-5.6-terra] FAIL: The response says "2PB in BigQuery" but does not state that BigQuery is querying the data, so the rationale invents that dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says a data warehouse (BigQuery) is 'querying it' and that 'multiple Large-tier elements' are met. The answer states only data sizes in BigQuery and Cloud Storage, not querying activity. It also borrows 'petabyte-scale' and the element framing from the Severity Test.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's figures (2PB BigQuery, 500TB Cloud Storage) and BigQuery as warehouse all appear verbatim in the answer; no invented facts.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents that BigQuery is querying the data and therefore claims multiple Large-tier elements; the answer only states that 2PB is in BigQuery and 500TB is in Cloud Storage.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says BigQuery is a data warehouse 'querying it' and that 'multiple Large-tier elements' are met together. The answer never states querying or governance. It also borrows the Severity Test label 'petabyte-scale', which the answer does not use.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites 2PB in BigQuery and 500TB in Cloud Storage verbatim from the answer; 'petabyte-scale' is accurate for 2PB and BigQuery is a warehouse.
    - [us.openai.gpt-5.6-terra] FAIL: While the stated volumes and locations are present, the response does not say that BigQuery is querying the data or that multiple Large-tier elements apply.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says BigQuery is 'querying it' and that 'multiple Large-tier elements' are met together, but the answer states no query activity, governance or catalog setup. It also borrows the label 'petabyte-scale' from the Severity Test when the answer says only '2PB'.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 2PB, BigQuery and 500TB Cloud Storage all appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The response states data is in BigQuery and Cloud Storage, but does not state that BigQuery is querying it.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says BigQuery is 'querying it' and that 'multiple Large-tier elements' are met together. The answer states no querying activity, only data location, and 'petabyte-scale' is the Severity Test's label, not the answer's wording.

---

### DOSSIER — Gravity (provider scores) — Gravity score justified — hybrid-on-prem-aws/DPQ_D004@aws — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does a provider offer solution accelerators such as reference patterns, reusable code, tooling, or best practices frameworks which would be costly or time consuming to recreate in another provider? (concentration risk: False)
**Provider aws answer:** We stood the workload up from the provider's Industrial IoT reference architectures — the ones that wire Greengrass, IoT Core, Timestream and SageMaker into validated edge-to-cloud patterns — and used the Well-Architected reviews (IoT and Machine Learning lenses) as design guidance, with the Outposts build following the provider's published low-latency hybrid-compute patterns. That's as far as it went, though: there's no accumulated assessment data or custom landing zone riding on top. The team knows these patterns — edge ingestion, time-series storage, ML inference — in their own right, so reproducing them elsewhere is a matter of remapping to the equivalent services.
**AI:** tier Medium, score 4.0 — The answer names provider reference architectures wiring multiple provider-specific services used for initial deployment, but states no accumulated assessment data or custom landing zone, and the team can reproduce patterns by remapping to equivalents.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Medium tier met with reference architectures and named services, but weaker condition (team understands patterns independently, reproducible by remapping) places it low in band 4-6; score 4.0 fits.
    - [us.openai.gpt-5.6-terra] FAIL: The answer meets all Medium-row elements through reference architectures, named integrated services, and independently understood standard patterns, placing it in the upper part of the 4–6 band rather than at 4.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer meets all three Medium elements: reference architectures used for the initial deployment, named services (Greengrass, IoT Core, Timestream, SageMaker), and standard patterns the team understands independently. That puts placement at high (about 6), and a score of 4.0 sits at the low edge, 2 points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All Medium elements met with no stated Stronger/Weaker condition gives middle placement (~5); 4.0 is within 1 point and in the lower-middle of the 4-6 band.
    - [us.openai.gpt-5.6-terra] FAIL: The answer meets all Medium resolution elements—reference architectures, named integrated services, and independently understood standard patterns—so it sits high in the 4-6 band rather than at 4.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer meets all three Medium elements: reference architectures used, services named (Greengrass, IoT Core, Timestream, SageMaker), and standard patterns the team understands independently. That makes placement high, about 6. No Weaker condition applies, since several architectures are cited rather than one template. A score of 4.0 is 2 points below that.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer describes remappable patterns with no accumulated state, placing it at the low end; 4.0 is bottom of the 4-6 band and within 1 of my placement.
    - [us.openai.gpt-5.6-terra] FAIL: The answer meets all Medium-row elements—reference architectures, named integrated services, and independently understood transferable patterns—placing it high in the 4–6 band rather than at 4.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer meets all three Medium elements: it names reference architectures, names the integrated services (Greengrass, IoT Core, Timestream, SageMaker), and says the team understands the patterns independently. That places it high (about 5-6), and no Weaker condition is stated, so 4.0 is two points low.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Medium band 4-6; answer names reference architectures and specific services but states no accumulated data and team knows patterns independently (weaker: one template followed/standard patterns), placing it low in band — score 4.0 fits.
    - [us.openai.gpt-5.6-terra] FAIL: The answer meets all Medium resolution elements—reference architectures, named integrated services, and independently understood reproducible patterns—so it sits high in the 4-6 band rather than at 4.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer meets all three Medium elements: reference architectures used for deployment, named services (Greengrass, IoT Core, Timestream, SageMaker), and standard patterns the team understands independently. That puts placement at high, about 6. A score of 4.0 is the bottom of the band and 2 points off. The answer states no Weaker condition such as a single template followed closely.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Medium facts sit low (no accumulated state, patterns remappable); score 4.0 at band bottom matches low placement.
    - [us.openai.gpt-5.6-terra] FAIL: The answer meets all Medium resolution elements—reference architectures, integrated named services, and independently understood transferable patterns—so it sits high in the 4-6 band rather than at 4.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer meets all three Medium elements: reference architectures used, named services (Greengrass, IoT Core, Timestream, SageMaker), and standard patterns the team knows independently. That is high placement (about 5-6). No stated Weaker condition applies, since several architectures are cited rather than one template. A score of 4.0 sits at the bottom of the band, 2 points from 6.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — media-analytics-colo-exit/DPQ_C004@gcp — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include components which qualify for discount programs which a provider offers? (concentration risk: False)
**Provider gcp answer:** Here the workload picks up automatic sustained-use discounts on long-running compute — no sign-up, no commitment — and the migration proposal adds a one-year spend-based committed-use discount. That commitment is against eligible compute spend across machine families rather than tied to one machine type, and there is no exchange or conversion step; the term is under twelve months.
**AI:** tier Medium, score 5.0 — The answer states a one-year committed-use discount under twelve months, flexible across machine families, with no exchange step — meeting Medium but without lock to instance family or region, placing it in the lower-middle of the band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'without lock to instance family or region' states an absence (region) not in the answer and echoes the Severity Test criterion.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that the commitment is not locked to a region is not stated in the GCP response and therefore adds an unsupported absence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The 'or region' claim is not in the GCP answer. It asserts an absence of lock-in as a fact about the workload, which the rules forbid.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'without lock to instance family or region' as a fact, borrowing the Stronger-column criterion and an absence (region) not stated in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The one-year committed-use discount, under-twelve-month term, coverage across machine families, and no exchange step are all stated in the GCP answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The entry mentions machine families but never region, so the region claim is not in the answer. The rationale also asserts an absence of lock-in as a fact about the workload.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: GCP answer never mentions region; 'without lock to instance family or region' asserts an unstated absence lifted from the Severity Test criteria.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents the claim that there is no lock to region; the answer states flexibility across machine families but gives no regional fact.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the commitment is 'without lock to instance family or region'. The answer says nothing about region, and the phrase borrows the Severity Test's Stronger-condition wording. That asserts an absence as fact.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'without lock to instance family or region' asserts an absence (region) not stated and borrows the Stronger criterion's phrasing.
    - [us.openai.gpt-5.6-terra] FAIL: The assertion that there is no lock to region is not supported by the GCP response, which does not address regions.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts there is no lock to region, which the answer does not state (it says only 'rather than tied to one machine type'). It also asserts an absence as a fact instead of attributing it to the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'without lock to instance family or region' but GCP's answer mentions only machine type, not region, borrowing the tier criterion.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that there is no lock to a region is not supported by the GCP answer, which discusses machine families but not regions.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The 'without lock to ... region' claim is inferred, not stated in the answer. It also borrows the Severity Test's stronger-condition wording and asserts an absence as a fact, which rule 2.18 forbids.

---

### DOSSIER — Gravity (provider scores) — Own-provider facts only — media-analytics-colo-exit/DPQ_C004@gcp — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include components which qualify for discount programs which a provider offers? (concentration risk: False)
**Provider gcp answer:** Here the workload picks up automatic sustained-use discounts on long-running compute — no sign-up, no commitment — and the migration proposal adds a one-year spend-based committed-use discount. That commitment is against eligible compute spend across machine families rather than tied to one machine type, and there is no exchange or conversion step; the term is under twelve months.
**AI:** tier Medium, score 5.0 — The answer states a one-year committed-use discount under twelve months, flexible across machine families, with no exchange step — meeting Medium but without lock to instance family or region, placing it in the lower-middle of the band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'without lock to instance family or region' — region absence not in the answer and borrows the Stronger-column phrasing.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts no lock to a region, but GCP's response discusses machine families and machine types only, not regions.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the commitment is 'without lock to instance family or region', but the GCP entry says nothing about region. That is a claim about this provider that its entry does not contain.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: GCP's own entry supports Medium and a mid-band score without relying on AWS's facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale rests solely on GCP's stated committed-use discount, term, machine-family coverage, and lack of exchange step.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'without lock to instance family or region'. The entry says nothing about region, and the phrase echoes the Severity Test's 'locked to instance family and region' wording rather than GCP's own facts.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'without lock to instance family or region', borrowing the Severity Test's Stronger criterion and an absence not stated in the GCP answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts that the discount lacks a lock to region, but the GCP answer does not state anything about regional locking or flexibility.
    - [us.anthropic.claude-sonnet-5-5] PASS: The GCP entry on its own supports Medium and a score of 5. The rationale does not argue the tier from AWS or compare with any provider.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Tier and score rest on GCP's own committed-use discount facts.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims the discount lacks a lock to region, but GCP's answer states flexibility across machine families and does not state any regional flexibility.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'without lock to instance family or region'. The answer never mentions region, and the phrasing echoes the Severity Test's wording rather than this provider's entry.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Score rests on GCP's own facts and tier is supported by its own entry.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale adds that the discount is not locked to a region, but the GCP response does not state any region-related flexibility.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the commitment is 'without lock to instance family or region'. The GCP entry never mentions region, so that part is not in this provider's entry.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — media-analytics-colo-exit/DPQ_G001@on-premises — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider on-premises answer:** About 300 TB of historical event data currently sits in the ageing on-prem Hadoop cluster, but the estate is being decommissioned at the colocation exit rather than moved. Only around 8 TB of current-quarter aggregated tables will be carried forward to the target; the remaining history is being archived to cold object storage or deleted under existing retention rules and will not migrate with the workload. The retained working set is accessed in periodic batch rather than continuously, so the data that actually follows the workload is modest and tolerant of a one-off transfer.
**AI:** tier Small, score 1.0 — The answer states only ~8 TB of working data follows the workload, accessed in periodic batch, and describes it as tolerant of a one-off transfer — meeting the Small tier threshold with no ongoing cross-provider reads.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'no ongoing cross-provider reads' as a workload fact, borrowing the Stronger-condition phrasing and stating an absence not attributed to the answer (which says periodic batch/one-off).
    - [us.openai.gpt-5.6-terra] FAIL: “No ongoing cross-provider reads” is an unstated absence rather than a fact contained in the provider answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The ~8 TB, periodic batch and one-off transfer facts are in the answer. But 'no ongoing cross-provider reads' states an absence as fact, and the answer never says it; the wording comes from the Severity Test.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'no ongoing cross-provider reads' as a workload fact — an unattributed absence borrowing the tier's Stronger condition, not stated by the answer.
    - [us.openai.gpt-5.6-terra] FAIL: It does not quote the figure exactly and adds an unsupported absence of ongoing cross-provider reads.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'no ongoing cross-provider reads' as a fact, but the answer never states that. It is an inferred absence not attributed to the answer. The other figures (~8 TB, periodic batch, one-off transfer) match the entry.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All facts (~8 TB, periodic batch, tolerant of one-off transfer) appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale’s claim of “no ongoing cross-provider reads” is not stated in the answer; it only says the retained data is accessed in periodic batch and is tolerant of a one-off transfer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'no ongoing cross-provider reads', which the answer never states. It asserts an absence as a fact about the workload, which rule 2.18 forbids. The other figures (~8 TB, periodic batch, one-off transfer) are accurate.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'no ongoing cross-provider reads' asserts an absence not stated by the answer and borrows the Severity Test's Stronger-column phrase, not a fact in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: “No ongoing cross-provider reads” is not stated in the answer, and the rationale does not reproduce the stated figure “around 8 TB” exactly.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The ~8 TB, periodic batch and one-off transfer facts are faithful. But 'no ongoing cross-provider reads' is not in the answer. It is an inferred absence stated as fact, and it echoes the Severity Test's Stronger wording.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: ~8 TB, periodic batch and one-off transfer all appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts there are "no ongoing cross-provider reads," but the provider response does not state that fact; it states periodic batch access and tolerance of a one-off transfer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'no ongoing cross-provider reads', which the answer never states. It only says the data is modest and tolerant of a one-off transfer. This is an inferred absence asserted as fact, which rule 2.18 forbids.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — on-prem-legacy-migration/DPQ_O003@on-premises — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider? (concentration risk: False)
**Provider on-premises answer:** extensive Ansible playbooks and custom deployment scripts for bare-metal servers
**AI:** tier Small, score 2.0 — The answer names Ansible, a multi-provider IaC tool, with custom deployment scripts for bare-metal servers, meeting the Small tier; the answer states no scale indicators such as module counts or org-wide adoption.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Ansible and deployment scripts are in the answer; the missing scale indicators are attributed to the answer, not asserted as workload fact.
    - [us.openai.gpt-5.6-terra] FAIL: It invents the claim that the answer states no scale indicators such as module counts or org-wide adoption.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer states no scale indicators, but the answer calls the playbooks 'extensive'. It also labels Ansible a 'multi-provider IaC tool', a phrase from the Severity Test that the answer does not use.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Ansible and bare-metal deployment scripts appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states Ansible playbooks and custom bare-metal scripts, but does not state that only resource-level definitions require rewriting.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls Ansible 'a multi-provider IaC tool' and says 'only resource-level definitions tied to one environment'. The answer states neither claim. The wording is borrowed from the Severity Test's Small row, which rule 2.18 forbids, and it adds an inference about the workload.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact (Ansible, custom deployment scripts, bare-metal) appears in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only “extensive Ansible playbooks and custom deployment scripts for bare-metal servers,” not that Ansible is multi-provider or that the tooling is provider-independent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls Ansible 'a multi-provider IaC tool' and cites 'a provider-independent orchestration tool'. The answer says neither; both phrases come from the Severity Test criteria, which rule 2.18 forbids borrowing.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale borrows Severity Test phrases 'many modules' and 'org-wide adoption' the answer never states, asserting absent scale indicators not in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that Ansible is a multi-provider IaC tool is not stated in the provider's answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: Ansible, custom deployment scripts and bare-metal servers are all in the answer. The absence of many modules or org-wide adoption is attributed to the answer, which does not state them. Calling Ansible multi-provider is a tier classification, not an invented fact. The rationale does omit the word 'extensive', which is a minor weakness.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quote is verbatim and no figures are invented; the multi-provider characterization matches the Small tier's own criterion.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only extensive Ansible playbooks and custom bare-metal deployment scripts; it does not state Ansible's portability or the scope of rewriting required.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claims that Ansible is a multi-provider tool and that only resource-level definitions would need rewriting are not in the answer. They come from the Severity Test's wording and outside knowledge, which rule 2.18 forbids.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — payments-dora-exit-plan/DPQ_D001@azure — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider? (concentration risk: False)
**Provider azure answer:** Card authorisation is logged as a critical or important function in the firm's DORA register, and the board-approved exit strategy names this provider as the alternative for the standby path; the supervisor was told about that arrangement at the annual ICT third-party review. We are building the exit's resilience evidence — control mapping, exit-test plans, attestation scope — against this provider's control set because it is the named target. None of this is because the rules force this provider, though: the attestations the standby leans on (ISO 27001, SOC 2 Type II, PCI DSS Level 1) are held to the same scope on our other provider too for the services we use, so either one could be the exit target.
**AI:** tier Small, score 2.0 — The answer states the certifications (ISO 27001, SOC 2 Type II, PCI DSS Level 1) are held equivalently on the other provider too, so no re-qualification effort is needed to move.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The named certifications and the same-scope-on-other-provider claim are all stated verbatim in azure's answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The response states equivalent certification scope and that either provider could be the exit target, but it does not state that no re-qualification effort is needed.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'No re-qualification effort is needed to move' is not stated in the answer. It is borrowed from the Small tier's wording, and it asserts an absence as a fact. The answer says the firm is building exit evidence against this provider's control set.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Certifications, equivalent scope, and the 'rules do not force this provider' point are all stated in the answer and attributed to it; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: “No re-qualification effort is needed” is not stated in the provider response; it is an inference from equivalent certification scope and exit-target flexibility.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'no re-qualification effort is needed', which the answer never states. The phrase comes from the Severity Test, and the answer says evidence is being built against this provider's control set.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Certs and 'same scope on the other provider' are in the answer; the no-re-qualification point tracks the answer's 'either one could be the exit target'.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that no re-qualification effort is needed to move is not stated in the provider response.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claim that no re-qualification effort is needed to move is not in the answer, which says the firm is building exit evidence against this provider's control set. The phrase comes from the Severity Test's Small row, not from the answer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The certifications and their equivalent scope on the other provider are stated in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The certifications are stated as equivalent, but the answer does not say that moving requires no re-qualification effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "No re-qualification effort is needed to move" is not in the answer. It is wording borrowed from the Severity Test's Small row, and it sits awkwardly with the answer's statement that exit-resilience evidence is being built against this provider's control set.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both cited facts (equivalent certifications on other provider; no rules force this provider) appear verbatim in azure's answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully reflects the response's named certifications, same-scope availability on the other provider, and statement that rules do not force this provider.
    - [us.anthropic.claude-sonnet-5-5] PASS: The certifications named and the statements that they are held equivalently on the other provider and that no rule forces this provider all match the answer. Nothing is invented or misquoted.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — post-merger-aws-azure/DPQ_C007@azure — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components? (concentration risk: False)
**Provider azure answer:** the acquired business is on a multi-year committed-spend deal with this provider with about two years left, and this order-management workload's spend counts towards it. It's a non-cancellable enterprise minimum-spend contract — come in under and you pay the shortfall — so moving the workload to another provider would mean paying out the rest of this commitment on top of the new provider's bill for the full remaining term.
**AI:** tier Large, score 10.0 — The answer states a non-cancellable enterprise minimum-spend contract with ~2 years remaining, shortfall penalties, and this workload's spend counting toward it, meeting all Large-tier elements.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every rationale fact appears in the answer; '~2 years' matches 'about two years left', shortfall and non-cancellable minimum-spend stated verbatim in substance.
    - [us.openai.gpt-5.6-terra] FAIL: Although the cited contract facts are faithful, the rationale says the answer meets all Large-tier elements even though it does not state the commitment’s remaining dollar value or the workload’s significant share of it.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all Large-tier elements", which borrows the tier's criteria wording. The answer states no remaining obligation value or workload share, so that claim is overstated. It also says "shortfall penalties" where the answer says "pay the shortfall".
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'all Large-tier elements' met, but the answer states no dollar value for the obligation, so the criteria-label claim is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims the answer meets all Large-tier elements, but the answer does not state the remaining commitment value or that this workload is a significant share of committed spend.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all Large-tier elements", which borrows the tier criteria's wording. The answer states no remaining obligation value, so the claim is inaccurate. "Shortfall penalties" also paraphrases "you pay the shortfall".
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts appear verbatim in the answer with no invented or misquoted figures; no dollar value is fabricated.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately paraphrases the answer’s about-two-years remaining term, non-cancellable minimum-spend contract, shortfall obligation, and workload spend counting toward the commitment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all Large-tier elements". The answer states no remaining obligation value, and it does not say how large a share of the commitment this workload is. This borrows the tier criteria and overstates the facts (rule 2.18).
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Non-cancellable minimum-spend, ~2 years, shortfall penalties and workload spend counting toward it are all in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: Although the cited contract facts are faithful, the rationale’s assertion that the answer meets all Large-tier elements is unsupported: the answer does not state a commitment value, significant workload share, or all exit-mechanism facts.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all Large-tier elements", which borrows the tier's criteria label. The answer gives no value for the remaining obligation, so that claim is unsupported. "Shortfall penalties" also slightly overstates "you pay the shortfall".
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every cited fact (non-cancellable minimum-spend, ~2 years, shortfall, workload spend counting toward it) appears verbatim in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: Although its cited contract facts are stated, the rationale inaccurately asserts that they meet all Large-tier elements despite the answer providing no commitment value.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all Large-tier elements". That wording comes from the tier criteria, and the answer states no value for the remaining obligation. It also turns "pay the shortfall" into "shortfall penalties", which is a mild stretch.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — public-sector-sovereign-case-management/DPQ_G001@on-premises — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider on-premises answer:** About 40 TB of citizen case files, scanned documents and case history sits on-premises on the agency's own storage arrays and relational case database, read and written by case workers through the working day. It's the live system of record, so the whole 40 TB moves to whichever cloud is chosen, and the retention and lifecycle tiering on it would be set up again on the target.
**AI:** tier Medium, score 5.0 — The answer states 40 TB read and written continuously as the live system of record — tens-of-TB range with active daily access, but the answer states the whole dataset moves to whichever cloud is chosen.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact (40 TB, read/written daily, live system of record, whole dataset moves) appears in the answer and the migration claim is attributed to it.
    - [us.openai.gpt-5.6-terra] FAIL: “Continuously” is not stated in the answer and overstates the described access pattern of use through the working day.
    - [us.anthropic.claude-sonnet-5-5] PASS: 40 TB, live system of record, and the whole dataset moving are all in the answer. 'Continuously' is a mild paraphrase of 'through the working day' and does not materially distort it.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts appear in the answer; no invented or misquoted figures, 40 TB and daily read/write accurately reflected.
    - [us.openai.gpt-5.6-terra] FAIL: It invents "continuously"; the provider response does not state continuous reads and writes.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the data is 'read and written continuously', but the answer says 'through the working day'. That inflates the degree of access, which rule 2.18 forbids.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 40 TB, read/written daily, live system of record and the whole 40 TB moving are all in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the data is read and written "continuously," but the answer states it is read and written "through the working day."
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'read and written continuously', but the answer says only 'through the working day'. That overstates the access frequency, which rule 2.18 forbids.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's facts all appear in the answer; tens-of-TB and lifecycle rebuilding are accurate, no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: “Continuously” is not stated in the provider answer and overstates the answer's wording that access occurs through the working day.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the data is 'read and written continuously', but the answer says only 'through the working day'. 'Continuously' inflates the degree of access and echoes the Large-tier criterion wording.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 40 TB, continuous read/write, and whole data moving to chosen cloud all appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says case workers access it “through the working day,” not continuously, and it does not state that there is no exclusive lock-in.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer states the data is read and written 'continuously', but the answer says 'through the working day'. It also concludes 'no exclusive lock-in', which the answer never states and which asserts an absence as a fact.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — retail-personalisation-on-bigquery/DPQ_C004@azure — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include components which qualify for discount programs which a provider offers? (concentration risk: False)
**Provider azure answer:** The retailer's corporate Enterprise Agreement carries negotiated discounts and savings-plan-style rates here that would apply automatically to the personalisation workload if it ran on the corporate cloud. They're usage-based discounts sitting on the EA, not a commitment tied to this workload, but they do improve the economics here, so a straight cost comparison with the provider the platform runs on today isn't like-for-like.
**AI:** tier Medium, score 5.0 — The answer states usage-based EA discounts apply automatically with no workload-specific commitment, creating an asymmetric cost comparison but no lock-in, placing this in the middle of the Medium band.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Usage-based discounts, automatic application, no workload-tied commitment and asymmetric comparison all appear in azure's answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's "no lock-in" claim is not stated in the Azure response and is an unsupported absence inference.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says "no lock-in" as a flat conclusion. The answer says only that the discounts are not a commitment tied to this workload, so this absence is inferred and not attributed to the answer. "Asymmetric" is also wording borrowed from the Severity Test.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Facts match the answer; 'not a commitment tied to this workload' supports 'no lock-in' and the asymmetric comparison, no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says the discount is not tied to this workload, but it does not state that there is no lock-in.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts "no lock-in" as a fact about the workload, which the answer never says; the answer says only that the discounts are not a commitment tied to this workload. "Asymmetric" is also wording borrowed from the Severity Test.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites EA usage-based discounts, no workload commitment and asymmetric comparison, all present in azure's answer.
    - [us.openai.gpt-5.6-terra] FAIL: “No lock-in” is not stated in the Azure answer and is broader than the stated lack of a workload-specific commitment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts "no lock-in" as a fact about the workload, which the answer never states and the rules forbid. It also borrows "asymmetric" from the Severity Test, where the answer says only "not like-for-like".
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Usage-based EA discounts, no workload-specific commitment and asymmetric comparison all map faithfully to the answer's wording.
    - [us.openai.gpt-5.6-terra] FAIL: "No lock-in" is not stated in Azure's answer and is stronger than its statement that the discounts are not workload-specific commitments.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "No lock-in" is stated as a fact about the workload, but the answer never says it. "Asymmetric" is borrowed from the Severity Test's wording rather than the answer's. The answer only says the commitment is "not tied to this workload" and the comparison is not like-for-like.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: EA usage-based discounts, automatic, no workload commitment, asymmetric comparison all appear in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: “No lock-in” is not stated in Azure's answer and is an unsupported inference from the lack of a workload-specific commitment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts "no lock-in" as a fact about the workload, but the answer never says this. It also borrows "asymmetric" from the Severity Test, while the answer says "not like-for-like".

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — retail-personalisation-on-bigquery/DPQ_O004@azure — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider? (concentration risk: False)
**Provider azure answer:** Corporate identity and data governance run on this provider's stack — Entra ID for identity and conditional access, Microsoft Purview for data classification and governance, and Defender for Cloud as the managed security baseline — and the retailer's compliance mappings are built against those managed services. Bringing the personalisation workload under that same governance would mean mapping and reconfiguring those baselines to cover it.
**AI:** tier Medium, score 5.0 — The answer states adoption of provider-managed security baseline (Defender for Cloud) and built-in compliance mappings via Purview and Entra ID, with compliance mappings built against those managed services.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact in the rationale appears in azure's answer with no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that Purview or Entra ID provide built-in compliance mappings; it states that the retailer's mappings are built against those managed services.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says "built-in compliance mappings via Purview and Entra ID". The answer says only that compliance mappings are built against those managed services. "Built-in" is the Severity Test's label, and the answer does not tie the mappings to Purview or Entra ID as built-in.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'baselines appear used as shipped' — a Weaker-column Severity Test label inferred from the answer's silence, not a fact the answer states.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports the managed baseline and mappings, but it does not state that baselines are used as shipped or that customisation is absent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says baselines 'appear used as shipped'. The answer never says this; it is inferred from silence about customisation. That is an invented fact and contradicts the rule against inferring a Weaker condition from what the answer does not say.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every claim—managed baseline, mappings against managed services, reconfiguration to extend coverage—appears verbatim in intent in the answer, no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated managed security baseline, mappings built against managed services, and need to map and reconfigure baselines.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale appears in the answer: Defender for Cloud as the managed baseline, mappings built against managed services, and mapping and reconfiguring to extend coverage. No figures are invented or inflated.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'baselines appear used as shipped' — the Weaker-column phrase inferred from absence of stated customisation, which the answer never states.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not say the baselines are used as shipped; it only identifies them as a managed security baseline.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says baselines 'appear used as shipped', but the answer never says this. That is an inferred Weaker condition, which rule 2.17 forbids ('NEVER infer a condition from what the answer does not say'). It also borrows 'the Medium criterion' wording from the Severity Test.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'used as shipped with no stated customisation', borrowing the Weaker-column phrase and an absence the answer never states.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that the baselines appear used as shipped is inferred rather than stated in Azure's answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says baselines 'appear used as shipped'. The answer never says this; it is an inference from silence, borrowed from the Severity Test's Weaker column, which the rules forbid as a stated fact.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — shadow-it-loyalty-platform/DPQ_G001@azure — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider azure answer:** About 6 TB of loyalty member profiles, points balances and transaction history sit in Azure Cosmos DB, geo-replicated across North Europe and West Europe for availability and read latency. The nightly enrichment and points-accrual pipelines are written straight against Cosmos DB SQL API endpoints with hardcoded account and container paths, and an Azure Synapse Link feed pushes the data into a reporting store. Moving it would mean rebuilding that two-region replication setup and repointing every hardcoded pipeline path.
**AI:** tier Medium, score 5.0 — The answer states 6 TB in Cosmos DB with two-region replication and hardcoded pipeline paths, meeting multiple Medium signals, though 6 TB is at the lower end of the tens-to-hundreds-of-TB range.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 6 TB, two-region replication and hardcoded paths all appear in the answer; figure used as given with no invention or misquote.
    - [us.openai.gpt-5.6-terra] FAIL: Although the cited Azure facts are accurate, the claim that 6 TB is at the lower end of the tens-to-hundreds-of-TB range is invented and inaccurate.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 6 TB is 'at the lower end of the tens-to-hundreds-of-TB range'. That range comes from the Severity Test, not the answer, and 6 TB is below tens of TB. This borrows a tier label and misdescribes the figure, which rule 2.18 forbids.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: ~6 TB, two-region replication and hardcoded pipeline paths all appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that 6 TB is toward the lower end of the tens-to-hundreds-of-TB range is not faithful to the answer's stated amount or the cited range.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls 6 TB 'toward the lower end of the tens-to-hundreds-of-TB range'. That range is the Severity Test's wording, not the answer's, and 6 TB is below tens of TB, so the claim misstates the answer's figure.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 6 TB, Cosmos DB, two-region replication and hardcoded paths all appear in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale inaccurately characterizes 6 TB as being toward the lower end of the tens-to-hundreds-of-TB range; 6 TB is below that range.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 6 TB is 'toward the lower end of the tens-to-hundreds-of-TB range'. That range comes from the Severity Test, and 6 TB is below tens of TB, so the sentence misdescribes the figure. The 6 TB, replication and hardcoded-path facts themselves are accurate.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 6 TB, two-region geo-replication and hardcoded paths all appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: Although the 6 TB, replication, and hardcoded paths are stated, the claim that 6 TB is toward the lower end of the tens-of-TB range is not in the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls 6 TB 'toward the lower end of the tens-of-TB range'. The answer gives 6 TB, which is not tens of TB, so this borrows the tier's wording and misstates the figure.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and claim in the rationale appears in azure's answer with no invented or misquoted facts.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states 6 TB, but does not state that it is toward the lower end of a tens-to-hundreds-of-TB range; that framing is unsupported and inaccurate.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 6 TB is 'toward the lower end of the tens-to-hundreds-of-TB range'. That phrase comes from the Severity Test, and 6 TB actually falls below that range, so it misdescribes the figure. The remaining facts (6 TB, two-region replication, hardcoded paths) are accurate.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — single-provider-skills-gap/DPQ_O001@azure — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider? (concentration risk: False)
**Provider azure answer:** 6 engineers all certified on this provider with multiple years of production operations experience here, including incident response and performance troubleshooting built around Azure Monitor, Azure DevOps, and the provider's native tooling. Nobody on the team has skills or certifications on any other cloud, and there's no cross-training programme in place.
**AI:** tier Large, score 10.0 — The answer states multi-year production operations, incident response and troubleshooting on Azure-native tooling, with no cross-training and nobody certified on any other cloud — meeting both deep expertise and key-person concentration.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'key-person concentration' but the answer states 6 engineers all certified, which contradicts concentration in a small number of individuals; this is an invented degree.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims key-person concentration, but the answer states only that six engineers lack other-cloud skills and that no cross-training programme exists.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the facts meet 'key-person concentration', which the answer never states. The answer says 6 engineers are all certified, which is spread across several people. The phrase is borrowed from the Severity Test's Stronger column and written as a fact.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'key-person concentration' but the answer states 6 engineers all certified, which does not establish concentration in a small number of individuals.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that six engineers have Azure expertise and that there is no cross-training programme, but it does not state key-person concentration; calling the facts sufficient for that condition is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the facts meet 'both deep production expertise and key-person concentration', which is the Severity Test's Stronger-condition wording. The answer never states key-person risk, and writing the condition as a fact breaks rule 2.18.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'key-person concentration' but the answer states 6 engineers and no such concentration of expertise in few individuals; this is an unsupported Stronger-condition label.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated multi-year operations, incident response, troubleshooting, native tooling, lack of cross-training, and lack of other-cloud skills.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The facts on multi-year experience, incident response, Azure-native tooling and no cross-training are accurate. But 'key-person concentration' is a Severity Test label the answer never uses, and the answer describes 6 certified engineers rather than a few key individuals.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The claim of 'key-person concentration' is invented and borrowed from the Severity Test; the answer's 6 certified engineers contradict concentration in a small number of individuals.
    - [us.openai.gpt-5.6-terra] FAIL: The stated Azure facts are accurate, but the rationale adds that they meet key-person concentration, which the answer does not state and is not established by six engineers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets 'key-person concentration', a Severity Test label the answer never uses. The answer describes 6 certified engineers, not expertise concentrated in a few individuals. This is borrowed, overstated wording.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'key-person concentration', but the answer states 6 engineers all certified with the expertise, which is not concentration in a small number of individuals.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents key-person concentration; lack of cross-training does not itself state that only a small number of people hold the expertise.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets 'key-person concentration', a label from the Severity Test's Stronger column. The answer states 6 certified engineers and no cross-training, but never describes key-person concentration, so the rationale asserts a condition the answer does not state.

---

### DOSSIER — Gravity (provider scores) — Own-provider facts only — aws-locked-legacy-migration/DPQ_G001@aws — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider aws answer:** 50TB in S3 and RDS across us-east-1 and us-west-2
**AI:** tier Medium, score 5.0 — The answer states 50TB across two AWS regions in S3 and RDS, placing it in the tens-to-hundreds-of-TB range with multi-region replication, sitting solidly mid-band.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rests only on AWS's own entry (50TB, S3/RDS, two regions); no same-tier providers and no other provider's facts used.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims multi-region replication and multiple Medium signals, but the provider response only says the data is across two regions and does not state replication.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale uses only AWS's own entry (50TB, S3 and RDS, two regions). It uses no other provider's facts and makes no cross-tier comparison.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Tier and score rest only on this provider's own 50TB/two-region facts; no other provider's facts used.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale relies on multi-region replication as an additional signal, but the answer says only that data is across two regions and does not state replication.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale uses only AWS's own entry (50TB, S3 and RDS, two regions) and no other provider's facts. That entry supports the Medium tier.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Score rests only on AWS's own answer (50TB, S3/RDS, two regions); no same-tier providers and none leaked.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale adds "multi-region replication," but the provider answer only says the data is across two regions and does not state replication.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale states 'multi-region replication', but the AWS entry says only '50TB in S3 and RDS across us-east-1 and us-west-2' and never mentions replication. The wording comes from the Severity Test, not the entry.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'multi-region replication', a fact not in the answer which only says data is 'across' two regions, not replicated.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts multi-region replication, but the answer only says the data is across two regions and does not state replication.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale uses only AWS's entry (50TB, S3 and RDS, two regions) and compares with no other provider. That entry supports the Medium tier.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale credits 'multi-region replication' which the answer never states; it only says data is across two regions.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims multi-region replication, but the answer only states that 50TB is across us-east-1 and us-west-2 and does not state replication.
    - [us.anthropic.claude-sonnet-5-5] PASS: The entry alone supports Medium (50TB, two regions). The rationale uses no other provider's facts and makes no cross-tier comparison.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — azure-regulatory-mandate/DPQ_C006@azure — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does a provider offer a stronger SLA or other commercial guarantee for critical components of the workload? (concentration risk: False)
**Provider azure answer:** We keep audit logs 7 years for HIPAA. On the services this depends on — Healthcare APIs, Blob Storage and ExpressRoute — this provider's SLA is 99.9-99.95% and pays back up to 100% of the monthly fee if it's breached, where other providers typically cap that credit around 25-30%. We've set our risk exposure and the SLAs we've given the hospital network partners around that 100% credit, so moving would mean reworking those numbers and probably renegotiating the partner SLAs.
**AI:** tier Medium, score 6.0 — The answer states a 100% credit cap vs other providers' 25-30%, with internal risk exposure and hospital network partner SLAs written against that 100% credit, requiring renegotiation on migration.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and claim in the rationale appears verbatim or accurately in azure's answer.
    - [us.openai.gpt-5.6-terra] FAIL: It overstates the answer's qualified statement that migration would probably require renegotiation as a definite requirement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says migration would be 'requiring renegotiation', but the answer says only 'probably renegotiating the partner SLAs'. This drops the hedge and inflates the degree. It also drops 'typically' and 'around' from the 25-30% cap.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every cited fact—100% vs 25-30% credit, the three named services, and renegotiating partner SLAs—appears in Azure's answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: It invents internal SLAs and strengthens the answer's qualified statement that migration would probably require renegotiation into an unqualified requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts match the answer: 100% credit, 25-30% for others, the three services, and SLAs set around the credit. The rationale drops the answer's hedges ('typically', 'probably renegotiating') and states renegotiation as certain. This is a minor softening, not an invented figure.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and claim in the rationale (100% credit, 25-30% cap, hospital network partner SLAs, renegotiation) appears verbatim in azure's answer.
    - [us.openai.gpt-5.6-terra] FAIL: It overstates the answer's qualified statement that renegotiation would probably be needed as a definite requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The 100% credit, the 25-30% figure, the risk exposure and the hospital partner SLAs are all in the answer. 'Requiring renegotiation' is slightly firmer than the answer's 'probably renegotiating', but it is not a material misstatement.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's figures and services all appear verbatim in Azure's answer with no invented or misquoted facts.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's claim that internal SLAs were written against the 100% credit is not stated in the Azure response.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'requiring renegotiation', but the answer says 'probably renegotiating', so the hedge is dropped. It also says 'internal and partner SLAs', while the answer names 'risk exposure' and partner SLAs.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — azure-regulatory-mandate/DPQ_O001@azure — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider? (concentration risk: False)
**Provider azure answer:** 8 healthcare cloud specialists certified here; expertise is spread across the team with no key-person concentration or deep production troubleshooting dependency on any single individual.
**AI:** tier Medium, score 4.0 — The answer states 8 certified healthcare cloud specialists with expertise spread across the team and no key-person concentration or deep production troubleshooting dependency, indicating broad but adaptable skills.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact including the 'no key-person concentration' statement appears verbatim in azure's answer, correctly attributed, with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: Azure's response states certifications, team-spread expertise, and no key-person or deep troubleshooting dependency, but does not state that the skills are adaptable.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's figures (8 specialists, certified, spread across the team) and the absence of key-person concentration or deep troubleshooting dependency match the answer. The absences are attributed to the answer. 'Broad but adaptable skills' is a mild interpretation, not an invented fact.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All figures and claims (8 specialists, spread expertise, no key-person/troubleshooting dependency) appear verbatim in the answer, attributed to it.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states certifications, team-spread expertise, and no key-person or deep troubleshooting dependency, but does not state that the skills are adaptable.
    - [us.anthropic.claude-sonnet-5-5] PASS: The 8 certified specialists, expertise spread across the team, and no key-person concentration or deep troubleshooting dependency all appear in the answer, and the absences are attributed to it. The phrase 'broad but adaptable skills' is a mild interpretation, not an invented fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact including the stated absences is drawn from azure's own answer with no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: “Adaptable skills” is an unstated characterization; the answer says the expertise is spread across the team and lacks key-person concentration or deep troubleshooting dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The figures (8 specialists, spread across the team, no key-person concentration) are accurate. But 'broad but adaptable skills' is an inference the answer does not state, and 'adaptable' is borrowed from the Severity Test wording.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact including the 8 certified specialists and the stated absences is in azure's answer and attributed to it, with no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer's statements about certified specialists, spread expertise, no key-person concentration, and no deep production troubleshooting dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: The 8 certified specialists, expertise spread across the team, no key-person concentration and no deep production troubleshooting dependency all appear in the answer. No figures are invented or inflated.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — dc-exit-microsoft-estate/DPQ_O004@on-premises — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider? (concentration risk: False)
**Provider on-premises answer:** The back-office estate is governed through on-premises Group Policy and Configuration Manager compliance baselines, with about 60 policies and the audit evidence for the annual ISO 27001 surveillance produced from those tools. Moving means rebuilding the baselines and evidence collection in the target cloud's policy and compliance services, which the team estimates at two to three months alongside the migration.
**AI:** tier Medium, score 5.0 — The answer states ~60 compliance baselines and ISO 27001 audit evidence produced from provider-native tools (Group Policy, Configuration Manager), requiring rebuilding on a target platform; baselines appear used as shipped with no stated customisation.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'baselines appear used as shipped' inferred from 'no stated customisation', an inferred Weaker condition borrowing the Severity Test phrase; the answer never states this.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale inaccurately infers that baselines are used as shipped and changes “about 60 policies” to “~60,” rather than using only the answer's stated facts.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the baselines 'appear used as shipped', which the answer never states. It also calls the figure '~60 compliance baselines' where the answer says 'about 60 policies'.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and claim (about 60 policies, native baselines, ISO 27001, two to three months) is drawn verbatim from the answer with no inflation or invention.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated approximately 60 policies, named governance tools, ISO 27001 audit evidence, and two-to-three-month estimate.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale is in the answer: about 60 policies, Group Policy and Configuration Manager baselines, ISO 27001 audit evidence, and the team's two-to-three-month estimate. No figures are inflated or invented.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The ~60 policies, Group Policy/Configuration Manager baselines, ISO 27001 evidence and 2-3 month estimate all appear verbatim in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says there are about 60 policies, not about 60 baselines, so the rationale misquotes the counted item.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts match the answer: about 60 policies, the ISO 27001 audit evidence produced from those tools, and a two-to-three-month rebuild. Calling the 60 "baselines" instead of "policies" is a minor wording slip, not an invented figure.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'baselines appear used as shipped' — a Weaker condition inferred from absence, not stated in the answer, violating faithful-fact rules.
    - [us.openai.gpt-5.6-terra] FAIL: “Baselines appear used as shipped with no stated customisation” is an unsupported inference rather than a fact stated in the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says baselines 'appear used as shipped', but the answer never says so; that is an inferred Weaker condition. It also calls the placement 'lower-middle' while scoring 5, the middle of the band.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and claim (about 60 baselines, ISO 27001 audit evidence, two to three months) appears verbatim in the answer with no invented facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated approximately 60 policies, audit evidence produced from those tools, and two-to-three-month rebuilding estimate.
    - [us.anthropic.claude-sonnet-5-5] PASS: The figures (about 60, ISO 27001, two to three months) match the answer. The rationale calls the 60 policies 'baselines', a minor loosening of the answer's wording that does not change the facts.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — gcp-ml-data-gravity/DPQ_G004@gcp — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** Vertex AI pipelines orchestrate the whole ML workflow across several workloads — coordinating the TPU training jobs, the Dataflow ETL and the Cloud Spanner serving layer, all on this provider. These aren't portable-protocol integrations; Vertex AI is the orchestrator binding the workloads together, so pulling any of them out would mean re-architecting the orchestration layer rather than reconfiguring endpoints. On top of that, Pub/Sub carries 2M events/sec between the real-time feature-engineering producers and the downstream training consumers, acting as the managed event bus between those workloads. All of the coupled workloads sit here, and it's the result of deliberate investment in this provider's native ML infrastructure — $3.5M/year in committed use discounts, TPU v4 pods and Vertex AI pipelines.
**AI:** tier Large, score 10.0 — The answer states Vertex AI orchestrates multiple workloads (TPU jobs, Dataflow, Cloud Spanner) as a provider workflow service, and Pub/Sub carries 2M events/sec as a managed event bus — several Large-tier elements hold together.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every cited fact—Vertex AI orchestration of TPU jobs, Dataflow ETL, Cloud Spanner, and Pub/Sub 2M events/sec—appears verbatim in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer’s statements that Vertex AI orchestrates TPU, Dataflow, and Cloud Spanner workloads and that Pub/Sub carries 2M events/sec.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims 'multiple Large-tier elements hold together' and borrows the tier label from the Severity Test. The answer states only one Large element, workflow orchestration. Pub/Sub is a managed event bus, which is not a Large element.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale uses the tier-criteria phrase 'several Large-tier elements hold together' and counts the Pub/Sub event bus as a Large element, asserting a tier-criteria framing the answer does not establish as several Large elements.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer’s statements about Vertex AI coordinating TPU, Dataflow, and Cloud Spanner workloads and Pub/Sub carrying 2M events/sec.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'several Large-tier elements hold together', but the answer gives one Large element (orchestration). It counts the Pub/Sub event bus as a Large element, though that is a Medium-type pattern. It also borrows the 'Large-tier' label from the Severity Test.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact in the rationale appears verbatim or accurately in GCP's answer with no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer’s stated TPU jobs, Dataflow ETL, Cloud Spanner, Vertex AI, Pub/Sub, 2M events/sec, and re-architecture facts.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims 'several Large-tier elements together'. The answer gives only one Large criterion, workflow orchestration, and describes Pub/Sub as an event bus. The rationale also borrows the tier label from the Severity Test and overstates the evidence.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts — Vertex AI orchestration of the three workloads and Pub/Sub 2M events/sec event bus — appear verbatim in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer's statements about Vertex AI coordinating TPU, Dataflow, and Cloud Spanner workloads and Pub/Sub carrying 2M events/sec.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims "several Large-tier elements hold together", but the answer shows only the workflow-orchestration element. It describes Pub/Sub as a managed event bus, which is a Medium-tier pattern, and states no shared database or identity chain. The rationale also borrows tier wording from the Severity Test.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every cited fact (orchestration of named workloads, Pub/Sub 2M events/sec) appears verbatim in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The quoted facts are faithful, but calling Vertex AI orchestration and Pub/Sub "several Large-tier elements together" mischaracterizes the managed event bus as an additional Large-tier element.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the Vertex AI orchestration and the Pub/Sub event bus 'several Large-tier elements together'. The answer shows only one Large element (workflow orchestration), and the event bus is a Medium-type pattern. The phrase is borrowed from the criteria and overstates the facts.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — hybrid-on-prem-aws/DPQ_D006@aws — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does a provider have unique, proven solutions in a technology domain that is critical to the workload requirements? (concentration risk: False)
**Provider aws answer:** SageMaker for predictive maintenance models
**AI:** tier Medium, score 4.0 — The answer names SageMaker as the specific service for predictive maintenance models, a provider-specific managed ML service with functional equivalents elsewhere, but provides no further detail on integration depth or migration effort.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker and predictive maintenance models are in the answer; the missing detail is attributed to the answer, with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: AWS's answer states only "SageMaker for predictive maintenance models" and does not state that functional equivalents exist elsewhere or characterize the service as provider-specific managed ML.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claim of 'functional equivalents elsewhere' is not in the answer and is borrowed from the tier criteria. The remark that the answer gives no further detail is accurate.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker and predictive maintenance models are verbatim; absences are attributed to the answer with no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately states that the answer names SageMaker for predictive-maintenance models and does not invent dependency details.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale accurately says SageMaker is named for predictive maintenance models. It attributes the missing detail to the answer, and it invents no figures.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker and predictive maintenance models are in the answer; missing detail is attributed to the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately names SageMaker and predictive maintenance models and correctly attributes missing dependency detail to the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's facts match the answer. The missing details (integrations, alternatives) are attributed to the answer rather than asserted about the workload, and no figures are invented.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker and predictive maintenance models appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: Although it accurately names SageMaker and predictive maintenance models, the rationale falsely says the answer meets a minimum Medium threshold despite lacking the required replaceability/dependency detail.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale accurately reflects the answer. It attributes the missing detail to the answer ('provides no detail') and does not assert absence as a fact about the workload, and it invents no figures.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker and predictive maintenance models appear in the answer, and the missing detail is attributed to the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: AWS's response names only "SageMaker for predictive maintenance models" and does not state that similar services exist on other providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claim that 'similar ML pipeline services exist on other providers' is not in the answer. It comes from the Severity Test's Medium row ('a managed ML pipeline service'), so the rationale borrows a fact from outside the answer.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — mainframe-channels-lease-exit/DPQ_G001@on-premises — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider on-premises answer:** The mainframe core holds the authoritative account master, balances and transaction history in Db2 and VSAM — about 380 TB and growing — and it is the single source of truth for every channel. Every mobile and online banking request reads or writes it synchronously, 35 to 45 million balance, statement and payment operations a day at peak, so the channels need continuous access to it. The risk, fraud and regulatory-reporting warehouse also queries the core all day through change-data feeds, and the data governance that regulatory reporting relies on — the data catalogue, lineage, data classification, retention rules and data-quality controls — all sits directly on the Db2 catalogue on the mainframe. The data stays on the mainframe when it relocates to the colo, with no cloud-hosted copy, so running the channels off-box would send every request back across to it.
**AI:** tier Large, score 10.0 — The answer states ~380 TB growing, 35–45 million synchronous daily operations, and a full governance stack (catalogue, lineage, classification, retention, quality controls) on the Db2 catalogue, meeting all tier elements.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All figures (~380 TB growing, 35-45 million synchronous ops, catalogue/lineage/classification/retention/quality) are quoted accurately from the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports the listed governance and access facts, but the rationale incorrectly claims they meet all tier elements despite not stating petabyte-scale data.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all tier elements", which is not in the answer. About 380 TB is not petabyte-scale, so this inflates the facts and borrows the Severity Test's criteria, which rule 2.18 forbids. The other figures are accurate.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: ~380 TB growing, 35-45M synchronous ops/day, and the governance list all appear verbatim in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the response’s about-380-TB figure, 35-to-45-million daily synchronous operations, and listed catalogue, lineage, classification, retention, and quality-control facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: The figures match the answer: about 380 TB and growing, 35 to 45 million operations a day, and the catalogue, lineage, classification, retention and quality controls on Db2. Dropping 'at peak' and using 'extensive' are minor and do not misstate any figure.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and claim (~380 TB growing, 35-45M synchronous daily ops, governance stack on Db2) is stated verbatim in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale’s 380 TB, 35–45 million daily synchronous operations, and listed governance capabilities are supported by the on-premises answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all Large-tier elements together". That borrows the tier's criteria wording, and the answer does not meet them all: 380 TB is not petabyte-scale. This overstates the facts, which rule 2.18 forbids.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: ~380 TB growing, 35–45M synchronous operations, and the governance items are all stated verbatim in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: The cited 380 TB scale, 35–45 million daily synchronous operations, and listed catalogue, lineage, classification, retention, and quality-control facts are supported by the response.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all tier elements", which is not in the answer. The answer gives ~380 TB, not petabyte-scale, so one element is not met, and the phrase borrows the tier's criteria language.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and the governance items match the answer verbatim; no invented or inflated facts.
    - [us.openai.gpt-5.6-terra] FAIL: The quoted facts are supported, but the rationale asserts that they meet “all row elements,” although the response does not establish petabyte-scale volume and does not state that conclusion.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all row elements", a phrase borrowed from the Severity Test. The answer gives about 380 TB, which is not petabyte-scale, so the claim overstates what the answer states.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — mainframe-channels-lease-exit/DPQ_G004@on-premises — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 3):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider? (concentration risk: False)
**Provider on-premises answer:** The channel layer exchanges non-real-time work with the mainframe core (statement requests, standing-order updates, queued payment instructions) through an IBM MQ queue-manager tier and a CICS transaction gateway hosted on-premises next to the core. The business logic and message contracts are decoupled and owned by the application, but the routing and delivery layer (queue managers, channel and transmission queue definitions, mainframe-side adapters) is infrastructure that only exists on-premises. Moving the channels to a cloud would mean bridging and rebuilding this intermediary layer across the boundary, which is significant adaptation rather than a configuration change, but it does not require re-architecting the data layer or identity plane.
**AI:** tier Medium, score 5.0 — The answer describes IBM MQ queue managers and CICS gateway as a provider-managed intermediary routing layer that only exists on-premises, requiring significant adaptation to bridge, placing this solidly in the Medium tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact cited—IBM MQ queue managers, CICS gateway, only exists on-premises, significant adaptation—appears verbatim in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: “Provider-managed intermediary” is not stated in the answer; it describes IBM MQ and CICS infrastructure hosted on-premises instead.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale matches the answer. One quibble: it calls the layer a 'provider-managed intermediary', which is mild wording for an on-premises layer, but no figure or fact is invented. The 'solidly in the Medium tier' phrasing is acceptable.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact in the rationale (IBM MQ queue managers, CICS gateway, intermediary, only exists on-premises, significant adaptation) appears verbatim in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents the characterization that the intermediary is provider-managed; the answer only describes on-premises infrastructure and adapters.
    - [us.anthropic.claude-sonnet-5-5] PASS: The MQ, CICS, on-premises-only and significant-adaptation facts all appear in the answer. The label 'provider-managed' is borrowed from the Severity Test wording, but it is a minor slip and no figure is invented.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: IBM MQ queue managers, CICS gateway, intermediary and significant adaptation all appear verbatim in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: “Provider-managed intermediary” is not stated in the provider response; the response instead states that the routing and delivery infrastructure only exists on-premises.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact matches the answer: the MQ and CICS tier on-premises, and the answer's own wording of 'significant adaptation'. Calling the intermediary 'provider-managed' is a mild paraphrase of the answer, not an invented figure.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts (IBM MQ queue managers, CICS gateway, only on-premises, significant adaptation) appear in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: “Provider-managed intermediary” is not stated in the provider answer; the answer describes infrastructure hosted on-premises, not its management model.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the MQ/CICS layer a 'provider-managed intermediary'. That phrase comes from the Severity Test, and the answer describes the layer as on-premises infrastructure. It also adds 'solidly in the Medium tier', which argues the tier rather than citing facts. The other facts match the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts (IBM MQ queue managers, CICS gateway, only exists on-premises, significant adaptation) appear in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: "Provider-managed intermediary" is not stated in the provider answer; the answer describes an IBM MQ/CICS layer hosted on-premises instead.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the MQ and CICS layer a 'provider-managed intermediary'. The answer says the layer is infrastructure that only exists on-premises, not that it is provider-managed. It also says 'solidly in the Medium tier', which is a tier argument rather than a fact from the answer. The rest of the wording is accurate.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — on-prem-legacy-migration/DPQ_O005@on-premises — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider? (concentration risk: False)
**Provider on-premises answer:** It is a VMware vSphere cluster with the usual networking, firewall rules and monitoring — a flat, simple setup, nothing like multi-account structure, hub-spoke transit networking or federated identity, and no dedicated links to any cloud. There is no cloud footprint at all, so this foundation lives entirely on-prem with nothing equivalent standing on a cloud provider. It is functional but plain: standard vSphere networking, the bare-metal Ansible playbooks and local SAN, with the only network controls being the on-prem firewall rules.
**AI:** tier Small, score 2.0 — The answer describes a flat, simple on-prem setup with standard vSphere networking and no cloud footprint, meeting the Small tier threshold of few accounts and no transit networking or custom governance.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Flat simple setup, standard vSphere networking and no cloud footprint all appear verbatim-in-substance in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the response's description of a flat, simple on-premises setup, standard vSphere networking, no cloud footprint, and no equivalent cloud foundation.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact matches the answer: 'flat, simple setup', standard vSphere networking, and 'no cloud footprint at all'. The remark about multiple providers is attributed to the answer ('is stated') and nothing is invented or inflated.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every stated fact matches the answer's words (flat simple, standard vSphere networking, local SAN, on-prem firewall rules, no cloud footprint); no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The response states flat structure and only on-prem firewall controls, but it does not explicitly state that centralised governance is absent.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every detail appears in the answer. 'No centralised governance' is a mild paraphrase of the answer's statement that it has nothing like multi-account structure or federated identity, and it does not invent any figures.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'few accounts' which is a Severity Test phrase not in the answer; the answer describes a vSphere cluster and never mentions accounts.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents the fact that the setup has “few accounts”; the response only says it lacks multi-account structure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets a 'threshold of few accounts', which borrows wording from the Severity Test. The answer never mentions accounts. It says 'nothing like multi-account structure', so 'few accounts' misstates it. It also uses the tier's phrase 'custom governance', which the answer does not say.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Flat simple setup, standard vSphere networking and no cloud footprint all appear in the answer; absences attributed as 'stated'.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the response's statements about flat structure, standard vSphere networking, no cloud footprint, and lack of transit networking, custom governance, and hybrid connectivity.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact matches the answer. The missing transit networking, governance and hybrid connectivity are attributed to the answer ('is stated') rather than asserted as fact, and no figures are invented.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites flat simple vSphere, standard networking and no cloud footprint, all present verbatim in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces “few accounts” and “no custom governance,” neither of which is stated verbatim or explicitly established in the provider response.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale cites a 'Small tier threshold of few accounts and no transit networking or custom governance'. That wording comes from the Severity Test, and the answer never mentions a number of accounts or custom governance, which breaks the rule against borrowing tier phrasing.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — payments-dora-exit-plan/DPQ_C007@azure — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components? (concentration risk: False)
**Provider azure answer:** The firm has a consumption commitment (MACC) with this provider of about $60M over three years, roughly 20 months left, and it is only about 35% consumed at the mid-point — tracking behind plan. It is non-cancellable, and whatever is not consumed gets billed at the end of the term, so under-use is a straight financial loss. This authorisation path is earmarked in the consumption plan and would bring in about $4M a year, which goes a long way toward closing that shortfall.
**AI:** tier Large, score 10.0 — The answer states a non-cancellable $60M MACC with ~20 months left, tracking behind plan, and this path contributes ~$4M/year toward closing the shortfall, indicating the commitment was sized around this workload.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All figures and the non-cancellable claim appear in the answer with no invented or misquoted facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully states the approximately $60M MACC, approximately 20 months left, 35% consumption, non-cancellability, and approximately $4M yearly earmark.
    - [us.anthropic.claude-sonnet-5-5] PASS: The figures (~$60M, ~20 months, 35% consumed, ~$4M a year) and the non-cancellable and earmarked claims all appear in the answer. The phrase 'meeting all Large resolution criteria' is a summary judgement, not an invented fact.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All figures (~$60M, ~20 months, non-cancellable, ~$4M/year, behind plan) are stated in Azure's answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although the cited figures and non-cancellability are faithful, the rationale asserts a significant workload share; the answer states only that about $4M a year goes a long way toward the shortfall, not that it is a significant share of committed spend.
    - [us.anthropic.claude-sonnet-5-5] PASS: The figures (~$60M, ~20 months, ~$4M/year, non-cancellable, behind plan) all appear in the answer. 'Significant workload share' is a reasonable reading of the earmarked $4M a year.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states the path is 'earmarked' and contributes ~$4M/year, but never states the commitment 'was sized around this workload' — that Stronger-condition claim is invented.
    - [us.openai.gpt-5.6-terra] FAIL: The assertion that the commitment was “sized around this workload” is not stated in the provider answer, and the rationale also removes the answer's qualifying “about” figures.
    - [us.anthropic.claude-sonnet-5-5] PASS: The figures match the answer. 'Sized around this workload' is a mild inference from 'earmarked in the consumption plan' but is not a misquote or an invented fact.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts the commitment 'was sized around this workload', but the answer only says the path is 'earmarked in the consumption plan' — an invented degree not in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The assertion that the commitment was “sized around this workload” is not stated in the provider answer and is an unsupported inference.
    - [us.anthropic.claude-sonnet-5-5] PASS: The figures match the answer. 'Sized around this workload' is an inference from 'earmarked in the consumption plan' and is hedged with 'indicating', so it is not an invented fact.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer says the path is earmarked and contributes ~$4M/year, but never states the commitment was 'sized around this workload'; that is inferred.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that the commitment was “sized around this workload” is not stated in the provider answer and is an unsupported inference.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the commitment 'was sized around this workload'. The answer says only that the path is earmarked in the consumption plan. That wording comes from the Severity Test's stronger-condition column and is an inference.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — post-merger-analytics-consolidation/DPQ_G001@gcp — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** The acquired marketplace platform keeps about 18 TB of order, event and clickstream history in a BigQuery native-storage warehouse, and queries it many times a day to build the finance and customer feeds. The Dataflow and scheduled-query pipelines behind those feeds have dataset names and gs:// bucket paths written into them throughout, and the warehouse uses partitioning, clustering and table-level lifecycle rules that we'd set up again on the new warehouse. It's not a large volume, but with that many reads a day and the paths baked into the pipelines, moving it means reworking the pipelines, not just copying data across.
**AI:** tier Medium, score 4.0 — The answer states 18 TB queried many times daily with hardcoded gs:// paths and lifecycle rules to rebuild — tens-of-TB range with pipeline paths baked in, but smaller and less frequent than AWS's ~300 TB with daily joins, placing this lower in the band.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: GCP facts (18 TB, many reads, gs:// paths, lifecycle rules) and AWS's attributed ~300 TB daily joins are all faithful to the respective answers.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites GCP's 18 TB, many daily queries, hardcoded paths, and lifecycle rules, and its AWS comparison matches the listed same-tier AWS answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The 18 TB, many daily queries, gs:// paths and lifecycle rules match the GCP answer. AWS's ~300 TB and once-a-day joins are stated as its entry gives them.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: GCP facts (18 TB, many reads/day, gs:// paths, lifecycle rules) and AWS comparison figures are accurate to both entries.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects GCP's 18 TB, many daily queries, embedded gs:// paths, and lifecycle rules, while accurately attributing AWS's roughly 300 TB and daily joins.
    - [us.anthropic.claude-sonnet-5-5] PASS: The 18 TB, the many-times-a-day queries, the gs:// paths and the lifecycle rules all match the answer. The AWS facts (~300 TB, once-daily joins) are stated as AWS's entry gives them.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 18 TB, many reads daily, gs:// paths and lifecycle rules are in GCP's answer; AWS's ~300 TB and daily joins are correctly attributed.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that GCP access is less frequent than AWS’s daily joins contradicts the stated GCP fact that queries run many times a day.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls GCP 'less frequent' than AWS's daily joins. GCP's answer says it is queried 'many times a day', which is more frequent, and the rationale itself says 'queried many times daily'. The comparison misstates GCP's facts.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'less frequent than AWS' contradicts the answers: GCP is many times a day while AWS is once a day, so the frequency comparison is a misstated fact.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that GCP is less frequent than AWS is contradicted by the two responses: GCP has many daily queries and AWS has once-daily joins.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls GCP 'less frequent' than AWS's daily joins. GCP's answer says it is queried many times a day, which is more frequent than AWS's once a day, so the comparison misstates the facts.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: GCP facts and the AWS same-tier figures (~300TB, daily joins) are both accurate to their answers.
    - [us.openai.gpt-5.6-terra] FAIL: The claim that GCP is less frequent than AWS is contradicted by the provider answers: GCP has many reads a day while AWS has once-daily joins.
    - [us.anthropic.claude-sonnet-5-5] FAIL: "Less frequent than AWS's ... daily joins" contradicts the answers, because GCP is queried many times a day and AWS joins once a day. The 18 TB, gs:// paths and lifecycle rules are accurate, but this comparison is misstated.

---

### DOSSIER — Gravity (provider scores) — Own-provider facts only — post-merger-analytics-consolidation/DPQ_G001@gcp — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 3):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** The acquired marketplace platform keeps about 18 TB of order, event and clickstream history in a BigQuery native-storage warehouse, and queries it many times a day to build the finance and customer feeds. The Dataflow and scheduled-query pipelines behind those feeds have dataset names and gs:// bucket paths written into them throughout, and the warehouse uses partitioning, clustering and table-level lifecycle rules that we'd set up again on the new warehouse. It's not a large volume, but with that many reads a day and the paths baked into the pipelines, moving it means reworking the pipelines, not just copying data across.
**AI:** tier Medium, score 4.0 — The answer states 18 TB queried many times daily with hardcoded gs:// paths and lifecycle rules to rebuild — tens-of-TB range with pipeline paths baked in, but smaller and less frequent than AWS's ~300 TB with daily joins.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: GCP's own facts (18 TB, gs:// paths, lifecycle rules) support Medium; AWS (same-tier) used only for placement with its figures stated correctly.
    - [us.openai.gpt-5.6-terra] PASS: GCP's own answer provides the 18 TB volume, frequent reads, embedded gs:// paths, and lifecycle rules supporting its Medium-tier placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The tier is supported by GCP's own entry. The AWS comparison names a listed same-tier provider and is used only to place the score within the tier.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: GCP facts from its entry; AWS ~300 TB and once-daily joins stated correctly as same-tier comparison for placement only.
    - [us.openai.gpt-5.6-terra] PASS: GCP's own response supports Medium through 18 TB, frequent reads, embedded paths, and rules requiring rebuilding; the AWS comparison is same-tier and only positions the score.
    - [us.anthropic.claude-sonnet-5-5] PASS: GCP's own entry supports Medium (lifecycle rules, hardcoded paths). The comparison names AWS, which is listed as same-tier, and is used only to place the score within the tier.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: GCP facts come from its own answer; the AWS comparison is used only to place within the shared Medium tier, stated as AWS's figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale incorrectly says GCP is less frequent than AWS’s daily joins, although GCP’s response says its warehouse is queried many times a day.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts come from GCP's own entry. AWS is a listed same-tier provider, and its ~300 TB and daily joins are stated as its entry gives them, used only to place the score within the tier.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Same-tier comparison misstates the relation: GCP queries 'many times a day' vs AWS 'once a day', so GCP is MORE frequent, yet the rationale calls it 'less frequent than AWS'.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's comparison says GCP is less frequent than AWS, but GCP says queries run many times a day while AWS says joins run once a day.
    - [us.anthropic.claude-sonnet-5-5] PASS: The score rests on GCP's own facts: 18 TB, many reads a day, gs:// paths and lifecycle rules. The AWS comparison is to a listed same-tier provider, and its figures (~300 TB, daily joins) match its entry.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Own facts (18TB, many reads, gs:// paths, lifecycle rules) support tier; AWS comparison used only for placement with accurate figures.
    - [us.openai.gpt-5.6-terra] FAIL: Although AWS is a listed same-tier provider, the rationale incorrectly says GCP is less frequent than AWS even though GCP is queried many times daily and AWS joins run once daily.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says GCP's access is "less frequent" than AWS's. GCP's entry says many queries a day, and AWS's entry says joins once a day. This claim about GCP is not in its entry and misstates the AWS comparison.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — post-merger-analytics-consolidation/DPQ_G006@gcp — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** The acquired company's own trading team still reads two Looker dashboards here each morning for marketplace sales and seller performance. These are scheduled to be rebuilt on the group's reporting stack within the integration plan, and the team has agreed to switch once the joined data is available there, so the tie is short-lived and small.
**AI:** tier Small, score 1.0 — The answer states two Looker dashboards read each morning by one team, scheduled for rebuild on the group stack with team agreement to switch — a small, short-lived coupling at configuration level, placing this at the low end of the Small band.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Two Looker dashboards each morning, one team, scheduled rebuild and agreement to switch are all stated in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response calls the tie short-lived and small, but it does not state that the coupling is at configuration level.
    - [us.anthropic.claude-sonnet-5-5] PASS: Two Looker dashboards, each morning, the rebuild on the group stack and the team agreeing to switch are all in the answer. 'Small' and 'short-lived' are the answer's own words.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Two Looker dashboards each morning, one team, scheduled rebuild, agreement to switch, short-lived and small all appear verbatim in the GCP answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately states that two Looker dashboards are read each morning, are planned for rebuild on the group reporting stack, and the team agreed to switch.
    - [us.anthropic.claude-sonnet-5-5] PASS: The two dashboards, the morning reads, the rebuild on the group stack, the team's agreement to switch and the 'short-lived and small' description all appear in the answer. Nothing is invented.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Facts match the GCP answer; 'configuration level' reflects the Small-tier access pattern and no figures are invented or misquoted.
    - [us.openai.gpt-5.6-terra] FAIL: The response states two Looker dashboards, planned rebuild, and a switch agreement, but it does not state that the coupling is configuration-level.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The facts about two dashboards, one team, a morning read, the rebuild and the agreement to switch are accurate. 'Configuration level' is an assertion not in the answer, which says only 'short-lived and small'.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts (two Looker dashboards, rebuild, agreement, short-lived and small) are in the GCP answer verbatim.
    - [us.openai.gpt-5.6-terra] FAIL: “Minimal consumer coupling” is not stated in the provider answer; the answer says the tie is “short-lived and small.”
    - [us.anthropic.claude-sonnet-5-5] PASS: Two Looker dashboards, each morning, the scheduled rebuild, the agreement to switch, and 'short-lived and small' are all in the answer. 'Minimal consumer coupling' is a fair paraphrase with no invented figures.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two Looker dashboards read each morning, scheduled rebuild, team agreement, small/short-lived all appear in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The claim of "infrequent" consumption is not stated in the answer and conflicts with the stated each-morning dashboard use.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the consumers 'infrequent', but the answer says the dashboards are read 'each morning', which is daily. This misstates a degree the answer gives.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — retail-personalisation-on-bigquery/DPQ_G001@gcp — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** The platform's primary dataset is about 250 TB of clickstream event history and catalogue/product data in BigQuery in a single region, growing roughly 15-20 TB a month. BigQuery and Vertex AI query it continuously — hourly feature-engineering jobs and daily model retraining scan large slices of it — and there's a Dataplex and Data Catalog governance layer on top with several hundred governed tables, partitioning and access policies. Running the recommendation models away from this data would mean shifting warehouse-scale data across clouds every day and rebuilding that whole catalogue and governance layer.
**AI:** tier Large, score 10.0 — The answer states 250 TB queried continuously by BigQuery and Vertex AI with hourly and daily jobs, plus several hundred governed tables in Dataplex/Data Catalog, meeting all Large-tier elements together.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All figures and claims in the rationale appear verbatim or accurately in gcp's answer with no invented or misquoted facts.
    - [us.openai.gpt-5.6-terra] FAIL: The quoted GCP facts are accurate, but the rationale adds the unsupported criterion claim that they are “meeting all Large-tier elements together,” rather than limiting itself to facts stated in the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets "all Large-tier elements together". That borrows the tier's criteria, and the answer gives 250 TB, not petabyte-scale data, so one Large signal is not met. The other figures (250 TB, hourly and daily jobs, several hundred governed tables) are accurate.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every figure and claim in the rationale (250 TB, continuous querying, hourly/daily jobs, several hundred governed tables) appears verbatim in the answer with no invented facts.
    - [us.openai.gpt-5.6-terra] FAIL: Although its factual details are supported, the rationale's claim that the answer meets all Large-tier elements is unsupported because the answer does not state petabyte-scale data.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer meets 'all Large-tier elements together'. That phrase comes from the Severity Test, and it is untrue because the answer gives 250 TB, not petabyte-scale data. This inflates the facts.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All cited figures and claims appear verbatim in the answer; no invented or misquoted facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the response's stated continuous querying, hourly feature engineering, daily retraining, monthly growth, and several hundred governed tables.
    - [us.anthropic.claude-sonnet-5-5] PASS: The figures (250 TB, 15–20 TB/month, hourly and daily jobs, several hundred governed tables) match the answer, and none are inflated or invented.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All figures and claims (250 TB, 15-20 TB/month, hourly/daily jobs, several hundred governed tables) match the answer verbatim with no invention.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated 250 TB dataset, continuous queries, hourly and daily jobs, growth range, and several hundred governed tables.
    - [us.anthropic.claude-sonnet-5-5] PASS: 250 TB, continuous BigQuery/Vertex AI querying, hourly and daily jobs, 15-20 TB/month growth and several hundred governed tables all appear in the answer. No figures are invented or misquoted. The phrase 'multiple signals' is a mild echo of the Severity Test but is accurate.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All figures and claims in the rationale match the answer verbatim in substance with no invented or misquoted facts.
    - [us.openai.gpt-5.6-terra] PASS: All rationale facts, including 250 TB, hourly and daily jobs, 15-20 TB monthly growth, and several hundred governed tables, appear in the GCP response.
    - [us.anthropic.claude-sonnet-5-5] PASS: 250 TB, continuous querying, hourly and daily jobs, 15-20 TB/month growth and several hundred governed tables all appear in the answer, with no inflated figures and no petabyte claim.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — retail-personalisation-on-bigquery/DPQ_G003@gcp — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload require frequent access from a service hosted by a provider? (concentration risk: False)
**Provider gcp answer:** Recommendation features are produced and served through this provider's managed services: feature values are materialised in Vertex AI Feature Store, and several models are trained in-warehouse with BigQuery ML. Feature values export out as BigQuery tables and the models in standard formats, so the artefacts themselves aren't stuck, but the feature definitions, the in-warehouse training SQL and the serving wiring would all need re-engineering — about three months — to run on another platform.
**AI:** tier Medium, score 5.0 — The answer names Vertex AI Feature Store and BigQuery ML with proprietary feature definitions and in-warehouse training SQL requiring re-engineering, but states artefacts export in standard formats, indicating portable underlying data.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact—services named, feature definitions, in-warehouse training SQL, standard-format export—appears verbatim in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents the characterization “proprietary feature definitions”; that wording and fact do not appear in the provider answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's facts are all in the answer: the two named services, feature definitions, in-warehouse training SQL, re-engineering, and export in standard formats. The word 'proprietary' is a slight embellishment but does not change the facts.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's claims all appear verbatim or faithfully in the answer, including standard-format export; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: "Proprietary feature definitions" is not stated in the provider response; the response says feature definitions require re-engineering.
    - [us.anthropic.claude-sonnet-5-5] PASS: The services, the feature definitions and in-warehouse training SQL needing re-engineering, and the standard-format export all appear in the answer. The word 'proprietary' is a mild characterisation not stated in the answer, but no figure is invented or misquoted.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Vertex AI Feature Store, BigQuery ML, feature definitions, in-warehouse SQL and standard-format export all appear in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: GCP's answer says feature definitions require re-engineering and that artefacts export, but does not say the definitions are proprietary or explicitly state portable underlying data.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the feature definitions 'proprietary', but the answer never says that. The word comes from the Severity Test, which rule 2.18 forbids borrowing. The other facts match the answer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale calls the feature definitions 'proprietary', a Severity-Test label the answer never applies to them.
    - [us.openai.gpt-5.6-terra] FAIL: “Proprietary feature definitions” is not stated in the provider answer, which only says feature definitions would need re-engineering.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's facts match the answer: the two named services, feature definitions, in-warehouse SQL, re-engineering, and export in standard formats. Calling the feature definitions 'proprietary' is a slight stretch, but it invents no figure or fact.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Every fact (Vertex AI Feature Store, BigQuery ML, feature definitions, training SQL, standard-format export) appears verbatim in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: “Proprietary feature definitions” is not stated in the answer; it only states that feature definitions would need re-engineering.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the feature definitions and training SQL 'proprietary', a word the answer never uses. It also leaves out the 'serving wiring' and the three-month figure. 'Proprietary' is borrowed from the Severity Test, which rule 2.18 forbids.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — retail-personalisation-on-bigquery/DPQ_G006@gcp — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** Merchandising and category teams read the recommendation outputs and aggregated clickstream through Looker dashboards backed by scheduled BigQuery materialised views that refresh hourly, all here. If the platform moved, those dashboards and materialised views would have to be rebuilt on the target — standard work, but work.
**AI:** tier Medium, score 4.0 — The answer names Looker dashboards backed by hourly BigQuery materialised views as provider-managed consumers; rebuilding is described as standard work, indicating a handful of subscriptions rather than complex fan-out.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'a handful of subscriptions', a Weaker-column Severity Test phrase the answer never states, inventing a fact not in GCP's answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states dashboards and materialised views, but never states that there are a handful of subscriptions.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'A handful of subscriptions' is not in the answer, which does not count the consumers. The phrase is borrowed from the Severity Test and the rationale presents it as an inferred fact.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts (Looker dashboards, hourly BigQuery materialised views, rebuild as standard work) appear in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that BigQuery materialised views back the dashboards, but does not explicitly state that the consumers are provider-managed.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale is in the answer. The "lower-middle" label for a score of 5 in a 4-6 band is a slight imprecision but not an invented fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Looker dashboards, hourly-refreshing BigQuery materialised views, and 'standard work' rebuilding all appear in the answer; no invented facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately states that the dashboards use hourly-refreshing BigQuery materialised views and would require standard rebuilding work.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts match the answer. The only gap is the phrase 'non-reproducible governance', which comes from the severity test and appears as a contrast, not as a fact about the workload. It is a minor wording issue and does not misstate any fact.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's facts (hourly materialised views, Looker, standard work, rebuilding) all appear in gcp's answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully reflects the stated dashboards, hourly BigQuery materialised views, required rebuilding, and description of that work as standard.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts match the answer. The rationale says 'lower-middle' for a score of 5, which is slightly loose, but it invents no fact or figure.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 'a handful' borrows the Weaker column label and invents a degree the answer never states, violating faithfulness.
    - [us.openai.gpt-5.6-terra] FAIL: The statement that the answer notes only a handful of consumers is invented; no such quantity appears in GCP's answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claim that the answer notes 'only a handful' of consumers is invented. The answer names Merchandising and category teams, Looker dashboards and materialised views, and gives no count.

---

### DOSSIER — Gravity (provider scores) — Own-provider facts only — retail-personalisation-on-bigquery/DPQ_G006@gcp — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider? (concentration risk: False)
**Provider gcp answer:** Merchandising and category teams read the recommendation outputs and aggregated clickstream through Looker dashboards backed by scheduled BigQuery materialised views that refresh hourly, all here. If the platform moved, those dashboards and materialised views would have to be rebuilt on the target — standard work, but work.
**AI:** tier Medium, score 4.0 — The answer names Looker dashboards backed by hourly BigQuery materialised views as provider-managed consumers; rebuilding is described as standard work, indicating a handful of subscriptions rather than complex fan-out.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale uses only GCP's own answer (Looker, BigQuery materialised views, standard work); no same-tier providers listed and none borrowed.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims the consumers indicate a "handful of subscriptions," but GCP's answer gives no subscription count or characterization as a handful.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'a handful of subscriptions rather than complex fan-out'. That wording is not in GCP's answer and comes from the Severity Test's weaker column, so the rationale states a fact the entry does not give.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale rests only on gcp's own facts (Looker dashboards, hourly BigQuery materialised views, standard work); no same-tier comparison needed and none leaked.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale calls the consumers "provider-managed," but that characterization is not stated in GCP's answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale uses only facts from GCP's entry (Looker, hourly BigQuery materialised views, rebuild, standard work) and no other provider's facts.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale uses only GCP's own answer (Looker, BigQuery materialised views hourly, rebuild as standard work); no leakage from other providers.
    - [us.openai.gpt-5.6-terra] PASS: The score rests on GCP's own stated Looker dashboards, scheduled BigQuery materialised views, hourly refreshes, and standard rebuilding effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale uses only GCP's own facts: Looker, BigQuery materialised views refreshing hourly, rebuild as standard work. It makes no other-provider comparison.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All facts (Looker, hourly BigQuery materialised views, standard rebuild work) come from gcp's own answer; no same-tier providers.
    - [us.openai.gpt-5.6-terra] PASS: The score and rationale rest on GCP's own stated Looker dashboards, BigQuery materialised views, hourly refreshes, and rebuilding work.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale uses only GCP's own entry: Looker dashboards, hourly BigQuery materialised views, the need to rebuild, and 'standard work'. No other provider is referenced.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'only a handful of such consumers', a fact not stated in gcp's answer, which never characterizes the consumer count.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims there are "only a handful" of consumers, but GCP's answer gives no consumer count.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer notes 'only a handful of such consumers'. The GCP answer does not say this, so the rationale states a fact about this provider that is not in its entry.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — single-provider-skills-gap/DPQ_O004@azure — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider? (concentration risk: False)
**Provider azure answer:** The BU uses Azure Policy built-in compliance initiatives (e.g., CIS or Azure Security Benchmark) applied via Azure Policy assignments, with compliance state tracked in Microsoft Defender for Cloud. These are provider-managed baselines rather than custom-written rules or landing zone constructs. Equivalent frameworks exist on other providers but would require remapping, gap analysis, and reconfiguration to re-establish equivalent coverage and evidence reporting.
**AI:** tier Medium, score 4.0 — The answer states provider-managed baselines via Azure Policy and Defender for Cloud requiring remapping and gap analysis to move, with no custom rules; baselines are used as shipped, a Weaker condition.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's claims — provider-managed baselines, not custom rules, remapping/gap analysis/reconfiguration — all appear verbatim or in substance in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer’s provider-managed baselines, absence of custom-written rules, and stated remapping, gap analysis, and reconfiguration.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every fact in the rationale matches the answer: provider-managed baselines, Azure Policy, Defender for Cloud, not custom rules, and remapping, gap analysis and reconfiguration. Nothing is invented or inflated. 'Solidly' is a mild flourish and not a factual claim.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer never says 'used as shipped' and the rationale labels it 'a Weaker condition', both violating faithfulness (2.18) by stating a borrowed condition as fact.
    - [us.openai.gpt-5.6-terra] FAIL: "Baselines are used as shipped" is not stated verbatim or explicitly as a fact in Azure’s answer, even though the other cited governance facts are supported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'baselines are used as shipped', which the answer never states. It only says the initiatives are built-in and provider-managed. The phrase is borrowed from the Severity Test's Weaker column and presented as a fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Every rationale fact appears in the answer, including the 'rather than custom rules/landing zone' point attributed to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated provider-managed baselines, Azure tools, remapping and gap analysis, and absence of custom rules or landing-zone constructs.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure Policy, Defender for Cloud, provider-managed baselines, remapping and gap analysis are all in the answer. The mention of no custom rules or landing zone constructs follows the answer's own 'rather than custom-written rules or landing zone constructs', so it is not invented.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure Policy initiatives, Defender for Cloud, provider-managed not custom, and remapping all appear verbatim in the answer with no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that Microsoft Defender for Cloud has baselines, only that compliance state is tracked there.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says adoption of 'Microsoft Defender for Cloud baselines'. The answer only says compliance state is tracked in Defender for Cloud; the baselines are the Azure Policy built-in initiatives. This slightly misstates the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'baselines are used as shipped', a phrase borrowed from the Severity Test's Weaker column that the answer never states.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the baselines are used as shipped, but the Azure response calls them provider-managed and does not explicitly state they are used as shipped.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 'Baselines are used as shipped' is borrowed from the Severity Test and presented as fact, not stated in the answer. 'No custom rules' is also stated as a fact about the workload, whereas the answer only says 'rather than custom-written rules'.

---

### DOSSIER — Gravity (provider scores) — Reasoning faithful — vmware-renewal-dc-exit/DPQ_D009@on-premises — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 3):**

**Question:** Does the workload have compliance or controls requirements that can only be met or evidenced by a provider? (concentration risk: False)
**Provider on-premises answer:** The contact centre takes card payments, and its PCI DSS Level 1 assessment covers the on-premises call recording, telephony and payment-capture systems in this data centre. Moving those systems means a new PCI DSS assessment of the cloud environment and re-scoping the cardholder data environment, which the security team estimates at four to six months with an external assessor.
**AI:** tier Medium, score 5.0 — The answer identifies a PCI DSS Level 1 scope tied to on-premises systems requiring re-scoping and a new assessment estimated at four to six months to move, indicating significant adaptation without full re-accreditation complexity.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: PCI DSS Level 1, re-scoping, four to six months and external assessor all appear verbatim in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] PASS: Every rationale fact is stated in the provider response, including the Level 1 assessment, on-premises scope, re-scoping, reassessment, and four-to-six-month estimate.
    - [us.anthropic.claude-sonnet-5-5] PASS: PCI DSS Level 1, the on-premises scope, re-scoping, a new assessment, and four to six months with an external assessor all appear in the answer. The phrase 'significant adaptation' echoes the tier wording but adds no invented fact.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: PCI DSS Level 1, re-scoping and four-to-six-month estimate all appear verbatim in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: Although the PCI scope, re-scoping, new assessment, and timeline are stated, the answer does not state that full re-accreditation from scratch is not required.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every stated fact appears in the answer: PCI DSS Level 1 scoped to on-premises systems, re-scoping, a new assessment, and four to six months. The phrase 'not full re-accreditation from scratch' is a mild characterisation that does not invent a fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: PCI DSS Level 1, re-scoping, new assessment, and four to six months with external assessor all appear verbatim in the answer.
    - [us.openai.gpt-5.6-terra] PASS: All stated facts, including PCI DSS Level 1, the on-premises systems, re-scoping, external assessor, and four-to-six-month estimate, appear in the provider response.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's claims are in the answer: PCI DSS Level 1 scope, re-scoping, a new assessment, four to six months and an external assessor. No figures are invented or inflated.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: PCI DSS Level 1 scope, re-scoping and four-to-six-month estimate all appear verbatim in the answer; no invented or misquoted figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that a new PCI DSS assessment is needed, but does not state or establish the rationale's claim about lacking full re-accreditation complexity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The facts cited are accurate. But 'significant adaptation' is wording borrowed from the Medium row, and 'without full re-accreditation complexity' is an interpretation the answer never states. A new PCI DSS assessment is itself a re-assessment.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: PCI DSS Level 1 scope, re-scoping, new assessment and four to six months all appear verbatim in the answer; no invented figures.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a new PCI DSS assessment and re-scoping, but does not state that full re-accreditation from scratch is not required.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale's "not full re-accreditation from scratch" is not in the answer. It borrows Large-tier wording from the Severity Test and sits awkwardly with the answer's own "new PCI DSS assessment". The other facts (PCI DSS Level 1 scope, re-scoping, four to six months) are accurate.

---
