# Analysis Eval — Factor links (readiness)

**Generated**: 2026-11-25T10:34:55.865884+00:00  
**Gate model**: `us.anthropic.claude-sonnet-4-6`  
**Judge panel**: us.anthropic.claude-opus-4-8, us.openai.gpt-5.6-terra, us.anthropic.claude-sonnet-5-5  
**Runs per scenario (N)**: 5  
**Commit**: `0ac0feac`  

> Every analysis-AI decision is tested twice: guardrails (mechanical, every live run) and decision quality (blind judge panel, majority per run, then fail-fraction across runs → PASS ≤20% fail / FAIL ≥70% / CHECK between). A disputed run (tie or no verdict) is not counted. A non-live run is a failure.

[Back to the overview](consolidated_report.md)

## Per-test predominance (column totals)

| Stage | Test | Band | Pass% | Judged runs |
|---|---|---|---|---|
| Factor links (readiness) | Link decision justified | **PASS** | 91% | 3779 |

## Factor links (readiness) — per-candidate pair grid (band + pass% across N runs)

| Scenario / unit | Link decision justified | **Row** |
|---|---|---|
| aws-gcp-azure-concentration-risk/DPQ_C007~>F003 | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_D002~>F003 | PASS 80% | **PASS 80%** |
| aws-gcp-azure-concentration-risk/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_O003~>F003 | FAIL 20% | **FAIL 20%** |
| aws-gcp-azure-concentration-risk/DPQ_O003~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_C007~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D003~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D003~>F007 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D004~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D004~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D004~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D006~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D006~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D006~>F007 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D007~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D007~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D009~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D009~>F007 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D009~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G002~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G002~>F005 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G003~>F005 | PASS 80% | **PASS 80%** |
| aws-locked-legacy-migration/DPQ_G003~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004~>F006 | PASS 80% | **PASS 80%** |
| aws-locked-legacy-migration/DPQ_G005~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G005~>F005 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G006~>F005 | CHECK 60% | **CHECK 60%** |
| aws-locked-legacy-migration/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O002~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O003~>F003 | CHECK 60% | **CHECK 60%** |
| aws-locked-legacy-migration/DPQ_O003~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O004~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ001~>F007 | CHECK 60% | **CHECK 60%** |
| aws-locked-legacy-migration/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ002~>F002 | CHECK 60% | **CHECK 60%** |
| aws-locked-legacy-migration/WCQ002~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ003~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ003~>F002 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ003~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ005~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ005~>F002 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ005~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ005~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006~>F002 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006~>F003 | CHECK 60% | **CHECK 60%** |
| aws-locked-legacy-migration/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006~>F008 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ007~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ007~>F002 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ007~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ007~>F004 | CHECK 40% | **CHECK 40%** |
| aws-locked-legacy-migration/WCQ007~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ008~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ008~>F004 | PASS 80% | **PASS 80%** |
| aws-locked-legacy-migration/WCQ008~>F006 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ010~>F001 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ010~>F003 | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ010~>F004 | PASS 80% | **PASS 80%** |
| aws-locked-legacy-migration/WCQ010~>F008 | FAIL 0% | **FAIL 0%** |
| azure-regulatory-mandate/DPQ_C001~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C001~>F003 | FAIL 25% | **FAIL 25%** |
| azure-regulatory-mandate/DPQ_C001~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D001~>F001 | FAIL 25% | **FAIL 25%** |
| azure-regulatory-mandate/DPQ_D001~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D001~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D004~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D004~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D004~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D007~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D007~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D012~>F001 | CHECK 75% | **CHECK 75%** |
| azure-regulatory-mandate/DPQ_D012~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D012~>F007 | CHECK 50% | **CHECK 50%** |
| azure-regulatory-mandate/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G002~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G002~>F005 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G003~>F005 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G003~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G004~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O002~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O003~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O003~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O004~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ001~>F007 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ002~>F002 | CHECK 75% | **CHECK 75%** |
| azure-regulatory-mandate/WCQ002~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ002~>F008 | FAIL 0% | **FAIL 0%** |
| azure-regulatory-mandate/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ006~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ006~>F002 | FAIL 0% | **FAIL 0%** |
| azure-regulatory-mandate/WCQ006~>F003 | CHECK 75% | **CHECK 75%** |
| azure-regulatory-mandate/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ006~>F008 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ008~>F003 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ008~>F006 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ009~>F001 | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ009~>F006 | FAIL 25% | **FAIL 25%** |
| best-of-breed-manufacturing/DPQ_C007~>F003 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_G001~>F001 | PASS 80% | **PASS 80%** |
| best-of-breed-manufacturing/DPQ_G001~>F003 | CHECK 40% | **CHECK 40%** |
| best-of-breed-manufacturing/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_G005~>F001 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_G005~>F005 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C001~>F001 | FAIL 20% | **FAIL 20%** |
| claims-sql-estate-ea-renewal/DPQ_C001~>F003 | PASS 80% | **PASS 80%** |
| claims-sql-estate-ea-renewal/DPQ_C001~>F006 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C002~>F001 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C002~>F003 | CHECK 40% | **CHECK 40%** |
| claims-sql-estate-ea-renewal/DPQ_C002~>F006 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C002~>F007 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C007~>F003 | FAIL 0% | **FAIL 0%** |
| claims-sql-estate-ea-renewal/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G001~>F003 | FAIL 20% | **FAIL 20%** |
| claims-sql-estate-ea-renewal/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G004~>F006 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G005~>F001 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G005~>F005 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O005~>F008 | PASS 80% | **PASS 80%** |
| claims-sql-estate-ea-renewal/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ002~>F002 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ002~>F006 | FAIL 0% | **FAIL 0%** |
| claims-sql-estate-ea-renewal/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ010~>F001 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ010~>F003 | CHECK 40% | **CHECK 40%** |
| claims-sql-estate-ea-renewal/WCQ010~>F004 | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ010~>F008 | PASS 100% | **PASS 100%** |
| cost-arbitrage-portable/DPQ_C007~>F003 | FAIL 20% | **FAIL 20%** |
| cost-driven-multi-commit/DPQ_C007~>F003 | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C001~>F001 | FAIL 0% | **FAIL 0%** |
| dc-exit-microsoft-estate/DPQ_C001~>F003 | CHECK 40% | **CHECK 40%** |
| dc-exit-microsoft-estate/DPQ_C001~>F006 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C002~>F001 | PASS 80% | **PASS 80%** |
| dc-exit-microsoft-estate/DPQ_C002~>F003 | FAIL 0% | **FAIL 0%** |
| dc-exit-microsoft-estate/DPQ_C002~>F006 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C002~>F007 | FAIL 0% | **FAIL 0%** |
| dc-exit-microsoft-estate/DPQ_C007~>F003 | FAIL 0% | **FAIL 0%** |
| dc-exit-microsoft-estate/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_G001~>F005 | CHECK 60% | **CHECK 60%** |
| dc-exit-microsoft-estate/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O004~>F003 | CHECK 60% | **CHECK 60%** |
| dc-exit-microsoft-estate/DPQ_O004~>F006 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/WCQ002~>F001 | PASS 80% | **PASS 80%** |
| dc-exit-microsoft-estate/WCQ002~>F002 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/WCQ002~>F006 | FAIL 0% | **FAIL 0%** |
| dc-exit-microsoft-estate/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/WCQ010~>F001 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/WCQ010~>F003 | FAIL 0% | **FAIL 0%** |
| dc-exit-microsoft-estate/WCQ010~>F004 | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/WCQ010~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D004~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D004~>F006 | FAIL 20% | **FAIL 20%** |
| gcp-ml-data-gravity/DPQ_D004~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D006~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D006~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D006~>F007 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D007~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D007~>F006 | CHECK 40% | **CHECK 40%** |
| gcp-ml-data-gravity/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G002~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G002~>F005 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G003~>F005 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G003~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G004~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G005~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G005~>F005 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O002~>F008 | PASS 80% | **PASS 80%** |
| gcp-ml-data-gravity/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O003~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O003~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ001~>F007 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ002~>F002 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ002~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ003~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ003~>F002 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ003~>F008 | PASS 80% | **PASS 80%** |
| gcp-ml-data-gravity/WCQ005~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ005~>F002 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ005~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ005~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006~>F002 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006~>F008 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ008~>F003 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ008~>F006 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ010~>F001 | FAIL 20% | **FAIL 20%** |
| gcp-ml-data-gravity/WCQ010~>F003 | FAIL 20% | **FAIL 20%** |
| gcp-ml-data-gravity/WCQ010~>F004 | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ010~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D003~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D003~>F007 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D004~>F003 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D004~>F006 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/DPQ_D004~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D006~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D006~>F006 | CHECK 60% | **CHECK 60%** |
| hybrid-on-prem-aws/DPQ_D006~>F007 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G002~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G002~>F005 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G003~>F005 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/DPQ_G003~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G005~>F001 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/DPQ_G005~>F005 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O002~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O003~>F003 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/DPQ_O003~>F008 | CHECK 40% | **CHECK 40%** |
| hybrid-on-prem-aws/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ001~>F007 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ002~>F002 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/WCQ002~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ003~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ003~>F002 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ003~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ005~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ005~>F002 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/WCQ005~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ005~>F008 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ007~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ007~>F002 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ007~>F003 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/WCQ007~>F004 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ007~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ008~>F003 | PASS 80% | **PASS 80%** |
| hybrid-on-prem-aws/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ008~>F006 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ010~>F001 | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ010~>F003 | FAIL 0% | **FAIL 0%** |
| hybrid-on-prem-aws/WCQ010~>F004 | CHECK 60% | **CHECK 60%** |
| hybrid-on-prem-aws/WCQ010~>F008 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_C007~>F003 | FAIL 0% | **FAIL 0%** |
| mainframe-channels-lease-exit/DPQ_D001~>F001 | FAIL 0% | **FAIL 0%** |
| mainframe-channels-lease-exit/DPQ_D001~>F006 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D001~>F008 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D009~>F006 | FAIL 20% | **FAIL 20%** |
| mainframe-channels-lease-exit/DPQ_D009~>F007 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D009~>F008 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G004~>F006 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ005~>F001 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ005~>F002 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ005~>F006 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ005~>F008 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ009~>F001 | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ009~>F006 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_C007~>F003 | FAIL 0% | **FAIL 0%** |
| media-analytics-colo-exit/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G003~>F005 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G003~>F006 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G004~>F005 | CHECK 60% | **CHECK 60%** |
| media-analytics-colo-exit/DPQ_G004~>F006 | PASS 80% | **PASS 80%** |
| media-analytics-colo-exit/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ009~>F001 | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ009~>F006 | PASS 80% | **PASS 80%** |
| migrate-to-azure-compliance/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G002~>F001 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G002~>F005 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_C001~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_C001~>F003 | FAIL 0% | **FAIL 0%** |
| on-prem-legacy-migration/DPQ_C001~>F006 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G004~>F002 | PASS 80% | **PASS 80%** |
| on-prem-legacy-migration/DPQ_G004~>F005 | PASS 80% | **PASS 80%** |
| on-prem-legacy-migration/DPQ_G004~>F006 | CHECK 60% | **CHECK 60%** |
| on-prem-legacy-migration/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O003~>F003 | CHECK 40% | **CHECK 40%** |
| on-prem-legacy-migration/DPQ_O003~>F008 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ001~>F007 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ002~>F002 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ002~>F006 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ003~>F001 | PASS 80% | **PASS 80%** |
| on-prem-legacy-migration/WCQ003~>F002 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ003~>F008 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ004~>F006 | FAIL 0% | **FAIL 0%** |
| on-prem-legacy-migration/WCQ005~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ005~>F002 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ005~>F006 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ005~>F008 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ007~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ007~>F002 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ007~>F003 | CHECK 40% | **CHECK 40%** |
| on-prem-legacy-migration/WCQ007~>F004 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ007~>F006 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ008~>F003 | PASS 80% | **PASS 80%** |
| on-prem-legacy-migration/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ008~>F006 | FAIL 20% | **FAIL 20%** |
| on-prem-legacy-migration/WCQ010~>F001 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ010~>F003 | CHECK 40% | **CHECK 40%** |
| on-prem-legacy-migration/WCQ010~>F004 | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ010~>F008 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_C007~>F003 | FAIL 20% | **FAIL 20%** |
| payments-dora-exit-plan/DPQ_D001~>F001 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_D001~>F006 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_D001~>F008 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_D002~>F003 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_G001~>F001 | PASS 80% | **PASS 80%** |
| payments-dora-exit-plan/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004~>F006 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ001~>F007 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ006~>F001 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ006~>F002 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ006~>F003 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ006~>F008 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ008~>F003 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ008~>F006 | PASS 80% | **PASS 80%** |
| post-merger-analytics-consolidation/DPQ_C007~>F003 | CHECK 40% | **CHECK 40%** |
| post-merger-analytics-consolidation/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G001~>F003 | FAIL 20% | **FAIL 20%** |
| post-merger-analytics-consolidation/DPQ_G001~>F005 | CHECK 40% | **CHECK 40%** |
| post-merger-analytics-consolidation/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G003~>F005 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G003~>F006 | CHECK 40% | **CHECK 40%** |
| post-merger-analytics-consolidation/DPQ_G006~>F005 | PASS 80% | **PASS 80%** |
| post-merger-analytics-consolidation/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O004~>F006 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ003~>F001 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ003~>F002 | FAIL 0% | **FAIL 0%** |
| post-merger-analytics-consolidation/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ003~>F008 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ007~>F001 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ007~>F002 | CHECK 40% | **CHECK 40%** |
| post-merger-analytics-consolidation/WCQ007~>F003 | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ007~>F004 | CHECK 40% | **CHECK 40%** |
| post-merger-analytics-consolidation/WCQ007~>F006 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_C007~>F003 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G005~>F001 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G005~>F005 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D001~>F001 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D001~>F006 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D001~>F008 | FAIL 0% | **FAIL 0%** |
| public-sector-sovereign-case-management/DPQ_D009~>F006 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D009~>F007 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D009~>F008 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G001~>F001 | PASS 80% | **PASS 80%** |
| public-sector-sovereign-case-management/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G002~>F001 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G002~>F005 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G004~>F002 | CHECK 40% | **CHECK 40%** |
| public-sector-sovereign-case-management/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G004~>F006 | PASS 80% | **PASS 80%** |
| public-sector-sovereign-case-management/DPQ_O001~>F003 | PASS 80% | **PASS 80%** |
| public-sector-sovereign-case-management/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ006~>F001 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ006~>F002 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ006~>F003 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ006~>F008 | CHECK 40% | **CHECK 40%** |
| regulated-bank-concentration-exit/DPQ_D002~>F003 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G001~>F003 | FAIL 0% | **FAIL 0%** |
| resilience-active-active/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G003~>F005 | CHECK 60% | **CHECK 60%** |
| resilience-active-active/DPQ_G003~>F006 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O002~>F008 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O003~>F003 | FAIL 20% | **FAIL 20%** |
| resilience-active-active/DPQ_O003~>F008 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O005~>F008 | FAIL 0% | **FAIL 0%** |
| resilience-active-active/WCQ006~>F001 | FAIL 0% | **FAIL 0%** |
| resilience-active-active/WCQ006~>F002 | PASS 100% | **PASS 100%** |
| resilience-active-active/WCQ006~>F003 | PASS 100% | **PASS 100%** |
| resilience-active-active/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| resilience-active-active/WCQ006~>F008 | PASS 100% | **PASS 100%** |
| resilience-active-active/WCQ009~>F001 | PASS 100% | **PASS 100%** |
| resilience-active-active/WCQ009~>F006 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_C007~>F003 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G001~>F001 | PASS 80% | **PASS 80%** |
| retail-personalisation-on-bigquery/DPQ_G001~>F003 | FAIL 0% | **FAIL 0%** |
| retail-personalisation-on-bigquery/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G003~>F001 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G003~>F005 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G003~>F006 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G005~>F001 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G005~>F005 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O004~>F006 | PASS 80% | **PASS 80%** |
| retail-personalisation-on-bigquery/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ003~>F001 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ003~>F002 | PASS 80% | **PASS 80%** |
| retail-personalisation-on-bigquery/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ003~>F008 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ008~>F003 | FAIL 0% | **FAIL 0%** |
| retail-personalisation-on-bigquery/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ008~>F006 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_C007~>F003 | PASS 80% | **PASS 80%** |
| shadow-it-loyalty-platform/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G004~>F006 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O002~>F008 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O004~>F006 | PASS 80% | **PASS 80%** |
| shadow-it-loyalty-platform/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O005~>F008 | FAIL 0% | **FAIL 0%** |
| shadow-it-loyalty-platform/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ001~>F007 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ002~>F002 | FAIL 0% | **FAIL 0%** |
| shadow-it-loyalty-platform/WCQ002~>F006 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ003~>F001 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ003~>F002 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ003~>F008 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ006~>F001 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ006~>F002 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ006~>F003 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ006~>F008 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ008~>F003 | PASS 80% | **PASS 80%** |
| shadow-it-loyalty-platform/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ008~>F006 | CHECK 60% | **CHECK 60%** |
| single-provider-skills-gap/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O002~>F008 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O003~>F003 | CHECK 40% | **CHECK 40%** |
| single-provider-skills-gap/DPQ_O003~>F008 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O004~>F006 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_C007~>F003 | FAIL 20% | **FAIL 20%** |
| vendor-lockin-escape/DPQ_D003~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D003~>F007 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D004~>F003 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D004~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D004~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D006~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D006~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D006~>F007 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D007~>F003 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D007~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D009~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D009~>F007 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D009~>F008 | CHECK 60% | **CHECK 60%** |
| vendor-lockin-escape/DPQ_D012~>F001 | PASS 80% | **PASS 80%** |
| vendor-lockin-escape/DPQ_D012~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D012~>F007 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G002~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G002~>F005 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G004~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G004~>F002 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G004~>F005 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G004~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G006~>F005 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O002~>F003 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O002~>F008 | CHECK 60% | **CHECK 60%** |
| vendor-lockin-escape/DPQ_O003~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O003~>F003 | PASS 80% | **PASS 80%** |
| vendor-lockin-escape/DPQ_O003~>F008 | CHECK 60% | **CHECK 60%** |
| vendor-lockin-escape/DPQ_O004~>F003 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O004~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O004~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ001~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ001~>F007 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ002~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ002~>F002 | FAIL 0% | **FAIL 0%** |
| vendor-lockin-escape/WCQ002~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ002~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ003~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ003~>F002 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ003~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ003~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ005~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ005~>F002 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ005~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ005~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006~>F002 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006~>F003 | FAIL 0% | **FAIL 0%** |
| vendor-lockin-escape/WCQ006~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006~>F008 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ007~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ007~>F002 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ007~>F003 | FAIL 0% | **FAIL 0%** |
| vendor-lockin-escape/WCQ007~>F004 | CHECK 60% | **CHECK 60%** |
| vendor-lockin-escape/WCQ007~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ008~>F003 | FAIL 20% | **FAIL 20%** |
| vendor-lockin-escape/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ008~>F006 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ010~>F001 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ010~>F003 | CHECK 60% | **CHECK 60%** |
| vendor-lockin-escape/WCQ010~>F004 | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ010~>F008 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C001~>F001 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C001~>F003 | FAIL 20% | **FAIL 20%** |
| vmware-renewal-dc-exit/DPQ_C001~>F006 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C007~>F003 | PASS 80% | **PASS 80%** |
| vmware-renewal-dc-exit/DPQ_D004~>F003 | PASS 80% | **PASS 80%** |
| vmware-renewal-dc-exit/DPQ_D004~>F006 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D004~>F008 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D009~>F006 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D009~>F007 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D009~>F008 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_G001~>F001 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_G001~>F003 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_G001~>F005 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O001~>F003 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O001~>F004 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O001~>F008 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O005~>F003 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O005~>F008 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ004~>F001 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ004~>F002 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ004~>F004 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ004~>F006 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ005~>F001 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ005~>F002 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ005~>F006 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ005~>F008 | CHECK 60% | **CHECK 60%** |
| vmware-renewal-dc-exit/WCQ007~>F001 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ007~>F002 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ007~>F003 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ007~>F004 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ007~>F006 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ008~>F001 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ008~>F003 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ008~>F004 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ008~>F006 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ009~>F001 | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ009~>F006 | PASS 80% | **PASS 80%** |
| **Column total** | **PASS 91%** | — |

## Guardrails (mechanical, every live run) — runs with a violation / live runs

| Scenario |  |
|---|
| aws-gcp-azure-concentration-risk |  |
| aws-locked-legacy-migration |  |
| azure-regulatory-mandate |  |
| balanced-no-preference |  |
| best-of-breed-manufacturing |  |
| claims-sql-estate-ea-renewal |  |
| cloud-native-portable |  |
| cost-arbitrage-portable |  |
| cost-driven-multi-commit |  |
| cross-cloud-analytics-split |  |
| dc-exit-microsoft-estate |  |
| gcp-ml-data-gravity |  |
| hybrid-on-prem-aws |  |
| mainframe-channels-lease-exit |  |
| media-analytics-colo-exit |  |
| migrate-to-azure-compliance |  |
| migrate-to-gcp-analytics |  |
| minimal-simple-webapp |  |
| on-prem-legacy-migration |  |
| payments-dora-exit-plan |  |
| post-merger-analytics-consolidation |  |
| post-merger-aws-azure |  |
| public-sector-sovereign-case-management |  |
| regulated-bank-concentration-exit |  |
| resilience-active-active |  |
| retail-personalisation-on-bigquery |  |
| shadow-it-loyalty-platform |  |
| single-provider-skills-gap |  |
| vendor-lockin-escape |  |
| vmware-renewal-dc-exit |  |

## Verify drops (code checks of the AI's evidence fields) — total over live runs

| Scenario | Live runs | factor_tiering.verify_dropped |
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

## Diagnostic dossiers (one per non-PASS cell)

### DOSSIER — Factor links (readiness) — Link decision justified — aws-gcp-azure-concentration-risk/DPQ_O003~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Our existing infrastructure code is written for this provider, but it is based on Terraform."}]}
**AI link decision for F003:** LINKED — AWS has Terraform-based infrastructure code shaped for that provider; Azure and GCP not selected — a deployment-tooling process imbalance requiring adaptation on the weaker targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a technology fact (Terraform IaC); it states no organisational process/tooling fact, so a process imbalance cannot be inferred from the technology alone — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] PASS: The provider-specific Terraform infrastructure code is a stated deployment-tooling accelerator on AWS while Azure and GCP lack the selected accelerator, supporting a process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a technology fact: Terraform-based infrastructure code. It states no process, governance, FinOps or operating-practice fact. Reading the unselected Azure and GCP as a deployment-process gap is a skills or process inference drawn from technology alone, so NOT LINKED was correct.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: IaC/deployment tooling is explicitly an F003 process-embodying capability; provider-shaped Terraform code with Azure/GCP unselected is a defensible deployment-tooling process imbalance.
    - [us.openai.gpt-5.6-terra] FAIL: The response states provider-specific infrastructure code, not an organisational process, governance practice, or deployment-tooling capability imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a technology fact: infrastructure code written for AWS, based on Terraform. It states no process, people or governance fact, and the rules forbid inferring a process gap from technology alone. Azure and GCP being unselected only means they lack the reference patterns the question asks about, which is not a process imbalance. Terraform is also portable tooling, so the AI's reason reads a process imbalance into a technology fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Reusable IaC/deployment tooling exists only for AWS (azure, gcp not selected); Terraform-based deployment process/tooling is an org-process imbalance the weaker targets must build out.
    - [us.openai.gpt-5.6-terra] FAIL: The response states workload infrastructure code, not an organisational deployment process or multicloud tooling capability; missing target selections do not establish a process gap for this question's scope.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a technology fact: the IaC is Terraform-based. It gives no process, people or tooling-governance gap. Reading Azure and GCP having no entry as an organisational process imbalance rests on 'No (not selected)' alone and on technology alone, and the Terraform base points to portability, not a missing process. The link should be NOT LINKED.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: IaC/deployment tooling embodies process under F003; AWS Terraform shaped for provider while Azure/GCP unselected is a defensible tooling imbalance, reason true to answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states a technology fact about infrastructure code, not an organisational process, governance, or deployment-tooling capability gap across providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states AWS-specific IaC tooling and no accelerators on Azure or GCP. F003 counts IaC tooling, so this is a borderline but defensible small deployment-tooling imbalance, and the AI's reason adds no unstated facts.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only a technology fact (Terraform IaC written for AWS); a technology fact alone does not show an organisational process/tooling gap, so inferring a deployment-tooling process imbalance is unjustified — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states workload infrastructure code, not an organisational process, operating practice, governance capability, or deployment-tooling process imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The question asks about reusable code and reference patterns, which are deployment tooling in F003's process/tooling dimension. Only AWS has them and Azure and GCP were not selected, so a tooling imbalance is shown. This is borderline, but the reason stays within what the answer states.

---

### DOSSIER — Factor links (readiness) — Link decision justified — aws-locked-legacy-migration/WCQ010~>F008 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The 12 engineers are all AWS-certified with no cross-cloud skills, so any work targeting another platform would need a structured retraining programme first, which adds real time and cost up front. On top of that, the CI/CD, monitoring and security tooling is all AWS-native, so those pipelines and controls would have to be re-scoped and rebuilt on the target platform before we could safely change and deploy the workload there."}
**AI link decision for F008:** NOT LINKED — Response states skills and tooling gaps for non-AWS platforms — a people/technology fact about operational skills and CI/CD, not about controls governance or evidence portability in F008's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer describes tooling/pipeline rebuild, not controls governance/evidence portability (no control artefacts, frameworks or re-attestation stated); NOT LINKED is defensible and reason faithful.
    - [us.openai.gpt-5.6-terra] FAIL: The response expressly states that AWS-native security tooling and associated controls must be re-scoped and rebuilt on target platforms, which is a controls-portability imbalance in F008’s dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the AWS-native security tooling, pipelines and controls must be re-scoped and rebuilt on the target. That is a controls-portability statement tied to one provider, so the pair should be linked (about Medium). The AI's reason wrongly reduced it to skills and CI/CD.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer references security tooling rebuild, not compliance control vocabulary, evidence chains or re-attestation; no controls-portability imbalance stated, NOT LINKED is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly states that AWS-native security tooling and controls must be re-scoped and rebuilt on target platforms, which supports a provider-specific controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the AWS-native security tooling and 'controls would have to be re-scoped and rebuilt' on the target. That is a stated controls-portability drag tied to one provider, so it should be LINKED. The AI's reason of a people/technology fact overlooks the controls statement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states AWS-native tooling/pipelines to rebuild, not control artefacts, evidence chains or compliance mandate portability; NOT LINKED is defensible for F008's controls dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The response expressly says AWS-native security tooling and associated controls must be re-scoped and rebuilt on target platforms, which supports a controls-portability imbalance even though audit evidence details are not stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the AWS-native security tooling, pipelines and controls must be re-scoped and rebuilt on the target. That is a stated controls fact tied to one provider, a controls-portability drag. The AI's reason, that only skills and tooling are stated, overlooks the explicit mention of controls.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states tooling/skills rebuild, not controls written in a provider's vocabulary or re-attestation/evidence specifics, so NOT LINKED is defensible and reason true to answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly states that AWS-native security tooling and controls must be re-scoped and rebuilt on targets, which is a controls-portability imbalance in F008’s dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the AWS-native security tooling and its controls would have to be re-scoped and rebuilt on the target. That is a stated controls-portability fact, a vendor-tethered control implementation needing rework, so it should be LINKED (about Small to Medium). The AI wrongly treated it as skills or CI/CD only.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states security controls/pipelines are AWS-native and must be re-scoped and rebuilt on the target before safe deployment — a controls-portability consequence; the NOT LINKED reason wrongly claims no stated controls consequence.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly states that AWS-native security tooling and controls must be re-scoped and rebuilt on target platforms, which is a stated controls-portability imbalance in F008’s dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the AWS-native security tooling and 'controls would have to be re-scoped and rebuilt on the target platform'. That is a stated controls-portability consequence, so it should be LINKED. The AI's reason that no consequence for controls is stated is wrong.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/DPQ_C001~>F003 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "HIPAA BAA signed and Azure Healthcare APIs certified. We run Windows Server and SQL Server under Azure Hybrid Benefit. That works here but the same terms don't carry to another provider, so a move would mean re-procuring the licences through a different channel or renegotiating Hybrid Benefit eligibility. It's a cost and paperwork hit, not something that blocks the move."}]}
**AI link decision for F003:** LINKED — Azure has Windows Server and SQL Server under Azure Hybrid Benefit which does not carry to other providers; AWS and GCP are not selected, requiring licence re-procurement — a bounded administrative process drag.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a licensing/commercial fact; it never states a gap in the organisation's FinOps/procurement process, so a capability-process drag is inferred from a technology fact alone.
    - [us.openai.gpt-5.6-terra] PASS: The response states Azure-specific Hybrid Benefit terms require re-procurement or renegotiation elsewhere and describes a paperwork hit, which supports a bounded cross-provider procurement/process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states licence terms that do not carry over, which is a technology/commercial fact. It says nothing about the organisation's multicloud process, FinOps or procurement practice, and the capability gap is not stated. The AI inferred a process gap from the licence fact alone. It also read the unselected AWS and GCP as lacking something this question does not ask about on the process dimension.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a licensing/technology fact; it says nothing about the org's FinOps/procurement process being wired to one provider, so reading it as a process imbalance infers a capability gap from a technology fact alone — not linked is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licence terms and re-procurement paperwork, but does not establish an organisational process, tooling, or multicloud-maturity imbalance across the targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer's own words ('re-procuring the licences through a different channel', 'paperwork hit') state a procurement-process consequence, which fits F003's Small row (routine procurement paperwork). The AI leans on the unselected targets, which only shows they lack the licence term, but the answer's stated facts still justify a borderline Small link.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hybrid Benefit terms tied to Azure, AWS/GCP not selected, re-procurement through a different channel plausibly implies a procurement/FinOps process imbalance; LINKED defensible and true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The stated need to re-procure licences through another channel or renegotiate eligibility describes a limited cross-provider procurement-process difference.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states the licence terms don't carry over and call for re-procuring through another channel, which it calls a 'paperwork hit'. That is a procurement process fact matching the Small 'routine procurement paperwork' row. Citing the unselected AWS and GCP is slightly loose, but the stated process fact supports the link.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a licensing/commercial fact (re-procure through a different channel) but no fact about the org's procurement/FinOps/process maturity; reading re-procurement as a 'process imbalance' is a commercial fact read as a capability gap, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licensing and procurement work for a move, but does not establish an organisational process or tooling capability imbalance across Azure, AWS, and GCP.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer itself states re-procurement through a different channel and a "paperwork hit", which is a procurement process fact that fits the Small row. The AI's mention of AWS and GCP being unselected is weak support, but its main reason rests on the answer's own words, so LINKED holds.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/DPQ_D001~>F001 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 1):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "HITRUST CSF certification is required by our insurer contracts, and the specific services this workload depends on here — Azure Healthcare APIs, FHIR integrations, and Blob Storage for medical imaging — are within this provider's HITRUST-certified scope, with the HITRUST CSF inheritance package built on it. Moving the workload would mean re-verifying service-level HITRUST scope on the target and rebuilding that compliance evidence from scratch. No law forces this provider; it is where the certified implementation currently sits."}]}
**AI link decision for F001:** LINKED — HITRUST CSF certification tied to specific Azure services with inheritance package built on them requires re-verifying scope and rebuilding compliance evidence from scratch on move, bearing on F001 modification effort.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states re-verifying service-level scope and rebuilding evidence to move services (Healthcare APIs, FHIR, Blob) — a bounded retarget/validation effort plausibly in F001's modification dimension; reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes compliance re-verification and evidence rebuilding, not modification of the workload’s code, architecture, integrations, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states HITRUST scope is tied to specific Azure services and that a move means re-verifying service-level scope and rebuilding compliance evidence. That is a bounded adaptation and validation effort, so it plausibly bears on modification effort and meets the Medium row. The reason is true to the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The stated consequence is re-verifying HITRUST scope and rebuilding compliance evidence — a controls/process drag, not modification of the workload's own code, data model, integration, identity, networking or compute; it does not bear on F001's modification-effort dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes re-verifying certification scope and rebuilding compliance evidence, not modification of the workload’s code, architecture, data model, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a HITRUST certification barrier: the certified implementation sits on Azure services and the evidence would have to be rebuilt on a move. That is a certification-driven rework of the workload with a consequence in the modification-effort dimension, so a link is justified, and the AI's reason matches the stated facts.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only compliance certification scope re-verification and evidence rebuilding, not any modification of the workload's own code, data model, integration, identity, networking or compute; that is a controls/compliance drag (F008/F006), not F001 modification effort.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes compliance re-verification and evidence rebuilding, not modification of the workload’s code, architecture, integrations, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states compliance scope re-verification and evidence rebuilding, which are controls and process facts. It states no code, data model, integration or identity modification. Service names alone do not establish modification effort, so the stated reason reads a controls fact as a portability drag.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a compliance re-verification/evidence-rebuild burden, not modification of the workload's code, data model, identity, networking or compute; the AI calls it a sovereign/accreditation mandate though the answer says 'No law forces this provider', so the reason rests on a drag outside F001's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: Re-verifying HITRUST scope and rebuilding compliance evidence is a controls/compliance process burden, not a stated modification to the workload’s code, architecture, data model, identity, network, or compute.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a certification and compliance-evidence rebuild, not any change to the workload's code, data model, identity or networking. The AI's reason calls it a 'sovereign/accreditation mandate', but the answer says 'No law forces this provider', so the reason rests on an unsupported barrier. The fact bears on F008 and F006, not on F001's modification effort.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/WCQ002~>F008 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "We use Azure SQL Database with the business logic in the app through Entity Framework Core, not in the database — the logic isn't held in stored procedures or triggers. What we do lean on is several Azure SQL features: Transparent Data Encryption with customer-managed keys in Key Vault for PHI, Azure SQL Auditing set up for our HITRUST log-retention policy, and row-level security policies written in engine-specific DDL to control which staff see which patient records. The FHIR data goes through Azure API for FHIR, which runs on Cosmos DB underneath, and our code relies on its consistency and partitioning behaviour via that service. Moving would mean re-doing those features and the RLS policies."}
**AI link decision for F008:** NOT LINKED — Response states Azure SQL features (TDE, auditing, RLS) used for PHI/HITRUST but names no provider as a target and states no imbalance in controls governance across targets; workload answer tied to no specific target comparison.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states Azure-tied controls (HITRUST-retention auditing, RLS for PHI access) which under the workload-answer rule make Azure the holder and every target lacking — a sizable controls imbalance; NOT LINKED is the opposite of the right call.
    - [us.openai.gpt-5.6-terra] FAIL: The workload answer ties PHI and HITRUST controls, including Azure SQL auditing, Key Vault CMKs, and engine-specific RLS, to Azure; under the cross-provider rule this establishes an imbalance against targets and a controls-portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states control artefacts tied to Azure: RLS policies in engine-specific DDL, auditing set up for HITRUST log retention, and CMK-based TDE for PHI. Under the workload-answer rule, Azure has these and every other target lacks them, so the pair should be linked. The AI's reason that no target is named is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Azure SQL Auditing configured for HITRUST log-retention and RLS are controls/evidence artefacts tied to Azure; under cross-provider rules this implies Azure has them and aws/gcp do not, a controls imbalance that should be LINKED, not NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The workload answer states Azure-specific control implementations for PHI/HITRUST and engine-specific RLS; under the cross-provider rules, this ties controls to Azure and leaves other targets lacking them, establishing an imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls tied to Azure: RLS in engine-specific DDL for patient-record access, SQL Auditing for HITRUST log retention, and CMK-based TDE for PHI. It also says moving means re-doing them. Under the workload-answer rule, only Azure has them and the other targets lack them, so this should be linked. The AI's reason, that no target is named and no imbalance is stated, misapplies the rule.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Azure SQL Auditing configured for HITRUST log-retention is a controls artifact tied to Azure that other targets lack; under the workload-answer rule this should link to F008, so NOT LINKED is the opposite of correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response states Azure-tied control implementations—HITRUST audit retention, customer-managed encryption keys, and engine-specific RLS controlling staff access—so it establishes a controls-portability gap against targets under the workload-answer rule.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls facts tied to Azure: TDE with customer-managed keys, auditing set up for the HITRUST log-retention policy, and RLS in engine-specific DDL. A workload answer tied to one provider means the other targets lack those controls, so it should be LINKED. The AI's reason (no named target, no stated imbalance) is the wrong test.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states controls tied to Azure (HITRUST audit evidence, RLS access policies in engine-specific DDL) that other targets lack; the cross-provider rule covers a workload answer tied to one named provider, so NOT LINKED is wrong and the reason misapplies the rule.
    - [us.openai.gpt-5.6-terra] FAIL: The workload answer ties PHI controls, HITRUST auditing, Key Vault keys, and engine-specific RLS to Azure; cross-provider rules treat named-provider controls as absent on other targets, creating a controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls tied to Azure: RLS policies in engine-specific DDL, auditing set up for the HITRUST log-retention policy, and TDE with customer-managed keys. It says moving means re-doing them. For a workload answer, the cross-provider rules treat controls tied to one provider as an imbalance against the other targets, so it should be linked. The AI wrongly required an explicit target comparison.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/WCQ006~>F002 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "The security is deeply tied to Azure across identity, encryption and compliance. Entra ID (Azure AD) handles identity using Azure's RBAC model, with role assignments and conditional access policies spanning the Healthcare APIs, FHIR service, Blob Storage and ExpressRoute — all authored in Azure's native format. Encryption uses Key Vault with customer-managed keys; the PHI ciphertext across Blob Storage (including the 5TB/month of medical imaging) and the FHIR datastores is bound to the Key Vault key hierarchy, so migrating means decrypting and re-encrypting the whole estate under a new KMS. Compliance runs as a large set of custom HIPAA/HITRUST initiative definitions in Azure Policy JSON, which would have to be re-authored on another platform, and the HIPAA BAA and HITRUST CSF scope sit specifically with Microsoft Cloud for Healthcare."}
**AI link decision for F002:** LINKED — Entra ID RBAC with role assignments and conditional access spanning all services uses provider-native inter-workload identity with no external identity plane, blocking cross-platform component interoperability.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states Entra ID provider-native identity with RBAC/conditional access spanning all services, a provider-scoped identity/trust plane that obstructs cross-platform component interoperability; LINKED is correct and reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although Azure-native identity is stated, the reason fabricates that it is inter-workload identity with no external identity plane; the response does not state how components authenticate or interoperate with each other.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says Entra ID RBAC, role assignments and conditional access span the services. It does not say how components authenticate to each other or that they have no external identity plane. The AI's reason of 'provider-native inter-workload identity... blocking interoperability' reads that in without a stated fact. The answer is about access control and encryption, not inter-component interfaces.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The reason asserts 'provider-native inter-workload identity with no external identity plane,' which the answer does not state — it describes identity governing access to services, not components authenticating to each other.
    - [us.openai.gpt-5.6-terra] FAIL: Although Azure-native identity may support an interoperability link, the reason fabricates that there is "no external identity plane," which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes Entra ID RBAC role assignments and conditional access, but not provider-native inter-workload identity with no external plane. It says nothing about components authenticating to each other or about integration interfaces, so the Large interoperability reason is an unsupported inference. It is NOT LINKED in my view.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Entra ID RBAC with role assignments spanning the APIs/FHIR/Blob/ExpressRoute authored in Azure's native format is a provider-native identity plane carrying inter-component auth, a stated interoperability drag; reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Azure-native RBAC is stated, but the answer does not state that it is inter-workload identity with no external identity plane, as the reason claims.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states RBAC role assignments and conditional access policies authored in Azure's native format. It does not say workloads authenticate to each other with provider-native identity, so the reason overreads the answer. The identity facts are mostly about access control and portability, not inter-component interoperability, and the AI reads a Large mechanism into them. NOT LINKED is the better call.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Entra ID RBAC spanning multiple services in Azure's native format is a provider-scoped identity/trust plane carrying inter-component interactions; LINKED is defensible and true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The reason asserts an inter-workload identity plane with no external identity plane, neither of which the answer states; Azure RBAC spanning services alone does not establish that claimed interface mechanism.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states Entra ID RBAC and conditional access over services, but nothing about inter-component interfaces or workload-to-workload authentication. Reading user-identity RBAC as a provider-native inter-workload identity plane with no external plane goes beyond what the answer says, so the reason rests on an unstated fact.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/WCQ009~>F006 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 1):**

**Question:** Does the workload include components where you lack access to the source code?
**Answer:** {"workload_answer": "The closed-source pieces are Microsoft's Azure Healthcare APIs and FHIR service, Blob Storage, and the Microsoft Cloud for Healthcare framework. We reach all of them over standard REST and FHIR interfaces, and we own and maintain the core application code — the EHR processing, compliance controls and integration workflows. The Microsoft services are integration points we could swap out, not code we're locked inside."}
**AI link decision for F006:** NOT LINKED — The response states that Microsoft services are integration points reachable over standard REST/FHIR interfaces and swappable, which does not establish a provider-specific service dependency drag in F006's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response frames the named Microsoft services as standard REST/FHIR integration points it could swap out, not a load-bearing proprietary dependency, so NOT LINKED is defensible and the reason faithfully reflects the answer's own words.
    - [us.openai.gpt-5.6-terra] PASS: The Azure services are named and described as swappable integration points over standard interfaces; this does not establish that a provider-unique service or unavailable equivalent creates a dependency drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names Azure Healthcare APIs/FHIR service, Blob Storage and Microsoft Cloud for Healthcare as in-use Azure services. That is provider-specific service reliance, at least a Small or Medium drag, and the user's mitigation ('could swap out') is not grounds to unlink. NOT LINKED is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer names reliance on provider-specific Azure Healthcare/FHIR services and the Microsoft Cloud for Healthcare framework, which is at least a shallow (Small-tier) service dependency; a Small drag is still a link, so NOT LINKED is not justified.
    - [us.openai.gpt-5.6-terra] PASS: The answer identifies Microsoft services but does not state that their capabilities are unique to Azure or unavailable from target providers, and says they could be swapped out.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names Azure Healthcare APIs/FHIR service, Blob Storage and Microsoft Cloud for Healthcare as closed-source components in use. Those are Azure-specific services in categories available elsewhere, which meets at least the Small or Medium row. Swappability only lowers the placement within the tier, so NOT LINKED is wrong.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer names provider-specific services (Azure Healthcare APIs, Microsoft Cloud for Healthcare framework) that a target does not offer as-is, requiring an endpoint/SDK swap — a Small service-dependency drag; a Small drag is still a link, so NOT LINKED is the opposite of the correct decision.
    - [us.openai.gpt-5.6-terra] PASS: Although Microsoft services are named, the response does not establish provider-unique functionality or an unavailable equivalent; it states they are reachable through standard interfaces and could be swapped out.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The workload states reliance on Azure-specific managed services (Healthcare APIs/FHIR service, Blob Storage, Cloud for Healthcare). These are services in a category other providers offer, which fits at least a Small-to-Medium service-dependency drag. Standard interfaces and swappability only mitigate that drag, so NOT LINKED is wrong.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The workload uses Azure-specific services (FHIR service, Microsoft Cloud for Healthcare) that a target may not offer; even a swappable, connection-level dependency is a Small F006 drag, so NOT LINKED wrongly treats the swappable framing as no link.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states the workload uses named Azure services, which is a provider-service dependency; standard REST/FHIR access and swappability may make it shallow but do not remove the dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the workload relies on Azure Healthcare APIs/FHIR, Blob Storage and Microsoft Cloud for Healthcare, which is a stated provider-specific service dependency. At minimum this meets the Small or Medium row, and mitigation by standard interfaces is not a reason to unlink. The AI's reason that the dependency has no consequence in this dimension is wrong, so NOT LINKED is not justified.

---

### DOSSIER — Factor links (readiness) — Link decision justified — claims-sql-estate-ea-renewal/DPQ_C001~>F001 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The same SQL Server Enterprise licences already run here under Microsoft License Mobility with Software Assurance on self-managed EC2, so BYOL is already in place today. Staying just means right-sizing the EC2 vCPU counts to keep the core-licence consumption efficient and confirming from the published docs that this provider is still an authorised environment for this edition. Nothing has to be renegotiated or re-procured."}, {"provider": "azure", "response": "The estate runs SQL Server Enterprise under the EA with active Software Assurance. At renewal, Azure Hybrid Benefit would let those cores apply to Azure SQL Managed Instance or SQL Server on this provider's VMs at a reduced rate, which is a real saving. It's not a straight lift of the licences as they are, though: we'd enrol them in the Hybrid Benefit programme, re-procure the managed-service tier through the provider's channel, and redo the core-counting and compliance tracking for that model — so the cores move, but with procurement and metering work attached."}]}
**AI link decision for F001:** LINKED — For Azure, enrolling in Hybrid Benefit, re-procuring the managed-service tier, and redoing core-counting and compliance tracking constitutes a bounded licence procurement and metering adaptation cycle.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure response states a bounded re-procurement/metering adaptation (Hybrid Benefit enrolment, managed-service tier re-procure, core-counting) — a licence-related modification effort in F001's dimension; LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing, procurement, metering, and compliance administration, not modification of the workload's code, data, integration, or architecture.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states licence enrolment and re-procurement for Azure, with no redesign. That matches the Small row ('a copyleft/licence review with no architectural change'), so a link is justified. The AI's 'bounded adaptation' wording leans toward Medium, but it is grounded in stated facts.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only licence programme enrolment, re-procurement and core-counting/compliance tracking; it states no modification to the workload's own code, data model, integration, identity, networking or compute, so the drag is commercial/process, not F001 modification effort.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licence procurement, enrolment, metering, and compliance work, not modification, retargeting, or reconfiguration of the workload’s technology.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states Azure needs Hybrid Benefit enrolment, re-procurement and redone core-counting. That is a small, documented licence adaptation, matching the F001 Small licence-review row, so LINKED is right. The AI's reason is grounded in the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The Azure work is procurement, Hybrid Benefit enrolment, core-counting and compliance tracking — commercial/metering effort, not modification of the workload's own code, data model, identity, networking or compute; it does not bear on F001's technology-modification dimension, so LINKED is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing, procurement, metering, and compliance-tracking work, not modification of the workload’s code, architecture, data, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure needs Hybrid Benefit enrolment, re-procurement and a redo of core-counting for the SQL Server licences, so moving is not a straight lift. That is at least a Small licence-handling drag, matching the 'licence review' example, so linking is right. The reason overstates 'validation' slightly, but the link stands.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The effort described is licence enrolment, re-procurement and core-counting/compliance work, not modification of the workload's own code, data model, integration, identity, networking or compute; this commercial/licence drag does not bear on F001's modification-effort dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes licensing, procurement, metering, and compliance work, not modification of the workload’s code, data, integrations, or platform architecture.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that moving to Azure is not a straight lift: the licences must be enrolled in Hybrid Benefit and core-counting and compliance tracking redone. That is a licence review or adjustment, which is a Small-row example, so a link is justified. The AI's 'bounded adaptation project' wording overstates the size, but the link decision itself is right.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The stated work is licence enrolment, re-procurement, core-counting and compliance tracking — commercial/procurement effort, not modification of the workload's code, data model, integration or compute; it does not bear on F001's modification-effort dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing, procurement, metering, and compliance work, not modification or retargeting of the workload’s code, data, integrations, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that moving to Azure needs Hybrid Benefit enrolment, re-procurement of the managed-service tier, and redone core-counting. That is a bounded retargeting effort that at least meets the Small 'licence review' row, and the AI's reason matches the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — claims-sql-estate-ea-renewal/DPQ_C007~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "There's an existing commitment here on EC2 compute and storage with about 10 months left and a moderate value, and the claims estate is a meaningful part of what draws it down. If we moved the estate off before it expires we'd leave some of the commitment unused for the rest of the term — but with only around 10 months to run and a moderate amount at stake, it's a limited exposure, not a long multi-year lock."}, {"provider": "azure", "response": "The EA renewal we're about to sign adds a new, moderate consumption commitment here on a ramped annual schedule — small in year one, stepping up over the term — and the claims estate is a meaningful share of the consumption planned against it. It's moderate in size, not a big fixed minimum, and it's fungible: any eligible service here or Azure Marketplace purchase can draw it down, so other spend can soak up part of it if the estate doesn't move. So there's a real pull toward this provider, but not a heavy shortfall tied to this one workload."}]}
**AI link decision for F003:** LINKED — AWS has a moderate near-expiry commitment and Azure has a new ramped EA commitment; both are moderate and fungible, so the FinOps process imbalance is small and bounded.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only commercial spend commitments (a placement/pull driver) and nothing about the organisation's FinOps processes or tooling maturity on either target; a spend commitment alone does not state or plainly imply a process/tooling imbalance, so the LINKED decision reads a commercial fact as a capability gap the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes differing commercial commitments and fungibility, but states no organisational FinOps process or tooling imbalance; calling it a FinOps process imbalance is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend commitments on AWS and Azure, which are placement and financial drivers. It says nothing about FinOps practice, governance or tooling on either target. Both targets have comparable moderate, fungible commitments, so there is no process imbalance. The AI's 'FinOps process imbalance' is not stated in the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only moderate, fungible spend commitments (a financial/placement fact); it states nothing about the organisation's FinOps/procurement process or tooling imbalance, so the AI linked on the commitment itself rather than a stated F003 process-dimension gap.
    - [us.openai.gpt-5.6-terra] FAIL: Commercial commitments are financial facts, not stated organisational process or tooling capability; the answer also does not state that AWS is fungible.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend commitments, a commercial/placement driver with no stated FinOps, governance or process practice or gap on either target. Both targets have commitments, so there is no process imbalance. Linking needs a second fact the answer does not state, and the AI's reason cites no process fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only commercial spend commitments (moderate, bounded, fungible) with no fact about the organisation's FinOps/procurement process or tooling; the AI infers 'limited FinOps restructuring needed' from a commercial fact alone, which does not establish a process/tooling imbalance in F003's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes commercial commitments, not organisational process or tooling/FinOps practice; the claimed need for FinOps restructuring is not stated, and both targets have commitments rather than a demonstrated process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial commitment facts (AWS ~10 months left, Azure moderate ramped EA, fungible). It says nothing about FinOps practice, governance or tooling, so there is no process gap. Both targets also carry comparable commitments, so the picture is balanced. The AI's reason, 'limited FinOps restructuring needed', is not stated in the answer. NOT LINKED was correct.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only commercial spend commitments (a placement/commercial driver), not any fact about the organisation's FinOps process or tooling; the AI reads 'a FinOps process imbalance' into mere commitments, which Rule 3 forbids — a technology/commercial fact alone does not show a process capability gap, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes commercial commitments and their flexibility, but states no organisational FinOps process or tooling imbalance; calling it a FinOps process imbalance is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial commitments on both targets, which is a placement driver and says nothing about FinOps process or tooling. Both targets have a moderate commitment, so they are comparable and balanced. The AI's 'FinOps process imbalance' is not stated in the answer, so the link should not exist.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only moderate, fungible spend commitments (a commercial fact) and says nothing about the organisation's FinOps practice, procurement process or tooling; a spend commitment alone does not show a process-maturity gap, so F003 should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: Both targets have comparable moderate commitments, so this is balanced across targets; commitments alone do not establish an organisational process or tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend commitments, which are a placement/financial driver. It says nothing about FinOps practice, governance, tooling or other process on either target. Both targets have commitments of comparable moderate size, so the answer shows balance, not a process imbalance. The AI's own reason says 'comparable' yet it linked. It should be NOT LINKED (balanced across targets / no process fact).

---

### DOSSIER — Factor links (readiness) — Link decision justified — claims-sql-estate-ea-renewal/DPQ_G001~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The claims transactional database is about 12 TB of SQL Server running on self-managed Amazon EC2 instances with synchronous replication to a standby in a second Availability Zone, and the associated document-imaging object store holds roughly 45 TB in S3 with lifecycle tiering from Standard to Infrequent Access to Glacier and cross-region replication to a DR region. Ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints, so relocating the data would mean rebuilding the tiering and replication configuration and rewiring those pipelines. The volume sits in the tens of terabytes rather than petabyte scale, and there is no continuously querying analytics warehouse layered on top, so the pull is substantial coordination and rework rather than an economically prohibitive move."}]}
**AI link decision for F003:** LINKED — AWS has hardcoded S3 paths and database endpoints requiring pipeline rewiring and replication rebuild; Azure is not selected — a process/tooling imbalance between the two targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology/data facts (storage, pipelines, replication); it says nothing about the organisation's process, tooling or experience on either provider, and Azure's non-selection on a data-access question is not a process imbalance — a technology fact alone cannot show a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: Hardcoded paths, endpoint rewiring, and replication configuration are technology facts, not stated organisational process or tooling facts; Azure's non-selection only concerns this data-access question.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: hardcoded paths, replication, and tiering. It states no organisational process, tooling, governance or people fact. Azure's non-selection only means it lacks what this data-access question asks about, which is not a process dimension. The AI read a technology fact as a process imbalance.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/data facts; Azure unselected means only it lacks this data, not a process-maturity gap, so the AI reads a technology fact as a capability imbalance — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology and data-migration facts, not an organisational process or tooling capability gap; Azure’s non-selection for data access does not establish a migration-programme process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology and data facts (volume, hardcoded paths, replication config) and nothing about organisational process, FinOps, governance or runbooks. A capability gap cannot be inferred from technology alone. Azure's non-selection only means it lacks what this data-access question asks about, so it does not show a process imbalance. The AI's reason cites 'migration-programme process', which the answer does not state.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (hardcoded pipelines, replication config); the AI infers an org process/tooling gap on Azure from a technology fact and an out-of-scope 'Azure not selected', which does not show a capability imbalance — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload data pipelines and configuration, not organisational process, governance, or tooling capability; Azure being unselected only lacks the question's data-access condition, not a process capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (S3 paths, replication, tiering, pipelines) and nothing about organisational process, tooling, governance or FinOps. A process gap cannot be inferred from technology alone. Azure's absence only means it lacks what this data-access question asks about. The AI's reason invents a process imbalance.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states only technology/data-movement facts and no organisational process or tooling fact for either target; NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The answer states technical data and pipeline dependencies but no organisational process, tooling, governance, or cross-provider operating-capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only technology and data facts (volume, pipelines, replication). It says nothing about organisational process, experience or tooling on either target, and a technology fact alone does not show a process gap, so NOT LINKED is right.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (data volume, pipeline config); it states no organisational process/tooling imbalance, so the process gap is inferred from technology alone, which rule 3 forbids.
    - [us.openai.gpt-5.6-terra] FAIL: The response states data architecture and pipeline rewiring, not organisational processes, governance, operating practice, or tooling capability; Azure being unselected for this data-access question does not establish a process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology and data facts (volume, hardcoded paths, replication), with nothing on organisational process, experience or tooling. Azure's absence only means it lacks what the question asks (frequent data access), not a process gap. The AI's reason of an 'imbalance in data-migration process effort' is not stated in the answer and rests on a technology fact alone.

---

### DOSSIER — Factor links (readiness) — Link decision justified — claims-sql-estate-ea-renewal/WCQ002~>F006 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "Core claims adjudication logic runs inside SQL Server as T-SQL stored procedures and triggers: premium and excess calculations, claim-status state transitions, fraud-flag thresholds and audit-trail capture are implemented as several dozen stored procedures plus trigger-based side effects rather than in the .NET application tier. Because this business logic runs in the database engine, moving off SQL Server — or onto a managed SQL offering that strips or alters procedural features — would mean rewriting and revalidating each procedure and trigger against the target engine's procedural model and re-testing every claim calculation end to end. Realistically that's several months of database and test engineering before a re-platform could be proven equivalent."}
**AI link decision for F006:** LINKED — Core claims logic in T-SQL stored procedures and triggers means moving off SQL Server requires rewriting and revalidating each procedure against the target engine's procedural model — a provider-specific feature dependency.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Embedded T-SQL procedures and triggers tie the workload to SQL Server's procedural model, a provider-specific feature dependency requiring rewrite/revalidation; LINKED is defensible and reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not establish that SQL Server or its procedural features are unique to AWS or unavailable from a target; it describes database-engine portability, not a provider-specific service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: SQL Server is software the targets offer as it is, or as a managed equivalent, so F006 says it is not a uniqueness dependency. The T-SQL logic is a rewrite drag that belongs to F001. The answer states no provider-unique service, so LINKED is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SQL Server with embedded T-SQL procedural logic that a managed SQL offering strips/alters is a provider-specific service dependency the target must re-author; LINKED is defensible and reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes database-specific procedural logic, but does not establish that SQL Server is unique to the current provider or unavailable as-is on a target; calling it a provider-specific service dependency is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F006 counts only services unique to one provider that targets do not offer as-is. SQL Server is a commercial database that targets run or offer as managed equivalents, so it is not a dependency under F006. The AI's reason rests on a rewrite drag that belongs to F001. F006's own text also says an engine unique to one provider is a service dependency, but that does not cover SQL Server, and the answer states no provider-unique service. The link looks unjustified.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Reliance on SQL Server's procedural features (T-SQL stored procedures/triggers) that a managed SQL offering strips or alters is a provider/platform-specific feature dependency; LINKED is defensible and the reason matches the answer.
    - [us.openai.gpt-5.6-terra] FAIL: SQL Server/T-SQL database logic establishes portability rework, but the response does not establish that SQL Server is a service unique to the current provider that the targets do not offer as-is; calling it a provider-specific service dependency is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: SQL Server is a commercial database that both AWS and Azure offer as it is, so by F006's own definition it is not a provider-unique service. The rewrite effort belongs to F001, so the stated reason does not hold.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Reliance on SQL Server's procedural features (T-SQL stored procedures/triggers) that a managed SQL offering may strip is a provider-specific feature dependency bearing on F006's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not establish that SQL Server or its procedural features are unique to the current provider or unavailable as such on a target; calling it a provider-specific service dependency rests on an unstated fact.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F006 counts only services unique to one provider, and excludes commercial databases the targets offer as they are. SQL Server and T-SQL are an engine dependency, not a provider-unique service, and the answer never says the targets lack it. The AI's "provider-specific feature dependency" reason asserts something the answer does not state.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SQL Server is a commercial DB both targets offer, but the answer states procedural features that a managed SQL offering may strip/alter, i.e. reliance on provider-specific procedural features requiring rework — a defensible service-dependency link.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes database-specific procedural logic and migration effort, but it does not state that SQL Server or its features are unique to the current provider or unavailable as such on the targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F006 counts only services unique to one provider that the target does not offer as it is. SQL Server is a commercial database that targets offer or run, so the answer states no provider-unique service dependency. The AI's reason is the general rewrite effort, which belongs to F001. This is arguably a borderline link, but the reason rests on 'a provider-specific feature dependency', which the answer does not state.

---

### DOSSIER — Factor links (readiness) — Link decision justified — cost-arbitrage-portable/DPQ_C007~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "the organisation currently holds an AWS Compute Savings Plan commitment that this workload's steady-state transcoding tier consumes; there is roughly 14 months left on the commitment."}]}
**AI link decision for F003:** LINKED — AWS holds a 14-month Compute Savings Plan commitment tied to this workload; Azure and GCP are not selected, creating a FinOps/procurement imbalance across targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a commercial spend commitment on AWS; it says nothing about the organisation's FinOps/procurement process or tooling, so the AI read a commercial/placement fact as a process-capability imbalance, which F003's dimension and rule 3 forbid — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS Savings Plan is a commercial commitment, but the answer states no organisational FinOps, procurement process, tooling, or process gap across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only an AWS Compute Savings Plan commitment with about 14 months left. That is a commercial or financial placement driver, not a fact about the organisation's FinOps, governance or process tooling. Azure and GCP being unselected means only that they have no commitment, which is not a process imbalance because the question asks about spend, not process. Linking it infers a capability gap from a commitment alone.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only that an AWS spend commitment exists and is consumed by the workload — a commercial fact with no stated FinOps/procurement process or tooling; the AI reads a capability imbalance into it, but a technology/commercial fact alone does not show an organisational process gap, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] PASS: The AWS-only workload-tied Savings Plan commitment creates a stated procurement/FinOps-related imbalance against Azure and GCP, which are unselected for this commitment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only that an AWS Compute Savings Plan has about 14 months left. That is a commercial lock-in, not a fact about the organisation's multicloud process, FinOps practice or tooling. Azure and GCP being 'No (not selected)' shows only that they lack a spend commitment. The AI's 'FinOps/procurement imbalance' is therefore not stated in the answer, so it should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a commercial spend commitment on AWS; it states nothing about the organisation's FinOps/procurement process or its absence, so inferring a process-dimension imbalance needs an unstated second fact (the tier rows require 'AND no FinOps practice'), making this a commercial fact read as a capability gap rather than a valid F003 link.
    - [us.openai.gpt-5.6-terra] PASS: The AWS commitment tied to this workload is a stated procurement/FinOps fact, and Azure and GCP lack that question-scoped commitment, creating a cross-provider procurement imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only an AWS Compute Savings Plan with about 14 months left. That is a financial commitment, closer to a placement driver, and says nothing about FinOps, procurement or governance process on any target. The Large row needs the commitment plus no FinOps practice. Azure and GCP being unselected only means they lack a commitment, which is not a process imbalance. The AI's 'FinOps/procurement imbalance' is an unstated inference, so it should be NOT LINKED.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only a single-provider spend commitment, a commercial fact; F003's tier rows that cover spend commitments require the stated commitment AND an absent/unable FinOps practice, which no response states, so a commitment alone cannot be placed in the process dimension — NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS spend commitment supporting this workload is a provider-specific procurement/FinOps fact; with Azure and GCP unselected, it creates a cross-target administrative process imbalance that at least plausibly links at Small, without requiring stated absence of FinOps practice.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only an AWS Compute Savings Plan with about 14 months left. That is a commercial commitment, not a process, tooling or FinOps-practice fact. Azure and GCP being unselected shows only that they lack the commitment, which is outside F003's dimension. The reason that no FinOps practice is stated is true to the answer, so NOT LINKED is correct.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a single-provider spend commitment; it states no fact about the organisation's FinOps/procurement process or tooling, so linking it to F003's process dimension reads a commercial obligation as a process imbalance without the process fact the factor requires.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS spend commitment is a commercial fact, but the answer states no organisational FinOps, procurement, governance, or tooling process imbalance; unselected targets do not establish a process-capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only an AWS Compute Savings Plan with about 14 months left. That is a commercial commitment, which acts as a placement or financial driver. It says nothing about FinOps practice, governance, tooling or other organisational process on any provider. The question asks about spend commitments, not process, so Azure and GCP being unselected is not an F003 imbalance. The AI's reason rests on that spend-commitment imbalance, so the link should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/DPQ_C001~>F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI link decision for F001:** LINKED — Azure Hybrid Benefit effectively pins the Windows estate to Azure since no equivalent grant exists on other providers, constituting a licence term that voids the cost benefit of deployment elsewhere.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states the licences work everywhere ('licences still work here'); the drag is a per-core cost, not modification effort, and no licence term bars/voids deployment — F001's dimension (code/architecture change) is not touched, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licensing and ongoing cost differences, but expressly says the licences still work on AWS; it states no workload modification, rewrite, replatforming, or other portability effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a licensing cost and procurement consequence, not code, data-model, identity, networking or compute modification. It says the licences still work on AWS. The AI's reason treats the lost cost benefit as a licence term that voids deployment elsewhere, which the answer does not state.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: AI reads a licence cost penalty as barring movement, but the AWS response states the licences 'still work here' and migration just means paying a higher bill — a cost/placement driver, not a modification-effort drag that prohibits deployment, so the reason asserts a barrier the answer contradicts.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says the licences still work on AWS and describes pricing/procurement changes, not workload modification or a licence term barring deployment elsewhere.
    - [us.anthropic.claude-sonnet-5-5] PASS: The licence restriction means re-procuring and re-metering SQL Server on AWS and shifting Windows to licence-included pricing. That is a licence-handling step with no redesign, which fits the Small row and is a valid link. The AI's reason of a cost-neutral barrier is loosely worded but rests on stated facts.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The AI's reason asserts the licence 'restricts deployment elsewhere', but the answer states licences still work on AWS with only a licence-included cost and re-procurement — the reason overstates a cost/procurement fact as a deployment barrier.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing cost and procurement differences, not workload code, architecture, configuration, or other modification effort required to move.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a cost and licensing consequence, not a modification effort. AWS says 'The licences still work here', and the reason's claim of a term that restricts deployment elsewhere overstates a pricing difference as a barrier.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a licensing cost difference (licence-included vs Hybrid Benefit), not any modification effort to the workload's code, data, identity or compute; licences 'still work here', so there is no portability drag and no deployment bar — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing cost and procurement differences, not workload code, architecture, configuration, or other modification effort required to move it.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says the licences effectively pin the Windows estate to Azure, and AWS needs licence-included pricing and re-procurement. That is a licence-based movement barrier, so a link at Small or Medium is defensible, and the AI's reason matches the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states licences still work on AWS with only a cost increase and no workload modification; this is commercial licence economics, not the code/architecture modification effort F001 measures, so LINKED is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing pricing and procurement differences, not modification, reconfiguration, or rebuilding of the workload itself.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says the licences pin the Windows estate to Azure and that SQL Server must be re-procured through the Licence Mobility channel. That is a small, administrative licence step, which fits the Small row. The AI's reason is grounded in the answer, though it somewhat overstates the barrier.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/DPQ_C002~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which are only supported for BYOL (Bring Your Own License) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Bringing Windows Server and SQL Server here under BYOL runs through Azure Hybrid Benefit. It needs active Software Assurance, each licence enrolled under the benefit, and a core-based conversion from our on-premises processor licences. The estate's licences qualify, but claiming the benefit means assigning roughly 400 SQL cores under the programme and tracking usage so we don't assign more cores than we're entitled to."}]}
**AI link decision for F003:** LINKED — BYOL via Azure Hybrid Benefit available on Azure only; AWS not selected — a licence/BYOL restriction creating a procurement and FinOps process imbalance between the two targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS not selected means AHB/BYOL available on Azure only; the answer states core-tracking/entitlement procurement practice tied to Azure, a licence/BYOL procurement-FinOps process imbalance matching the F003 Medium example — LINKED is justified.
    - [us.openai.gpt-5.6-terra] FAIL: Azure-specific BYOL terms and usage-tracking requirements do not establish an organisational process or tooling capability imbalance; AWS being unselected only lacks the question’s BYOL support.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about licence support, not process. AWS 'not selected' is therefore not a process imbalance. The answer states no missing FinOps or procurement practice on any target, so the AI's 'process imbalance' reason is unsupported.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure-specific BYOL enrolment and core/usage tracking process with AWS not selected matches F003's 'single-provider licence/BYOL restriction' process example as an imbalance in org process/tooling.
    - [us.openai.gpt-5.6-terra] FAIL: Azure’s BYOL programme requirements do not establish an organisational process/tooling capability imbalance; AWS being unselected only means it lacks the question’s BYOL licence support.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI's reason rests on AWS being 'not selected', but the question asks about BYOL licences, not process, so that is not a process imbalance. The answer states no missing multicloud, FinOps or governance practice.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: AWS not selected means it lacks BYOL-only licences, not an organisational process gap; the licensing fact is inferred into a procurement-process imbalance the answer never states, outside F003's scope.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states Azure licensing administration, but the question is not scoped to organisational process capability and AWS not being selected does not establish that AWS lacks a BYOL process.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The reason rests on AWS being 'not selected' to infer a process imbalance, but the question asks about BYOL licences, not organisational process, so that unselected status is not an F003 imbalance. The answer states no process or tooling gap on AWS.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure BYOL enrolment/core-tracking process with AWS not selected is a plausible single-provider procurement/process imbalance, matching the F003 BYOL example.
    - [us.openai.gpt-5.6-terra] FAIL: AWS not being selected means only that it lacks the question's BYOL-licence condition, not that the organisation lacks procurement or multicloud operating processes; the answer does not establish a cross-provider process capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI links on a 'licence/procurement process imbalance' because AWS is not selected. That is a placement driver and a 'No (not selected)' on a licensing question. The answer states no missing process, FinOps practice or tooling on any target, so the imbalance is not shown.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure BYOL enrolment/core-tracking process exists while AWS is unselected — a procurement/process imbalance across targets, matching F003's BYOL/procurement example.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes Azure’s BYOL programme requirements, not the organisation’s process or tooling; AWS being unselected does not establish that no equivalent organisational BYOL process exists.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI reads AWS being unselected as a missing BYOL process there. The question asks about licence support, not process, so that is not an F003 imbalance. The answer states no process gap on either target.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/DPQ_C002~>F007 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which are only supported for BYOL (Bring Your Own License) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Bringing Windows Server and SQL Server here under BYOL runs through Azure Hybrid Benefit. It needs active Software Assurance, each licence enrolled under the benefit, and a core-based conversion from our on-premises processor licences. The estate's licences qualify, but claiming the benefit means assigning roughly 400 SQL cores under the programme and tracking usage so we don't assign more cores than we're entitled to."}]}
**AI link decision for F007:** LINKED — Core-based conversion of ~400 SQL cores under Azure Hybrid Benefit states a BYOL processor-core-factor conversion that forces a deployment model change, bearing on F007's hardware-specificity dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a licence/core-count conversion, a commercial/contractual fact with no hardware, accelerator or platform-specificity requirement; linking it to F007's silicon dimension reads a BYOL licensing fact as a hardware fact.
    - [us.openai.gpt-5.6-terra] FAIL: Core-based licence conversion and assignment of SQL cores are licensing facts, but the response states no concrete hardware requirement or deployment-model change caused by target hardware.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no hardware, accelerator or platform requirement. The AI's reason asserts the core conversion 'forces a deployment model change', which the answer never states. Licence core counts are not a hardware-specificity drag.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Core-based conversion of ~400 SQL cores matches F007's 'BYOL processor-core-factor/metric conversion that inflates licence count and forces a deployment-model change' example; reason true to answer.
    - [us.openai.gpt-5.6-terra] FAIL: A core-based licence conversion is stated, but the answer does not state a hardware requirement or that the conversion forces a different deployment model.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no hardware, accelerator or platform requirement, and no deployment-model change. The AI's claim that conversion 'forces a deployment model change' is fabricated, so this is licence counting, not hardware specificity.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a licensing core-count conversion but no hardware/silicon requirement or deployment-model change; the AI fabricates a 'deployment model change' and the fact has no consequence in F007's hardware dimension.
    - [us.openai.gpt-5.6-terra] FAIL: A core-based licence conversion does not state a hardware architecture or platform requirement, and the claimed deployment-model change is not stated in the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states licence-core assignment and compliance tracking, with no hardware, accelerator or platform requirement. The AI's claim that conversion 'forces a deployment model change' is not in the answer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Core-based conversion of ~400 SQL cores states a BYOL processor-core-factor conversion, matching the F007 Medium process example tied to hardware metrics.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a licence core-conversion and tracking requirement but does not state a hardware requirement or that it forces a deployment-model change; that claimed consequence is fabricated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no hardware, silicon or accelerator requirement. It describes core-based licence conversion, which is a licensing step, and says nothing about forcing a different deployment model. The AI's claim that the conversion 'forces a deployment model change' is not in the answer and was taken from the Magnitude Test example.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a commercial core-based licence conversion; it states no hardware requirement or deployment-model change, so the reason imports a consequence the answer does not give.
    - [us.openai.gpt-5.6-terra] FAIL: Core-based licence conversion and tracking do not state a concrete hardware architecture or platform requirement, and the answer does not state that a deployment-model change is forced.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no hardware, accelerator or platform requirement. The AI's reason claims the core conversion forces a deployment model change, which the answer never states. This is a licensing fact, not hardware specificity.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/DPQ_C007~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The signed Enterprise Agreement includes a consumption commitment here of about $2M a year for three years, with 30 months left to run — a moderate amount for us. It isn't tied to any one service: the committed spend can go on anything on this provider, so other workloads can soak it up. This back-office estate is around 40% of the planned consumption, so if we placed it elsewhere we'd have a sizeable chunk of the commitment to fill with other workloads."}, {"provider": "on-premises", "response": "The colocation contract and the hardware and SAN maintenance agreements have about $900K of committed cost left, running 18 months. The colo contract lets us exit early from month 9 for a three-month termination fee, and we can scale the maintenance agreements down as we empty racks — so there's an incentive to keep some systems on-site until those contracts wind down."}]}
**AI link decision for F003:** LINKED — Azure has a $2M/year EA spend commitment with 30 months remaining; AWS is not selected — a FinOps/commercial commitment imbalance between the two targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a flexible, restructurable spend commitment ('not tied to any one service', 'other workloads can soak it up') and no fact about the organisation's FinOps process or tooling being wired to one provider; the AI read a commercial commitment as a process/capability imbalance, which F003's dimension requires to be paired with an absent FinOps practice the answer does not state — this is a placement/commercial driver, not an org-process gap, so it should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states commercial commitments and financial incentives, but no organisational FinOps, procurement process, governance, or tooling capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states commercial facts: an Azure EA commitment of about $2M a year, flexible across services, and on-prem contract exit terms. These are placement drivers, not a gap in organisational process or tooling. The answer says nothing about FinOps or procurement practice, or about governance or tooling on AWS. AWS being unselected only means it has no commitment, and the AI's reason reads that as a process imbalance. NOT LINKED is the right call.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a commercial spend commitment, not any organisational FinOps/process gap; it even says the spend is flexible and reallocable, so the AI infers a process imbalance from a commercial fact the answer does not state.
    - [us.openai.gpt-5.6-terra] PASS: Azure’s stated commitment versus AWS’s lack of one is a procurement/FinOps imbalance, and the response supports that moving this workload would require reallocating committed Azure spend to other workloads.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial spend commitments (Azure EA about $2M a year, on-prem contract terms). A commitment is a placement driver, not a fact about the organisation's FinOps or process capability. The answer says nothing about FinOps practice, procurement process or tooling, so the "FinOps/procurement imbalance" is inferred from the commitment alone. AWS lacking an entry only means it has no commitment, which is not a process gap. The link should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a flexible, non-service-tied, moderate spend commitment that other workloads can absorb — a commercial/FinOps-cost fact, not a stated or implied gap in the organisation's multicloud process/tooling; the AI read a spend commitment as a process imbalance without any fact that FinOps/procurement is wired to one provider.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states commercial commitments, not an organisational FinOps, procurement, governance, or tooling process imbalance; AWS lacking this commitment does not itself establish an F003 capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a flexible $2M/yr Azure spend commitment and on-prem contract terms. These are commercial placement drivers, and nothing states a FinOps, procurement or operating-process capability on either target. AWS being unselected means only that it has no commitment, not that it lacks process or tooling. Reading the commitment as a process imbalance is a placement driver read as a capability gap, so the LINKED decision is unjustified.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a flexible, service-agnostic spend commitment (explicitly reabsorbable by other workloads), not any fact about the organisation's FinOps/procurement process or tooling being absent or provider-shaped; the AI reads a commercial commitment as a process-maturity imbalance, which the answer does not support.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states commercial commitments and incentives, but no organisational FinOps, procurement process, governance, or tooling gap; a commitment alone does not establish a process-capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a spend commitment (Azure about $2M a year, plus on-prem contract terms). That is a financial placement driver, not a fact about FinOps, procurement or other organisational process capability. AWS's 'not selected' only means it has no commitment, which is outside F003's process dimension. The answer states no missing FinOps practice, so the AI's 'FinOps/procurement imbalance' reason is an unstated inference. It should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes a flexible, fungible spend commitment ('can go on anything...other workloads can soak it up') and states nothing about the organisation's FinOps/procurement process or tooling being wired to one provider; the AI infers a process imbalance that the answer does not state and that its flexibility contradicts.
    - [us.openai.gpt-5.6-terra] FAIL: The response states a commercial commitment, but no organisational FinOps, procurement process, governance, or tooling imbalance; Azure’s commitment alone does not establish a process-capability gap versus AWS.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a commercial spend commitment on Azure and on-prem contract terms, which is a placement driver rather than an organisational process or tooling fact. It says nothing about FinOps, procurement or governance practice on any target. AWS being 'not selected' only means it lacks a commitment, which is not a process imbalance. The AI's reason reads the unselected AWS as a FinOps/procurement process gap, which the answer does not state.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/WCQ002~>F006 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "About 15 percent of the back-office business rules sit in T-SQL stored procedures and SQL Agent jobs in the finance and order databases. Moving to SQL Server on any cloud keeps them working unchanged; only a move to a different database engine would require rewriting them, which is not planned."}
**AI link decision for F006:** LINKED — T-SQL stored procedures and SQL Agent jobs are managed-DB features (embedded logic) with equivalents on other engines, but the response states they are unchanged on SQL Server on any cloud, limiting the drag to a cross-engine scenario not planned.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: SQL Server is a commercial DB every target offers as-is, which F006 explicitly excludes; the response states it is unchanged on any cloud, so there is no provider-unique dependency and this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly says the SQL Server logic works unchanged on any cloud, so SQL Server is not stated to be unique to the current on-premises provider or unavailable as-is on either target.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F006 excludes commercial databases that every target offers as is, and the answer says SQL Server runs unchanged on any cloud, so it states no provider-unique service dependency. The AI's link rests on a hypothetical cross-engine scenario that the answer says is not planned.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: T-SQL embedded logic is a SQL Server-specific feature set portable across targets as a commercial DB equivalent; the reason ties the drag to engine-specific features, a defensible service-dependency link.
    - [us.openai.gpt-5.6-terra] FAIL: SQL Server is stated to work unchanged on any cloud, so the answer does not establish reliance on a service unique to the current provider or unavailable on either target.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says SQL Server on any cloud keeps the logic working unchanged. F006 treats a commercial database that every target offers as it is as NOT a dependency. The decision to link is therefore wrong, and the stated reason (equivalents on other engines, limited to SQL Server portability) does not show provider-unique reliance.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SQL Server is a commercial database every target offers, so by F006's uniqueness test it is NOT a provider-specific dependency and this should be NOT LINKED; the LINKED decision is the opposite of mine.
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly says SQL Server on any cloud keeps the logic working unchanged, so it does not establish a service unique to the current provider that targets lack.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F006 counts only services that the target providers do not offer as they are. The answer says SQL Server runs unchanged on any cloud, and F006's definition names commercial databases that every target runs as NOT a dependency. The AI's LINKED decision is therefore wrong, and its own reason concedes SQL Server is available everywhere.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: T-SQL stored procedures are managed-DB embedded-logic features with equivalents on other engines; the embedded-logic dependency is a service-dependency drag, so LINKED with an accurate reason is justified.
    - [us.openai.gpt-5.6-terra] FAIL: The response states SQL Server can run unchanged on any cloud, so it does not establish a service unique to the current provider or unavailable as-is on the targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: SQL Server is offered as it is by every target (AWS, Azure), and the answer says the logic works unchanged there. F006 says commercial databases that every target runs are NOT a dependency, so no provider-unique service is stated. The LINKED decision is wrong.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SQL Server/T-SQL is a commercial database both targets offer; the response states it keeps working unchanged on SQL Server on any cloud, so the service-dependency link is weak but the reason is true to the answer and a conditional drag is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: SQL Server is stated to work unchanged on any cloud, so the answer does not establish reliance on a service unique to the current provider or unavailable as such on either target.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F006 excludes commercial databases that every target offers as is, and SQL Server runs on any cloud. There is no unique-service dependency, and the reason rests on a hypothetical engine change the answer rules out, so NOT LINKED was right.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/WCQ010~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "Licence mobility is restricted and adds cost, but doesn't block the move. The SQL Server and Windows Server licences are governed by Software Assurance and the vendor's cloud-deployment rules: on some platforms they can be reused, on others Windows Server has to switch to licence-included pricing or dedicated hosts. A couple of packaged back-office applications are under vendor agreements that tie support to specific certified configurations, so re-platforming them means a vendor support review before cutover. Together that's a licence true-up and a vendor support review — a few months of procurement and legal work before the estate can move."}
**AI link decision for F003:** LINKED — Licence true-up and vendor support review needed before move; no provider-specific FinOps or procurement practice stated, implying single-provider process wired to current estate.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a one-time licence/procurement effort, not a cross-provider process gap; the AI's reason infers 'no FinOps or procurement practice' from licensing facts, reading absence as a stated imbalance (a placement/licensing fact read as a capability gap).
    - [us.openai.gpt-5.6-terra] FAIL: The response states procurement/legal licence work and support review, but does not state a provider-specific organisational process, tooling, or target capability imbalance; the claimed absence of FinOps/procurement practice is fabricated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states licence true-up, procurement and legal work, which is a process fact that plausibly meets the Small row (routine procurement/support-agreement paperwork). However, the AI's reason asserts single-provider process 'implied' from the absence of any FinOps or procurement practice. The answer states no such practice or gap, so the reason rests on a fabricated inference.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Licence true-up and vendor support review are a procurement/legal process needing bounded administrative adaptation before the move — a defensible process-dimension (F003) drag; reason states it is tied to no specific provider and is administrative, true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states procurement/legal and vendor-review work but identifies no provider-specific process/tooling capability or imbalance across AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a licence true-up and vendor support review, which is procurement/legal paperwork. It states nothing about the organisation's multicloud experience, governance, FinOps or tooling on any target. The link rests on a technology/licence fact and the AI's 'implying' is not a one-step inference of a process imbalance across targets.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Workload answer states a licence/procurement fact tied to no specific provider and shows no imbalance between aws and azure; under cross-provider rules this should be NOT LINKED, and the AI's own reason concedes it is tied to no provider.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes procurement, licensing, and vendor-support review work but states no provider-specific organisational process/tooling capability or imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states licence true-up, procurement and legal work, and a vendor support review. These are licence and vendor-agreement facts, not a gap in multicloud governance, FinOps, or operating processes. The AI calls it a process imbalance tied to no provider, but it states no organisational process imbalance across the targets, so the link is not justified.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a one-off licence true-up and vendor support review tied to no provider; it states nothing about the organisation's multicloud process/tooling imbalance across targets, so this is a procurement/legal step not an F003 process-maturity drag.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes generic licensing, procurement, legal, and vendor-support work, but does not state a provider-specific organisational process/tooling capability or an imbalance across AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a licence true-up and vendor support review, described as a few months of procurement and legal work. That is organisational process, and it matches the Small example of routine procurement/support-agreement paperwork. The AI's inference is stated, so the link is justified.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states a licence true-up and vendor support review — procurement/legal activities tied to the move, not an imbalance in the organisation's cross-provider process/tooling between targets; it states no provider-shaped process gap for F003.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes workload-specific procurement/legal work but does not state provider-specific organisational process or tooling capability, nor an imbalance across AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a licence true-up, a vendor support review and months of procurement and legal work before the move. That is organisational process, matching the Small example of routine procurement/support-agreement paperwork. It bears on process in one step, and neither side leans on a technology fact alone. LINKED is defensible.

---

### DOSSIER — Factor links (readiness) — Link decision justified — gcp-ml-data-gravity/DPQ_D004~>F006 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does a provider offer solution accelerators such as reference patterns, reusable code, tooling, or best practices frameworks which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "Training artefacts sit in Cloud Storage with lifecycle policies, and we built the stack from the provider's Vertex AI reference architectures and solution templates — the ones that wire Vertex AI Pipelines, BigQuery ML, Cloud Storage and Pub/Sub into an end-to-end ML pipeline. Those templates gave us the initial IaC and the service wiring. The actual patterns underneath — feature engineering, training workflows, serving — are bread-and-butter for the 10 ML engineers, who know them regardless of which cloud they're on. Doing the same on another provider would be a job of rewriting the IaC and swapping in the equivalent services, not designing something new."}]}
**AI link decision for F006:** NOT LINKED — Response states the stack was built from provider reference architectures but that the underlying patterns are standard and moving would mean rewriting IaC and swapping equivalent services, not a proprietary service dependency drag.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer explicitly says underlying patterns are standard and moving is rewriting IaC and swapping equivalent services, not a load-bearing proprietary service dependency; NOT LINKED matches and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states the stack wires GCP services into the ML pipeline and moving requires swapping equivalent services, which supports a provider-specific service dependency with a substitution effort even though the underlying patterns are standard.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names Vertex AI Pipelines, BigQuery ML and Pub/Sub as the wired services. It says the move means 'swapping in the equivalent services', which is a service-substitution fact with a consequence in F006's dimension. That fits at least a Small or Medium row, 'provider-specific service in a category available elsewhere'. The AI's reason that this is 'not a proprietary service dependency drag' is a weak ground for not linking, so a link was warranted.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states equivalent services exist and moving is IaC rewrite plus swapping equivalents, with patterns provider-agnostic; no load-bearing proprietary-service dependency drag stated, so NOT LINKED is defensible and true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: Although GCP services are named, the response explicitly says equivalent services can be swapped in and does not state a unique or proprietary service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names Vertex AI Pipelines, BigQuery ML and Pub/Sub, and says the move means swapping in equivalent services. That is still a stated technology fact about provider-specific managed services in categories available elsewhere. It fits the Medium row of a systematic rebuild of the service wiring, or at least the Small row. The AI's NOT LINKED decision is wrong because it dismisses the dependency as 'no proprietary service dependency drag'.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states the stack uses GCP-specific services (Vertex AI Pipelines, BigQuery ML) and moving means swapping equivalent services — a provider-specific-service dependency in F006's dimension, so NOT LINKED is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that Vertex AI, BigQuery ML, Cloud Storage and Pub/Sub are wired into the workload and must be swapped for equivalents, which supports a provider-specific service dependency even though the underlying patterns are portable.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer names Vertex AI, BigQuery ML and similar services but states that equivalent services can be swapped in and the patterns are portable. It states no unique-service dependency beyond use alone, and rewriting IaC is process or tooling rather than F006's dimension. Not linking is defensible, and the reason is accurate.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer explicitly frames the move as rewriting IaC and swapping in equivalent services (not designing something new), describing portable patterns rather than a load-bearing proprietary service dependency; NOT LINKED is defensible and the reason reflects the answer's own words.
    - [us.openai.gpt-5.6-terra] FAIL: The response states an end-to-end pipeline wired to Vertex AI Pipelines, BigQuery ML, Cloud Storage, and Pub/Sub, with equivalent services needing substitution; that is a provider-service dependency with a bounded replacement path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names Vertex AI Pipelines, BigQuery ML and Pub/Sub, and says the move means 'swapping in the equivalent services'. That is a stated reliance on provider-specific services in categories available elsewhere, which meets the Medium row (substitution with a known path) or at least the Small row. It is a technology fact in a workload-coupling factor, so it should be linked. The AI's reason, that this is only portable patterns and standard migration effort, overlooks the service dependency itself.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response says moving is swapping in equivalent services and rewriting IaC, patterns known regardless of cloud — no proprietary service with no equivalent; NOT LINKED is correct and the reason is faithful.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that the GCP stack wires provider services and that another provider requires swapping equivalent services, which supports a provider-specific service dependency with a substitution path; F006 does not require that no equivalent exists.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the stack uses Vertex AI Pipelines and BigQuery ML wired by GCP templates, and that moving means swapping in equivalent services. That is a provider-specific service in a category available elsewhere, a Medium or Small substitution drag. The AI's NOT LINKED reason ignores that service swap and focuses on the portable patterns. It should be linked.

---

### DOSSIER — Factor links (readiness) — Link decision justified — gcp-ml-data-gravity/WCQ010~>F001 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier that blocks changing the workload, but there is real overhead. The 10 ML engineers are certified on GCP and have no hands-on experience on another platform, so any re-platforming would need a structured retraining programme first. The $3.5M/year committed use discount on TPU and compute keeps billing whatever we do, so moving compute off-platform during the term means paying on both sides. And the TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere. None of it stops a change outright; it adds months of training and remediation and a period of double spend."}
**AI link decision for F001:** NOT LINKED — The response states skills gaps, double-spend costs and a need for retraining, which are people/process/financial concerns, not technology modification effort in F001's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states TPU v4 jobs and Vertex pipeline pod configs need reworking to run elsewhere — a technology modification effort in portability's dimension.
    - [us.openai.gpt-5.6-terra] PASS: The stated need to rework TPU v4 training jobs and pod configurations in Vertex AI pipelines is a workload technology modification effort relevant to portability.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that TPU v4 training jobs and pod configurations inside Vertex AI pipelines need reworking before they could run elsewhere. That is a technology modification effort in the compute layer, so linking is right and the reason is true to the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states TPU v4 jobs and pod configs in Vertex AI pipelines 'would need reworking before they could run elsewhere' — a stated technology modification-effort fact in F001's dimension; NOT LINKED ignores it.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly states that TPU v4 training jobs and pod configurations inside Vertex AI pipelines would need reworking elsewhere, a workload technology modification effort in F001's dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a technology fact: "TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere." That is modification effort in F001's dimension (Medium or Large). The AI's reason only addressed skills and cost and ignored this statement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states TPU v4 jobs and pod configs inside Vertex AI pipelines would need reworking before running elsewhere — a stated technology modification drag in F001's dimension; the NOT LINKED reason ignores this and wrongly claims only skills/cost facts.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly states that TPU v4 training jobs and pod configurations inside Vertex AI pipelines would need reworking to run elsewhere, a technology modification consequence in F001's portability dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states that the TPU v4 training jobs and pod configurations inside the Vertex AI pipelines need reworking before they can run elsewhere. That is a technology fact with a modification-effort consequence, so it should be linked. The AI's reason ignores it and cites only skills and cost.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states TPU v4 training jobs and pod configurations inside Vertex AI pipelines 'would need reworking before they could run elsewhere' — a technology modification fact in F001's dimension; NOT LINKED is the wrong call. FAIL candidate, but judging strictly the AI overlooked a stated technology rework consequence.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly states that TPU v4 training jobs and pod configurations in Vertex AI pipelines would need reworking to run elsewhere, a workload-modification consequence in F001.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a technology fact: TPU v4 training jobs and pod configurations inside Vertex AI pipelines need reworking before they can run elsewhere. That is modification effort in F001's dimension, at least Medium. The AI's reason ignores this and wrongly says there is no technology consequence.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states TPU v4 jobs and pod configs in Vertex AI pipelines 'would need reworking before they could run elsewhere' — a stated technology reconfiguration drag squarely in F001's dimension; NOT LINKED ignores this fact.
    - [us.openai.gpt-5.6-terra] FAIL: The stated TPU v4 training jobs and pod configurations inside Vertex AI pipelines would need reworking elsewhere, directly establishing a workload-modification portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states that the TPU v4 training jobs and pod configurations inside Vertex AI pipelines need reworking before they could run elsewhere. That is a technology fact about modification effort, so it should be LINKED. The AI's reason ignores it.

---

### DOSSIER — Factor links (readiness) — Link decision justified — gcp-ml-data-gravity/WCQ010~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier that blocks changing the workload, but there is real overhead. The 10 ML engineers are certified on GCP and have no hands-on experience on another platform, so any re-platforming would need a structured retraining programme first. The $3.5M/year committed use discount on TPU and compute keeps billing whatever we do, so moving compute off-platform during the term means paying on both sides. And the TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere. None of it stops a change outright; it adds months of training and remediation and a period of double spend."}
**AI link decision for F003:** LINKED — A $3.5M/year committed use discount on GCP with no equivalent on AWS or Azure implies a FinOps/procurement process wired to one provider, a process imbalance across targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The $3.5M/year committed-use discount on GCP is a single-provider FinOps/procurement commitment, a process imbalance against the unselected targets, matching F003's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The committed-use discount and resulting double spend state a financial commitment, but do not state or plainly imply a GCP-specific FinOps/procurement process or tooling gap across targets; the reason also invents no equivalent on AWS or Azure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The $3.5M/year committed use discount is a billing commitment, and the answer says nothing about FinOps practice, procurement process or tooling. The AI inferred a process gap from a cost fact alone, and 'no equivalent on AWS or Azure' is not stated. The 'retraining programme' point is a people fact, not a process one. The remaining facts are technology and cost facts, so the link is not justified.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states a spend commitment and retraining but no organisational process/tooling imbalance across targets; NOT LINKED is defensible as technology/people facts alone don't establish an F003 process gap.
    - [us.openai.gpt-5.6-terra] FAIL: The team's GCP-only certification and lack of hands-on experience elsewhere plainly imply no established operating practice on the other targets, creating an inferred cross-provider process/experience imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F003's own paragraph counts a people fact that implies no operating experience on a target. The engineers have "no hands-on experience on another platform" and a structured retraining programme is needed first. That implies no operating practice on the other targets, which is a linkable inference. The AI dismissed it as people facts alone.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states a skills gap (people/F004) and a spend commitment (commercial), but no organisational process/tooling imbalance across providers; NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The stated lack of hands-on experience outside GCP plainly implies an organisational operating-practice gap on other providers, as F003 expressly permits as an inference from a people response.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F003 counts a people response when it implies no operating practice on a target. The engineers have no hands-on experience on any other platform, and the answer ties the capability to GCP alone. One inferred step gives a process and experience imbalance, so it should be linked. The AI dismissed it as only an F004 fact.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The $3.5M/year committed use discount is a single-provider spend commitment implying FinOps/procurement practice wired to GCP with no equivalent on AWS/Azure — a process imbalance; LINKED is justified and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: A GCP committed-use discount and double-spend exposure are financial facts, not stated organisational process or tooling facts; the response does not state that AWS or Azure lack an equivalent or that FinOps/procurement is provider-wired.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a $3.5M/year committed use discount that keeps billing, plus double spend, which implies a FinOps/procurement process tied to GCP. The AI links it and the inference is reasonable, although 'no equivalent on AWS or Azure' goes slightly beyond the text. The GCP-only certification and retraining also bear on process experience.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response states a spend commitment and retraining need but no organisational process/tooling apparatus wired to one provider; NOT LINKED is defensible and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The team’s lack of hands-on non-GCP experience and required structured retraining plausibly implies missing operational practice on other targets, which the factor expressly permits as an inferred process gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F003 counts a people response when it implies a gap in organisational experience on a target. Engineers with no hands-on experience off GCP imply no operating practice on AWS or Azure, which is a labelled inference. The answer should be LINKED, and the AI's reason treats the skills gap as outside F003.

---

### DOSSIER — Factor links (readiness) — Link decision justified — hybrid-on-prem-aws/WCQ010~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The workload is deeply integrated with proprietary SCADA and OT systems from industrial vendors, whose licence agreements are tied to specific certified hardware and software configurations. Changing the implementation — abstracting the historian databases, say, or re-platforming the edge compute — would mean fully revalidating the safety and operational certifications on those SCADA systems, which typically runs 12–18 months and has to be done before anything goes live on the factory floor. On top of that, the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack, and because the architecture is so tightly coupled there are no automated integration tests over the SCADA-to-cloud data paths — so there's no way to confirm a change hasn't broken a critical control loop short of manual re-certification."}
**AI link decision for F003:** NOT LINKED — The response states SCADA licence and certification constraints and a lack of cross-cloud hands-on experience, but these are technology/people facts with no stated consequence in F003's organisational process or tooling dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states technology coupling and a people skills gap but no organisational process/tooling fact; NOT LINKED is correct and the reason faithfully describes the response.
    - [us.openai.gpt-5.6-terra] FAIL: The team’s lack of hands-on experience outside AWS plausibly implies no established operating practice on the non-AWS targets, creating an F003 process/experience imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the team has no hands-on work outside AWS Outposts and Direct Connect, and there is no automated integration testing on the SCADA-to-cloud paths. F003 explicitly counts no production experience on a target as implying no operating practice there, so it should be linked. The AI wrongly dismissed this as people/technology only.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states technology coupling, licence/certification and a skills/testing gap but no organisational process/tooling imbalance across targets; NOT LINKED is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The team's stated lack of hands-on experience outside the current AWS stack plainly implies an AWS-only operating-practice gap, which is a permitted one-step inference for F003.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the team has no hands-on experience outside AWS Outposts and Direct Connect, and that there are no automated integration tests over the SCADA-to-cloud paths. F003 counts no production experience on a target as an inferred process gap, and a fact tied to one provider means the other targets lack it. The AI's NOT LINKED treats these as only technology and skills facts, which is wrong.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states no automated integration tests over the SCADA-to-cloud data paths — an organisational tooling/process gap wired to the current single-provider stack — which bears on F003's process/tooling dimension, so NOT LINKED is the wrong decision.
    - [us.openai.gpt-5.6-terra] FAIL: The stated lack of hands-on experience outside the current AWS stack plainly supports an inferred absence of operating practice on other targets, which is an F003 process/experience imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F003's own text counts a people fact implying no operating practice on a target. The answer says the team has not worked hands-on outside the AWS Outposts/Direct Connect stack, and that no automated integration tests cover the SCADA-to-cloud paths. These imply a process and tooling gap, so NOT LINKED is wrong.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states no org process/tooling fact in F003's dimension; the lack of experience outside AWS is a people fact, and NOT LINKED without inferring a process gap is defensible and not fabricated.
    - [us.openai.gpt-5.6-terra] FAIL: The stated lack of hands-on experience outside the current AWS stack plainly implies, in one step, no established operating practice on other targets, which bears on F003's process/experience dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F003's own definition says a team with no hands-on operation on a target implies no operating practice there, so inferring a process gap is allowed. The answer states the team has not worked outside the AWS Outposts/Direct Connect stack, and it also has no automated tests. NOT LINKED wrongly dismisses these as people and technology facts only.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The stated facts are technology coupling, licence/certification and missing integration tests — technology facts, not an organisational process/tooling imbalance; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The team has not worked hands-on outside the current AWS stack, which plainly implies an AWS-concentrated operating-practice gap and thus a cross-provider process/experience imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the team has no hands-on experience outside the AWS Outposts/Direct Connect stack. F003 counts that as an inferred gap in operating practice on the other targets, so it should be LINKED. The AI ignored this statement and cited only licence and test facts.

---

### DOSSIER — Factor links (readiness) — Link decision justified — mainframe-channels-lease-exit/DPQ_C007~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The bank has an existing enterprise discount commitment with this provider of about 8 million dollars a year with roughly 10 months left on the current term, taken out to support the digital-channels estate. The channels programme is only one consumer and the rest of the digital business unit already draws down most of the annual minimum, so this workload is a moderate incremental share rather than the whole commitment, and convertible reserved instances within it provide an exchange path. The remaining term is under a year and the exposure is moderate, so the commitment is a real but not overwhelming pull."}, {"provider": "gcp", "response": "The bank has no spend commitment with this provider at all — the relationship is limited to time-boxed promotional migration credits offered during the sales process, with no minimum-spend contract, reserved capacity or committed-use agreement in place. Because there is no contractual obligation, placing the workload elsewhere would strand nothing. The only financial incentive is the short-term promotional credit, which creates negligible lock-in."}]}
**AI link decision for F003:** LINKED — AWS has an $8M/yr enterprise spend commitment while GCP has none, creating a FinOps/procurement imbalance in F003's process dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a commercial spend commitment (AWS $8M/yr, GCP none); it states no fact about the organisation's FinOps/procurement process or tooling, and a spend commitment alone is a commercial/financial fact, not an organisational-process capability gap, so F003 should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an AWS spend commitment and no GCP commitment, but it does not state an organisational FinOps, procurement, governance, or tooling capability gap across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a commercial spend commitment (AWS about $8M a year, GCP none). That is a placement driver, not a fact about FinOps, process or tooling maturity. F003's spend-commitment examples need a second fact, an absent FinOps practice, which the answer never gives. The AI's 'FinOps/procurement imbalance' is therefore asserted rather than stated, and the link should not stand.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states AWS has an $8M/yr single-provider discount commitment while GCP has none — a provider-shaped FinOps/procurement imbalance in F003's process dimension, bound to the question's scope; reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states unequal spend commitments, but does not state an organisational FinOps, procurement process, or tooling capability gap between AWS and GCP.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a commercial fact: an $8M/yr AWS commitment and no GCP commitment. That is a placement and lock-in driver, not a statement about FinOps, procurement or governance process or tooling on either target. The AI's "FinOps/procurement imbalance" reason asserts a capability gap the answer never states, so NOT LINKED is the right call.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has an $8M/yr single-provider spend commitment while GCP has none; this plausibly implies a FinOps/procurement process shaped to one provider that the weaker target lacks, a drag in F003's FinOps-practice dimension, and the reason states only facts the answer gives.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an AWS spend commitment and no GCP commitment, but does not state organisational FinOps, procurement processes, or tooling; the claimed process imbalance is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a commercial fact: an AWS spend commitment and no GCP commitment. That is a placement driver, not a fact about the organisation's FinOps, procurement or multicloud process or tooling. The AI's reason of a 'FinOps/procurement imbalance' asserts a practice gap the answer never states, so this should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a commercial spend commitment (AWS $8M/yr, GCP none), a financial/placement fact, not a process or tooling gap; it even states an exchange path and existing BU drawdown, implying FinOps capability exists, so reading this as a multicloud-process imbalance treats a commercial driver as a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an AWS spend commitment and no GCP commitment, but no organisational FinOps, procurement process, or tooling capability imbalance; the stated FinOps/procurement imbalance is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a financial commitment (AWS about $8M/yr with roughly 10 months left, GCP none), which is a commercial placement driver and not a fact about organisational process or tooling. It says nothing about FinOps practice, governance or landing zones on either target. The AI's "FinOps/procurement imbalance" is not stated in the answer, and GCP lacking a commitment is not a process gap. This should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only a spend commitment (a financial/commercial lock-in fact) and says nothing about the org's FinOps/procurement process or tooling; the AI infers an 'AWS-shaped FinOps/procurement process' the response never states, reading a financial fact as a process-capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an AWS spend commitment and no GCP commitment, but does not state an organisational FinOps or procurement process shaped around AWS; the AI’s claimed process adaptation is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a commercial fact: an AWS spend commitment of about $8M a year, and none with GCP. That is a placement driver, not a fact about the organisation's process or tooling. The AI's reason says the FinOps/procurement process is shaped around AWS, but the answer never states that. The F003 rows that cover spend commitments also need a missing FinOps practice, and the answer says nothing about FinOps. This should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — mainframe-channels-lease-exit/DPQ_D001~>F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The digital channels must meet the financial regulator's outsourcing and operational-resilience requirements under the EBA Guidelines on Outsourcing Arrangements (EBA/GL/2019/02) and PRA SS2/21. Those requirements are provider-neutral and do not name any provider, but today the channel services are certified within this provider's financial-services compliance scope — specifically the SOC 2 Type II and ISO 27001 certification frameworks, where the in-scope services, the provider's Artifact attestations, and the control mappings and outsourcing register entries the bank has filed with the supervisor are all built on this provider's specific services and their certified scope. Moving to another cloud would require re-verifying that the equivalent services fall within the target provider's SOC 2 and ISO 27001 scope and rebuilding the control mappings and filed evidence chain on the new provider. The requirement is met on the current certified implementation here; no law forces this provider."}]}
**AI link decision for F001:** LINKED — Control mappings and filed evidence chain built on this provider's specific certified services must be rebuilt on a target provider, a bounded re-verification and audit effort bearing on modification effort.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response describes control-mapping and evidence-chain rebuild (a controls/compliance effort owned by F008), not modification of the workload's own code, data model, identity, networking or compute; the AI reads audit/control re-verification as F001 modification effort, which is not F001's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes control mappings, attestations, and audit evidence rebuilding, not modification of the workload’s code, data, integrations, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only compliance facts (certification scope re-verification, control mappings, filed evidence chain) and no code, data model, identity or networking change to the workload. That is a controls drag for F008, not modification effort, so linking F001 is not justified.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states control mappings, evidence chains and outsourcing register entries must be rebuilt — a controls/evidence concern (F008), not modification of the workload's own code, data model, integration, identity or compute; it states no technology-modification drag for F001.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes compliance evidence and control-mapping rework, not modification of the workload’s own code, data model, integrations, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that control mappings, filed evidence and the outsourcing register entries are built on this provider's services and must be rebuilt on a new provider. That is a technology/modification effort the answer actually states, so LINKED is right and the reason is true to the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only compliance control mappings and evidence chains must be rebuilt — a controls/process fact (F008), not a modification of the workload's own code, data model, identity, networking or compute, so F001's portability dimension is not engaged.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes compliance evidence, control mappings, and audit re-verification, not modification of the workload’s code, architecture, data, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a compliance evidence-chain rebuild and re-verification, which is a controls/process burden. It states no code, data model, identity, networking or compute change, so there is no technology modification effort for F001. The AI's reason about rebuilding the evidence chain is not a modification of the workload.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only control-mapping/evidence-chain rebuilding, a controls/process consequence (F008/F006); it states no modification of the workload's own code, data model, identity, networking or compute, so it does not bear on F001's modification-effort dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes compliance evidence, control mappings, and re-verification processes, not modification of the workload’s code, data model, integrations, networking, identity, or compute.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that control mappings and the filed evidence chain must be rebuilt and re-verified on a new provider. That is bounded policy-translation and validation work, which fits a Medium-type portability drag. The AI's reason matches what the answer states. This is a borderline link, but overlap with F006 and F008 is allowed.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states control mappings and filed evidence chain are built on this provider's specific services and must be rebuilt/re-verified to move — a reconfiguration/rebuild effort bearing on portability; LINKED is defensible and reason tracks the words.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes compliance evidence, control mappings, and re-verification work, not modification of the workload's code, data model, integrations, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states re-verifying certification scope and rebuilding control mappings and filed evidence. That is a controls and re-attestation drag (F008). It states no code, data-model, identity or network modification effort, and it says no law forces the provider, so there is no certification barrier either. The AI's reason rests on controls effort, not portability effort.

---

### DOSSIER — Factor links (readiness) — Link decision justified — mainframe-channels-lease-exit/DPQ_D009~>F006 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have compliance or controls requirements that can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The channel layer's security controls and audit evidence (the SOC 2 Type II report and the evidence reviewed by the regulator each year) are scoped to the on-premises data centre and its physical and network controls. Running the channels on a cloud provider means re-scoping the controls, collecting new evidence over a full audit period and re-presenting it to the regulator, roughly six to nine months of compliance work."}]}
**AI link decision for F006:** LINKED — SOC 2 Type II audit evidence scoped to the on-premises data centre requiring re-scoping, new evidence collection and regulator re-presentation states compliance evidence tooling that must be rebuilt.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states compliance evidence scoped to on-premises needing re-scoping and re-presentation, matching F006's compliance evidence tooling that must be rebuilt; link and reason are true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although re-scoping certification evidence can bear on F006, the reason fabricates that compliance evidence tooling must be rebuilt; the answer states new evidence collection and audit work, not tooling.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a compliance re-scoping and re-evidencing burden, not reliance on a provider-unique service, API or feature. F006's uniqueness test is not met, and "compliance evidence tooling that must be rebuilt" is not stated. The AI's reason adds a fact the answer does not give.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Audit evidence scoped to on-premises that must be re-collected and re-accredited plausibly matches F006's compliance evidence/tooling rows; reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states control re-scoping and new audit evidence collection, but does not state that provider-specific compliance evidence tooling must be rebuilt.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that the SOC 2 Type II evidence is scoped to the on-premises data centre and must be re-scoped, re-collected and re-presented to the regulator. That is a compliance and evidence rebuild, which matches the Medium example 'compliance certification scope... re-verified, or evidence tooling rebuilt'. The AI's reason is true to the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response describes audit scope tied to the on-premises data centre and regulatory re-presentation, a controls-portability/process matter owned by F008; it names no proprietary service/tooling dependency, and the reason asserts 'evidence tooling that must be rebuilt' which the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports compliance re-scoping and new audit evidence, but it does not state that compliance evidence tooling must be rebuilt.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says compliance evidence (SOC 2 report, regulator-reviewed evidence) is scoped to the on-premises estate and must be re-collected and re-presented. This matches the Medium row for compliance scope and evidence tooling that must be re-verified or rebuilt, so a link is justified and the AI's reason is true to the answer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states compliance evidence/controls tethered to on-premises must be re-scoped, re-collected and re-accredited — a provider-specific evidence/tooling dependency in F006's dimension; LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states control scoping and audit re-evidence work, but identifies no proprietary service or compliance evidence tooling that must be rebuilt; the AI's reason invents that tooling dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states audit-scope and evidence re-collection work, which is a controls/process re-accreditation burden for F008. It states no provider-specific service, API or feature and no tooling that must be rebuilt, so the AI's "evidence tooling that must be rebuilt" reason asserts a fact the answer does not state.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The reason asserts provider-specific compliance 'evidence tooling to be rebuilt', but the answer states re-scoping audit scope and re-collecting/re-presenting evidence over an audit period — a controls/audit drag (F008), not a stated proprietary-service/tooling dependency.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes re-scoping controls and producing new audit evidence, but does not state provider-specific compliance evidence tooling that must be rebuilt.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states on-premises-scoped compliance controls and audit evidence that must be rebuilt, re-collected and re-presented to the regulator. This matches F006's Medium/Large example of evidence tooling to be rebuilt and re-accredited, so LINKED is right and the reason is faithful to the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — media-analytics-colo-exit/DPQ_C007~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "There is an existing spend commitment here tied to the company's advertising relationship — about $3M a year, with roughly ten months left on the current term. This analytics workload's warehouse and ML spend is earmarked to go against it, so landing here helps draw the remaining commitment down. It is one meaningful chunk of that commitment, not the whole thing."}, {"provider": "aws", "response": "The streaming platform already carries a large commitment here, but the existing streaming workloads burn through all of it regardless of where this analytics workload lands. This workload would be a tiny slice of it, and moving it off would not drop the company under any threshold or leave a shortfall."}]}
**AI link decision for F003:** LINKED — GCP has an existing $3M spend commitment the analytics workload is earmarked against; AWS has a large commitment already fully consumed, creating a FinOps/procurement imbalance between the targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states commercial spend commitments (placement/commercial drivers), not any fact about the organisation's FinOps processes or tooling; reading the commitment as a 'FinOps/procurement imbalance' treats a spend-commitment placement driver as a capability gap, which the factor excludes — no process/tooling fact is stated or implied, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states differing spend commitments and workload allocation, but no organisational FinOps, procurement process, or tooling capability gap between GCP and AWS.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend commitments (GCP ~$3M with ~10 months left, AWS large but already consumed). That is a commercial placement driver, not a fact about FinOps, process or tooling capability. It states no missing FinOps practice, so there is no process imbalance between targets, and the AI's 'FinOps/procurement imbalance' is not supported by the answer. NOT LINKED was correct.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states existing spend commitments on both targets but no fact about the organisation's FinOps process/tooling or any gap in it; the AI read a commercial spend difference as a process-capability imbalance, which F003's process dimension does not support without a stated 'no FinOps practice' fact.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states differing commercial commitments, but it does not state an organisational FinOps, procurement, governance, or tooling capability/process gap across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend commitments on GCP and AWS, which are commercial placement facts. It states no FinOps, procurement or process/tooling gap, so the 'FinOps/procurement imbalance' reason is not stated in the answer and the link should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states commercial spend commitments on both targets but no fact about the organisation's FinOps/procurement process or tooling; a spend commitment alone is not a process-maturity imbalance, and the answer actually shows the commitments are being managed, so there is no stated or one-step-implied process gap to link.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states uneven commercial commitments, but no organisational FinOps, procurement process, or tooling capability gap; the claimed process imbalance is not stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives only commercial commitments: GCP has about $3M a year earmarked for this workload, and AWS has a large commitment already consumed by other workloads. It states no FinOps, procurement or process practice on either target. The commitment is a placement driver, not a process gap, and the Large row needs a commitment AND no FinOps practice. The AI's claimed 'imbalance in FinOps/procurement process' is not stated, so NOT LINKED was the right call.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states differing spend-commitment facts but nothing about the organisation's FinOps/procurement process or tooling; the AI read a commercial placement driver as a process imbalance, which F003 (process-dominant) does not support — NOT LINKED was correct.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes uneven commercial commitments and workload allocation, but states no organisational FinOps/procurement process or tooling gap between targets; a commitment alone is not a process-capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend commitments, which are placement and commercial drivers; it states no FinOps, procurement process or tooling gap on either target, and both targets have a commitment. The AI's 'FinOps/procurement position differs' is an unstated inference, so NOT LINKED is correct.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only differing commercial spend positions (both described as flexible/non-binding) and nothing about the org's FinOps process or tooling lacking or being provider-wired; the AI reads a spend-commitment difference as a FinOps/procurement capability imbalance, which is a placement/commercial driver, not a stated process-dimension gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states differing commercial commitment exposure, but no organisational FinOps process, procurement practice, governance, or tooling gap between targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial spend commitments on GCP and AWS. These are a placement driver, not a process, FinOps or tooling capability gap. The AI's claim of a differing FinOps/procurement position is not stated in the answer, so NOT LINKED is correct.

---

### DOSSIER — Factor links (readiness) — Link decision justified — on-prem-legacy-migration/DPQ_C001~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The Oracle Database Enterprise Edition processor licences are perpetual and counted on-premises with Oracle's 0.5 core factor. Oracle's terms penalise running them on the public clouds: on the clouds Oracle authorises, its policy counts two vCPUs as one processor licence with no core factor, so running the same databases there needs roughly twice the licences, about 48 extra processor licences for this estate, unless the databases move to an Oracle-operated service. On top of that, the databases run as Oracle Real Application Clusters, and Oracle does not support RAC on any of the public clouds' general-purpose compute, so moving the clusters there would leave them without Oracle vendor support or force a re-platform onto an Oracle-operated service. Staying on the current on-premises servers keeps the existing licences valid and supported with no new purchase, which ties the databases to on-premises."}]}
**AI link decision for F003:** LINKED — Oracle licence terms penalise all three cloud targets equally (roughly double licences or re-platform), and no target is selected — a single-provider licence restriction affecting all targets with no cross-provider FinOps/procurement practice.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only licence/technology facts; it says nothing about the organisation's FinOps/procurement process, so the reason's 'no cross-provider FinOps/procurement practice' is a fabricated capability gap inferred from a technology fact alone.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licensing and RAC support constraints, but no organisational process, tooling, FinOps, procurement practice, or cross-provider maturity gap; the claimed absence of such practice is fabricated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only licence-metric and RAC-support technology facts and nothing about organisational process, FinOps, procurement or multicloud practice. The AI's reason asserts 'no cross-provider FinOps/procurement practice', which is fabricated. A licence restriction is a placement driver, not a process gap, so NOT LINKED is correct.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/licence facts tied to one provider; it states no organisational FinOps or procurement process fact, so the reason's 'no FinOps or procurement practice across providers' is fabricated, not stated or implied.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licensing and RAC support facts, not organisational FinOps, procurement, governance, or multicloud process; absence of stated practice cannot establish a process gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: NOT LINKED was correct. The answer states only licence terms and technology facts, which are a placement driver and not a statement about the organisation's process, people or tooling. The AI's reason rests on 'no FinOps or procurement practice is stated', an inferred gap from silence, so the link is not justified.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/licensing facts; it gives no organisational process, FinOps or tooling fact, and the reason relies on a WCQ010 'no cross-provider FinOps practice' secondary that does not appear in any shown response here, so the capability-gap link is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licence and RAC support constraints, not organisational process or tooling, and the reason fabricates a WCQ010 FinOps fact not present in this answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only licence-count and support terms, which are technology and licensing facts with no organisational process, tooling or FinOps fact. The AI's reason relies on a statement from another response (WCQ010) that this answer does not contain. This should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only licence/support technology facts affecting all targets equally; the reason fabricates 'no cross-provider FinOps practice', a process fact the answer never states, so this should be NOT LINKED (balanced across targets).
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licence and technology constraints, not organisational procurement, legal-review, or cross-provider FinOps processes; the claimed capability gap is fabricated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only licence-count and support-terms facts, which are technology and commercial facts, with nothing about organisational process, FinOps or tooling. The AI's reason 'no cross-provider FinOps practice' is fabricated, and a placement/licence driver is read as a process gap. It should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states a licence/commercial fact, not any fact about the organisation's process, FinOps or procurement practice; the AI infers a process imbalance from a licence driver alone, which does not show a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licensing and vendor-support constraints, not organisational processes, tooling, procurement practice, or legal-work capability on the targets; unselected targets lack only the question’s licensing condition.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only licence terms and Oracle support limits, which are technology and licensing facts. It states nothing about the organisation's multicloud processes, tooling, FinOps or procurement practice. The AI read the unselected targets as a process gap, but the question asks about licences, not process, so this is a placement driver read as a capability gap.

---

### DOSSIER — Factor links (readiness) — Link decision justified — on-prem-legacy-migration/WCQ004~>F006 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use direct point-to-point service connections rather than industry-standard integration patterns?
**Answer:** {"workload_answer": "The ERP and batch components talk straight to the Oracle database over JDBC, using hard-coded connection strings and credentials kept in config files — there are no queues, service buses or API gateways anywhere. What ties it together is just the connection details: database hostnames, ports and Oracle's JDBC URL format (e.g. jdbc:oracle:thin:@hostname:1521:SID) sitting in environment variables and property files. None of the integration carries any business logic; it is purely wiring pointing at the on-prem Oracle endpoints."}
**AI link decision for F006:** LINKED — Hard-coded Oracle JDBC URL format (jdbc:oracle:thin:@hostname:1521:SID) in config files is a provider-specific connection-level coupling requiring addressing and configuration changes to move.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only standard JDBC connection wiring to Oracle, a commercial DB targets offer as equivalents with no unique feature; this is not a provider-specific-service dependency, so the link rests on a product/connection name, not a stated uniqueness.
    - [us.openai.gpt-5.6-terra] FAIL: Oracle JDBC URL syntax and hard-coded connection settings do not establish reliance on a service unique to the on-premises provider or unavailable on targets; they show configuration coupling only.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Oracle database is software the targets offer as is or as a managed equivalent, so it is not a provider-unique dependency under F006. The JDBC URL is a standard connection format, and the answer states no provider-unique service. The link rests on a product name and connection details, so NOT LINKED is right.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Oracle is a commercial DB targets offer as managed equivalents, so per the factor it is NOT a provider-unique dependency; a JDBC URL is a connection string, not provider-specific service reliance — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: Oracle-specific JDBC URL syntax and on-prem Oracle endpoints do not establish reliance on a service unique to the current provider that targets cannot offer as-is; this is stated connection configuration, not a proven proprietary-service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Oracle is a commercial database that the targets offer as-is, so by F006's own definition it is not a provider-unique dependency. The JDBC URL format is a product name and a connection detail, and no unique service is stated. This should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Oracle via standard JDBC URL format is a commercial DB/connection convention, not a provider-unique service; the factor's own guidance excludes commercial databases targets can offer, so linking reads a standard wiring format as a proprietary-service dependency.
    - [us.openai.gpt-5.6-terra] FAIL: Oracle JDBC URL syntax and hard-coded connection details do not establish a service unique to the on-premises provider or unavailable on targets; the reason wrongly treats connection configuration as provider-specific service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The reason treats the Oracle JDBC URL format as provider-specific coupling. F006 tests uniqueness to a provider, and Oracle is a commercial database that the targets offer or run as it is. The stated fact is only endpoint reconfiguration, which belongs to F001 and F002, so NOT LINKED is right.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Oracle is a commercial DB targets offer as an equivalent, expressly excluded from F006; a standard JDBC connection string is not a provider-unique service dependency, so LINKED is unjustified.
    - [us.openai.gpt-5.6-terra] FAIL: An Oracle JDBC URL and connection configuration do not establish reliance on a service unique to the on-premises provider or unavailable on targets; the stated coupling is configuration-level, not proven provider-specific service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Oracle is a commercial database the targets offer as it is, so it is not a provider-unique service. The JDBC URL format and hostnames are plain connection addressing, not a unique-service dependency. The AI's reason rests on the product name and URL format, so the link is unjustified.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The connection-level JDBC endpoint coupling plausibly matches the Small shallow/connection-level service-dependency row; LINKED is defensible and the reason rests on stated config-file facts.
    - [us.openai.gpt-5.6-terra] FAIL: The response identifies an Oracle database and Oracle JDBC URL format, but does not state that Oracle is unique to the on-premises provider or unavailable as-is on targets; connection syntax alone does not establish a proprietary-service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Oracle is software the targets offer as it is, so it is not a provider-unique dependency under F006. Hostnames and the JDBC URL format are generic connection details rather than a proprietary service, so the AI's reason does not justify the link and it should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — on-prem-legacy-migration/WCQ008~>F006 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Provisioning is done with Ansible playbooks against bare-metal servers, and VMware vSphere handles the virtualisation and cluster networking — both portable tools, nothing tied to a cloud provider's own IaC or CI/CD. The catch is the playbooks are written around bare-metal and vSphere, so the resource definitions and inventory logic would all have to be reworked for cloud infrastructure. It is a systematic rewrite of those definitions and provisioning logic, not just swapping a step here and there."}
**AI link decision for F006:** LINKED — Ansible playbooks and vSphere resource definitions are written for bare-metal/vSphere and require a systematic rewrite of all provisioning logic for cloud infrastructure.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer explicitly says the tools are portable and nothing is tied to a provider's proprietary service; there is no unique-service dependency, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not establish reliance on a provider-unique service or feature unavailable on targets; it expressly calls the tools portable and only states a portability rewrite.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the tools are portable and nothing is tied to a cloud provider's own services. The rewrite is needed because the playbooks target bare-metal/vSphere, but the answer never says vSphere is a service no target offers. vSphere is software the targets can run, so the reliance is not unique to the provider. The answer's own stated fact does not support a provider-unique service dependency, so the link is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer explicitly says the tools are portable and not tied to any provider's IaC; there is no provider-unique service dependency, so LINKED misreads the IaC rewrite as a service substitution.
    - [us.openai.gpt-5.6-terra] FAIL: Using vSphere and needing to rework provisioning logic does not itself state a provider-unique service dependency or that no target offers the service as-is.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says both tools are portable and tied to no cloud provider's own services. The rewrite concerns bare-metal/vSphere-specific resource definitions, not reliance on a provider-unique service that targets lack. Ansible is available everywhere. vSphere is the current estate's virtualisation platform, but the answer frames the drag as playbook rework, which belongs to F001. Linking on the vSphere name and the rewrite is a weak, unsupported inference.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer explicitly says Ansible/vSphere are portable and nothing is tied to a provider's own service, so there is no provider-unique service dependency; LINKED is the opposite of correct.
    - [us.openai.gpt-5.6-terra] FAIL: The answer calls Ansible and vSphere portable and does not state that either is unique to the on-premises estate or unavailable as such on targets; rewrite effort alone is a portability fact, not a proprietary-service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says both tools are portable and 'nothing tied to a cloud provider's own' services, so no unique provider service is relied on. The AI's 'rebuild and validation' reasoning adds a fact the answer does not state; the rewrite effort belongs to F001.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response explicitly says the tools are portable and nothing is tied to a provider's own IaC/CI-CD, so no provider-specific proprietary-service dependency; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The answer calls Ansible and vSphere portable tools and does not state that the workload depends on a unique provider service, API, or feature unavailable from targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says Ansible and vSphere are portable tools with nothing tied to a cloud provider's own IaC. The rework is of the definitions written around them, not reliance on a service unique to a provider that targets lack. NOT LINKED is right, though vSphere could be argued as on-prem specific, and the AI's reason is true to the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer explicitly says the tools are portable with nothing tied to a provider's own IaC/CI/CD; there is no provider-unique service dependency, so the rewrite is F001 portability, not an F006 service substitution — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer calls Ansible and vSphere portable tools and does not state reliance on a provider-unique service, API, or feature unavailable on targets; rewrite for cloud infrastructure alone is a portability fact, not a proprietary-service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the tools are portable and not tied to a cloud provider's own services. The rewrite is driven by bare-metal/vSphere-specific playbooks, which is general movability (F001) rather than reliance on a provider-unique service. LINKED rests on a stretch, so the link is not justified.

---

### DOSSIER — Factor links (readiness) — Link decision justified — payments-dora-exit-plan/DPQ_C007~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The group has an Enterprise Discount Program commitment of about $25M over three years, roughly 14 months left, but other workloads already run past the annual minimum, so it is met wherever this path sits. This authorisation service is only about 4% of our spend here, and moving it off would not drop the group under any threshold or leave a shortfall."}, {"provider": "azure", "response": "The firm has a consumption commitment (MACC) with this provider of about $60M over three years, roughly 20 months left, and it is only about 35% consumed at the mid-point — tracking behind plan. It is non-cancellable, and whatever is not consumed gets billed at the end of the term, so under-use is a straight financial loss. This authorisation path is earmarked in the consumption plan and would bring in about $4M a year, which goes a long way toward closing that shortfall."}]}
**AI link decision for F003:** LINKED — Azure has a $60M MACC tracking behind plan with this workload earmarked to close the shortfall, while aws commitment is already met by other workloads — a FinOps/procurement imbalance favouring azure as the target.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The Azure non-cancellable MACC tracking behind plan and earmarked to close a shortfall shapes FinOps/procurement process toward Azure while AWS's commitment is not load-bearing for this path — a real imbalance in F003's process dimension, matching its single-provider-spend-commitment examples; reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: Azure’s under-consumed, non-cancellable commitment and workload earmark in its consumption plan state a provider-shaped FinOps/procurement process, unlike AWS where the commitment is already met regardless of this path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend commitments (AWS EDP, Azure MACC) and how the workload fits them. That is a placement or commercial driver, not a fact about multicloud process, FinOps practice or tooling. It does not say FinOps is wired to one provider or that either target lacks a practice. Linking it takes a second, unstated fact, so NOT LINKED is correct.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states a commercial/financial commitment imbalance (Azure MACC non-cancellable, behind plan vs AWS met), not an organisational FinOps process/tooling gap; both providers show comparable active FinOps practice, so the AI reads a process imbalance the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states unequal commercial commitments and financial exposure, but it does not state or plainly imply an organisational FinOps, procurement, governance, or tooling capability gap across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial spend commitments (AWS EDP already met; Azure MACC behind plan with this workload earmarked). That is a placement driver, not a fact about FinOps, process or tooling maturity on either target. The answer states no FinOps practice or its absence, so the 'FinOps/procurement imbalance' reason is an unlabelled inference and the link should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states a non-cancellable Azure MACC behind plan with this workload's spend earmarked vs an already-met AWS commitment, a FinOps/procurement-process imbalance in F003's dimension; the AI's reason rests only on stated facts.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states uneven commercial commitment exposure, but not an organisational FinOps/procurement process or tooling gap requiring restructuring; the claimed process imbalance is not established.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend-commitment facts: AWS's EDP is already met, and Azure's MACC is behind plan with this path earmarked. These are financial placement drivers. They say nothing about FinOps practice, processes or tooling, so they show no process gap. Both providers also have commitments, so the targets are comparable in kind. The AI's 'FinOps/procurement imbalance requiring restructuring' is not stated in the answer, so NOT LINKED is correct.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states spend-commitment facts (EDP, MACC amounts, consumption tracking) but no fact about the organisation's FinOps/procurement PROCESS or tooling maturity; a commercial commitment is a financial/placement fact, not a stated process-capability gap, so the imbalance read as a FinOps process imbalance is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states unequal commercial commitments and financial exposure, but does not state an organisational FinOps/procurement process or tooling capability imbalance across AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial facts: an AWS EDP that is met regardless, and an Azure MACC tracking behind plan. Both targets have a commitment, and neither response says anything about FinOps, procurement or governance process or tooling. A spend commitment is a placement driver, not a process-capability gap. The 'FinOps/procurement process imbalance' in the AI's reason is not in the answer. The Large example needs 'no FinOps practice' stated. The correct decision is NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states commercial spend-commitment facts (MACC behind plan, non-cancellable) but no fact about the organisation's FinOps/procurement process or tooling; the AI infers a process imbalance from the commitment alone, which rule 3 forbids for a capability factor.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states uneven commercial commitments and financial exposure, but does not state or plainly imply an organisational FinOps/procurement process or tooling capability gap between AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only spend-commitment facts: a met AWS EDP, and an Azure MACC running behind plan that this path would help fill. That is a commercial placement driver, not a fact about FinOps process, tooling or multicloud experience. The AI's 'FinOps/procurement process imbalance' is not stated in the answer, and the Azure commitment favours moving to Azure. It should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — post-merger-analytics-consolidation/DPQ_G001~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired marketplace platform keeps about 18 TB of order, event and clickstream history in a BigQuery native-storage warehouse, and queries it many times a day to build the finance and customer feeds. The Dataflow and scheduled-query pipelines behind those feeds have dataset names and gs:// bucket paths written into them throughout, and the warehouse uses partitioning, clustering and table-level lifecycle rules that we'd set up again on the new warehouse. It's not a large volume, but with that many reads a day and the paths baked into the pipelines, moving it means reworking the pipelines, not just copying data across."}, {"provider": "aws", "response": "The group data lake holds roughly 300 TB in S3 under a Glue Data Catalog, with lifecycle policies tiering older partitions to Glacier Instant Retrieval. The consolidation needs the marketplace data joined against this lake every day, and the Glue and EMR jobs that run those joins have s3:// paths and catalog database names written in directly. It's a few hundred TB with that tiering and those pipeline paths to re-point, and the joins run once a day rather than continuously."}]}
**AI link decision for F003:** LINKED — GCP has pipelines with baked-in paths and daily multi-read access to 18 TB; AWS has 300 TB with daily joins and baked-in paths — both targets have provider-shaped pipeline processes to rework, comparable in kind and depth.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states only technology facts (pipelines with baked-in paths, data volumes); it states no organisational process/tooling fact and both targets having pipeline rework is not an imbalance in maturity — a technology fact alone cannot establish a process gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload technology and data pipelines, not organisational processes, governance, tooling maturity, or a cross-provider process imbalance; provider-shaped pipeline paths alone do not establish a capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (pipelines, paths, volumes) and nothing about organisational process, governance, FinOps or tooling practice. A technology fact alone does not show a process gap. The AI's own reason calls the targets 'comparable in kind and depth', which would mean balanced and not linked.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only technology facts (pipeline paths, warehouse config); F003 needs an organisational process/tooling imbalance, and a tech fact alone does not show one — the AI inferred a process gap from technology.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology and data-pipeline facts, not organisational process, governance, or tooling capability imbalances across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: data volumes, hardcoded pipeline paths and lifecycle rules. It states nothing about the organisation's multicloud process, governance, FinOps or experience. A capability gap cannot be inferred from technology alone, and the AI's "bounded process adaptation" reason rests on pipeline rework, which is not process.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (paths/names baked into pipelines); no organisational process/tooling fact is stated, so a technology fact is wrongly read as a process capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states workload data-pipeline technology facts, not organisational processes, governance, or tooling capability imbalances across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: pipeline paths, catalog names and data volumes. It states nothing about organisational process, governance, FinOps or multicloud operating practice. A technology fact alone does not show a process gap, so NOT LINKED is right and the AI's link is unjustified.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (hardcoded pipeline paths/warehouse config); it never states or implies an org process/tooling gap, so F003's capability dimension is not engaged — a technology fact read as a process imbalance.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes provider-specific technology and pipeline paths, not organisational processes, governance, operating practice, or tooling capability gaps across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives only technology facts: hardcoded paths in pipelines and lifecycle rules. It states no organisational process, governance, FinOps or tooling gap, and the rules bar inferring a process gap from technology alone. The AI read hardcoded pipeline paths as a process drag, so LINKED is wrong.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states only technology/data facts (pipelines, paths, warehouse config) with no organisational process or tooling fact and no process imbalance across targets; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The answer states technology and data-location facts only; it provides no organisational process, governance, tooling, or operational-practice imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only data volumes, pipeline paths and access frequency. It gives no organisational process, tooling, governance or FinOps fact for either target, so NOT LINKED is correct and the reason is accurate.

---

### DOSSIER — Factor links (readiness) — Link decision justified — post-merger-analytics-consolidation/WCQ003~>F002 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the storage layer use approaches that are not based on industry-standard protocols or broadly supported interfaces?
**Answer:** {"workload_answer": "About 18 TB of order and clickstream history sits in BigQuery native tables. The application only reads and writes it with standard SQL, and the pipelines already write a nightly Parquet export of every table to S3-compatible object storage for a downstream partner, so the data itself and the way it is accessed are portable. What is provider-specific is the table partitioning and the lifecycle (expiry) rules, which would be recreated on the new warehouse. The team estimates two to three weeks to move the tables and repoint the pipelines."}
**AI link decision for F002:** LINKED — Provider-specific table partitioning and lifecycle rules are configuration-level, provider-scoped elements on an otherwise standard SQL/portable data layer, bearing on interoperability at the discovery/config layer.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes storage/access via standard SQL and Parquet exports, not an inter-component interface tied to one provider; no components-interoperating-across-platforms drag is stated, so NOT LINKED was right.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states standard SQL access and portable exports, but does not state an inter-component interface, discovery mechanism, or cross-platform integration path impeded by the storage settings.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says nothing about components interoperating across platforms. Access is stated as standard SQL, and partitioning and lifecycle rules are storage-management settings, not an inter-component interface or integration mechanism. The AI stretched them into a 'discovery/config layer' interoperability drag, which the answer does not state. This should be NOT LINKED.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes storage config (partitioning/lifecycle), not an inter-component interface that only resolves in one provider; access is standard SQL/Parquet, so no interoperability drag is stated.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that application access uses standard SQL and portable Parquet exports; it does not state a provider-scoped inter-component interface, discovery mechanism, or integration path that obstructs interoperability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says access is standard SQL and the Parquet export is S3-compatible, so the components already interoperate. Partitioning and lifecycle rules are storage-management settings, not an inter-component interface or integration mechanism. The AI's reason stretches them into a discovery/config-layer interoperability drag, which the answer does not state.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states standard SQL access and standard Parquet export; the partitioning/lifecycle recreation is modification/service-dependency, not an inter-component interface that only resolves in one provider, so no F002 interoperability drag is stated.
    - [us.openai.gpt-5.6-terra] FAIL: FAIL: Provider-specific storage partitioning and expiry rules do not establish an inter-component interface or cross-platform integration drag; the response instead states application access is standard SQL.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says nothing about components interoperating across platforms. Access is over standard SQL and the data is exported as Parquet. Partitioning and expiry rules are storage configuration, not an inter-component interface or integration mechanism, so the AI's reason stretches them into interoperability drag.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Partitioning and lifecycle/expiry rules are internal storage configuration, not an inter-component interface that only resolves in one provider; data is accessed via standard SQL and exported to Parquet, so there is no stated interoperability drag — this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: Partitioning and lifecycle rules are storage-management features, not an inter-component interface, discovery mechanism, or cross-platform integration path; the answer instead states standard SQL and portable Parquet access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Access is by standard SQL and Parquet over S3-compatible storage, so components already interoperate over standard interfaces. Partitioning and lifecycle rules are storage-management features, not inter-component interface or integration mechanisms. Calling them a 'config-level provider-scoped element' at the 'discovery/config layer' stretches the Small row, so the stated reason does not hold and the answer should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Partitioning and lifecycle rules are warehouse data-management features, not an inter-component interface mechanism; access is stated as standard SQL, so no cross-platform interoperability drag is stated.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes standard SQL access and portable Parquet exports, but does not state an inter-component integration, discovery, endpoint, or interface path made provider-scoped by partitioning or lifecycle rules.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says access is standard SQL and Parquet on S3-compatible storage. Partitioning and expiry rules are not an inter-component interface or integration mechanism, so there is no interoperability drag; calling them a config/discovery-layer element is a stretch.

---

### DOSSIER — Factor links (readiness) — Link decision justified — public-sector-sovereign-case-management/DPQ_D001~>F008 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The contracting authority's procurement framework — mandatory for this agency's case data from the next contract award in 14 months — requires the highest level of the national sovereign cloud qualification, which assesses the operator's legal jurisdiction and ownership as well as technical controls. For the services this workload needs (container hosting, managed PostgreSQL, object storage and customer-held key management), this provider's partner-operated sovereign cloud, run by a domestically controlled operator, holds that qualification, and the workload must run there once the framework applies."}]}
**AI link decision for F008:** LINKED — GCP's partner-operated sovereign cloud holds the mandatory national sovereign qualification the workload must use; Azure is not selected — a controls-portability imbalance between the two targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F008 explicitly excludes residency/placement mandates ('only this provider can host'); the answer states a run-location mandate, not controls tied to one provider's vocabulary, so it should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider placement eligibility, not that control artefacts, evidence, re-attestation, or control vocabulary are tied to GCP; the factor explicitly excludes residency/eligibility placement judgements.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a placement mandate (the workload must run on the qualified provider) and says nothing about control artefacts, evidence chains or re-attestation. F008 excludes residency and eligibility placement drivers, so the link is not justified and the reason reads a placement driver as a controls imbalance.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a residency/placement mandate (where it must run), which F008 explicitly excludes; it states nothing about controls tied to one provider's vocabulary, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes provider eligibility and placement under a sovereign qualification, not provider-specific control artefacts, evidence chains, re-attestation, or controls portability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a placement mandate: the workload must run on GCP's sovereign cloud because of a qualification. F008 says a placement or eligibility judgement is not a controls drag. The answer states nothing about control artefacts, evidence chains or re-attestation, and Azure's non-selection is not a controls gap. It should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states residency/placement eligibility, not controls tied to one provider's vocabulary; F008 explicitly excludes residency mandates, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider eligibility and placement under a qualification, not provider-specific control artefacts, evidence chains, re-attestation, or controls architecture portability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only where the workload must run (GCP's sovereign cloud holds the qualification). F008 excludes residency and eligibility placement drivers from controls drag. The answer says nothing about control artefacts, evidence chains or re-attestation, so the link reads a placement driver as a controls gap and should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F008 explicitly excludes residency eligibility and 'only this provider can host in-jurisdiction' placement judgements; the answer states no fact about controls themselves (artefacts, evidence, re-attestation), so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes a provider-placement and qualification eligibility constraint, not that the workload's controls, evidence artefacts, or control vocabulary are provider-specific or require re-attestation/reimplementation on Azure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a placement mandate: the workload must run on the sovereign cloud that holds the qualification. F008 says residency or eligibility mandates are not a controls drag. The answer states no control artefacts, evidence chains or re-attestation. Azure's non-selection reflects only what the question asks, not a controls gap, so LINKED is wrong.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F008 explicitly excludes residency/placement mandates ('where the workload may run') and requires facts about controls tied to one provider's vocabulary; the answer states only a sovereignty placement mandate, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes provider eligibility and placement under a procurement framework, not provider-specific control artefacts, evidence chains, re-attestation, or controls portability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a residency/sovereignty placement mandate: only GCP's sovereign cloud can host the workload. F008 says this is not a controls drag, and the answer says nothing about control artefacts, evidence chains or re-attestation. Azure's non-selection reflects eligibility, not a controls imbalance. It should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — resilience-active-active/DPQ_G001~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "10TB in Aurora here — an active replica kept continuously in sync with the replica on our other provider to meet the FCA/SEC operational-resilience mandates; the replication is there for compliance and resilience, not performance or cost. It's active-active, so neither side is the primary: data is written and read on both at once over the dedicated interconnect here, with lifecycle and replication policies configured on this provider's storage layer."}, {"provider": "azure", "response": "10TB in Cosmos DB here — an active replica kept continuously in sync with the replica on our other provider to meet the FCA/SEC operational-resilience mandates; the replication is there for compliance and resilience, not performance or cost. It's active-active, so neither side is the primary: data is written and read on both at once over the dedicated interconnect here, with lifecycle and replication policies configured on this provider's storage layer."}]}
**AI link decision for F003:** LINKED — AWS and Azure each have active-active 10TB replicas with provider-specific storage/replication policies; GCP not selected — a DR/replication process imbalance across targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology facts (data, replication, storage-layer policies); it states no organisational process/tooling fact, so inferring a process imbalance from the technology alone is not a valid capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states storage and replication technology, not organisational processes or tooling; GCP being unselected only lacks the question's data-access scope, not a DR/process capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: replica sizes, active-active sync, an interconnect and storage-layer policies. It states no organisational process, tooling or experience fact. The reason leans on GCP being 'not selected', but this question asks about data access, not process, so that is not a process imbalance.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The reason infers a process/tooling imbalance from GCP being unselected and from technology facts (storage/replication policies); a technology fact alone does not show an org process gap, and the question is about data hosting, not F003's process dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states storage and replication technology, not organisational process or tooling; GCP's absence only concerns the question's data-access scope.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question is about data access, not process. The answer states only technology facts (replication, policies) and a compliance mandate, none of which show a process or tooling gap. The AI's 'process/tooling imbalance' rests on GCP being 'not selected', which is out of scope for this factor.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (storage-layer replication policies); the AI infers a process/tooling imbalance from technology plus GCP unselected, which rule 3 forbids — no organisational process/tooling fact is stated.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states data replicas and storage-layer policies, but does not state an organisational process, governance, operating practice, or tooling capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology and compliance facts (10TB replicas, active-active, lifecycle policies) and nothing about process, experience or tooling. Per rule 3 a technology fact alone shows no capability gap. The AI's reason of a 'process/tooling imbalance' for GCP rests on GCP being unselected, which only means GCP lacks a replica, not a process gap. It should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The AI infers a process/tooling imbalance from technology and data-hosting facts alone; the answer states nothing about the organisation's multicloud processes on GCP, and GCP's non-selection is bound to data-hosting scope, not the process dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technical replication and storage-policy configuration, not an organisational DR, governance, or tooling process imbalance; GCP’s unselected data access does not establish a process gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: replica placement, active-active replication and storage policies. It says nothing about organisational process, tooling or experience. GCP's 'not selected' only shows it lacks this data access, which is not a process gap, so the AI's 'DR/replication process imbalance' is read from a technology fact and a non-selection. This should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The AI reads an organisational process/tooling imbalance from a purely technology fact (active-active replica, storage-layer replication policies); GCP non-selection means it lacks the replica, not a process capability, so a technology fact alone does not show a process gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states data replication and storage-layer policies, not an organisational process/tooling capability gap; GCP's non-selection only concerns hosted-data access, not DR process maturity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer shows an active-active replica kept in sync for compliance on both AWS and Azure, so these two targets are balanced. GCP being unselected only means it lacks this data-access question's scope (a data replica), not a process or tooling gap. The answer states no org process, FinOps or governance facts. The 'DR/replication process imbalance' is a technology fact read as a process gap.

---

### DOSSIER — Factor links (readiness) — Link decision justified — resilience-active-active/DPQ_O003~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Enterprise Support. Infrastructure-as-code is managed using Terraform, with provider-independent GitOps pipelines for deployment orchestration. The resource definitions target this provider, but the module structure, pipeline workflows, and team skills are shared with our other provider."}, {"provider": "azure", "response": "Premier Support. Infrastructure-as-code is managed using Terraform, with provider-independent GitOps pipelines for deployment orchestration. The resource definitions target this provider, but the module structure, pipeline workflows, and team skills are shared with our other provider."}]}
**AI link decision for F003:** NOT LINKED — Both AWS and Azure use Terraform with provider-independent GitOps pipelines and shared module structure; GCP not selected but no process/tooling imbalance between the two active targets — balanced across targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets share provider-independent GitOps pipelines and module structure with no stated process/tooling imbalance; NOT LINKED balanced across targets is correct and true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: GCP was not selected and therefore lacks the question-scoped accelerators, while AWS and Azure state shared Terraform modules and GitOps pipelines; this is a process/tooling imbalance across all targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about IaC modules, GitOps pipelines and reusable patterns, which are deployment tooling in F003's dimension. GCP is a target and was not selected, so it lacks them. The AI ignored GCP and called the targets balanced; this is at least a Small imbalance and should be LINKED.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Pipelines, modules and skills are provider-independent and shared across aws/azure with no process imbalance stated; NOT LINKED 'balanced across targets' is justified.
    - [us.openai.gpt-5.6-terra] FAIL: AWS and Azure have shared Terraform/GitOps tooling, but GCP was not selected and therefore lacks the scoped accelerators; this creates a process/tooling imbalance rather than balance across all targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states provider-independent GitOps pipelines, with shared module structure, workflows and team skills. Its only drag is provider-specific resource definitions, which is a technology fact. GCP's 'not selected' tells us only that it lacks these reusable-code assets, which are not clearly process, so no F003 process imbalance is stated. NOT LINKED is defensible.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets share provider-independent GitOps pipelines, module structure and team skills; process/tooling is comparable across AWS and Azure, so NOT LINKED — balanced across targets is justified.
    - [us.openai.gpt-5.6-terra] FAIL: GCP was not selected, so it lacks the requested best-practice accelerators; AWS and Azure have shared Terraform modules and GitOps tooling, creating an organisational tooling imbalance rather than balance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer covers reference patterns, GitOps pipelines and shared workflows, which are process and tooling. GCP is a target with no entry, so it lacks them, and its resource definitions and team practice would have to be built. That is a real imbalance, so 'balanced across targets' is wrong and the pair should be LINKED (Small or Medium).
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Pipelines and team skills are shared across both active targets (aws, azure) with provider-independent GitOps; no process imbalance stated, so NOT LINKED/balanced-across-targets is justified.
    - [us.openai.gpt-5.6-terra] FAIL: GCP is an unselected target for a question about BU reference patterns and reusable accelerators, while AWS and Azure have shared IaC modules and GitOps tooling; this states a process/tooling imbalance rather than balance across all targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about reusable accelerators, which is deployment tooling and process, and that is F003's dimension. GCP is a target that was not selected, so it lacks these pipelines and modules. That is an imbalance, yet the AI called it balanced by ignoring GCP, so NOT LINKED is wrong.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Module structure, pipeline workflows and team skills are stated as shared across both active targets (provider-independent GitOps); no process imbalance between AWS and Azure, and GCP unselected concerns IaC not process scope — NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: Shared GitOps pipelines and reusable module structure are organisational deployment tooling on AWS and Azure, while unselected GCP lacks the scoped accelerators, so a cross-target process/tooling imbalance is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI's NOT LINKED reasoning says the targets are balanced. But GCP is a target with no entry, so it is a No for this question, and the question asks about accelerators such as reference patterns and reusable code. Process and tooling are F003's own dimension. The answer states provider-independent GitOps pipelines, shared module structure and shared skills on AWS and Azure only, so GCP lacks them. That is an imbalance, probably Small to Medium, and the AI ignored it.

---

### DOSSIER — Factor links (readiness) — Link decision justified — resilience-active-active/DPQ_O005~>F008 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "This provider hosts a fully operational landing zone with a multi-account structure, hub-spoke networking over Direct Connect, centralised logging, federated IAM, and PCI-DSS/SOX governance controls. It is no more mature than our other provider's foundation; both were built in parallel to satisfy the regulatory active-active mandate, and the DR runbooks mirror the two symmetric foundations."}, {"provider": "azure", "response": "This provider hosts a fully operational landing zone with a multi-subscription structure, hub-spoke networking over ExpressRoute, centralised logging, federated IAM, and PCI-DSS/SOX governance controls. It is no more mature than our other provider's foundation; both were built in parallel to satisfy the regulatory active-active mandate, and the DR runbooks mirror the two symmetric foundations."}]}
**AI link decision for F008:** LINKED — AWS and Azure each have PCI-DSS/SOX governance controls in their landing zones; GCP is not selected, creating a controls-portability imbalance for that target.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states PCI-DSS/SOX governance controls on AWS and Azure foundations; GCP not selected lacks them, a genuine controls-portability imbalance; reason rests on stated facts, not a product name alone.
    - [us.openai.gpt-5.6-terra] FAIL: GCP being unselected establishes only that it lacks the requested cloud foundation, not that it lacks PCI-DSS/SOX controls or has a controls-portability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about a cloud foundation, not controls, so GCP's 'not selected' is not a controls imbalance. The answer says nothing about provider-specific control artefacts or re-attestation. It shows PCI-DSS/SOX controls already running on two providers, which points to portability. The AI's controls-portability reason rests on the unselected GCP entry alone.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS and Azure each have PCI-DSS/SOX governance controls in their landing zones while GCP is not selected, a controls-governance imbalance the third target would need to build; reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although AWS and Azure state PCI-DSS/SOX governance controls, GCP being unselected establishes only that it lacks the asked-about cloud foundation, not that it lacks equivalent controls or control evidence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about the foundation, not controls, so GCP's "not selected" is not a controls imbalance. The answer says only that AWS and Azure both have comparable PCI-DSS/SOX governance controls. It states nothing about provider-specific control vocabulary or re-attestation, and the active-active mandate is a placement driver. NOT LINKED was correct.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states PCI-DSS/SOX governance controls operating on AWS and Azure landing zones while GCP is unselected; the controls-portability gap for the third target is a fact the answer states, bearing on F008's controls dimension.
    - [us.openai.gpt-5.6-terra] FAIL: GCP being unselected establishes only that it lacks the asked-about cloud foundation, not that it lacks PCI-DSS/SOX controls or equivalent control evidence; the stated controls imbalance is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about the landing zone and networks, not controls, so GCP's 'not selected' status is not a controls imbalance. The answer's own controls facts are PCI-DSS/SOX governance on AWS and Azure, which are symmetric. It says nothing on provider-specific control vocabulary or re-attestation. The AI's reason rests on GCP's absence, which is outside this factor's scope.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states PCI-DSS/SOX governance controls operational on AWS and Azure while GCP is not selected (lacks them) — a controls-portability imbalance in F008's dimension; reason matches the stated facts.
    - [us.openai.gpt-5.6-terra] FAIL: GCP's unselected status establishes only that it lacks the asked-for cloud foundation, not that it lacks PCI-DSS/SOX controls or that controls are provider-tethered.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about the cloud foundation, not controls, so GCP's "not selected" is not a controls imbalance. The answer says only that AWS and Azure have symmetric PCI-DSS/SOX governance controls. It says nothing about controls written in one provider's vocabulary, and the parallel build for the active-active mandate is a placement driver. The reason therefore rests on a non-controls imbalance.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states PCI-DSS/SOX governance controls on aws/azure foundations; GCP unselected lacks them — a controls-portability imbalance stated by the response.
    - [us.openai.gpt-5.6-terra] FAIL: The question is about cloud foundations, not controls portability; GCP being unselected establishes no landing zone foundation, but does not establish that GCP lacks PCI-DSS/SOX controls or control evidence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The question asks about the cloud foundation, not controls, so GCP's "not selected" is not a controls imbalance. The answer only says AWS and Azure both have PCI-DSS/SOX governance controls, which is comparable between them. It says nothing about controls written in one provider's vocabulary, so this should be NOT LINKED. The AI's reason rests on GCP's absence.

---

### DOSSIER — Factor links (readiness) — Link decision justified — resilience-active-active/WCQ006~>F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "Security is built on open standards on both providers. Identity federation is OIDC and SAML, with the trust set up on each side in AWS IAM Identity Center and Azure Entra ID. Encryption is AES-256 with customer-managed keys kept in a Thales HSM rather than either provider's KMS, so the ciphertext isn't tied to a provider. TLS certificates come from ACME-compatible CAs and can be re-issued on either side. Audit logs from AWS CloudTrail and Azure Monitor are normalised into Splunk in OCSF, so nothing downstream depends on a provider's native log format. PCI-DSS and SOX controls are written as provider-agnostic policy definitions mapped onto both environments. The only provider-specific pieces are the federation trust setup and certificate management on each side."}
**AI link decision for F001:** NOT LINKED — The response states security is built on open standards with no provider-specific modification effort, so it states no portability drag in F001's technology-modification dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states open-standards security with only config-level provider-specific pieces and no modification effort; NOT LINKED to the portability-modification dimension is reasonable and true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The stated provider-specific federation trust setup and certificate management are configuration-level changes, which can create a Small portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the federation trust setup and certificate management are provider-specific on each side. Those are several configuration steps to redo on a target, which is a Small drag that should link. The AI's reason, that it states no provider-specific modification effort, ignores this, and linking F002 on the same facts is inconsistent.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer describes open-standards security (OIDC/SAML, AES-256 with external HSM, ACME certs, OCSF logs) with only federation trust and cert management as per-side config; this states no core modification drag, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly identifies provider-specific federation trust setup and certificate management, which plausibly creates at least a small configuration/reconfiguration portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states provider-specific pieces remain: 'federation trust setup and certificate management on each side'. Moving to a target means redoing these identity and certificate configuration steps, which is a Small portability drag in the Small row's config-level terms. The AI's reason that no provider-specific modification effort is stated is therefore not true to the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states open-standard, provider-independent security with only config-level per-side trust/cert pieces; no modification-effort drag, so NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The stated provider-specific federation trust setup and certificate management plausibly require configuration when moving, a Small portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states that 'the only provider-specific pieces are the federation trust setup and certificate management on each side'. Moving would mean redoing identity trust and certificates, a Small configuration drag in F001's identity dimension. The AI's reason, 'no provider-specific modification effort', contradicts the answer, so NOT LINKED is wrong.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states open-standards security with only peripheral federation/cert config; no core modification drag, so NOT LINKED is defensible and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly says federation trust setup and certificate management are provider-specific pieces on each side, which plausibly entails small provider-specific reconfiguration when moving.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the federation trust setup and certificate management are provider-specific on each side. Re-establishing those on a target is a Small configuration-level adjustment, which still counts as a link. The AI's reason, 'no provider-specific modification effort', contradicts that statement, and F002 was linked on the same fact.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer describes open-standard security with only admin-level federation/cert pieces; no core modification drag stated, so NOT LINKED to portability is justified and true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The stated provider-specific federation trust setup and certificate management are configuration-level technology changes, which can create a Small portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states provider-specific federation trust setup (identity) and certificate management on each side. That is a Small config-level modification step in F001's identity dimension, and a Small drag is still a link. The AI linked F002 on the same facts yet refused F001 as having no modification effort.

---

### DOSSIER — Factor links (readiness) — Link decision justified — retail-personalisation-on-bigquery/DPQ_G001~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The platform's primary dataset is about 250 TB of clickstream event history and catalogue/product data in BigQuery in a single region, growing roughly 15-20 TB a month. BigQuery and Vertex AI query it continuously — hourly feature-engineering jobs and daily model retraining scan large slices of it — and there's a Dataplex and Data Catalog governance layer on top with several hundred governed tables, partitioning and access policies. Running the recommendation models away from this data would mean shifting warehouse-scale data across clouds every day and rebuilding that whole catalogue and governance layer."}]}
**AI link decision for F003:** LINKED — GCP has a 250 TB BigQuery dataset with continuous ML access and a Dataplex/Data Catalog governance layer; Azure is not selected — migration-programme practice exists for GCP only, implying a process imbalance.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/data facts (BigQuery dataset, governance layer); it states no fact about the organisation's processes or tooling, and a migration-programme practice imbalance is inferred from technology alone, which F003 forbids.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes data, provider tooling, and a governance layer, but does not state GCP-only migration-programme practice or an Azure process/tooling gap; Azure's non-selection concerns data access, not process maturity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only data volume, query patterns and a governance catalogue layer, all technology facts. It says nothing about the organisation's multicloud experience, processes or FinOps. The AI's reason, 'migration-programme practice exists for GCP only', is not stated in the answer. Azure's absence from the answer only shows it lacks what the question asks about (data hosting), not a process gap. The link should be NOT LINKED.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology facts (data, BigQuery, Vertex AI, Dataplex governance layer); it states no organisational process/tooling or migration-programme practice, so inferring a process imbalance from the technology alone is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states data, analytics, and a governance technology layer, not GCP-only migration-programme process or tooling; the question scope does not establish a process-capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a data location and a governance catalogue, which are technology facts. It states no organisational process, people or FinOps fact. Azure being 'not selected' only means it lacks what this question asks (data hosted there), which is not a process gap. The AI's 'migration-programme practice exists for GCP only' is a fabricated inference.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The Dataplex/Data Catalog governance layer with several hundred governed tables, partitioning and access policies is an org process/tooling capability wired to GCP while Azure is not selected — a process imbalance; LINKED is justified and the reason reflects the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states technology and data-governance configuration on GCP, but does not state organisational multicloud process, tooling, or migration-programme practice, and Azure being unselected only concerns frequent data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology and data facts (BigQuery, Vertex AI, Dataplex, volume). It says nothing about the organisation's processes, FinOps or migration-programme practice. The AI's reason, "migration-programme practice exists for GCP only", is not stated and is not a labelled inference. Azure's absence from the answer is a No only for what the question asks (data access), not for process. This should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response states a large co-located dataset with continuous ML access and a Dataplex/Data Catalog governance layer on GCP only (Azure not selected), matching the Medium process example of a migration-programme/governance practice tied to one provider; the imbalance is a valid F003 link.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes technology and a governance layer, but does not state organisation-wide migration processes or tooling on GCP only; Azure’s non-selection concerns data access, not process maturity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: data volume, BigQuery/Vertex AI use and a Dataplex catalogue layer. It states no process, people or FinOps practice. The AI's reason asserts 'migration-programme practice on GCP only', which the answer never says. Azure being unselected only means it lacks what this data-access question asks about, which is not a process imbalance.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only data/technology facts (BigQuery dataset, Dataplex/Data Catalog layer); it states no organisational process or migration-programme practice, so inferring a GCP-only process imbalance from technology alone is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: The response states data-platform and governance technology, not an organisational cross-provider process or tooling gap; Azure's non-selection applies only to frequent data access.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only data volume, continuous access and a governance catalogue, which are technology facts. It states no organisational process, practice or tooling gap on Azure, and the question asks about data access, not process. The reason 'a migration-programme process exists only for GCP' is not stated in the answer, and Azure's non-selection reflects only the question's scope. A process gap cannot be inferred from technology alone, so this should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — retail-personalisation-on-bigquery/WCQ008~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Deployment and ML orchestration are tied to GCP-specific tooling with no portable equivalent: the recommendation training and retraining pipelines run on Vertex AI Pipelines, data transforms run on Dataform and Dataflow templates, and the stack is deployed with gcloud and GCP-native infrastructure definitions rather than Terraform or Kubernetes manifests. Model serving, scheduled retraining triggers and the feature-refresh jobs are expressed as Vertex AI and Cloud Scheduler/Workflows resources whose definitions do not translate automatically to another provider's ML platform. Re-platforming would mean rebuilding the pipeline definitions, retraining orchestration and deployment automation from scratch on the target's ML tooling and revalidating every step. This is a significant engineering effort of a few months and, together with the native storage coupling, is one of the two main portability blockers."}
**AI link decision for F003:** LINKED — Deployment and ML orchestration are entirely in GCP-native tooling with no portable equivalent; rebuilding pipelines from scratch on a target's ML tooling is a net-new load-bearing build.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states only technology facts (GCP-native tooling, rebuilding pipelines) with no fact or plain implication about the organisation's processes/tooling maturity across targets; F003 requires a process fact, and a technology fact alone does not show a capability gap — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes workload technology and engineering re-platforming, not an organisational process, governance, or cross-provider tooling capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: GCP-native pipelines, tooling and definitions to rebuild. It states no organisational process, governance or practice gap, and a technology fact alone does not show a capability gap. The AI's reason rests on a workload rebuild, so NOT LINKED is right.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (GCP-native tooling, rebuild effort); it states no organisational process/tooling imbalance across targets, and F003 needs a stated or plainly-implied process gap, not a technology fact alone.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes workload technology and engineering re-platforming, but does not state an organisational process, governance, or cross-provider tooling capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (GCP-native tooling, rebuilding pipeline definitions). It states no organisational process, governance or FinOps fact, and technology alone must not be read as a process gap. The AI's 'net-new load-bearing build' reads a technology fact as an organisational layer, so the link is unjustified.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology facts (GCP-native tooling, pipeline rebuild); it states no fact about the organisation's processes/tooling maturity, and F003 forbids inferring a process gap from technology alone.
    - [us.openai.gpt-5.6-terra] FAIL: The response states workload technology and engineering re-platforming effort, but does not state an organisational process, governance, or cross-provider tooling capability gap; technology alone cannot establish this process factor.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology and engineering facts: GCP-native tooling and a rebuild of the pipelines. It gives no organisational process, FinOps, governance or experience fact for any provider. A technology fact alone does not show a process gap, so this should be NOT LINKED. The AI's reason reads the rebuild as a net-new organisational layer, which the answer does not state.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/tooling coupling and engineering rework; it states no fact about the organisation's processes or tooling maturity imbalance across gcp vs azure in F003's dimension, and a technology fact alone does not show a process gap — this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload technology and engineering re-platforming, but does not state an organisational process, governance, or tooling capability imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: GCP-native tooling and pipeline definitions that must be rebuilt. It states no organisational process, governance or FinOps fact, and no fact tied to any provider's operating practice. A technology fact alone does not show a process gap, so this should be NOT LINKED. The AI's 'net-new load-bearing build' reason treats a technology rebuild as an organisational build.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology/tooling facts and rebuild effort; it states no organisational process, governance or operating-practice gap, so inferring a net-new org build from the tooling alone is a technology-to-process leap rule 3 forbids — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes workload technology and engineering re-platforming effort, but does not state an organisational process, governance, or cross-provider tooling capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: GCP-native tooling and how the stack is deployed. It states no organisational process, governance or FinOps fact. Inferring a process-maturity gap from technology alone is not allowed for a cross-provider factor, and the AI's reason ('net-new load-bearing build') rests on exactly that inference.

---

### DOSSIER — Factor links (readiness) — Link decision justified — shadow-it-loyalty-platform/DPQ_O005~>F008 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Central IT's landing zone here has been built up over about six years: an AWS Control Tower organisation of around 120 vended accounts split by team and environment, a Transit Gateway hub-and-spoke network with a central inspection VPC, Service Control Policies enforcing data-residency and security guardrails, and federated IAM Identity Center trust from the corporate directory. New workloads get a vended account with guardrails, central logging and network connectivity already wired in, and there's nothing like it on any other provider."}, {"provider": "azure", "response": "The loyalty platform lives in a single standalone subscription here that marketing created outside central IT. There is no management-group hierarchy, no landing zone, no central or transit networking and no policy guardrails; it is a flat subscription with resources created directly in the portal. Anything beyond this baseline would be greenfield."}]}
**AI link decision for F008:** NOT LINKED — Response describes landing zone and network infrastructure differences between targets — a technology/foundation fact with no stated consequence for controls governance, compliance evidence chains, or audit portability.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer describes foundation/governance differences with no stated controls-portability consequence (evidence chains, re-attestation, audit); NOT LINKED is defensible and reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: AWS SCPs explicitly enforce data-residency and security guardrails while Azure has no policy guardrails, which is a stated controls-governance imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls facts: AWS has 'Service Control Policies enforcing data-residency and security guardrails' and Azure has 'no policy guardrails'. That is a controls imbalance, with AWS controls in provider-native constructs. The AI's reason, that there is no stated consequence for controls, misreads the answer, so NOT LINKED is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer describes landing-zone/network foundation differences but states no fact about controls portability, compliance evidence chains or re-attestation; SCPs are mentioned only as guardrails, not as an evidenced control vocabulary that must be re-authored, so NOT LINKED is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: AWS SCPs are explicitly stated to enforce data-residency and security guardrails, while Azure has no policy guardrails; this is a stated controls-governance imbalance, not merely infrastructure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls facts: AWS has 'Service Control Policies enforcing data-residency and security guardrails', while Azure has 'no policy guardrails'. That is a controls imbalance, with controls written in AWS-native vocabulary and missing on Azure. The AI's reason, that the response is only infrastructure with no controls consequence, overlooks these statements, so NOT LINKED is wrong.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response describes landing-zone/network foundation differences but states no controls-portability facts (control artefacts, evidence chains, re-attestation) tied to a vendor's control vocabulary, so NOT LINKED is correct and the reason is true to the answer; SCPs are mentioned but no evidence/re-accreditation drag is stated.
    - [us.openai.gpt-5.6-terra] FAIL: AWS SCPs explicitly enforce data-residency and security guardrails, while Azure has no policy guardrails; this is a stated controls-governance imbalance relevant to controls portability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states control facts: AWS has 'Service Control Policies enforcing data-residency and security guardrails', while Azure has 'no policy guardrails'. That is a controls-governance imbalance in provider-native constructs, so it should be linked. The AI's reason that it is 'technology only' ignores these statements.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response describes landing-zone/network foundation differences but states nothing about controls portability, compliance evidence chains or audit re-accreditation; SCPs are mentioned only as guardrails within the foundation, so NOT LINKED is defensible and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that AWS SCPs enforce data-residency and security guardrails while Azure has no policy guardrails, which is a stated controls-governance imbalance relevant to controls portability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls facts: AWS Service Control Policies enforce data-residency and security guardrails, while Azure has no policy guardrails. That is a provider-native controls imbalance, so it should link at a low tier. The AI's claim of no stated consequence for controls misreads the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response describes landing-zone and network foundation differences, not the portability of security/compliance controls, evidence chains or re-attestation; SCPs are mentioned only as guardrails within the foundation, with no stated controls-portability consequence, so NOT LINKED is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: AWS SCPs explicitly enforce data-residency and security guardrails, while Azure has no policy guardrails; this is a stated cross-provider controls-governance imbalance in F008's dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls facts, not just technology: AWS has 'Service Control Policies enforcing data-residency and security guardrails' while Azure has 'no policy guardrails'. That is a controls imbalance on the Azure target, so it should be LINKED, probably Medium or Small. The AI's NOT LINKED reason overlooks these stated guardrail facts.

---

### DOSSIER — Factor links (readiness) — Link decision justified — shadow-it-loyalty-platform/WCQ002~>F002 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "A lot of the business logic lives in the database rather than in application code. The Cosmos DB member store has server-side stored procedures and pre/post triggers — written in Cosmos's partition-scoped JavaScript — that do points validation and atomic balance updates. A separate Azure SQL points-ledger uses T-SQL stored procedures and triggers for accrual reconciliation and audit. All of this runs inside the database engines, so moving off Azure would mean rewriting that validation, cascading and reconciliation logic either in the application tier or in another engine's procedural language. Realistically that's months of work plus re-validating correctness."}
**AI link decision for F002:** LINKED — Cosmos DB stored procedures and T-SQL triggers encode business logic inside the database engines, creating an inter-component integration mechanism that must be rewritten to interoperate across platforms.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Business logic embedded in two database engines is reasonably read as an integration mechanism re-authored to keep components interoperating across platforms; a defensible borderline link in F002's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: Database-embedded logic and migration rewrite needs do not state an inter-component interface, integration mechanism, or cross-platform communication path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes logic embedded in the databases and says nothing about components interoperating across platforms. The AI's reason, an inter-component integration mechanism, is not stated; the drag is rewrite effort, which is F001's dimension, so this should not be linked.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Proprietary DB-embedded logic/dialects plausibly bear on cross-platform interoperability (Cosmos DB SQL is a listed example); overlap is designed and the reason rests on stated facts.
    - [us.openai.gpt-5.6-terra] FAIL: Database-resident business logic does not itself establish a provider-scoped inter-component interface or integration mechanism; the response states no cross-platform component interaction path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes logic embedded in databases that must be rewritten. It says nothing about inter-component interfaces, protocols, identity or event fabrics, so the interoperability drag is not stated. The AI's reason invents an 'integration mechanism'; the real drag is F001/F006.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Stored procedures/triggers encoding validation and reconciliation inside the DB engines plausibly bear on cross-platform interoperability of the data layer (proprietary dialects/DB-coupled logic); LINKED is a defensible read true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Database-embedded business logic establishes portability and service-dependency rework, but the response does not state an inter-component interface, integration path, or cross-platform communication mechanism.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states logic embedded in databases and a rewrite effort. It does not state any inter-component interface, protocol, identity or event mechanism that only resolves inside one provider. That is F001/F006 territory, and the AI's reason of an 'inter-component integration mechanism' is an unstated leap.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: DB-embedded logic and proprietary query dialects (Cosmos SQL, T-SQL) match F002's example of provider-coupled data-access intermediaries that must be mediated to interoperate across platforms.
    - [us.openai.gpt-5.6-terra] FAIL: Database-embedded business logic creates a portability and service-dependency issue, but the response does not state an inter-component interface, integration mechanism, or cross-platform communication path that must be rebuilt.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes embedded business logic in the databases, which is a portability and service-dependency fact. It states nothing about components interoperating over provider-scoped interfaces, events or identity. The AI's reason, an inter-component integration mechanism, is not stated in the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Business logic embedded in database engines plausibly matches F002's Large/Medium inter-component integration drag (business logic inside the integration layer, DB-level coupling); a borderline but defensible link within scope.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes database-resident business logic and migration rewrite effort, but does not state an inter-component interface, integration mechanism, or cross-platform communication path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer concerns business logic embedded in the databases, which is a rewrite or portability matter. It states nothing about components interoperating over standard protocols or interfaces, and no provider-scoped integration mechanism. The AI's reason ('inter-component integration mechanism') is not stated in the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/DPQ_C007~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "$1.2M/year savings plan commitment with 12 months remaining"}]}
**AI link decision for F003:** LINKED — AWS has a $1.2M/year savings plan with 12 months remaining; Azure and GCP not selected — a large irrevocable single-provider spend commitment with no FinOps restructuring practice inferred from WCQ010.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: A $1.2M savings-plan commitment is a commercial fact; the required 'no FinOps practice to restructure it' secondary is not stated in the answer and cannot be inferred from a spend commitment alone — the reason reads a placement/commercial driver as an organisational process gap and cites WCQ010 not present in the inputs.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only an AWS savings-plan commitment; it does not state a FinOps/process capability gap or support the claimed inference from WCQ010.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a $1.2M/year AWS savings plan with 12 months remaining. That is a commercial placement driver, not a fact about the organisation's process or tooling. The AI's reason calls it 'large irrevocable', which the answer does not say, and it relies on a no-FinOps inference from another question (WCQ010). On this answer alone the link is not justified.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a $1.2M AWS spend commitment; it says nothing about the organisation's FinOps/process capability, and unselected targets lack only a spend commitment (question scope), not FinOps practice. The AI's 'no FinOps or spend-restructuring practice' is a fabricated capability gap, so the link rests on a fact the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an AWS savings-plan commitment, but it does not state that FinOps or spend-restructuring processes are absent on Azure or GCP; unselected targets lack only the commitment, not organisational process capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer only states a $1.2M/year AWS savings plan with 12 months left, a commercial commitment that acts as a placement driver and says nothing about process or tooling. The AI's reason, that no FinOps or spend-restructuring practice exists on any target, is not stated in the answer. It is inferred from the unselected targets alone, so NOT LINKED is correct.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a $1.2M/year savings plan (a commercial/financial fact); it says nothing about FinOps process or tooling, so the AI's 'no FinOps restructuring practice' is a fabricated capability gap inferred from a commitment and unselected targets, which rule 3 forbids.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS savings-plan commitment states a commercial arrangement, not FinOps process or tooling; Azure and GCP being unselected does not imply they lack FinOps restructuring practice.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a $1.2M/yr AWS savings plan with 12 months left, a financial commitment that acts as a placement driver. It says nothing about FinOps, procurement or governance process or tooling. The AI's reason infers 'no FinOps restructuring practice' for Azure and GCP from their being unselected, but the question asks about spend commitments, not process, so that 'No' is outside F003's dimension.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: A $1.2M single-provider savings-plan commitment is itself a provider-shaped FinOps/procurement imbalance (AWS has it, Azure/GCP do not) with a consequence in F003's process dimension (Medium: FinOps/procurement rebuilt for single-provider discount programmes); it should be LINKED, and the AI wrongly relied only on the Large criterion's unmet secondary.
    - [us.openai.gpt-5.6-terra] PASS: The spend commitment alone does not state an organisational process, tooling, or FinOps capability imbalance; it does not establish that no FinOps practice exists.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only a $1.2M/year AWS savings plan with 12 months left. That is a financial placement driver, not a fact about process, tooling or FinOps practice, so NOT LINKED is right. The AI's reason (no FinOps-practice fact stated) matches the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a time-bounded $1.2M/year AWS spend commitment; the AI infers a FinOps/procurement process 'wired to one provider' from this commercial fact alone, but the response states no fact about the organisation's FinOps or procurement process, so the inferred capability gap rests on a financial fact, which the rules forbid.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only an AWS commercial savings-plan commitment; it does not state or plainly imply a FinOps/procurement process or tooling capability gap across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a $1.2M/year AWS savings plan with 12 months left, which is a commercial or financial commitment and says nothing about FinOps, procurement or governance process or tooling. Azure and GCP being unselected means only that they lack a spend commitment, not a process gap. The AI's 'FinOps/procurement process wired to one provider' is an unstated inference, so it should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/WCQ002~>F002 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "The media processing pipeline uses DynamoDB with a single-table design to track job state and asset metadata across the transcoding workflows. Business logic — such as job routing rules and asset lifecycle state transitions — is embedded in the application layer, not in stored procedures or triggers. However, the DynamoDB single-table design relies on composite partition/sort key patterns and sparse indexes that are inseparable from DynamoDB's data model, meaning migration to a relational or alternative NoSQL store would require redesigning the data model and rewriting the access patterns throughout the application code."}
**AI link decision for F002:** LINKED — DynamoDB composite key patterns and sparse indexes inseparable from DynamoDB's data model state database-specific features that affect inter-component interoperability at the data layer.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes a data-model migration problem, not an inter-component interface or integration mechanism that only resolves inside one provider; no cross-platform interoperability break is stated, so LINKED is not justified.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes database-model and application access-pattern migration work, but states no provider-scoped inter-component interface, integration mechanism, or cross-platform communication issue.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes data-model and access-pattern coupling inside the application. It says nothing about components interoperating across platforms through provider-scoped interfaces, so the AI's reason stretches the stated facts and the link should not be made.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The composite key patterns and sparse indexes tied to DynamoDB's data model bear on how components access/interoperate over standard interfaces; access-pattern rewrite is a plausible interoperability drag, and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes database data-model and application access-pattern rewrites, but does not state an inter-component interface, integration path, or cross-platform protocol interoperability issue.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says nothing about inter-component interfaces, protocols, events or identity. It describes data-model and access-pattern rewrites, which is F001/F006 territory. Calling that a 'bounded adaptation bearing on interoperability' is an unstated inference, so it should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: DynamoDB composite-key/sparse-index access patterns woven across application code bear on components interoperating across platforms (proprietary data access / query patterns); a defensible link, and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes data-model and application access-pattern migration, not an inter-component interface, integration path, or cross-platform interoperability mechanism.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a data-model and access-pattern redesign, not an inter-component interface or integration mechanism that only resolves in one provider. The AI's stated reason, interoperability drag, is not in the answer. The data-model rewrite belongs to F001, and F002 should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes a data-model/code rewrite to move (F001/F006), not an inter-component interface or integration mechanism scoped to one provider; no components-interoperating-across-platforms drag is stated.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes a data-model and application access-pattern migration problem, but does not state an inter-component interface, protocol, or integration path that prevents components from interoperating across platforms.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes data-model and access-pattern rewrite, which is portability (F001) or service dependency (F006). It states nothing about an inter-component interface, integration mechanism, identity or event fabric that only resolves inside one provider. The AI's reason stretches 'data model redesign' into interoperability without any stated interface fact.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The DynamoDB data model with composite keys/sparse indexes is a database-specific feature at the data layer that mediates component data access; a bounded interoperability drag is a defensible link and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes a database data-model and application access-pattern migration problem, but states no provider-scoped inter-component interface, integration mechanism, or cross-platform communication issue.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes data-model and access-pattern coupling, not an inter-component interface or integration mechanism that only resolves inside one provider. It states no cross-component protocol, identity, or event path, so the interoperability link is an overreach. That is a F001/F006 matter and the AI's reason stretches it.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/WCQ006~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "The workload relies heavily on AWS-native security services throughout its architecture. IAM policies with complex cross-service trust chains govern access between MediaConvert, Rekognition, Step Functions, and S3, written in AWS-specific policy language. Encryption at rest uses AWS KMS-managed keys across the 30TB asset store and ongoing 10TB/month ingestion, meaning ciphertext is bound to AWS KMS and cannot be decrypted outside of AWS without a dedicated key migration effort. CloudFront distributions use AWS Certificate Manager for TLS, and compliance controls are implemented using AWS-native tooling tied to these services. Migrating to a provider-independent security posture would require re-authoring IAM policies into a different identity model, decrypting and re-encrypting the full data estate under portable key management, and rebuilding trust relationships across the orchestration and media processing pipeline from scratch."}
**AI link decision for F003:** LINKED — AWS-native IAM, KMS, and compliance tooling exist only on AWS; all targets lack equivalent process/tooling, implying a net-new build of security governance on any target.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology facts (AWS-native security services/tooling); the AI inferred a net-new org process/tooling build from technology alone, which rules forbid — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-native security technology and controls do not by themselves establish an organisational process or multicloud-tooling capability gap across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: AWS IAM, KMS, ACM and AWS-native compliance tooling. It states nothing about the organisation's process, governance, FinOps or experience. The AI infers a process/tooling gap on all targets from technology alone, which the capability-factor rules forbid.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (AWS-native security tooling); it states no organisational process, governance, FinOps or deployment-pipeline fact, and no imbalance across targets in the process dimension — a technology fact alone cannot imply a process gap here.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes AWS-native security technology and controls, not the organisation's deployment governance, operating processes, or multicloud tooling maturity; the stated from-scratch process claim is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The reason asserts 'deployment governance ... entirely in AWS-native tooling', which the answer does not state. The answer gives only technology facts (IAM, KMS, ACM) plus one thin line that compliance controls use AWS tooling, which F008 owns. No organisational process or FinOps gap is stated.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology facts; the AI infers a cross-target process/tooling gap from technology alone, which rule 3 forbids — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload security technology and controls, not the organisation's multicloud operating processes or tooling capability; it does not establish that targets lack equivalent processes.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (AWS IAM, KMS, ACM, and 'compliance controls implemented using AWS-native tooling'). It states nothing about organisational process, experience or governance. The AI's reason that 'all targets lack equivalent processes' is an inference from technology alone, which the rules forbid.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology facts (AWS-native tooling/IAM/KMS); the AI infers a process/experience rebuild from technology alone, which rule 3 forbids — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-native security tooling and controls are technology/control facts, not evidence that the organisation lacks equivalent multicloud processes or tooling on every target.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives only technology facts (IAM, KMS, ACM) plus 'compliance controls... AWS-native tooling'. It states no organisational process, governance, FinOps or experience gap. The AI's reason, 'all targets lack equivalent processes', asserts a process fact the answer does not state. Inferring a process gap from technology alone is not allowed, so this should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states compliance controls implemented in AWS-native tooling tied to these services — a provider-shaped process/tooling fact; LINKED with the imbalance inferred against targets is defensible and true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states AWS-native security technology and controls, not an organisational multicloud process, governance, or tooling capability gap across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: IAM, KMS, ACM and "compliance controls ... implemented using AWS-native tooling". It states no organisational process, experience or governance gap, and a technology fact alone does not show one. The reason also invents that this effort is a bounded re-implementation.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/WCQ007~>F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The observability stack is built on AWS-proprietary tooling throughout. Application code is instrumented with the AWS X-Ray SDK for distributed tracing, which requires re-instrumentation to migrate to an open standard like OpenTelemetry. Log querying and alerting are built on CloudWatch Logs Insights with a substantial library of saved queries and alert rules written in CloudWatch's proprietary query language — accumulated over years of tuning the media processing pipeline — that would need to be recreated in any target platform's query language. CloudWatch dashboards and composite alarms are tightly coupled to CloudWatch-native metrics and namespaces. There is no OpenTelemetry instrumentation in place today. Migrating observability would require re-instrumenting tracing across the transcoding and orchestration services, rewriting the saved-query and alerting library, and rebuilding dashboards — representing months of rework alongside the broader migration effort."}
**AI link decision for F003:** LINKED — Operational runbooks and compliance workflows encoded in AWS-native observability (CloudWatch, X-Ray) must be rebuilt; no target has any equivalent observability process.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts; the reason asserts runbooks/compliance workflows and absent target processes that the answer never states, inferring a process gap from technology alone.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology coupling in observability tooling, but does not state organisational runbooks, compliance workflows, or multicloud process/tooling capability; the reason fabricates those process facts.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts (proprietary tooling, re-instrumentation, rewriting queries); it states no organisational process/tooling fact or operating-practice gap, and a technology fact alone does not establish a process imbalance, so LINKED is not justified.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states provider-specific observability technology and migration rework, but does not state operational runbooks, organisational processes, or a process/tooling capability imbalance; the AI's runbook claim is fabricated.
    - [us.anthropic.claude-sonnet-5-5] PASS: The accumulated alert-rule and saved-query library and the dashboards are operational tooling that exists only on AWS and must be rebuilt on any target. That is a valid process/tooling link. The AI's mention of 'runbooks' and 'full rebuild' goes slightly beyond the answer, but the decision holds.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: This is a workload_answer stating only technology facts about proprietary observability tooling tied to AWS; it states no organisational process/tooling imbalance across targets, and a process gap cannot be inferred from the technology alone.
    - [us.openai.gpt-5.6-terra] FAIL: The response states technology dependencies only; it does not state operational runbooks, compliance workflows, or an organisational process/tooling imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: X-Ray SDK, CloudWatch queries and dashboards. It states no organisational process, runbook or governance fact, and the claim that runbooks and compliance workflows exist is fabricated. A process gap cannot be inferred from technology alone.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/instrumentation facts; F003 is process-dominant and a technology fact alone cannot show an organisational process gap, so the inferred process rebuild is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: Although provider-native observability tooling can evidence a process/tooling gap, the reason fabricates AWS-only runbooks and overstates a full monitoring-practice rebuild not expressly stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: proprietary tooling, saved queries and alerts, and rework. It states no organisational process or practice fact, so inferring a process gap from technology alone is not allowed. The reason also asserts that runbooks are encoded and that all targets lack operational process, which the answer does not say.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Saved-query/alerting library and dashboards encoded in AWS-native observability imply provider-shaped operating tooling/process no target has; LINKED to the process dimension is defensible and reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology dependencies and observability artefacts, not organisational runbooks, compliance workflows, governance processes, or a cross-provider process imbalance; the AI invents those process facts.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (SDK, queries, dashboards) and no organisational process or runbook fact. The AI's reason asserts "operational runbooks and compliance workflows", which the answer never states; it comes from the Magnitude Test examples.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/WCQ008~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes. The workload uses AWS CloudFormation as its primary IaC tool, with Step Functions workflows defined in Amazon States Language for orchestrating the transcoding pipeline. Deployment is managed through AWS CodePipeline. None of these have portable equivalents or automated translation paths — CloudFormation templates must be rebuilt from scratch for any other provider, the Step Functions state machine definitions are AWS-proprietary and cannot be migrated directly, and CodePipeline has no cross-provider equivalent. Deployment tooling would need to be fully rebuilt to move this workload."}
**AI link decision for F003:** LINKED — Entire deployment governance (CloudFormation IaC, CodePipeline, Step Functions ASL) is in AWS-native tooling with no portable equivalent; no target has any equivalent deployment process.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only workload-technology facts; it states nothing about the organisation's process/tooling maturity across targets, so inferring a deployment-process imbalance reads a technology fact as a capability gap — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states provider-native deployment technology and required rebuilds, but does not state an organisational process, governance, or cross-provider tooling-capability imbalance; the claimed absence of target deployment processes is not stated.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says deployment tooling (IaC, CI/CD pipeline, orchestration) is AWS-native and must be fully rebuilt for any other provider. That is deployment-pipeline tooling, which F003 counts as organisational process and tooling. It matches the Large example 'entire deployment governance in provider-native tooling'. The AI's claim that no target has an equivalent is a fair inference, since none was selected.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Deployment pipelines/IaC are the tooling that embodies process; the entire AWS-native deployment governance has no portable equivalent, so both targets lack an equivalent process — an imbalance in F003's dimension; AI reason tracks the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states technology and deployment-tooling dependencies, but no organisational process, governance, or multicloud operating-practice gap; it does not establish that targets lack a deployment process.
    - [us.anthropic.claude-sonnet-5-5] PASS: This is borderline. F003 explicitly counts IaC and CI/CD pipelines as process tooling, and the answer says the deployment tooling (CloudFormation, CodePipeline) has no portable equivalent and must be fully rebuilt. That matches the Large example for deployment tooling in provider-native form. The AI's wording 'governance' is slightly embellished but the link holds.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology facts (IaC/orchestration tooling to be rebuilt); it states nothing about the organisation's processes, governance, or operating practice across targets — a technology fact alone cannot establish an F003 process imbalance, so LINKED is not justified.
    - [us.openai.gpt-5.6-terra] FAIL: The response states technology and deployment-tooling facts only; it does not state an organisational process, governance, or multicloud tooling capability gap, and the reason fabricates deployment governance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that deployment tooling (CloudFormation, CodePipeline) has no cross-provider equivalent and must be fully rebuilt. That is a deployment-pipeline and IaC/CI-CD process fact, which the F003 Large row names. The workload answer ties it to AWS, so every other target lacks it, and the link is justified.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Deployment pipelines/IaC-CI-CD tooling are explicitly within F003's process dimension; the AWS-native deployment apparatus with no portable equivalent is an imbalance all targets lack, true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states provider-native deployment technology and rebuild effort, but does not state an organisational process, governance, or multicloud-tooling capability gap across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: AWS IaC, orchestration and CI/CD tools with no portable equivalent. It states no governance, process or approval fact. The AI's reason asserts an 'entire deployment governance' process that the answer never mentions, so a technology fact was read as a process gap.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Deployment governance/pipeline tooling (IaC, ASL, CodePipeline) is AWS-native with no portable equivalent and no target has it — a process-tooling imbalance against the targets; reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload deployment technology, not organisational governance, operating processes, or cross-provider process/tooling capability; calling it the entire deployment governance is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: the IaC tool, the workflow language and the CI/CD pipeline are AWS-specific. It states no organisational process, governance or FinOps fact. The AI's reason asserts "entire deployment governance" and "no target has any equivalent", which the answer does not say. This reads a tooling fact as a process gap, and the cross-provider rule says not to link on that. An argument exists that deployment pipelines count as tooling, but the reason still overreaches, and the AI's own F004 decision rests on the opposite principle.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vmware-renewal-dc-exit/DPQ_C001~>F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The estate runs Windows Server and some SQL Server Standard licences under an active Software Assurance agreement. Azure Hybrid Benefit lets those SA-covered licences run on Azure Virtual Machines and Azure VMware Solution at a much lower rate, but the benefit only exists on this provider and only holds while Software Assurance stays current — let SA lapse and the licences fall back to licence-included pricing. So placing the workload here means checking SA coverage and Hybrid Benefit eligibility and re-buying licences where SA has lapsed."}, {"provider": "gcp", "response": "The same Windows workloads carry no licence specific to this provider tying them to it. They'd land first on Google Cloud VMware Engine as a lift-and-shift, then can move to native Compute Engine, where Windows runs on licence-included on-demand images — no Software Assurance or special agreement needed. The one wrinkle on the native path is that Windows is licensed per vCPU, so you pick right-sized or custom machine types to keep the count sensible."}]}
**AI link decision for F003:** LINKED — Azure Hybrid Benefit ties SA-covered licences to Azure only, requiring eligibility checks and re-procurement; GCP has no such licence restriction — a procurement/FinOps process imbalance between the targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response states a single-provider licence/BYOL restriction (Azure Hybrid Benefit needs active SA) with GCP on licence-included on-demand — a FinOps/procurement process imbalance matching the Medium 'single-provider licence/BYOL restriction AND no cross-provider FinOps/procurement practice' example; LINKED with a reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states provider-specific licence terms and actions, but does not state an organisational process, tooling, governance, or FinOps capability imbalance between Azure and GCP.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure's answer states SA-coverage checks and re-procurement tied to Azure Hybrid Benefit while GCP needs none — a FinOps/procurement process imbalance between targets in F003's dimension; reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: Azure requires SA coverage checks and possible licence re-procurement while GCP requires no special agreement, which states a limited procurement/FinOps process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is about licence terms and states nothing about the organisation's FinOps, procurement or multicloud process or tooling. The 'process imbalance' is an unstated inference, and a licence restriction alone is not a process gap, so it should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only a licence/commercial fact tied to Azure; it states nothing about the organisation's FinOps/procurement process or its absence, so the AI infers a process step from a technology/commercial fact alone.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states differing licence terms and required Azure eligibility checks, but does not state or plainly imply an organisational FinOps, procurement, governance, or tooling capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a licence and pricing tie, which is a commercial fact. It says nothing about the organisation's multicloud process, FinOps, procurement practice, or tooling on either target. Reading a one-off licence check as a process-maturity imbalance is an unlabelled inference that treats a placement or commercial driver as a capability gap, so this should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The AI reads a licence/pricing technology-commercial fact as a FinOps/procurement process imbalance, but the answer states no fact about the organisation's cross-provider process or lacking FinOps practice; a technology fact alone does not show a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The response states licensing and pricing differences, but does not state an organisational FinOps, procurement, governance, or tooling capability gap between Azure and GCP.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a licensing and pricing fact, not an organisational process or tooling gap. It says nothing about FinOps, procurement practice or governance on either target, so the 'FinOps/procurement process imbalance' in the reason is not stated. A licence restriction is a placement or commercial driver, not a capability gap, so this should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only licensing/commercial facts and a coverage-check step; it states no fact about the organisation's FinOps/procurement process or tooling, so reading a process imbalance from the licence fact is inferring a capability gap from a technology/commercial fact.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licence terms and checks, but does not state organisational FinOps, procurement, governance, tooling, or process capability that differs between Azure and GCP.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only licensing and commercial facts. It says nothing about FinOps, procurement or governance practice on either target, so the AI's 'FinOps/procurement process imbalance' is not stated. A technology or commercial fact alone does not show a process gap.

---

### DOSSIER — Factor links (readiness) — Link decision justified — aws-locked-legacy-migration/DPQ_G006~>F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The data's downstream consumers are all hosted here: a Kinesis stream feeding 12 Lambda functions via event source mappings, Step Functions workflows pulling from DynamoDB and S3, and SageMaker pipelines reading training data out of S3. There are also three years of CloudFormation stacks and custom CDK constructs around it. It is all this provider's event routing and serverless triggers, so another provider would mean wiring the same streaming and event patterns up again."}]}
**AI link decision for F005:** NOT LINKED — The response states downstream consumers using provider-native event routing (Kinesis, Lambda, Step Functions, SageMaker), which is a proprietary-service coupling fact, not a data-mass, volume, egress, or residency fact in F005's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes downstream consumers co-located with the data that must be re-wired on another provider, which matches F005's stated co-location-affinity dimension and its Medium example 'Downstream streaming/event/catalogue consumers co-located with the data that must be re-pointed and re-validated on the target'; the NOT LINKED decision wrongly dismisses this as only proprietary-service coupling.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that all downstream consumers are hosted with the data and would need streaming/event patterns rewired elsewhere, showing a co-location and downstream-consumer data-gravity drag in F005's dimension.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states data whose downstream consumers (Lambda, Step Functions, SageMaker) are co-hosted with it, so the workload is attracted to where the data sits. A Medium example is "Downstream streaming/event/catalogue consumers co-located with the data that must be re-pointed and re-validated", and co-location affinity is in F005's dimension. Overlap with F006 is expected and is not a reason to unlink. The NOT LINKED decision is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes downstream consumers (SageMaker, Step Functions) co-located with data in S3/DynamoDB that would need re-pointing — a co-location affinity drag matching F005's Medium example of co-located downstream consumers; NOT LINKED wrongly treats this as F006-only overlap, which the factor says is fine and reviewable.
    - [us.openai.gpt-5.6-terra] PASS: The response describes provider-specific downstream event and serverless integrations, but states no data mass, transfer burden, latency/co-location requirement, or data-location binding for F005.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states data consumers (Kinesis/Lambda/Step Functions/SageMaker) co-located with the data in AWS, which matches the Medium example 'downstream consumers co-located with the data that must be re-pointed'. Not linking because the services are proprietary is the 'another factor owns it' error.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states downstream consumers (Kinesis, Lambda, Step Functions, SageMaker) co-located with the data that would need re-wiring on another provider, a co-location affinity drag matching F005's Medium example of co-located downstream consumers.
    - [us.openai.gpt-5.6-terra] FAIL: The link is warranted by stated co-located downstream consumers, but the reason asserts they must be re-pointed and re-validated without labelling that as an inference.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states downstream consumers (Kinesis to Lambda, Step Functions, SageMaker) co-located with the data in AWS. This matches the Medium example 'downstream streaming/event consumers co-located with the data that must be re-pointed and re-validated', so it is a co-location drag in F005's dimension. The AI's reason is true to the answer and does not invent facts.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states downstream consumers (Kinesis/Lambda/Step Functions/SageMaker) co-located with the data in S3/DynamoDB, matching F005's co-located-consumer data-gravity example; reason is true to the answer and overlap with F006 is permitted.
    - [us.openai.gpt-5.6-terra] PASS: The answer states that all downstream consumers are hosted with the data and that moving would require rewiring streaming and event patterns, supporting a co-located-consumer data-gravity drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that downstream consumers (Kinesis-fed Lambdas, Step Functions, SageMaker) are co-located with the data, so they would need re-pointing and re-validating on a target. That matches the Medium example 'Downstream streaming/event/catalogue consumers co-located with the data' and is a co-location drag on data movement. The AI's reason is true to the answer. The answer's own mention of proprietary event routing also overlaps F006, but overlap is fine.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states downstream consumers (Kinesis, Lambda, Step Functions, SageMaker) co-located with the data and reading from S3/DynamoDB, which matches F005's Medium example of co-located streaming/event consumers that must be re-pointed and re-validated — a data-location drag, so LINKED is right.
    - [us.openai.gpt-5.6-terra] PASS: The response states that downstream streaming, workflow, and ML consumers are hosted with the data services and would need equivalent event patterns wired again, supporting a data-location/co-location drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says the data's downstream consumers (Kinesis, 12 Lambdas, Step Functions, SageMaker) are all co-located with it. That matches the Medium example of consumers co-located with the data that must be re-pointed and re-validated, so it is a co-location affinity drag in F005's dimension. The AI's reason is true to the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — aws-locked-legacy-migration/DPQ_O003~>F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU keeps a big internal library of CloudFormation modules and reusable stack templates — networking, compute, security baselines, data-pipeline patterns — and all 12 engineers use them. They have got years of deployment know-how baked in using CloudFormation-native bits like nested stacks, custom resources and macros, all tied to the provider's resource schemas, so none of it would carry over to another provider — the modules would have to be written again."}]}
**AI link decision for F003:** LINKED — AWS has a large internal library of CloudFormation modules with nested stacks, custom resources and macros tied to provider resource schemas; Azure and GCP are not selected, so none would carry over.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only a technology fact (IaC modules tied to AWS schemas); it states no organisational process/tooling gap, and a technology fact alone cannot show a capability gap, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] PASS: The AWS-only internal library of reusable CloudFormation deployment templates and provider-specific deployment know-how is organisational tooling and practice that Azure and GCP lack for this question’s scope.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology: reusable IaC modules that must be rewritten. The reference to "years of deployment know-how" is not a stated org-level process or tooling gap. The rules say a technology fact alone does not show a capability gap, and the Azure/GCP "No (not selected)" only means they lack the reusable code the question asks about. Linking on that inference is unjustified; NOT LINKED would be right.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A BU-wide library of reusable IaC modules used by all 12 engineers is deployment tooling embodying process, tied to AWS; azure/gcp unselected implies no equivalent deployment process there — a cross-provider process imbalance; LINKED is justified.
    - [us.openai.gpt-5.6-terra] PASS: The shared internal CloudFormation module library and deployment know-how are organisational deployment tooling/process facts, and the unselected targets lack the scoped accelerators; the stated rewrite requirement supports a provider-shaped process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a BU-wide library of reusable modules used by all 12 engineers, with years of deployment know-how. That is organisational deployment tooling and practice that exists only for AWS and would be rewritten for the other targets, which are not selected. This is a process fact, not technology alone, and the AI's reason matches it.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The BU's provider-native IaC/deployment tooling used by all engineers is org-level process/tooling; azure/gcp unselected makes it an imbalance in F003's dimension; LINKED justified.
    - [us.openai.gpt-5.6-terra] PASS: The AWS-only reusable IaC library and deployment know-how are organisational tooling/process assets, and the response states that none carries over to another provider, establishing a cross-provider maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that all 12 engineers use the internal library, with years of deployment know-how baked in, and that none of it carries over to another provider. That reads as org-level IaC and deployment tooling and practice wired to AWS. Azure and GCP were not selected, so they lack it. This fits F003 and the reason is grounded in the answer.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology artefacts (reusable IaC modules/templates) and 12 engineers using them; it states no organisational process/tooling gap and a technology fact alone does not show a capability gap, so LINKED is not justified.
    - [us.openai.gpt-5.6-terra] PASS: The AWS-only internal library of reusable deployment templates and embedded deployment know-how is organisational tooling/process capability, while Azure and GCP are unselected and lack the scoped accelerators.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a BU-wide reusable library and years of deployment know-how used by all 12 engineers, tied to AWS, with nothing on Azure or GCP. That is organisational deployment tooling and IaC standards wired to one provider, an imbalance in F003's process/tooling dimension.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/IaC artefacts (CloudFormation modules) and that 12 engineers use them; a technology fact alone does not show an organisational process/tooling gap, and no process capability is stated or plainly implied, so LINKED is not justified.
    - [us.openai.gpt-5.6-terra] PASS: The provider-specific internal deployment-template library and organisation-wide use by all 12 engineers establish provider-shaped organisational tooling that Azure and GCP lack for this question's scope.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a technology fact: IaC modules tied to provider schemas. Known-how is mentioned only in passing, as 'years of deployment know-how baked in'. Under the rules, a technology fact alone does not show an organisational process or tooling gap. The AI also leans on Azure and GCP being unselected, which only says they lack these modules. Not linking was the better call.

---

### DOSSIER — Factor links (readiness) — Link decision justified — aws-locked-legacy-migration/WCQ001~>F007 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The 200+ EC2 instances run on custom AMIs with EBS snapshots, so moving them means converting the images and remapping storage paths. The bigger issue is that the app pulls its credentials and instance identity straight from the EC2 metadata service at 169.254.169.254 — those calls are hardcoded and would have to be found and reworked for anywhere else. The Lambda functions also lean on high memory settings and long timeouts, and the CI/CD and monitoring that build and ship the compute artifacts are all AWS-native."}
**AI link decision for F007:** LINKED — Custom AMIs with EBS snapshots requiring image conversion and storage-path remapping states a VM image-format conversion with no native-code complications, a Small hardware drag.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states no specific hardware, accelerator or silicon requirement; custom AMIs/EBS snapshots are software image artifacts (an F001 concern), not a hardware-specificity drag, so F007 should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The Small hardware/platform link is supportable from image conversion and storage-path remapping, but the reason fabricates that there are "no native-code complications," which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F007 needs a silicon, accelerator or hardware-configuration requirement. The answer describes AMI/EBS image conversion, metadata-service calls and Lambda memory/timeout settings, which are software and platform-service coupling, not hardware specificity. The AI's reason stretches the Small example about image-format conversion, but there is no hardware requirement, so it should be NOT LINKED.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Custom AMIs with EBS snapshots needing image conversion and storage-path remapping is an image-format/host-config adaptation with no native-code driver complications — a Small hardware-specificity drag, correctly linked.
    - [us.openai.gpt-5.6-terra] PASS: Custom AMIs requiring image conversion and storage-path remapping state a platform/image migration dependency consistent with the factor's Small hardware/platform drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states custom AMIs with EBS snapshots needing image conversion and storage-path remapping. That meets the Small F007 examples (VM image-format conversion, hardcoded device paths), so a link is right and the reason is grounded in the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Custom AMIs with EBS snapshots needing image conversion and path remapping match F007's Small VM image-format conversion example; a stated platform/image drag, reason faithful to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Image conversion supports a Small hardware/platform drag, but the reason adds that there are “no native-code complications,” which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no hardware, accelerator or silicon requirement. AMI/EBS image conversion and path remapping is image-format and storage friction, and metadata-service calls and Lambda limits are software and platform matters. The F007 Small row's image-conversion example is literal, but the factor's own dimension is hardware specificity, so the link looks unjustified.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Custom AMIs/EBS snapshots requiring image conversion and storage-path remapping is a VM image-format/config step with no native-code complications — a Small hardware-specificity drag, matching F007's Small example.
    - [us.openai.gpt-5.6-terra] FAIL: Image conversion and storage-path remapping can support a Small platform/hardware link, but the reason fabricates that there are "no native-code complications," which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: Custom AMIs needing image conversion and storage-path remapping, and hardcoded metadata-service calls, match F007's Small row (VM image-format conversion, device-path and host-metadata reconfiguration). The link is valid as a Small drag. The AI's 'no native-code complications' wording is slightly loose but not a fabricated fact.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Custom AMIs with EBS snapshots requiring image conversion and storage-path remapping is a VM image-format/device-path step with no native-code complications — a valid Small hardware-specificity drag in F007's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: Although image conversion may support a small platform-related drag, the reason fabricates that there are "no native-code complications," which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: The Small row names VM image-format conversion and device-path renaming, and the answer states custom AMIs/EBS snapshots needing image conversion and path remapping. Likewise, the Small examples include host-metadata reconfiguration. This is a borderline but valid Small link, and the AI's reason is true to the answer and claims no native-code or accelerator dependency.

---

### DOSSIER — Factor links (readiness) — Link decision justified — aws-locked-legacy-migration/WCQ002~>F002 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "Yes. The RDS Postgres instances carry a lot of the ERP logic as PL/pgSQL stored procedures and triggers — order validation, inventory reconciliation and the financial posting all run inside the database rather than in the Java app. The DynamoDB side uses a single-table design where the partition and sort keys encode the entity relationships, and the data-access code sets consistency per call (strongly consistent for financial records, eventually consistent for reporting)."}
**AI link decision for F002:** LINKED — PL/pgSQL stored procedures and triggers encode ERP business logic inside the database, creating a database-specific feature dependency that affects component interoperability.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: DB-embedded logic and DynamoDB single-table design with proprietary query/consistency semantics bear on cross-platform component interoperability; a defensible F002 link.
    - [us.openai.gpt-5.6-terra] FAIL: Database-embedded logic and DynamoDB data modelling do not state an inter-component interface, integration mechanism, or cross-platform communication dependency; the claimed interoperability consequence is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no inter-component interface or integration mechanism that only resolves inside one provider. Stored procedures and DynamoDB key design are portability and service-dependency facts, not interoperability facts. The AI's reason asserts an interoperability effect without a stated basis or a labelled inference, so it should not be linked.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: DynamoDB single-table design encoding entity relationships in keys plus per-call consistency and DB-embedded logic are provider-scoped data constructs that sit in the inter-component path, bearing on cross-platform interoperability.
    - [us.openai.gpt-5.6-terra] PASS: Database-embedded procedures and triggers plus DynamoDB-specific key modeling and per-call consistency behavior establish a provider-specific data interaction path that can obstruct cross-platform interoperability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says nothing about how components talk to each other: no interfaces, protocols, identity, events or integration mechanism. Stored procedures and DynamoDB key design are data-layer and logic facts, so linking needs a second fact that is not stated, and the AI's reason reads an interoperability consequence into them.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Database-specific features (PL/pgSQL, DynamoDB single-table design with proprietary key encoding and per-call consistency) plausibly sit in the inter-component data path, a reasonable interoperability drag for F002.
    - [us.openai.gpt-5.6-terra] FAIL: The response states database implementation and data-access facts, but does not state an inter-component interface, integration path, or cross-platform communication mechanism that obstructs interoperability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no inter-component interface or integration mechanism that only resolves inside one provider. Stored procedures, a single-table key design and per-call consistency settings are data-layer and portability facts. Linking needs an extra step the answer does not give, and the AI's reason only asserts an interoperability drag.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Database-specific features (proprietary query dialects, DynamoDB single-table design, per-call consistency) create a cross-platform interoperability drag at the data layer; link is justified and reason reflects stated facts.
    - [us.openai.gpt-5.6-terra] PASS: The DynamoDB-specific key model and per-call consistency behavior are stated data-layer constructs in the access path that plausibly require adaptation for cross-platform interoperability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes database-embedded logic, a DynamoDB key design and per-call consistency settings. It states nothing about how components interoperate across platforms (interfaces, events, identity or protocols). Reading the drag as interoperability is a stretch, and the reason leans on the factor's topic.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Database-specific features (PL/pgSQL, DynamoDB single-table design, per-call consistency) create a cross-platform interoperability drag at the data layer; LINKED is defensible.
    - [us.openai.gpt-5.6-terra] PASS: The database-specific stored-procedure logic and DynamoDB-specific data-model and consistency semantics plausibly create a data-layer interoperability adaptation drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: Database-specific features (PL/pgSQL, DynamoDB key-encoded model, per-call consistency) plausibly mean proprietary data access and type coupling, a Medium-tier drag in one common-knowledge step. This is a borderline but reasonable link, and the AI's reason is true to the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — aws-locked-legacy-migration/WCQ006~>F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "Yes. Security is deep in AWS. IAM carries hundreds of policies with cross-service trust across Lambda, Step Functions, SageMaker and EC2, including cross-account trust relationships built up over 8+ years. The 50TB+ estate across S3, RDS, DynamoDB and EBS snapshots is encrypted with AWS KMS (both AWS-managed and customer-managed keys), and the ciphertext cannot be read outside AWS without decrypting and re-encrypting the whole estate. Compliance-as-code runs as AWS Config rules and Security Hub controls in AWS's own rule formats, and everything feeds CloudTrail."}
**AI link decision for F003:** LINKED — AWS-native IAM, KMS encryption, and compliance-as-code (Config/Security Hub/CloudTrail) are all tied to AWS, implying no equivalent process or tooling exists on any other target — a process/tooling imbalance.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance-as-code via AWS Config/Security Hub in AWS rule formats is org process/tooling wired to one provider; only AWS is named (workload answer tied to AWS), so azure/gcp lack the operating practice — a valid cross-provider process imbalance.
    - [us.openai.gpt-5.6-terra] PASS: AWS-native compliance-as-code and evidence tooling are stated organisational tooling facts, and a workload answer tying them to AWS implies the targets lack that AWS-specific process/tooling capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (IAM, KMS, Config rules) and nothing about organisational process, governance or FinOps. The AI's reason infers process from the technology and from other targets going unnamed, which is a capability gap built from technology alone. It should be NOT LINKED.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance-as-code tooling (Config/Security Hub/CloudTrail) embodies org process tied to AWS; workload answer implies no equivalent process/tooling on Azure/GCP, an inferred process imbalance stated as such.
    - [us.openai.gpt-5.6-terra] PASS: AWS-native compliance-as-code and associated security tooling are stated organisational tooling facts tied to AWS, supporting a process/tooling imbalance against the targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: Compliance-as-code in AWS Config and Security Hub is governance tooling tied to one provider, and Azure and GCP have no equivalent. That is a tooling-based process imbalance, a defensible link with the inference stated.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only AWS-tied technology; inferring an organisational process/tooling gap from technology alone is forbidden, and no process fact is stated.
    - [us.openai.gpt-5.6-terra] PASS: AWS-native compliance-as-code is stated organisational tooling tied to AWS, plausibly establishing a process/tooling imbalance against the other targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: This is a technology-only answer. It states AWS IAM, KMS and Config tooling but nothing about organisational process, governance practice or experience. The rules forbid inferring a process gap from technology alone. The AI's reason reads 'implying no equivalent process exists', which is exactly that inference, so NOT LINKED is correct.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance-as-code tooling wired to AWS Config/Security Hub native formats is org-level process/tooling tied to one provider; implying no equivalent exists on azure/gcp is a reasonable one-step inference stated as inferred, a process imbalance.
    - [us.openai.gpt-5.6-terra] PASS: AWS-native compliance-as-code tooling and rule formats are organisational tooling tied to AWS, supporting a process/tooling imbalance against the other targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts: AWS Config rules, Security Hub, KMS and IAM. It states nothing about organisational process, governance or experience. Inferring a process gap from technology alone is not allowed. The AI's reason reads 'no equivalent process or tooling exists' into this, so NOT LINKED is right.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance-as-code in AWS Config/Security Hub rule formats is tooling that embodies process tied to AWS; no target selected, so a process/tooling imbalance is plainly implied, a valid cross-provider link.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states AWS technology and control tooling, not an organisational process or tooling capability gap across providers; no lack of target-side process is stated or implied.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (IAM, KMS, Config rules). It states no process, governance or FinOps fact, and a process gap cannot be inferred from technology alone. The AI's 'implying no equivalent process exists' is an unsupported inference.

---

### DOSSIER — Factor links (readiness) — Link decision justified — aws-locked-legacy-migration/WCQ007~>F004 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "Yes. The observability stack is all AWS. Tracing is the X-Ray SDK compiled into the Java code. Monitoring and alerting run on CloudWatch — a big accumulated library of Metrics Insights queries, composite CloudWatch alarms, and Logs Insights saved queries that hold years of operational knowledge and our SLO thresholds. CloudWatch Anomaly Detection models have been trained against years of baseline data for the key business metrics."}
**AI link decision for F004:** LINKED — Years of operational knowledge embedded in CloudWatch/X-Ray tooling (queries, anomaly models, SLO thresholds) states a deep provider-native observability expertise that must be rebuilt on any other target.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only AWS-native observability tooling, a technology fact; no team-expertise concentration or skills gap is stated or plainly implied, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: Provider-native observability products and stored operational knowledge do not themselves state a team expertise or hands-on skills imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says CloudWatch holds 'years of operational knowledge', which implies the team's observability expertise is concentrated on AWS. F004 explicitly names deep proprietary-observability expertise as a Medium case. The answer is a technology fact, but this one-step inference to team expertise is plausible, and the AI's reason ('no people-skills gap') overlooks it. NOT LINKED is the wrong decision.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states only technology/tooling facts and no people-skills consequence, so NOT LINKED in the people dimension is justified.
    - [us.openai.gpt-5.6-terra] PASS: AWS-native observability tooling alone does not state team expertise, operating experience, or a people-skills imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the library holds "years of operational knowledge", which implies the team's expertise is concentrated in CloudWatch, and the Magnitude Test names proprietary observability expertise as a Medium people drag. The workload answer ties it to AWS and no other target has it. Not linking looks too strict: the link is borderline but likely valid, and the AI's reason that no people consequence is stated is not true to the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Years of operational knowledge in AWS-native observability plausibly implies team expertise concentrated on AWS (Medium example: proprietary-observability expertise to rebuild); borderline but defensible LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response states AWS-native tooling and operational knowledge stored in queries, alarms, and models, but does not state or plainly imply the team's individual expertise or an expertise imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only tooling artifacts (queries, alarms, trained models) and says nothing about team skills, cross-training or key people. Reading 'deep provider-native expertise' into it infers a people gap from a technology fact alone, which the rules do not allow.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts; the AI infers a team-expertise gap from the tooling alone, which the rules forbid — a technology fact read as a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The response states technology and operational knowledge embedded in AWS tooling, but does not state or plainly imply team members' expertise, production experience, or a people skills gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no people or skills facts. 'Years of operational knowledge' is held in saved queries and alarms, which is tooling, not team expertise. The AI's reason (a deep provider-native expertise gap) goes beyond the answer. Rule 3 says a technology fact alone does not show a skills gap, so this should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Years of operational knowledge in proprietary AWS observability plausibly implies team expertise concentrated on one provider, matching the deep proprietary-observability expertise example; LINKED defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states no fact about team members, their skills, production experience, or expertise concentration; proprietary observability technology alone cannot establish a people capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts, that is, tooling and a library of queries that hold knowledge. It states nothing about the team's skills or experience, so the AI's claim of expertise that must be rebuilt infers a people gap from technology alone.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/DPQ_D012~>F001 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload architecture require service limits which can only be met by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The main services are Azure AD, Key Vault and Defender for Cloud. Our needs — authentication API rates, Key Vault crypto operations for PHI encryption, and Defender security-event ingestion — all sit inside the default quotas or are handled by routine self-service increases. The 5TB/month of imaging in Blob Storage runs within standard throughput tiers; nothing is on a specially negotiated capacity deal. The same limits are available on other providers with ordinary configuration, though the compliance re-certification would be the harder part of a move."}]}
**AI link decision for F001:** NOT LINKED — The response states all service limits sit inside default quotas or routine self-service increases available on other providers, stating no modification effort in F001's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states limits are met and available elsewhere with ordinary configuration, so no modification effort in F001's dimension; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response states service limits fit default quotas or routine increases and are available elsewhere with ordinary configuration, without stating workload modification effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says limits fit default quotas, are available elsewhere with ordinary configuration, and nothing is negotiated. It states no code, data, identity or networking modification, so NOT LINKED is right. The compliance re-certification comment is a process point, not F001's dimension.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states limits are met elsewhere with ordinary configuration and no negotiated deal, so no modification-effort drag; NOT LINKED is correct and reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response describes ordinary, cross-provider quota handling and no workload modification effort, so NOT LINKED is justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no code, data, identity or networking rework. It says limits fit default quotas and ordinary configuration on other providers, so no modification-effort drag is established; re-certification is not a code-change fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states limits sit within defaults and are available elsewhere with ordinary config; no modification effort in F001's dimension, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: Routine self-service quota increases and ordinary target configuration describe a Small administrative/configuration step, which is a portability drag under F001.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says routine self-service quota increases and 'ordinary configuration' on other providers are needed. That is a configuration step, which meets F001's Small row ('a self-service request', configuration adjustment). The AI's reason that no modification effort is stated overlooks this, and F007 is linked on the same facts.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states limits sit in default quotas available elsewhere with ordinary configuration, no modification effort in F001's dimension; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response says the stated service limits are within default quotas or routine increases available on other providers, and states no workload modification effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states 'routine self-service increases' and that the same limits are 'available on other providers with ordinary configuration', plus re-certification as the harder part of a move. That is a Small configuration or self-service drag in F001, so NOT LINKED is wrong and its 'no modification effort' reason overlooks these facts.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/DPQ_D012~>F007 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload architecture require service limits which can only be met by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The main services are Azure AD, Key Vault and Defender for Cloud. Our needs — authentication API rates, Key Vault crypto operations for PHI encryption, and Defender security-event ingestion — all sit inside the default quotas or are handled by routine self-service increases. The 5TB/month of imaging in Blob Storage runs within standard throughput tiers; nothing is on a specially negotiated capacity deal. The same limits are available on other providers with ordinary configuration, though the compliance re-certification would be the harder part of a move."}]}
**AI link decision for F007:** LINKED — Routine self-service quota increases and no specially negotiated capacity deal state a default-quota self-service increase matching the Small tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Routine self-service increases to match source ceilings map to F007's Small example 'a default-quota self-service increase'; LINKED with a reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Routine service-quota increases for authentication, crypto, ingestion, and storage throughput do not state a specific hardware, accelerator, or platform-feature requirement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer shows no hardware or platform-feature requirement. Default quotas, routine self-service increases and no negotiated capacity describe the absence of a limit-driven drag. The Small row (default-quota self-service increase) is about a ceiling that must be matched on the target, which the answer does not state. The link rests on matching the row's wording, not on a stated fact.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Routine self-service quota increases and no negotiated capacity deal match the Small-tier 'default-quota self-service increase to match the source ceiling'; LINKED is justified and true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The stated routine self-service quota increases and absence of negotiated capacity align with the Small-tier platform/quota example.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states limits are met by default quotas or routine self-service increases and nothing is on a negotiated capacity deal. This matches the F007 Small example of a default-quota self-service increase, so a Small link is justified.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states needs sit within default quotas or routine increases and are portable with ordinary config; it describes no hardware/platform-specificity requirement, so the Small hardware-limit link rests on topical quota resemblance, not a stated hardware drag.
    - [us.openai.gpt-5.6-terra] PASS: The stated routine self-service increases and absence of negotiated capacity support the Small default-quota/self-service hardware-platform limit step described by F007.
    - [us.anthropic.claude-sonnet-5-5] PASS: Needs within default quotas or routine self-service increases, with no negotiated capacity deal, match F007's Small example of a default-quota self-service increase. This is a platform-limit consequence, so linking at Small is justified.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states needs sit inside default quotas with no negotiated capacity deal and limits available elsewhere — it affirms no capacity ceiling/hardware drag, so the AI wrongly reads an absent drag as a Small self-service increase.
    - [us.openai.gpt-5.6-terra] FAIL: The quotas described are service/API, cryptographic-operation, ingestion, and storage-throughput limits, not a concrete hardware, accelerator, or platform-specific hardware requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states needs fit default quotas or routine self-service increases, which matches F007's Small example of a default-quota self-service increase. The reason is true to the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/WCQ002~>F002 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 3):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "We use Azure SQL Database with the business logic in the app through Entity Framework Core, not in the database — the logic isn't held in stored procedures or triggers. What we do lean on is several Azure SQL features: Transparent Data Encryption with customer-managed keys in Key Vault for PHI, Azure SQL Auditing set up for our HITRUST log-retention policy, and row-level security policies written in engine-specific DDL to control which staff see which patient records. The FHIR data goes through Azure API for FHIR, which runs on Cosmos DB underneath, and our code relies on its consistency and partitioning behaviour via that service. Moving would mean re-doing those features and the RLS policies."}
**AI link decision for F002:** LINKED — Azure SQL row-level security in engine-specific DDL and Cosmos DB consistency/partitioning behaviour are database-specific features that create an interoperability drag at the data-layer interface.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Provider-specific RLS DDL and Cosmos DB consistency/partitioning the code relies on are provider-scoped data constructs in the integration path; LINKED is defensible and grounded in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response describes provider-specific database constructs and Cosmos-backed FHIR behavior relied upon by code, plausibly requiring replacement or mediation for cross-platform component interaction.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no inter-component interface or integration mechanism that only resolves inside one provider. RLS DDL and Cosmos consistency behaviour are not interoperability breaks, and Azure API for FHIR is itself a standard interface. The AI's reason asserts an interoperability consequence the answer does not state.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Engine-specific DB features and Cosmos consistency/partitioning the code relies on create a data-layer interoperability drag; overlap with F001/F006 is fine; reason true to answer.
    - [us.openai.gpt-5.6-terra] PASS: The response states code relies on Azure API for FHIR/Cosmos DB consistency and partitioning behavior, plus engine-specific database policies, supporting a provider-specific data-layer interoperability drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: This is borderline, but the engine-specific RLS DDL and reliance on Cosmos consistency and partitioning behaviour are database-specific features at the data-layer interface. That plausibly meets the Small or Medium rows, and the AI's reason does not assert anything the answer lacks.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Database-specific features (RLS in engine DDL, Cosmos DB behaviours) plausibly create a data-layer interoperability drag across platforms; LINKED is defensible and the reason rests on stated facts.
    - [us.openai.gpt-5.6-terra] PASS: The response states that code relies on Azure API for FHIR/Cosmos DB consistency and partitioning behavior and uses engine-specific RLS DDL, supporting a provider-specific data-layer interoperability drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: Borderline. Code relies on Cosmos DB consistency and partitioning behaviour, and access is engine-specific RLS, so a provider-specific data construct sits in the data path. That plausibly fits a Medium-type drag, so I accept LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Engine-specific RLS DDL and Cosmos DB consistency/partitioning the code relies on are provider-scoped data-layer dialects/behaviours that drag on cross-platform interoperation; LINKED is defensible and reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Database-specific features and data-access behavior do not by themselves establish an inter-component cross-platform interface or integration mechanism.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no inter-component interface, protocol, or integration mechanism that only resolves in one provider. RLS and Cosmos behaviour are service and feature reliance (F001/F006), and the AI's reason makes the leap to interoperability without stating it as an inference.

---

### DOSSIER — Factor links (readiness) — Link decision justified — azure-regulatory-mandate/WCQ006~>F003 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "The security is deeply tied to Azure across identity, encryption and compliance. Entra ID (Azure AD) handles identity using Azure's RBAC model, with role assignments and conditional access policies spanning the Healthcare APIs, FHIR service, Blob Storage and ExpressRoute — all authored in Azure's native format. Encryption uses Key Vault with customer-managed keys; the PHI ciphertext across Blob Storage (including the 5TB/month of medical imaging) and the FHIR datastores is bound to the Key Vault key hierarchy, so migrating means decrypting and re-encrypting the whole estate under a new KMS. Compliance runs as a large set of custom HIPAA/HITRUST initiative definitions in Azure Policy JSON, which would have to be re-authored on another platform, and the HIPAA BAA and HITRUST CSF scope sit specifically with Microsoft Cloud for Healthcare."}
**AI link decision for F003:** LINKED — Security deeply tied to Azure via Entra ID RBAC, Key Vault CMK hierarchy, and Azure Policy HIPAA/HITRUST JSON — all provider-native constructs that must be rebuilt on any target, a process/tooling imbalance.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Workload answer tied to Azure with no per-target process/tooling imbalance stated; NOT LINKED is justified and the reason accurately reflects the absence of a cross-provider process comparison.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that compliance runs through a large Azure-native custom policy-definition estate, which is provider-tied organisational compliance tooling; as a workload answer tied to Azure, it establishes a target capability imbalance under the cross-provider rules.
    - [us.anthropic.claude-sonnet-5-5] PASS: This is a workload answer describing technology and tooling (Entra, Key Vault, Azure Policy). It states no organisational process, governance practice or FinOps gap tied to one provider, and the rules forbid inferring a process gap from technology alone. NOT LINKED is correct.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Workload answer states only Azure-native security technology/controls with no organisational process or tooling imbalance across targets; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: Custom Azure Policy compliance definitions are provider-shaped organisational compliance tooling, and the Azure-tied workload answer implies weaker target capability under the cross-provider workload-answer rule.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only technology facts (Azure-native tooling) and no organisational process, experience or tooling imbalance across targets. A workload answer tied to no process fact is correctly NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F003 needs an organisational process/tooling fact; the answer states only technology/controls facts (Entra config, Key Vault binding, Azure Policy JSON) and no fact about governance/FinOps/deployment process maturity, so a process imbalance is inferred from technology alone, barred by rule 3.
    - [us.openai.gpt-5.6-terra] PASS: The large custom Azure Policy compliance definitions are provider-native governance tooling that must be re-authored on another platform, showing a process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states technology facts: identity, encryption and Azure Policy JSON. It gives no organisational process, governance, FinOps or tooling-maturity gap, and no fact about the targets' multicloud experience. A technology fact alone does not show a process gap, so the F003 link is not justified.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states technology/controls facts, not an organisational process/tooling imbalance across targets; NOT LINKED matches and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The Azure-specific compliance-policy tooling and compliance implementation state an organisation-level provider-shaped tooling/process capability; as a workload answer tied to Azure, it implies targets lack that capability.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer is a workload answer with only technology and controls facts. It states nothing about organisational process, FinOps, landing zones or per-target experience, and a technology fact alone does not show a process gap, so NOT LINKED is right.

---

### DOSSIER — Factor links (readiness) — Link decision justified — best-of-breed-manufacturing/DPQ_G001~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The predictive-maintenance ML reads 18 months of sensor telemetry — about 400TB — that already lives in BigQuery, along with the feature store and training datasets. It's not just touched at retraining: the feature pipelines, model-monitoring and scoring jobs hit BigQuery all day, and we've got dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables. Retraining runs several times a week straight against BigQuery."}]}
**AI link decision for F003:** LINKED — GCP has a large co-located dataset (400TB in BigQuery) with continuous ML/feature-pipeline access all day; AWS and Azure are not selected — a process imbalance in migration-programme practice.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only technology/data facts about GCP and no organisational process or tooling fact; NOT LINKED is correct since a technology fact alone does not show a process gap.
    - [us.openai.gpt-5.6-terra] PASS: The answer provides technology and data-governance facts only, not an organisational process or tooling capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only technology and data facts: 400TB in BigQuery, pipelines and access policies. It says nothing about the organisation's multicloud process, governance or FinOps, and a technology fact alone does not show a process gap. NOT LINKED is correct, and the AI's reason, that a required secondary fact is not stated, is consistent with that.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a data/technology fact tied to GCP; the AI infers an org process/migration-practice imbalance from a technology fact and unselected targets on a non-process question, which does not show a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a technology and data-location dependency, not organisational migration processes, tooling, or practice; unselected targets lack frequent data access, not migration-programme capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only data volume, access pattern and technology constructs, and no organisational process, tooling or experience fact. The AI's 'migration-programme practice' imbalance is not stated, and the unselected AWS and Azure targets only lack what a data-access question asks about, so this should be NOT LINKED.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a technology/data fact (400TB in BigQuery with ML access); it states no organisational process or tooling fact, so inferring a migration-programme process imbalance from the dataset alone is a forbidden technology-to-capability inference.
    - [us.openai.gpt-5.6-terra] FAIL: The response states a data-location and access pattern, not organisational processes or tooling; unselected targets do not establish a migration-programme process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a 400TB dataset and continuous access, which are data-gravity and technology facts. It states no organisational process, FinOps, migration-programme or governance practice tied to one provider. The unselected AWS and Azure show only that they lack what the question asks about (data access). Reading that as a process imbalance is an unlabelled leap, so the reason rests on a fact the answer does not state.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/data facts (BigQuery location, pipelines, native governance config) and nothing about organisational process or migration-programme practice; the reason infers a process imbalance from a technology fact alone, which F003 forbids.
    - [us.openai.gpt-5.6-terra] FAIL: The response states data volume, location, and workload access patterns, not organisational migration-programme processes or tooling; unselected targets for this data-access question do not establish a process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology and data facts: 400TB in BigQuery, access patterns, and access policies. It states nothing about organisational process, FinOps, migration-programme practice or experience per provider. Reading a process imbalance from the unselected AWS and Azure entries rests on a technology fact alone, and the question is about data access rather than process. The 'migration-programme practice' in the AI's reason is not stated, so NOT LINKED is right.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only technology/data facts, no organisational process or tooling imbalance across targets, so NOT LINKED is correct; a technology fact alone does not show a process gap.
    - [us.openai.gpt-5.6-terra] PASS: The answer states technology and data-location facts only, with no organisational process, tooling, or operating-practice capability gap across providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states data location and access patterns, plus catalog and policy entries. These are technology and data facts and say nothing about the organisation's multicloud process, FinOps or migration practice for any provider. The secondary fact is not stated, so NOT LINKED is right and the reason is true to the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — claims-sql-estate-ea-renewal/DPQ_C002~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which are only supported for BYOL (Bring Your Own License) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The Windows Server 2022 Datacenter licences have active Software Assurance, so they qualify for Azure Hybrid Benefit — we can put the existing cores on this provider's compute without paying for the OS again. It's a licence-mobility programme we'd have to enrol in and keep tracked: the benefit is assigned and reconciled per VM against the Software Assurance core entitlement, and the Datacenter core allocation has to be mapped onto the target VM core counts. So BYOL does move here, but through those enrollment and reconciliation steps, not untouched."}]}
**AI link decision for F003:** LINKED — AWS not selected (no BYOL issue); Azure requires Hybrid Benefit enrolment, per-VM reconciliation and core-mapping steps — a licence-process imbalance between the two targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only a technical licence-mobility process for one VM licence on Azure; it states no organisational process/tooling fact (FinOps, governance, procurement maturity) and no capability imbalance between targets, so the F003 process dimension is not touched.
    - [us.openai.gpt-5.6-terra] FAIL: The response states Azure licence-administration steps, but AWS being unselected establishes only that it lacks the question’s BYOL licence condition, not that it lacks comparable organisational process or tooling.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer itself states a process fact: a licence-mobility programme that must be enrolled in and tracked, with per-VM reconciliation. That is a Small process drag on Azure with no AWS equivalent, so the link is defensible, though the AI's 'AWS not selected' remark adds little.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only licence-mobility/commercial steps, not any organisational process or tooling gap; AWS's non-selection means it lacks BYOL licences, not multicloud process, so this reads a technology/commercial fact as a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licence enrolment and reconciliation for Azure, but it does not establish an organisational process or tooling capability gap on AWS; the unselected AWS entry concerns BYOL licence support, not process maturity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI's reason leans on 'AWS is not selected' as a process gap, but this is a licensing question, not a process question. It also reverses the direction: the enrolment burden falls on Azure, and the answer says nothing about AWS process maturity, so no process imbalance across targets is shown.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a commercial/licence-mobility fact; no organisational process/FinOps/procurement gap is stated, so a capability imbalance is inferred from a technology/commercial fact — not a valid F003 link.
    - [us.openai.gpt-5.6-terra] FAIL: FAIL: The answer describes licence administration for Azure, not an organisational cross-provider process/tooling capability imbalance; AWS being unselected only concerns the BYOL licence scope.
    - [us.anthropic.claude-sonnet-5-5] PASS: Borderline but defensible. The answer states a licence-mobility programme that must be enrolled in, tracked and reconciled per VM on Azure. That is organisational process paperwork on one target, a Small-tier imbalance, and the reason stays within the stated facts.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS not selected (lacks BYOL path) while Azure needs enrolment and ongoing licence-tracking/reconciliation — a bounded procurement/FinOps process imbalance, matching the BYOL-restriction process example.
    - [us.openai.gpt-5.6-terra] PASS: Azure explicitly requires enrolment, tracking, per-VM assignment, and reconciliation, while AWS has no selected BYOL issue; this supports a bounded target-specific procurement/process adaptation.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a licence programme that must be enrolled in, tracked and reconciled per VM. That is an organisational process and tracking burden on Azure. The F003 examples include a single-provider BYOL restriction, so a Small or Medium process imbalance is a reasonable link and the reason stays within the stated facts.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a per-VM licence mechanism (a technology/commercial fact); it states no organisational process/tooling gap, so a technology fact is read as a capability imbalance.
    - [us.openai.gpt-5.6-terra] PASS: The answer states Azure-specific licence enrolment and ongoing reconciliation procedures while AWS is unselected for the BYOL scope, supporting a limited cross-provider licence-process imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a licence-mobility programme that must be enrolled in, tracked and reconciled per VM on Azure. That is a bounded organisational process matching the Small row. The AI's 'AWS not selected' remark is weak, but the reason also rests on the stated Azure process, so the link holds.

---

### DOSSIER — Factor links (readiness) — Link decision justified — claims-sql-estate-ea-renewal/WCQ010~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The SQL Server Enterprise and Windows Server licences sit under a Microsoft EA with active Software Assurance, and the EA terms set which clouds we can bring them to and how cores are counted. Before any re-platform went live we'd need a formal licence compliance review to confirm BYOL rights, Software Assurance currency and per-core conversion on the target, and some legacy .NET Framework components still pin parts of the estate to Windows hosts. None of that stops a change, but it adds a licence review, procurement and change-approval cycle on top of the technical work — weeks to a few months running alongside."}
**AI link decision for F003:** LINKED — Licence review, procurement and change-approval cycle required before re-platform: a single-provider licence restriction with a bounded process drag on any target.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states a licence review, procurement and change-approval cycle tied to single-provider EA terms — an organisational process drag matching the Medium BYOL/procurement example; LINKED is justified.
    - [us.openai.gpt-5.6-terra] FAIL: The response states licensing, procurement, and approval requirements but does not establish an imbalance in organisational process or tooling between AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a licence review, procurement and change-approval cycle. That is organisational process, but it bears on the licence and does not show a gap in multicloud process or tooling on a target. The workload answer ties no process fact to one provider. The AI's reason, 'a single-provider licence restriction', overreads the EA terms, which say only that they set which clouds the licences can go to.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states a workload/licence technical constraint and a licence-review/procurement/change-approval cycle for THIS move, but no organisational process/tooling imbalance between aws and azure in the process dimension; linking rests on a technical/licensing fact read as a provider-shaped process gap.
    - [us.openai.gpt-5.6-terra] FAIL: The response states licensing and procurement review requirements, but does not state a provider-specific organisational process/tooling imbalance or lack of multicloud operating practice across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a licence compliance review, procurement and change-approval cycle that must run before any re-platform. That is an organisational process drag, matching the Small/Medium rows (procurement paperwork, change-advisory gating). The AI's reason is stated in the answer and the link is justified.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Licence compliance review, procurement and change-approval cycle tied to EA/BYOL terms is a provider-shaped organisational process drag; LINKED matches the F003 Medium licence/BYOL+procurement example.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a licence review, procurement, and approval cycle, but does not establish an imbalance in organisational process or tooling between AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a licence compliance review, procurement and change-approval cycle before re-platform. That is an organisational process drag, and it matches the Medium example of a single-provider licence/BYOL restriction with a change-approval gate. LINKED is justified, and the reason does not invent facts.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a one-off workload licence review/procurement/change-approval cycle under EA terms, not any imbalance in the org's multicloud process/tooling between aws and azure; no provider-shaped process gap is stated, so NOT LINKED was correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response states a licence/procurement review process but does not tie organisational process or tooling capability to AWS versus Azure, so it does not establish a cross-provider process imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a licence review, procurement and change-approval cycle running for weeks to months. That is organisational process work wired to Microsoft EA/BYOL terms, and it matches the Small/Medium process rows. The link is justified and the reason is accurate.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states a uniform licence/procurement/change-approval cycle but no organisational process imbalance across aws/azure; the Medium criterion's required second fact (no cross-provider FinOps/procurement practice) is not stated, so NOT LINKED is justified.
    - [us.openai.gpt-5.6-terra] PASS: The answer states licence, procurement, and approval activities but does not establish a cross-provider organisational process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a licence review, procurement and change-approval cycle of weeks to months, which is an organisational process drag that fits the Small or Medium rows. The AI rejected the link only because one Medium criterion's secondary fact (no FinOps practice) was missing, and did not consider the Small row. It should be LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/DPQ_C001~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI link decision for F003:** LINKED — Azure Hybrid Benefit preserves SA licences on Azure only; AWS requires licence-included Windows pricing — a licence-driven FinOps/procurement imbalance between the two targets.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a commercial/licensing cost imbalance and no fact about the organisation's FinOps/procurement process or its absence; a technology/commercial fact alone cannot show a process-capability gap, so this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes provider-specific licensing economics and procurement actions, not the organisation's cross-provider processes, governance, FinOps practice, or tooling capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states licence terms and pricing, which are a placement driver and a commercial fact. It states nothing about the organisation's FinOps, procurement or multicloud process or tooling on either target. The AI's 'FinOps/procurement imbalance' is an unstated inference, not a stated capability gap.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only licensing/technology and commercial facts and no organisational FinOps/procurement/process gap; a technology or cost fact alone does not imply a process-maturity gap, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response states licensing and cost differences only; it provides no organisational process, governance, FinOps, procurement-practice, or tooling imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only licence terms and costs. It says nothing about FinOps, procurement or multicloud process or tooling, and the question asks about licences, not process. Not linked is right, and the AI's reason that the secondary is not stated is true.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states AHB preserves SA on Azure while AWS falls to licence-included pricing, a licence/FinOps/procurement process imbalance between targets that matches F003's dimension and example.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licence terms and pricing differences but does not state an organisational process, tooling, governance, FinOps, or procurement capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a procurement imbalance between targets. Azure Hybrid Benefit carries the SA licences, while on AWS the SQL Server deployment must be re-procured through the Licence Mobility channel with its own metering and Windows moves to licence-included pricing. This fits a Small procurement-process gap, and the reason matches it.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The reason reads a licensing-cost/pricing difference between AWS and Azure as a process imbalance, but the answer states no fact about the organisation's FinOps, procurement or governance practice; a licensing/placement driver alone does not establish an org-process capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licence entitlements, pricing, and procurement requirements, but no organisational process, tooling, governance, or multicloud operating-capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states licence terms and pricing, not any organisational process, FinOps practice or tooling on either target. A licence restriction is a placement driver, not a process-capability gap, so NOT LINKED was correct and the AI's 'procurement process imbalance' reason infers a process fact the answer does not state.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a licensing/cost fact and no organisational FinOps or procurement process gap; the AI infers a process imbalance from a commercial fact, which rule 3 forbids.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a licensing and cost imbalance but does not state or plainly imply an organisational process, tooling, governance, or FinOps capability gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states licence terms and cost consequences, which are a placement or commercial driver, not an organisational process, FinOps or tooling gap. The AI's 'licence/FinOps process imbalance' asserts a FinOps practice gap the answer never states.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/DPQ_G001~>F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "About 45 TB of structured data sits in SQL Server databases on the data-centre SAN, alongside roughly 10 TB of file-share documents that batch jobs consume. Nightly ETL, SSIS packages and reporting jobs reference fixed SAN volume paths and UNC share names hard-coded across dozens of SQL Agent jobs, so moving the data means re-pointing every job and rebuilding the storage layout rather than just copying files. The total volume fits comfortably inside a single migration window, but the tightly-coupled path references require coordinated rework across the estate."}]}
**AI link decision for F005:** LINKED — 55 TB of data with hard-coded path references requiring coordinated rework across the estate bears on data-gravity drag via distribution and migration effort.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer says the 55 TB fits comfortably in one migration window; the drag is hard-coded path coupling (portability), not data mass/distribution/location, so F005 should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] PASS: The answer states approximately 55 TB of data hosted on the current estate, which is a material data-volume fact bearing on data-migration friction.
    - [us.anthropic.claude-sonnet-5-5] PASS: 
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response says the 55 TB fits comfortably in a single migration window; the drag is hard-coded path rework (portability), not data mass/location, so the data-gravity link rests on a misread reconfiguration fact.
    - [us.openai.gpt-5.6-terra] FAIL: The stated rework is caused by hard-coded paths and storage layout, a portability issue; the response also says the 55 TB fits comfortably in one migration window and does not establish data-mass, distribution, latency, or transfer-cost drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: 
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer says volume fits a single migration window, so data mass is no drag; the stated friction is hard-coded path rework (portability), not data gravity—the reason borrows F001's anchor.
    - [us.openai.gpt-5.6-terra] PASS: The stated 55 TB dataset hosted on the current estate and consumed by batch jobs establishes material data-volume and co-location friction relevant to data gravity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states about 55 TB of data (45 TB databases plus 10 TB files), which bears on data mass, but it also says the volume fits comfortably inside a single migration window. That puts it at best at a Small or low-Medium data-gravity drag. The AI's reason leans on hard-coded path coupling, which is F001's modification effort and not data mass or location pull, so the stated reason rests on the wrong anchor.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: ~55 TB of structured and file-share data that must move is a stated data-mass/volume fact in data-gravity's dimension; LINKED matches and the reason cites the volume.
    - [us.openai.gpt-5.6-terra] FAIL: Although the response states about 55 TB of data, it says that volume fits comfortably in one migration window; the cited hard-coded-path rework is portability friction, not data-mass, distribution, transfer-cost, or latency gravity.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states about 45 TB of SQL data plus 10 TB of file shares, which is data mass bearing on movement friction. The 55 TB total is a fair sum of the stated volumes. The path-reference coupling is weaker evidence for data gravity, but the volume alone supports a Small-to-Medium link.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The stated 55 TB of co-located data requiring coordinated migration rework bears on the data-mass/distribution dimension; LINKED is justified and the reason rests on stated facts.
    - [us.openai.gpt-5.6-terra] PASS: The response states approximately 55 TB of data hosted on the current estate and consumed by batch jobs, which creates a data-volume and location-related migration drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states about 45 TB of SQL Server data plus 10 TB of file shares, with batch jobs bound to fixed SAN and UNC locations. That is a data mass and location-coupling drag, so LINKED is right. The reason cites no fact the answer lacks.

---

### DOSSIER — Factor links (readiness) — Link decision justified — dc-exit-microsoft-estate/DPQ_O004~>F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The back-office estate is governed through on-premises Group Policy and Configuration Manager compliance baselines, with about 60 policies and the audit evidence for the annual ISO 27001 surveillance produced from those tools. Moving means rebuilding the baselines and evidence collection in the target cloud's policy and compliance services, which the team estimates at two to three months alongside the migration."}]}
**AI link decision for F003:** NOT LINKED — Both targets are not selected; the response describes on-premises Group Policy and ITSM baselines for the current provider only — balanced across targets (both lack it equally).

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Governance/compliance baselines and evidence tooling embody org process, exist only on-prem, and both targets lack them — a valid process-dimension imbalance stated in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The answer states on-premises governance tooling and audit-evidence processes that must be rebuilt for cloud targets; with both targets unselected, this is a process/tooling imbalance against the current estate.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states governance baselines and audit-evidence tooling that exist only on-premises and must be rebuilt in the target, taking 2-3 months. That is organisational governance process and tooling tied to one provider, so the link is right. The reason leans on the unselected targets but is consistent with the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states on-prem governance tooling/process (compliance baselines, evidence collection) that both unselected targets lack — a current-provider-Yes/targets-No imbalance the rules treat as an imbalance against today's estate, not 'balanced across targets'; the NOT LINKED reason misapplies the balance rule.
    - [us.openai.gpt-5.6-terra] FAIL: The current on-premises estate has governance tooling and controls while both targets lack the scoped capability, which is a cross-provider process/tooling imbalance rather than a balanced-target case.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer gives a Yes for the current provider only, and both targets lack it. That is an imbalance against today's estate, not 'balanced across targets'. The reason also cites 'ITSM baselines', which the answer never states. The answer describes compliance tooling and governance process that must be rebuilt, so the pair should be linked.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response states governance/compliance tooling (Group Policy, ConfigMgr baselines, ISO evidence) exists only on-premises and must be rebuilt in the target's policy/compliance services over 2-3 months — an org process/tooling imbalance both unselected targets lack; reason true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The answer states organisation-level governance tooling and audit-evidence processes on-premises that must be rebuilt for both unselected targets, creating a process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The governance and compliance apparatus (Group Policy and Configuration Manager baselines, evidence collection) exists only on-premises. Neither target is selected, so both lack it, which is a process imbalance with a bounded rebuild. The reason is true to the answer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: On-premises governance tooling and compliance process (baselines, evidence collection, 2-3 month rebuild) is a Yes-for-current-provider/No-for-both-targets imbalance in F003's process dimension; 'balanced across targets' is wrong, should be LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The on-premises estate has established governance tooling and baselines while both targets lack what the question asks about, creating a process/tooling imbalance against the current estate; the reason also invents ITSM baselines.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is Yes only for on-premises, the current provider, and both targets lack it. The rules call that an imbalance against today's estate, not balanced across targets. The answer states a governance and compliance tooling apparatus (about 60 baselines, evidence collection) that must be rebuilt in a bounded 2–3 months, which is a Medium process drag, so it should be linked. The AI's reason also cites 'ITSM baselines', which the answer never states.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Governance tooling (GP/SCCM) and ISO evidence pipelines embody org process; current provider has them, both targets unselected must rebuild — a process/tooling imbalance, true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response states that governance baselines and audit-evidence tooling exist on premises and must be rebuilt for target clouds; with both targets unselected, this is a valid process/tooling imbalance against the current estate.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that on-premises governance and compliance baselines and audit-evidence collection exist and must be rebuilt. That is a process and tooling fact, and neither target has it, so linking is right.

---

### DOSSIER — Factor links (readiness) — Link decision justified — gcp-ml-data-gravity/DPQ_D007~>F006 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does a provider offer unique marketplace capabilities that align with the workload's goals?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "We use Cloud Endpoints for the model-serving APIs, and it's deployed straight as a native service — we didn't procure it through the marketplace, and the workload doesn't really lean on the marketplace at all. Cloud Endpoints is just the built-in API management layer, so any marketplace line item would be a billing convenience if anything. The same API-gateway function could be stood up through the provider's direct services or other tooling without having to renegotiate anything with the marketplace or an ISV."}]}
**AI link decision for F006:** NOT LINKED — Response states the workload does not use the marketplace and Cloud Endpoints is a native built-in service with no marketplace dependency, so there is no provider-specific marketplace service dependency drag.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer says the workload does not lean on the marketplace and Cloud Endpoints is a native built-in layer replaceable via direct services, stating no proprietary provider-specific service dependency drag, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response states the workload uses Cloud Endpoints as a native API-management service; although it says an alternative function can be stood up elsewhere, that supports a shallow/provider-service substitution drag rather than no F006 link.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the workload uses Cloud Endpoints, a GCP-native API management service. That is a provider-specific service in a category available elsewhere, and the answer says it could be replaced by other tooling. That fits at least the Small row, so it should be LINKED. The AI's reason only rules out a marketplace dependency, which is not what F006 tests.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer says Cloud Endpoints is a native built-in API layer not relied on, substitutable via direct services without renegotiation; it states no load-bearing proprietary service dependency, so NOT LINKED matches and the reason is faithful.
    - [us.openai.gpt-5.6-terra] PASS: The response states the workload does not rely on marketplace capabilities and that the API-gateway function can be provided through direct services or other tooling, so no proprietary-service dependency is established.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the model-serving APIs run on Cloud Endpoints, a GCP-native API management service. That is a provider-specific service in use, with at least a Small drag (re-creating the gateway on a target), and a Small drag is still a link. The AI's reason looks only at marketplace procurement and ignores that stated native-service dependency.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer affirms Cloud Endpoints is a native, non-load-bearing service substitutable via direct services without re-authoring; no proprietary service dependency drag stated, so NOT LINKED is justified.
    - [us.openai.gpt-5.6-terra] PASS: The response does not state that Cloud Endpoints is unique or unavailable on targets, and says the same API-gateway function can be provided through direct services or other tooling.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the workload uses Cloud Endpoints, a native provider API-management service, in the model-serving path. That is a provider-specific service in a category available elsewhere, so at least a Small link in F006's dimension. The AI's 'no proprietary service dependency' reason ignores this stated use.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Workload uses GCP-native Cloud Endpoints as its API-management layer, a provider-specific service in a category available elsewhere, which plausibly meets the Small service-dependency row; NOT LINKED overlooks this and a Small drag is still a link.
    - [us.openai.gpt-5.6-terra] PASS: Although it names Cloud Endpoints, the response states only a replaceable API-gateway function and says it can be stood up through other tooling, not a unique proprietary dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the workload uses Cloud Endpoints, a GCP-native API management service that AWS and Azure do not offer as is. That is a stated technology fact with a Small-tier drag in a category available elsewhere. The AI's reason, 'no proprietary service dependency is stated', is wrong, and its NOT LINKED decision should be LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer explicitly states Cloud Endpoints is a built-in native layer not procured via marketplace and replaceable by direct services; no proprietary service dependency drag, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states the workload uses GCP-native Cloud Endpoints for model-serving APIs; this is a provider-specific service dependency, even though an alternative API-gateway function could be implemented elsewhere.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the workload uses Cloud Endpoints, a GCP-native service, deployed directly as the API management layer. That is a stated technology fact about a provider-specific service in a category available elsewhere, which meets at least the Small row. The AI conflated 'no marketplace dependency' with 'no provider-specific service dependency', so NOT LINKED is wrong.

---

### DOSSIER — Factor links (readiness) — Link decision justified — hybrid-on-prem-aws/DPQ_D006~>F006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does a provider have unique, proven solutions in a technology domain that is critical to the workload requirements?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SageMaker for predictive maintenance models"}]}
**AI link decision for F006:** NOT LINKED — The response states only that SageMaker is used for predictive maintenance models; naming the service alone does not establish a proprietary service dependency in F006's dimension without further stated facts.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: SageMaker is a provider-specific AWS service in a category (managed ML) and naming it meets the Small/Medium 'provider-specific service' row by use alone, which is a service-dependency drag in F006's dimension, so this should be LINKED.
    - [us.openai.gpt-5.6-terra] PASS: Naming SageMaker establishes service use but does not itself establish that the workload depends on provider-unique functionality unavailable on targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says AWS uses SageMaker, a provider-specific managed ML service, for predictive maintenance models. The question asks about unique provider solutions in a critical domain, and the response names one. One common-knowledge step shows a service dependency (Small/Medium: a provider-specific service in a category available elsewhere). The Small row is met by use alone, so NOT LINKED is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: SageMaker is a provider-specific AWS ML service in a category available elsewhere; naming it establishes a provider-specific service dependency (the Small/Medium row met by use alone), so NOT LINKED is wrong under rule 2 and F006's uniqueness test.
    - [us.openai.gpt-5.6-terra] PASS: SageMaker is named as used for predictive-maintenance models, but the answer states no unique feature, target absence, or dependency requiring substitution.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says SageMaker, a provider-specific managed service, is used for predictive maintenance models. Under the F006 rules, a one-step inference that this is a provider-specific service in a category available elsewhere meets the Medium or Small row. The AI's NOT LINKED reason treats a named service as no dependency, which understates the fact. F006 is the service-dependency factor.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker is a provider-specific managed ML service; naming its use states a provider-service dependency bearing on F006, so LINKED is justified by use alone (at most the Medium 'category available elsewhere' row).
    - [us.openai.gpt-5.6-terra] PASS: SageMaker is stated as the predictive-maintenance solution on AWS, establishing reliance on a provider-specific managed ML service in F006's service-dependency dimension.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states the workload uses SageMaker, a provider-specific managed ML service in a category other providers also offer. That plausibly meets the Medium or Small service-dependency row, and the reason does not invent facts.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker is a provider-specific service used by the workload; naming it supports a service-dependency link, and the reason tracks the answer.
    - [us.openai.gpt-5.6-terra] PASS: AWS is selected for the stated SageMaker predictive-maintenance solution while Azure and GCP are unselected for this unique-solution question, supporting a provider-specific service dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says the workload uses SageMaker, an AWS-specific managed ML service, for predictive maintenance models. This is a provider-specific service dependency in a category available elsewhere, which meets at least the Small or Medium row. The AI states this inference without asserting unstated facts, so LINKED is right.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SageMaker is a provider-specific managed ML service used by the workload; naming it states a provider-specific-service dependency bearing on F006, so LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: AWS alone is selected for a unique proven solution in the critical domain, and SageMaker is named as that managed service, supporting a provider-specific service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The reason rests on the product name alone. The answer does not say the workload depends on SageMaker features that no target offers, and Azure and GCP have managed ML equivalents. At most a Small use-only link could be argued, so the AI's confident LINKED decision is not well supported.

---

### DOSSIER — Factor links (readiness) — Link decision justified — hybrid-on-prem-aws/DPQ_O003~>F008 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "We're on Enterprise Support with an IoT specialist SA, and the team has built up a big library of CloudFormation modules — covering Greengrass component deployments, Outposts networking, IoT Core rule pipelines and Timestream ingestion — accumulated over four factory rollouts and now used org-wide. The modules bake in the sub-10ms latency configurations and the SCADA integration patterns, all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up."}]}
**AI link decision for F008:** LINKED — AWS has a large org-wide CloudFormation library encoding compliance and SCADA patterns in provider-native schemas while Azure and GCP are not selected; controls artefacts must be rebuilt wholesale.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response states IaC infrastructure modules, not compliance controls artefacts, evidence chains or governance; NOT LINKED for no controls-portability dimension is correct and true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response describes infrastructure modules and integration patterns, not security or compliance controls, evidence, audit artefacts, or provider-specific control vocabulary.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer describes IaC modules, latency configurations and SCADA integration patterns. It states no compliance controls, evidence chains, attestation or audit facts, so there is nothing in the controls-portability dimension. NOT LINKED is correct, and the AI's reason is true.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer describes infrastructure IaC modules (latency configs, SCADA integration, networking), not security/compliance control artefacts, evidence chains or re-attestation; NOT LINKED with a reason true to the answer is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response describes infrastructure modules and technical patterns, but states no security, compliance, audit-evidence, or controls-portability facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states nothing about controls, compliance, audit or evidence. It describes only IaC patterns and latency/SCADA configurations, which is technology. NOT LINKED is correct and the reason is true to the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states deployment/infrastructure patterns, not security/compliance controls; the reason fabricates 'compliance patterns' and 'controls artefacts', so LINKED rests on a fact the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states latency configurations and SCADA integration patterns, not security or compliance controls; the reason fabricates compliance/control artefacts from provider-native modules.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says nothing about compliance controls, evidence, audit or re-attestation. It mentions "SCADA integration patterns" and latency configurations, which are technology facts. The AI's reason claims the library encodes "compliance" patterns, which the answer does not state. That is a fabricated fact, and a controls gap cannot be inferred from technology alone, so NOT LINKED is correct.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The modules are deployment/infrastructure IaC (Greengrass, Outposts, IoT Core, Timestream, latency/SCADA patterns), not security/compliance controls; recasting them as controls artefacts is a fact the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes deployment modules and technical patterns, not security or compliance controls, control artefacts, audit evidence, or provider-specific control vocabulary.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states IaC modules, latency configurations and SCADA integration patterns, which are deployment accelerators. It says nothing about controls, compliance, audit or evidence. This is a technology fact alone, and it is not a controls-portability drag. The question is about reference patterns, not controls, so Azure and GCP's "No" is not an F008 imbalance. The AI's "controls-artefact imbalance" is not stated in the answer, so it should be NOT LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states deployment IaC (CloudFormation modules for Greengrass, networking, ingestion, latency/SCADA integration), not security/operational control artefacts, evidence chains or compliance mandates; the reason recasts deployment code as a controls-artefact imbalance, a fact the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes IaC, latency, and SCADA deployment patterns, but states no security or compliance controls, evidence artefacts, mandates, or control vocabulary.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states IaC modules and latency/SCADA integration patterns, which are deployment accelerators. It says nothing about security or compliance controls, control vocabulary, evidence or re-attestation. Linking would treat a technology fact as a controls gap, and the AI's 'controls-artefact imbalance' is not stated in the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — hybrid-on-prem-aws/WCQ010~>F004 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The workload is deeply integrated with proprietary SCADA and OT systems from industrial vendors, whose licence agreements are tied to specific certified hardware and software configurations. Changing the implementation — abstracting the historian databases, say, or re-platforming the edge compute — would mean fully revalidating the safety and operational certifications on those SCADA systems, which typically runs 12–18 months and has to be done before anything goes live on the factory floor. On top of that, the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack, and because the architecture is so tightly coupled there are no automated integration tests over the SCADA-to-cloud data paths — so there's no way to confirm a change hasn't broken a critical control loop short of manual re-certification."}
**AI link decision for F004:** NOT LINKED — Statement 3 mentions the team lacks hands-on experience outside AWS, but this is a workload answer with no per-target breakdown, and the primary facts are SCADA licensing and certification constraints, not a people-expertise imbalance across named targets.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer explicitly states the team has no hands-on experience outside AWS, a people-expertise concentration leaving non-AWS targets weaker; LINKED is correct and reason is true.
    - [us.openai.gpt-5.6-terra] PASS: The response expressly states that the team has not worked hands-on outside the current AWS stack, supporting an AWS-concentrated expertise gap for the other targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The stated lack of hands-on team experience outside the current AWS stack is a direct people-expertise imbalance across the non-AWS targets, so the link is justified.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states the team has no hands-on experience outside AWS — a people-expertise concentration tied to one provider that cross-provider rules let a workload answer count; the link was wrongly dropped as 'no per-target breakdown'.
    - [us.openai.gpt-5.6-terra] FAIL: The workload answer explicitly states the team has not worked hands-on outside the current AWS stack, establishing an AWS-versus-other-targets expertise imbalance under the workload-answer rule.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the team 'hasn't worked hands-on with platforms outside the current AWS' stack. That is a people-expertise fact tied to one provider, so Azure and GCP lack it and the link should be valid. The AI wrongly dismissed it for having no per-target breakdown, which does not apply to a workload answer.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states the team hasn't worked hands-on outside the current AWS Outposts/Direct Connect stack — a skills concentration on the current provider implying no expertise on azure/gcp; LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The team is stated to lack hands-on experience outside the current AWS stack, establishing an AWS-versus-targets expertise imbalance in the people dimension.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states the team has no hands-on experience outside the AWS stack. That is a people-dimension imbalance against the other targets, so LINKED is correct and the reason is faithful.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Team has no hands-on experience outside AWS stack, a people-expertise fact tied to AWS with azure/gcp unselected; LINKED is correct and reason matches the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response explicitly states that the team has not worked hands-on with platforms outside the current AWS stack, establishing an AWS-concentrated expertise gap.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states the team has no hands-on experience outside the current AWS stack. That is a team-expertise imbalance against the other targets, so LINKED is correct and the reason matches the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a people fact (team has no hands-on experience outside AWS) tied to one provider, which under the workload-answer rule is a linkable skills imbalance against azure/gcp; NOT LINKED is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The workload answer explicitly states the team lacks hands-on experience outside the current AWS stack, establishing an AWS-concentrated people-expertise gap against the targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states that the team hasn't worked hands-on outside AWS, a people-expertise fact tied to one provider. Under the rules for a workload answer, the other targets lack it, so this should be LINKED. The AI wrongly demanded a per-target breakdown.

---

### DOSSIER — Factor links (readiness) — Link decision justified — media-analytics-colo-exit/DPQ_G004~>F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The analytics platform pulls playback and viewing events from the streaming platform's event stream hosted here, picking them up hourly in batch rather than synchronously. It reads them off a standard object-store drop and a Kafka-protocol topic, so the two workloads are not wired together beyond that feed. Moving the analytics consumer is a matter of re-pointing the stream endpoint and credentials."}]}
**AI link decision for F005:** LINKED — Events are picked up hourly via a standard object-store drop and Kafka topic; re-pointing endpoint and credentials states a modest, documented procedure with no architectural change.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hourly batch feed over standard interfaces states no data volume, egress, residency or co-location drag; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The answer provides no data volume, transfer cost, residency, latency, or co-location fact that would establish a data-gravity drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no data volume, egress, residency or co-location pull, only an hourly batch feed. Nothing falls in the data-gravity dimension, so NOT LINKED is right and the reason is accurate.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states no data mass, volume, distribution, or residency fact; an hourly batch feed and endpoint repoint has no consequence in the data-gravity dimension — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response gives no data volume, transfer cost, location, latency, replication, or residency fact; endpoint re-pointing does not establish a data-gravity drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states nothing about data volume, egress, residency, or co-location pull. It gives only an hourly batch feed and an endpoint re-point. The linking reason treats a configuration step as a data-gravity drag, so the link is not supported.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states hourly batch pull from an object-store drop re-pointed by endpoint change — a downstream consumer data feed matching the Small data-gravity example; reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Hourly batch events and a standard object-store drop state no data volume, transfer cost, location affinity, latency constraint, or other data-gravity drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no data volume, egress, co-location or residency fact. Hourly batch pickup and endpoint re-pointing describe an interface, not data mass or location pull. The AI's 'modest-friction data interface' reason infers a data-gravity drag the answer does not state, so NOT LINKED was correct.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states only an hourly batch feed re-pointable by config, with no data-mass, egress, residency or co-location pull; NOT LINKED is correct and reason true.
    - [us.openai.gpt-5.6-terra] PASS: The response gives no facts about data volume, transfer cost, residency, latency co-location, or other data-mass/location friction.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no data volume, egress, residency or co-location pull; the feed is hourly batch events. NOT LINKED is correct and the reason is true to the answer.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states a loosely coupled batch feed with no data volume, egress, or residency drag; NOT LINKED is correct and the reason is accurate.
    - [us.openai.gpt-5.6-terra] PASS: The answer gives no data volume, transfer-cost, latency, distribution, or residency fact that would establish data gravity.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no data volume, egress cost, latency or residency fact, only an hourly batch feed. There is no data-gravity drag, so NOT LINKED is correct and the reason is accurate.

---

### DOSSIER — Factor links (readiness) — Link decision justified — on-prem-legacy-migration/DPQ_G004~>F006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "tightly coupled to a shared on-prem Oracle database instance via direct JDBC connections, where the same database instance is used by multiple workloads including the nightly batch processing and the ERP system; separating these workloads would require re-architecting the data layer to split the shared schema. This coupling is driven primarily by engineering resilience and operational consolidation decisions made when the system was originally built on-premises."}]}
**AI link decision for F006:** LINKED — Tight coupling to a shared on-prem Oracle instance via direct JDBC with a shared schema across multiple workloads requires re-architecting the data layer to split it, a provider-specific structural dependency.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Oracle is a commercial DB targets offer as managed equivalents, so not a provider-unique service; the coupling is schema/architectural, and NOT LINKED is justified.
    - [us.openai.gpt-5.6-terra] PASS: The response identifies an Oracle database and shared-schema coupling but states no provider-unique service, feature, or lack of an equivalent on targets, so a service-dependency link is not justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: Oracle is a commercial database that the targets offer or run as it is, so it is not a provider-unique service. The answer states no unique service. NOT LINKED is correct and the reason is true to the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Oracle is a commercial database targets offer as a managed equivalent, explicitly NOT a provider-unique dependency; the drag is structural shared-schema coupling, so the LINKED reason misreads it as a provider-specific service.
    - [us.openai.gpt-5.6-terra] FAIL: The response names an on-prem Oracle database but does not state it is unique to the on-prem provider or unavailable as-is on any target; product naming alone does not establish a provider-specific service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Oracle is a commercial database the targets offer as it is, so it is not a service unique to on-prem. The shared-schema coupling is not a provider-unique service dependency, so the link rests on a misread of the factor.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Oracle is a commercial database every target offers as it is, which F006 explicitly excludes as a dependency; the drag is the shared-schema coupling, not provider-unique service reliance.
    - [us.openai.gpt-5.6-terra] FAIL: Naming an on-prem Oracle database and shared schema does not establish a provider-unique service or that no target offers it or an equivalent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Oracle is a commercial database that the targets offer or run as it is, so by F006's definition it is not a provider-unique service dependency. The stated coupling is the shared schema, not a unique service, so LINKED is wrong.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Oracle is a commercial DB targets offer as equivalents, not a provider-unique service; the drag is schema coupling, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response names an on-prem Oracle instance and shared schema but does not establish that the service or its features are unique to on-premises or unavailable on targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Oracle is a commercial database targets offer as equivalent; the drag is shared-schema coupling, not a provider-unique service, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The answer identifies an Oracle database instance but does not establish that it is unique to the on-premises provider or unavailable on targets as required for this factor.
    - [us.anthropic.claude-sonnet-5-5] PASS: Oracle is a commercial database the targets offer as it is, and the answer names no provider-unique service. Not linking is correct, and the reason matches the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — on-prem-legacy-migration/DPQ_O003~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "extensive Ansible playbooks and custom deployment scripts for bare-metal servers"}]}
**AI link decision for F003:** NOT LINKED — Ansible playbooks and deployment scripts exist only for on-premises bare-metal; all three cloud targets are unselected equally, so there is no imbalance between targets — balanced across targets.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response states only a technology/tooling accelerator fact and no organisational process imbalance across targets; NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The answer states deployment tooling for on-premises bare-metal, but no organisational multicloud process or tooling capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer shows deployment tooling and accelerators held only on the current on-prem estate, with no target selected. That is an imbalance against today's estate in F003's process/tooling dimension. The AI's reason, that the tools are portable and not cloud-tied, relies on product knowledge the answer does not state.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Deployment pipelines/tooling are explicitly in F003's dimension; the automation exists only for the current on-prem estate with no target selected, a plausible deployment-tooling imbalance; LINKED reason stays true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The extensive reusable deployment automation is organisational deployment tooling on the current estate, while all cloud targets are unselected, supporting a cross-target deployment-tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states deployment tooling (Ansible playbooks, deployment scripts) that exists only for on-premises, and the question asks about reusable accelerators. No target is selected, so every target lacks them. That is a deployment-tooling and process imbalance in F003's dimension, since deployment pipelines are named as F003 tooling.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only a technology/automation fact for on-prem with no selected targets; no organisational process imbalance between targets is shown, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The on-premises-only deployment playbooks and scripts are organisational deployment tooling; with every target unselected, this is an imbalance against the current estate, not a balanced capability across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states deployment automation (playbooks and scripts) and the question asks about reusable accelerators. These are tooling that embodies deployment process, and they exist only on the current provider (on-premises) while every target lacks them. The rules treat 'Yes only for current provider, No on every target' as an imbalance, so this should be linked. F003 explicitly counts deployment pipelines and IaC tooling. The AI's 'balanced across targets' reason wrongly treats the unselected targets as equal when the current provider has the capability.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response states only a technology/tooling fact tied to on-prem bare-metal; it states no organisational process or governance capability for any cloud target, so NOT LINKED is correct and the reason does not fabricate facts.
    - [us.openai.gpt-5.6-terra] FAIL: Extensive Ansible playbooks and custom deployment scripts are stated organisational deployment tooling; with all cloud targets unselected, they establish a provider-shaped tooling imbalance relevant to F003.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The BU's extensive playbooks and deployment scripts are organisational deployment tooling and reusable accelerators, which sit in F003's process/tooling dimension. Only the on-premises estate has them and every target lacks them, so there is an imbalance against today's estate. Dismissing them as a technology fact alone is wrong, so this should be linked.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states only a technology/automation fact (playbooks and scripts) with no stated or implied organisational process/tooling imbalance across targets; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: Extensive custom bare-metal Ansible playbooks and deployment scripts are stated organisational deployment tooling on the current estate, while targets lack the asked accelerators, showing a provider-shaped tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Should be linked. The answer states extensive reusable Ansible playbooks and deployment scripts that exist only on-premises, and the question asks about established accelerators that would be costly to recreate elsewhere. That is deployment tooling and process present on the current provider and absent on every target, an imbalance against today's estate in F003's dimension. The AI's reason, that the tools are portable and the work is only technology, misses this.

---

### DOSSIER — Factor links (readiness) — Link decision justified — on-prem-legacy-migration/WCQ007~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The current on-premises observability stack is built around standard tooling consistent with a legacy mainframe and Oracle environment: logs are emitted in syslog and standard Oracle alert-log formats, and infrastructure metrics are collected via SNMP and vendor-provided agents. There is no OpenTelemetry instrumentation in place, and no cloud provider observability tooling has been adopted. The team's monitoring consists of static-threshold alerting rules configured in on-premises tools (such as Nagios or equivalent), a modest library of saved queries and dashboards built against those local tools, and no ML-based anomaly detection or synthetic monitoring scripts. Because the workload has no existing cloud footprint, none of the observability configuration is tied to a cloud provider's proprietary query language or SDK. Migration to any cloud provider would require setting up collector distributions, configuring notification channels, and remapping log retention policies, but instrumentation code itself does not need to be rewritten and there is no substantial accumulated body of provider-specific operational intelligence to recreate."}
**AI link decision for F003:** LINKED — Observability migration needs collector setup, notification-channel config, and log-retention-policy remapping on any cloud target — a small, bounded procedural adaptation with no provider-specific lock-in.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: No cloud observability tooling on any target; migration needs bounded procedural adaptation (collector, notification channels, log-retention remapping), a Small process imbalance; LINKED is justified.
    - [us.openai.gpt-5.6-terra] FAIL: Collector setup and observability configuration are technology facts, not stated organisational process or multicloud tooling capability facts; they do not establish a cross-target process imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The on-premises estate has alerting, dashboards and retention practice, while the targets need notification channels and log-retention policies set up. That matches F003's Small example, and the rationale stays within what the answer states, so linking is a defensible borderline call.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F003 is cross-provider and needs an imbalance, but the answer states no provider-specific process tie and the adaptation is equal across all targets, so it is balanced; LINKED is not justified.
    - [us.openai.gpt-5.6-terra] PASS: The response states that moving to any cloud requires configuring collectors, notification channels, and retention policies, which is a limited observability-tooling and operational-procedure adaptation across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology work (collector setup, notification channels, retention remapping) and no organisational process or tooling imbalance across targets. The reason's 'no provider-specific lock-in' is not a process-dimension imbalance, and a technology fact alone should not link a cross-provider factor.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The adaptation is equally applicable to all targets with no provider-tied process fact, so it is balanced across targets and should be NOT LINKED; the AI's own reason ('equally applicable to all targets') describes balance, not an imbalance.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes workload observability technology and migration configuration work, but does not state an organisational process or cross-provider tooling-capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states process-level work: notification-channel setup and log-retention remapping, which is a listed Small example. The work applies to every target, but the answer shows a drag against today's on-prem estate, so a Small link is defensible. The reason is true to the answer.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Notification-channel and log-retention updates match the Small process example and apply to every target; LINKED is justified and true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response states target migration requires observability setup, notification configuration, and retention-policy remapping, which supports a small tooling/procedural maturity gap from the current estate.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology/config setup work (collectors, notification channels, retention remapping) and no organisational process, governance or tooling imbalance across the targets. Technology alone is not a process gap, so NOT LINKED is right and LINKED is the wrong decision. The 'equally applicable to every target' reason also describes a balanced case, which should be unlinked.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Workload answer ties nothing to a target provider; observability is vendor-neutral and migration effort is equal on every target, so there is no cross-provider process imbalance to link.
    - [us.openai.gpt-5.6-terra] FAIL: Collector setup, notification configuration, and retention remapping are technology/configuration tasks, not stated organisational multicloud processes or tooling capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: On-prem observability tooling exists and no target has it. Setting up notification channels and log-retention policies on any target is a procedural process/tooling gap that matches a Small example, so LINKED is right.

---

### DOSSIER — Factor links (readiness) — Link decision justified — on-prem-legacy-migration/WCQ010~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "Oracle's licensing makes cloud awkward — on the clouds we'd consider, the licence terms push us onto dedicated hosts to avoid the worst cost penalties, so there is real cost and procurement work before we can move, probably a legal and commercial review to land on the least-painful model. On top of that the team of 20 holds no cloud certifications, so they would need a proper training programme before they could stand up and run a cloud deployment. Neither of these stops the move; they just add cost and lead time to it."}
**AI link decision for F003:** LINKED — Oracle licensing requires a legal/commercial review and procurement work before any cloud move; this is a bounded FinOps/procurement process needed equally on every target.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Licensing/procurement cost is a commercial fact applying equally to all targets; the AI's own reason ('needed equally on every target') describes balance, not an F003 process imbalance across targets.
    - [us.openai.gpt-5.6-terra] FAIL: The stated legal/commercial review and procurement work is described as applying across the clouds considered, not as an imbalance in process/tooling capability between targets or against a stated current-provider capability.
    - [us.anthropic.claude-sonnet-5-5] PASS: The legal/commercial review and procurement work are organisational process facts in F003's dimension (Small/Medium procurement paperwork), and the team's lack of cloud experience also implies a process gap. The AI's reason is grounded in the answer.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Oracle licensing requiring legal/commercial review and procurement work is a process/procurement adaptation bearing on F003's dimension, affecting all targets equally; LINKED is justified.
    - [us.openai.gpt-5.6-terra] PASS: The stated legal/commercial review and procurement work are organisational process activities required before cloud movement and plausibly create a bounded process adaptation across the considered targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: Procurement work and a legal/commercial review are process steps that fall in F003's dimension. The reason matches what the answer states, and every cloud target lacks cloud practice compared with the on-premises estate.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Licensing/legal-commercial review is a cost/commercial concern, not an organisational process/tooling gap; reading one-off commercial work as a process apparatus gap is unjustified.
    - [us.openai.gpt-5.6-terra] FAIL: Licensing-related procurement and legal review do not state an organisational multicloud process/tooling capability gap or an imbalance between targets; the claim that it is absent on all targets is unsupported.
    - [us.anthropic.claude-sonnet-5-5] PASS: LINKED is defensible. The answer states procurement and legal/commercial review work, and a team with no cloud certifications implies no operating practice on any target, which is a gap against on-premises. The reason describes the gap as equal across all targets and does not claim a fact the answer omits.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states licensing cost/procurement/legal review but does not state any missing FinOps or cross-provider procurement process; the reason fabricates 'no FinOps or cross-provider procurement practice' as a process gap not in the answer.
    - [us.openai.gpt-5.6-terra] PASS: Legal/commercial review and procurement work before moving are stated organisational process activities affecting the cloud targets; the reason does not falsely claim such practice exists.
    - [us.anthropic.claude-sonnet-5-5] PASS: Procurement work and a legal and commercial review before moving are organisational process steps. They fit Small, or Medium at most, and apply to all targets. The no-certification team also implies no operating practice on any target. LINKED is justified.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: AI's own reason says the licensing cost applies equally to all targets with no imbalance and names no specific provider, which under cross-provider rules is 'balanced across targets' and should be NOT LINKED; the LINKED decision contradicts its reason.
    - [us.openai.gpt-5.6-terra] FAIL: The stated legal/commercial and procurement work applies generally to the contemplated clouds and is not tied to one target's process capability versus another, so it establishes no cross-target process imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: Linking is defensible. The answer states procurement and legal/commercial review work, and the team has no cloud certifications, which implies no cloud operating practice. Every target lacks this against the current on-premises estate, so it is an imbalance at about the Small level. The AI's 'no imbalance' wording is muddled, but the decision and its facts match the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — post-merger-analytics-consolidation/DPQ_C007~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired company's commitment on that platform is nearly done — under a year left and about 85% already used, with roughly $1.2M of balance remaining. Other workloads from the acquired business unit already run more than that residual through the platform every month, so taking this analytics platform off it wouldn't leave anything unspent."}, {"provider": "aws", "response": "The group holds a three-year enterprise discount agreement with this provider worth about $60M, with 26 months left, and it's currently running around 20% behind the committed annual minimum. The agreement can't be cancelled and any shortfall is billed at the end of the term, so anything under-consumed is money lost. Putting the consolidated analytics workload here is specifically earmarked to help close that shortfall."}]}
**AI link decision for F003:** LINKED — AWS has a $60M irrevocable 3-year EDA running 20% behind minimum with 26 months left; GCP commitment is nearly exhausted — a large spend imbalance favouring AWS consolidation, a FinOps process drag on GCP.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only commercial spend commitments (a placement/commercial driver), not any fact about the org's FinOps process or tooling; reading the spend commitment as a FinOps process drag infers a capability gap the response does not state, which the rules forbid.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states unequal commercial commitments, but no organisational FinOps process, governance, or tooling gap; the claimed FinOps process drag is not stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer only gives spend-commitment facts (GCP nearly used up, AWS $60M and behind minimum). These are commercial placement drivers, not a stated gap in FinOps, process or tooling, and nothing says whether a FinOps practice exists. The AI's "FinOps process drag on GCP" is an unstated inference, so it should be NOT LINKED.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The spend commitment alone is a commercial/FinOps driver; the response shows the org actively managing cross-provider spend (absorbing GCP residual, earmarking workload to close AWS shortfall), so the 'no FinOps practice to restructure it' secondary is not supported and NOT LINKED is justified.
    - [us.openai.gpt-5.6-terra] PASS: The answer describes commercial commitments and consumption positions, but does not state an organisational FinOps, procurement, governance, or tooling capability gap; it also does not state no FinOps practice to restructure the commitments.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only commercial spend commitments: GCP's is nearly exhausted, and AWS's is a $60M shortfall that moving the workload would help close. These are placement drivers, not facts about FinOps, process or tooling maturity. The answer never says there is no FinOps practice, so the Large row's second element is missing. NOT LINKED is correct and the stated reason is true to the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states spend commitments and that the workload is earmarked to close the AWS shortfall — a commercial/placement driver, not a fact about the organisation's FinOps practice/process; F003's dimension needs a process fact (e.g. 'no FinOps practice to restructure it'), which the response does not state, so a placement driver was read as a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: Spend commitments and their imbalance do not state an organisational process/tooling or FinOps capability gap; the response gives no evidence of missing or provider-shaped multicloud processes.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial spend-commitment facts: AWS is $60M and behind its minimum, and GCP is nearly used up. It states nothing about FinOps practice, governance or tooling on either target. A commitment is a placement driver, not a process gap. The Large row needs an irrevocable commitment AND no FinOps practice, and the second part is not stated. The AI's reason rests on the commitment alone, so the link is unjustified and should be NOT LINKED.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only commercial spend commitments; it states no fact about the organisation's FinOps/governance processes or tooling, so the AI reads a commercial commitment as a process imbalance — a placement/commercial driver treated as a capability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states differing commercial commitments and a placement incentive, but no organisational process, FinOps practice, governance, or tooling imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only commercial spend commitments (a $60M AWS agreement running behind minimum, a nearly exhausted GCP one). That is a placement driver, not a fact about FinOps, governance or tooling process. The Large row needs a spend commitment AND no FinOps practice, and the answer says nothing about FinOps practice. The AI read a spend imbalance as a process gap, so it should be NOT LINKED.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer shows active FinOps management of both commitments (modeling GCP residual, earmarking the workload to close the AWS shortfall), contradicting the 'no FinOps practice to restructure it' secondary; no org process/tooling maturity gap is stated, so NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response describes provider spend commitments and workload placement intent, but states no organisational FinOps, procurement, governance, or tooling capability gap across providers; the required no-FinOps fact is not stated.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only commercial spend commitments (GCP nearly used up, AWS about $60M, non-cancellable, shortfall billed). That is a placement driver, not a fact about process or tooling. The Large row needs an irrevocable commitment AND no FinOps practice, and the answer says nothing about FinOps practice. NOT LINKED is right, and the AI's reason is true to the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — post-merger-analytics-consolidation/DPQ_G001~>F005 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired marketplace platform keeps about 18 TB of order, event and clickstream history in a BigQuery native-storage warehouse, and queries it many times a day to build the finance and customer feeds. The Dataflow and scheduled-query pipelines behind those feeds have dataset names and gs:// bucket paths written into them throughout, and the warehouse uses partitioning, clustering and table-level lifecycle rules that we'd set up again on the new warehouse. It's not a large volume, but with that many reads a day and the paths baked into the pipelines, moving it means reworking the pipelines, not just copying data across."}, {"provider": "aws", "response": "The group data lake holds roughly 300 TB in S3 under a Glue Data Catalog, with lifecycle policies tiering older partitions to Glacier Instant Retrieval. The consolidation needs the marketplace data joined against this lake every day, and the Glue and EMR jobs that run those joins have s3:// paths and catalog database names written in directly. It's a few hundred TB with that tiering and those pipeline paths to re-point, and the joins run once a day rather than continuously."}]}
**AI link decision for F005:** LINKED — ~300 TB tiered S3 data lake with multi-region Glue catalog and Glacier tiering states material data-volume friction requiring per-region cutover and rehydration, bearing on data-gravity drag.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states ~300 TB in S3 with Glacier tiering and daily joins plus 18 TB in BigQuery queried many times daily — data mass/volume facts bearing on data-gravity drag.
    - [us.openai.gpt-5.6-terra] FAIL: A data-gravity link is justified by the roughly 300 TB tiered data lake and daily joins, but the AI's reason fabricates multi-region scope, per-region cutover, and required rehydration, none of which the answer states.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Linking is right, since about 300 TB in S3 plus 18 TB in BigQuery with daily reads is a data-mass and access drag. But the reason cites a 'multi-region Glue catalog' and 'per-region cutover', and the answer states neither, so it rests on fabricated facts.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: ~300 TB tiered S3 lake and 18 TB warehouse with volume/tiering and re-pointing create bounded data-mass migration friction, in F005's data-gravity dimension.
    - [us.openai.gpt-5.6-terra] FAIL: A data-gravity link is justified by the 300 TB tiered lake and daily joins, but the reason fabricates multi-region joins, which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states about 300 TB in S3 and 18 TB in BigQuery with daily or many-times-daily access, which is a data-mass and access drag. This fits data gravity at Medium. The AI's reason has one minor error: "multi-region joins" is not stated, but the volume and tiering it cites are.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: ~300 TB tiered S3 lake with Glacier tiering and daily joins states real data-mass/volume friction, a valid data-gravity link true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: A data-gravity link is justified by the roughly 300 TB tiered lake and daily joins, but the reason fabricates multi-region scope and rehydration/per-region-cutover requirements not stated in the answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A link is right, given roughly 300 TB tiered to Glacier, 18 TB queried daily and cross-provider joins. But the reason asserts a 'multi-region Glue catalog' and 'per-region cutover', and the answer states neither.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: ~300 TB tiered S3 lake with daily joins is a stated data-mass/volume fact in F005's data-gravity dimension; reason faithful to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The data-volume link is justified by the roughly 300 TB tiered lake, but the stated reason fabricates “multi-region joins,” which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states about 300 TB in S3 (tiered) and 18 TB in BigQuery, both read many times a day or daily. That is a data mass and location drag in F005's dimension, so LINKED is right. The 'multi-region joins' wording in the reason is slightly inaccurate, since the answer says daily joins and no multi-region setup, but the link rests on the stated volume and access.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states ~300 TB S3 lake with Glacier tiering queried/joined daily — a genuine data-mass/co-location drag in F005's dimension; LINKED is correct and reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: A data-gravity link is justified by the roughly 300 TB tiered lake and daily joins, but the reason fabricates multi-region scope, per-region cutover, and required rehydration, none of which the answer states.
    - [us.anthropic.claude-sonnet-5-5] FAIL: LINKED is right: about 300 TB of tiered data (Glacier Instant Retrieval) plus 18 TB, with daily cross-provider joins, is real data-gravity friction. But the reason invents a "multi-region Glue catalog", per-region cutover and rehydration, none of which the answer states.

---

### DOSSIER — Factor links (readiness) — Link decision justified — post-merger-analytics-consolidation/DPQ_G003~>F006 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access from a service hosted by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "There's one in-warehouse ML model, for product ranking, built and called with plain SQL — CREATE MODEL and ML.PREDICT run inside the warehouse with no proprietary SQL extensions beyond standard syntax. It's a single non-critical model refreshed weekly, and the target warehouse has the same kind of in-warehouse ML, so moving it comes down to re-running a few SQL statements and pointing them at the new warehouse."}]}
**AI link decision for F006:** LINKED — An in-warehouse ML model built with plain SQL (CREATE MODEL / ML.PREDICT) is a provider-specific managed ML feature with an equivalent on the target warehouse, requiring only re-running SQL statements.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states standard SQL with no proprietary extensions and the same capability on the target, so no provider-unique dependency; LINKED is the opposite of correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response says the SQL has no proprietary extensions and the target has the same kind of in-warehouse ML; it does not establish a provider-unique service dependency or target-unavailable feature.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the model uses plain SQL with no proprietary extensions beyond standard syntax, and that the target has the same kind of in-warehouse ML. That states no reliance on a provider-unique service. The AI's reason calls it 'a provider-specific managed ML feature', which the answer does not state, and it rests on the product feature alone. This should be NOT LINKED.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response explicitly states no proprietary SQL extensions and the target warehouse offers the same in-warehouse ML; this is a shallow connection-level dependency (Small), a defensible link bound to the answer's facts.
    - [us.openai.gpt-5.6-terra] FAIL: The response states plain standard SQL with no proprietary extensions and says the target has the same kind of capability, so it does not establish reliance on a provider-unique service or feature.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a dependency on an in-warehouse ML service that the target also offers, with moving reduced to re-pointing SQL. That fits the Small row for a shallow dependency over a capability available elsewhere. This is borderline, but the AI's reason states only what the answer says.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer explicitly states no proprietary SQL extensions beyond standard syntax and that the target has the same in-warehouse ML; this denies a provider-specific dependency, so the LINKED reason rests on the product name against the response's own words.
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly says there are no proprietary SQL extensions and that the target has the same kind of in-warehouse ML, so it does not establish a provider-unique service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the model uses no proprietary SQL extensions beyond standard syntax and that the target warehouse has the same kind of in-warehouse ML. That points against a provider-unique service dependency. The AI's reason calls CREATE MODEL and ML.PREDICT a provider-specific service, which relies on product-name knowledge rather than a stated fact.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states in-warehouse ML (CREATE MODEL/ML.PREDICT) with standard syntax and that the target warehouse offers the same in-warehouse ML, a shallow equivalent-available service dependency — a valid Small link.
    - [us.openai.gpt-5.6-terra] FAIL: The response expressly says there are no proprietary SQL extensions beyond standard syntax and that the target has the same kind of in-warehouse ML; the AI fabricated provider-specific SQL extensions and should not link F006.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI's reason says the model 'uses provider-specific SQL extensions'. The answer says the opposite: 'no proprietary SQL extensions beyond standard syntax', and the target has the same in-warehouse ML. The reason rests on a fact the answer contradicts, and no provider-unique service dependency is stated.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer explicitly states plain SQL with no proprietary extensions and an equivalent on the target; NOT LINKED is defensible and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response expressly says the model uses plain SQL without proprietary extensions and that the target has equivalent in-warehouse ML capability, so it does not establish a unique provider-service dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says the SQL has no proprietary extensions beyond standard syntax and that the target warehouse has the same kind of in-warehouse ML. It states no dependency on a service the target lacks, so not linking is defensible.

---

### DOSSIER — Factor links (readiness) — Link decision justified — post-merger-analytics-consolidation/WCQ007~>F002 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "Around 25 dashboards and 40 alert rules are defined in Cloud Monitoring and Cloud Logging. Most service instrumentation already emits OpenTelemetry, so only the dashboard and alert definitions are provider-specific and would be rebuilt in the group's monitoring stack, which the team estimates at about a week."}
**AI link decision for F002:** LINKED — Dashboard and alert definitions are provider-specific (Cloud Monitoring/Logging) but instrumentation is already OpenTelemetry, so only a config/definition-layer element is provider-scoped, bearing on interoperability.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Observability dashboards/alerts are not inter-component interfaces; no interoperability consequence stated, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The answer does not state a provider-scoped inter-component interface, protocol, or integration path.
    - [us.anthropic.claude-sonnet-5-5] PASS: Dashboards and alert definitions are observability tooling, not an inter-component interface or integration mechanism. The answer says instrumentation already emits OpenTelemetry, so components interoperate over standards. NOT LINKED is right.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Dashboards/alerts are observability presentation artifacts, not an inter-component interface/integration mechanism; instrumentation is OpenTelemetry so components interoperate — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: Dashboards and alert rules are observability definitions, not an inter-component interface or integration mechanism; OpenTelemetry instrumentation does not establish an interoperability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F002 covers components interoperating over standard protocols. The answer says instrumentation already emits OpenTelemetry, a standard. Only dashboard and alert definitions are provider-specific, and these are not an inter-component interface or integration mechanism. The AI's reason stretches 'config/definition-layer element' onto an interoperability break the answer does not state, so NOT LINKED is correct.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Observability tooling has no consequence in the components-interoperating-across-platforms dimension; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response establishes provider-specific observability definitions but no inter-component interface or cross-platform integration consequence.
    - [us.anthropic.claude-sonnet-5-5] PASS: Dashboards and alert definitions are observability tooling, not an inter-component interface. Instrumentation already emits OpenTelemetry, a standard. There is no interoperability drag, so NOT LINKED is right.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: OpenTelemetry-standard instrumentation with only provider-specific dashboard/alert definitions is a config-layer element on an otherwise interoperable path; a defensible peripheral interoperability link.
    - [us.openai.gpt-5.6-terra] FAIL: Provider-specific observability definitions do not establish a provider-scoped inter-component interface or integration path; OpenTelemetry instrumentation alone does not create an interoperability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says instrumentation already emits OpenTelemetry, so components interoperate over standards. Dashboard and alert definitions are not an inter-component interface or integration mechanism. The AI's reason stretches them into an interoperability drag, so NOT LINKED is correct.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Dashboards and alerts are observability definitions, not an inter-component interface carrying cross-platform interactions; they do not bear on F002's components-interoperating dimension.
    - [us.openai.gpt-5.6-terra] FAIL: Dashboards and alert rules are observability configuration, not an inter-component interface or integration path whose cross-platform interoperability is impaired.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says instrumentation already emits OpenTelemetry, a standard. Dashboards and alert definitions are not an inter-component interface or integration mechanism, so there is no interoperability drag. The AI's reason presents a config-layer element as interoperability drag, which the answer does not state. NOT LINKED is correct.

---

### DOSSIER — Factor links (readiness) — Link decision justified — post-merger-analytics-consolidation/WCQ007~>F004 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "Around 25 dashboards and 40 alert rules are defined in Cloud Monitoring and Cloud Logging. Most service instrumentation already emits OpenTelemetry, so only the dashboard and alert definitions are provider-specific and would be rebuilt in the group's monitoring stack, which the team estimates at about a week."}
**AI link decision for F004:** LINKED — Dashboard and alert definitions are provider-specific (Cloud Monitoring/Logging) while instrumentation is OpenTelemetry; the team estimates a week to rebuild, a bounded skills gap tied to one provider's tooling.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Only a tooling-rebuild fact, no stated team-skills consequence or expertise imbalance; NOT LINKED matches and reason is true.
    - [us.openai.gpt-5.6-terra] PASS: The answer states no team expertise, operating experience, or provider-specific skills imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no team skills or expertise fact for any provider. A technology fact alone must not be turned into a skills gap, so NOT LINKED is right.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states no team-skills fact; the AI infers a skills gap from a technology/observability fact alone, which F004 forbids — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The response states provider-specific observability definitions and a one-week rebuild estimate, but no team expertise, skills concentration, or cross-provider people-capability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no fact about team skills or expertise. It only gives a one-week rebuild estimate, which is an effort figure, not a skills gap. The AI inferred a skills gap from technology alone, which the rules forbid for a capability factor.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only a technology rebuild; the AI inferred a team skills gap from a technology fact alone, which rule 3 forbids.
    - [us.openai.gpt-5.6-terra] FAIL: Provider-specific observability definitions and a one-week estimate do not state or plainly imply a team expertise imbalance; the reason improperly infers a skills gap from technology alone.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no fact about team skills or expertise. The AI inferred a skills gap from technology alone (provider-specific dashboards, a week-long rebuild), which the rules forbid. It should be NOT LINKED.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states a technology rebuild fact with no stated people-skills consequence per provider; NOT LINKED is correct and the reason is faithful.
    - [us.openai.gpt-5.6-terra] PASS: The response contains no stated team expertise, training, or provider-specific skills imbalance; the one-week estimate is not a people-capability fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no team skills or expertise fact for any target. The dashboard/alert rebuild is technology only, so NOT LINKED is correct and the reason is accurate.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only a technology rebuild fact; the AI inferred a team skills gap from technology alone, which the rules forbid, so it should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: A team estimate of one week to rebuild definitions does not state or plainly imply a provider-specific team expertise imbalance; technology facts alone cannot establish a skills gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no fact about team skills or expertise. The week estimate is an effort figure for a rebuild, not a skills gap, and a technology fact alone cannot imply a people gap. The AI's 'acquirable skills gap' reason is an unstated inference, so it should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — public-sector-sovereign-case-management/DPQ_G004~>F002 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Case workers author and store case documents in Microsoft 365, which runs on this provider, and the case management system reads and attaches them through the Microsoft Graph REST API over HTTPS with token-based auth. If the case management system moved to another platform, that integration just needs its endpoint and credentials re-pointed — the interface itself doesn't change. Being co-located with the productivity suite is handy for the document workflow but isn't required for it to work."}]}
**AI link decision for F002:** NOT LINKED — The response states the Microsoft Graph REST API integration needs only endpoint and credential re-pointing, which describes a config-level swap with no interoperability drag, so no tier row is met.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The interface is a standard REST API over HTTPS that stays unchanged, only repointed; no provider-scoped interface carries the interaction, so NOT LINKED is defensible and reason matches the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Endpoint and credential re-pointing for an otherwise standard REST/HTTPS interface matches F002's Small configuration-level interoperability drag; a small drag must still be linked.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a standard REST/HTTPS integration with token auth where only endpoint and credentials need re-pointing. That is the Small row (hard-coded endpoints, config-level) and counts as a small drag, so NOT LINKED is wrong. The AI's 'no drag' reasoning contradicts the rule that a small drag is still a link.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: A standard HTTPS REST interface whose only provider-scoped element is endpoints/credentials fits F002's Small row; LINKED is reasonable and reason rests on stated facts.
    - [us.openai.gpt-5.6-terra] FAIL: A small interoperability link is supportable, but the reason fabricates that the endpoints and credentials are hard-coded; the response says only that they must be re-pointed.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The interface is standard REST/HTTPS with token auth and already interoperable, so only an endpoint or credential re-pointing remains. That plausibly meets the Small row, so linking is defensible. But the reason says 'hard-coded endpoints and credentials', which the answer never states. That is a fabricated fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states a standard REST/HTTPS interface that does not change on move, so no provider-scoped interoperability drag exists; NOT LINKED matches and reason is faithful.
    - [us.openai.gpt-5.6-terra] FAIL: The REST/HTTPS interface can remain interoperable after endpoint and credential re-pointing, which matches F002's Small configuration-level interoperability drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The interface is standard REST over HTTPS with token auth and is already interoperable. Only the endpoint and credentials change, so there is no provider-scoped interoperability drag beyond the Small row's endpoint repointing. Not linking is defensible, and the reason is true to the answer. A Small link would also have been acceptable.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The Graph REST API integration repointable at config level is a peripheral provider-scoped interface element; valid Small interoperability link true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although a Small interoperability link is supportable from endpoint and credential re-pointing over REST/HTTPS, the AI's reason fabricates that the endpoints and credentials are hard-coded; the response does not state that.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The interface is a standard REST API over HTTPS with token auth, and the answer says the interface itself doesn't change. No provider-scoped interoperability break is stated. The AI's reason says 'hard-coded endpoints', which the answer does not state; it only says endpoint and credentials need re-pointing. That is a fabricated detail, and the link rests on it. NOT LINKED would be the better decision.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Graph API integration re-pointable at config level is a peripheral provider-scoped interface element — a Small interoperability drag; LINKED is justified and faithful to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: A small interoperability link is supportable from the endpoint re-pointing, but the reason fabricates that endpoints and credentials are hard-coded.
    - [us.anthropic.claude-sonnet-5-5] PASS: A standard REST/HTTPS interface with only an endpoint and credentials to re-point fits the Small interoperability row, so a link is defensible. The reason's 'hard-coded' is a mild embellishment, but the config-level re-pointing it relies on is stated.

---

### DOSSIER — Factor links (readiness) — Link decision justified — public-sector-sovereign-case-management/WCQ006~>F008 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "Authentication and authorisation are tied to the agency's on-premises directory service: the case management application integrates directly against that directory's proprietary LDAP schema, Kerberos realm, and group-based entitlements rather than against a standards-based federation layer. The coupling is contained rather than pervasive: all directory calls go through a single authentication and authorisation module in the application, the entitlement model is a bounded set of about thirty directory groups mapped to a handful of case-worker roles, the custom security extensions are two schema attributes used for case-access scoping, and the audit identity is taken from that same module. Service accounts use a dozen directory-issued credentials hard-wired into the application configuration. Because the identity plane is bound to the local directory instead of OIDC or SAML federation, moving to a cloud provider requires re-implementing that one module against a cloud identity provider, re-mapping the entitlements, and re-issuing all service credentials, following documented procedures and without re-architecting the application itself. This is a moderate effort of several months, including a security re-accreditation of the new identity flows before go-live."}
**AI link decision for F008:** NOT LINKED — The response describes identity/authentication coupling to an on-premises directory with no per-target breakdown; it states no controls imbalance between providers in F008's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response states identity coupling and a security re-accreditation but no control artefacts tied to one target over another; no controls imbalance between targets, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response states provider-tied authentication, authorisation, audit identity, and required security re-accreditation, which are controls-portability facts tied to the on-premises estate and imply a target controls gap.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer mentions a security re-accreditation of the new identity flows. It states nothing about controls written in one provider's vocabulary, and it names no per-target imbalance. It is a workload answer and the question does not ask about controls, so NOT LINKED is defensible.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Identity-plane coupling with no per-target breakdown states no controls-vocabulary imbalance between targets; NOT LINKED is defensible and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly states that new identity flows require security re-accreditation before go-live; this is a controls-portability fact tied to the current on-premises identity architecture and implies a target controls gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls facts tied to the on-prem directory: entitlements as directory groups, audit identity from the same module, re-mapping of entitlements and a security re-accreditation of the new identity flows. For a workload answer, a controls fact tied to the current provider with no target having it should be LINKED (about Medium). The AI's 'no per-target breakdown' reason is wrong.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states identity re-implementation and re-accreditation but no controls written in one provider's vocabulary and no cross-provider controls imbalance, so NOT LINKED is right.
    - [us.openai.gpt-5.6-terra] FAIL: The reason inaccurately says no specific provider is named: the response expressly ties the identity plane to the agency’s on-premises directory, though it does not clearly establish provider-specific controls portability.
    - [us.anthropic.claude-sonnet-5-5] PASS: Correct NOT LINKED: the answer is about identity and directory coupling. It mentions a security re-accreditation only in passing and states nothing about controls written in one provider's vocabulary, and no target imbalance is stated.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The re-accreditation is incidental to the identity move, not controls in one provider's vocabulary, and no cross-target imbalance is stated; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The stated security re-accreditation of replacement identity flows is a controls-portability fact tied to replacing the on-premises identity control implementation on the targets, so it supports a cross-provider controls imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states re-mapping of directory-group entitlements, re-issuing credentials and a security re-accreditation of the new identity flows. Those are controls re-mapping and re-accreditation facts with a consequence on every target, so this should be linked. The AI dismissed them as technology and process facts.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states identity re-implementation and re-accreditation, not controls in a provider control vocabulary or a per-target controls imbalance; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response states on-premises identity controls must be reimplemented and that the new identity flows require security re-accreditation, which is a controls-portability and re-accreditation burden tied to the current estate.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states entitlement re-mapping and 'a security re-accreditation of the new identity flows before go-live'. That is a controls re-accreditation burden tied to the on-prem directory, which no target has. It fits at least the Small tier, so Not Linked is wrong.

---

### DOSSIER — Factor links (readiness) — Link decision justified — resilience-active-active/DPQ_G003~>F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access from a service hosted by a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Direct Connect gives dedicated private connectivity to this provider — FCA/SEC operational-resilience and PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path to it at all times. It runs on standard networking protocols (BGP, private VLANs); what's specific to this provider is just the circuit provisioning and routing configuration on this side."}, {"provider": "azure", "response": "ExpressRoute gives dedicated private connectivity to this provider — FCA/SEC operational-resilience and PCI-DSS/SOX rules require a guaranteed low-latency, isolated network path to it at all times. It runs on standard networking protocols (BGP, private VLANs); what's specific to this provider is just the circuit provisioning and routing configuration on this side."}]}
**AI link decision for F005:** LINKED — Dedicated interconnects (Direct Connect / ExpressRoute) with compliance-mandated low-latency isolated paths state ongoing cross-provider data access over a dedicated interconnect.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer describes ongoing dedicated-interconnect access with a low-latency path, matching the Small data-gravity row for interconnect access; LINKED is defensible and reason tracks the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes dedicated low-latency connectivity but does not state data volume, data location, transfer, or ongoing cross-provider data access; the AI's stated data-gravity fact is unsupported.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a dedicated interconnect with a guaranteed low-latency path required at all times. This fits the Small example of ongoing access over a dedicated interconnect, a latency and location-coupling drag. The AI's phrase 'data access' is a mild inference.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states a required low-latency network path, not data mass, volume, egress or location pull; it states no data-gravity fact, so the link rests on an inferred 'ongoing data access' the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states low-latency private connectivity requirements, but it does not state data volume, data transfer, dataset location, or cross-provider data access creating data gravity.
    - [us.anthropic.claude-sonnet-5-5] PASS: A dedicated interconnect with a required low-latency path to the provider matches the Small example of ongoing cross-provider access over a dedicated interconnect. The answer gives no volume, but the link is borderline-valid and the reason is a fair reading.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Ongoing cross-provider access over a dedicated interconnect with low-latency path matches the Small data-gravity example; reason faithfully cites the stated interconnect.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a low-latency isolated network path to provider-hosted services, but does not state data volume, data location, transfer, or data-access facts establishing data gravity.
    - [us.anthropic.claude-sonnet-5-5] PASS: Borderline, but a required low-latency, always-on dedicated interconnect to the provider plausibly matches the Small example of ongoing cross-provider access over a dedicated interconnect. The AI's 'data access' wording is a mild inference.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states only a network-path/connectivity fact with no data-volume, egress, co-location, or residency consequence; NOT LINKED is correct for data-gravity and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The answer describes dedicated low-latency network connectivity and compliance requirements, but states no data mass, egress, distribution, or data-location drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states dedicated connectivity driven by resilience and compliance rules and says nothing about data volume, egress or data location. Residency is not mentioned, so there is no data-gravity consequence. NOT LINKED is correct.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states no data mass, volume, egress, or residency fact; a dedicated connectivity path is not a data-gravity drag, so inferring 'ongoing cross-provider data exchange' is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states dedicated low-latency connectivity, but does not state data volume, dataset location, transfer friction, or ongoing cross-provider data exchange; that reason adds an unstated data-gravity fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: A required dedicated low-latency path for ongoing access to a provider-hosted service is a location/co-location pull. It matches the Small example of cross-provider access over a dedicated interconnect. The link is borderline, but its reason fits the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — shadow-it-loyalty-platform/WCQ008~>F006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "The platform was largely stood up through the Azure portal and is now maintained with provider-native infrastructure-as-code: ARM/Bicep templates for infrastructure, with much of the original configuration created by hand in the console rather than captured as code. The ARM/Bicep templates and the click-ops configuration have no portable equivalent or automated translation path, so they would have to be rebuilt from scratch as portable IaC (e.g. Terraform) for another provider. CI/CD runs on Azure DevOps Pipelines; the pipeline tool itself is not provider-locked and can deploy to other providers, but its Azure service connections, ARM/Bicep deployment tasks and resource-specific steps are Azure-specific and would need to be reworked. The provider-native IaC and the hand-built portal state are the primary deployment lock-in and must be unwound before anything else can move, so this directly blocks portability. Rebuilding the IaC and re-pointing the pipeline is a substantial, largely from-scratch effort for the infrastructure layer."}
**AI link decision for F006:** LINKED — ARM/Bicep templates and hand-built portal state with no portable equivalent or automated translation path, requiring from-scratch rebuild, state a load-bearing proprietary service whose interaction layer must be rebuilt wholesale to move.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: ARM/Bicep and portal config are deployment/IaC tooling, not a reliance on a provider-unique in-workload service; this is portability (F001) drag, and F006's proprietary-service-dependency dimension is not stated.
    - [us.openai.gpt-5.6-terra] PASS: The response states that provider-native ARM/Bicep templates and portal-created configuration have no portable equivalent or translation path and must be rebuilt, supporting a provider-specific deployment-service dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states reliance on Azure-native ARM/Bicep and Azure service connections and deployment tasks, which must be rebuilt for another provider. That is a provider-specific deployment service dependency with a consequence in F006's dimension, and the AI's reason matches what the answer states.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: ARM/Bicep and portal state are deployment/IaC tooling, not a load-bearing proprietary service the workload relies on; AI stretches deployment tooling into a service dependency the answer does not state.
    - [us.openai.gpt-5.6-terra] PASS: ARM/Bicep, portal-managed configuration, and Azure-specific deployment tasks are stated provider-native dependencies with no portable translation path and a required rebuild to move.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F006 needs reliance on a provider-unique service with no equivalent offered elsewhere. ARM/Bicep and Azure DevOps are deployment tooling, and the answer itself says the pipeline tool can deploy to other providers. The AI's reason calls them a load-bearing proprietary service rebuilt wholesale, which overstates the facts, and the effort belongs to F001. The Large-tier reasoning is not supported by the answer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes a deployment/IaC toolchain (ARM/Bicep, click-ops) to be rebuilt, which is an F001 portability drag, not reliance on a proprietary runtime service the workload consumes; the AI misreads IaC rebuild as a load-bearing proprietary-service dependency.
    - [us.openai.gpt-5.6-terra] PASS: The response states reliance on Azure-native ARM/Bicep, portal configuration, and Azure-specific pipeline steps with no portable equivalent or automated translation path, supporting a provider-specific dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: ARM/Bicep and the portal state are a deployment portability drag (F001), not reliance on a provider-unique service that the target lacks. Terraform is an equivalent, so the AI's 'load-bearing proprietary service' reason overreads the answer. It names no unique service and does not meet F006's test.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure-specific ARM/Bicep deployment tooling with no portable equivalent requiring rebuild plausibly bears on reliance on a provider-specific feature a target lacks; link is defensible and reason true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response states that provider-native ARM/Bicep and Azure-specific deployment steps have no portable equivalent or translation path and require rebuilding, supporting a provider-specific deployment-service/tooling dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure-native ARM/Bicep and Azure service-connection deployment tasks are provider-specific services that must be rebuilt, which is a service-dependency drag in the deployment category. Overlap with F001 is fine, and the reason is grounded in the answer.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: ARM/Bicep and Azure DevOps are deployment tooling/methods, not a load-bearing proprietary service/API the workload relies on at runtime; drag is portability/process, not F006's service-dependency dimension.
    - [us.openai.gpt-5.6-terra] PASS: The response states provider-native ARM/Bicep and portal state have no portable equivalent or translation path and must be rebuilt, supporting a provider-specific IaC dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: ARM/Bicep and Azure DevOps service connections are Azure-unique deployment services that a target does not offer as they are, so the answer states a provider-service dependency. The link is justified, and the reason rests on stated facts.

---

### DOSSIER — Factor links (readiness) — Link decision justified — single-provider-skills-gap/DPQ_O003~>F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "IaC is all Terraform, pointed at this provider's resources today. Terraform itself works across providers, so moving would mean rewriting the resource blocks for the new provider's schema — the pipelines, module structure and the team's way of working would carry over as-is."}]}
**AI link decision for F003:** LINKED — Azure IaC resource blocks are provider-specific and must be rewritten for another provider; AWS and GCP not selected — a bounded, known adaptation effort.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a technology fact (IaC rewrite), and the pipelines, module structure and team's way of working carry over as-is — no organisational process/tooling gap on the unselected targets; a technology fact alone cannot imply a process imbalance.
    - [us.openai.gpt-5.6-terra] PASS: The answer describes provider-shaped IaC resource definitions requiring rewrite while portable pipeline and module practices carry over; this supports a bounded deployment-tooling adaptation imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The only drag stated is a technology fact: resource blocks need rewriting. The answer says 'pipelines, module structure and the team's way of working would carry over as-is', which points against any process or tooling gap. The AI leaned on 'AWS and GCP not selected', which shows no process imbalance. NOT LINKED is correct.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only a technology/IaC fact (Terraform resource blocks), and explicitly says pipelines, module structure and the team's way of working carry over as-is; it states no organisational process/tooling gap, so F003 should be NOT LINKED — a technology fact alone does not show a process imbalance.
    - [us.openai.gpt-5.6-terra] FAIL: Provider-specific Terraform resource blocks establish workload adaptation, but the response says pipelines, module structure, and team ways of working carry over and states no organisational process or tooling gap across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states a technology fact (Terraform resource blocks need rewriting) and then says pipelines, module structure and ways of working carry over as-is. That points to no organisational process gap. Rewriting resource schemas is workload modifiability (F001), not a missing governance, FinOps or foundation layer. The AI's linked reason treats the rewrite as a process imbalance, and inferring a process gap from technology alone is not allowed. The unselected AWS and GCP targets only lack what this question asks about (accelerators), which is not a process question.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states cross-provider Terraform with pipelines and module structure carrying over — vendor-neutral tooling, no stated process imbalance; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response states the pipelines, module structure, and team way of working carry over as-is, supporting that there is no stated cross-provider organisational process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states the pipelines, module structure and the team's way of working carry over as-is, which suggests balanced process. But it also states that the IaC resource blocks need rewriting for the new provider, and that is provider-shaped tooling, which is Medium or Small in F003. The answer is current-provider-only with no target entries, so the targets lack what the question asks about. NOT LINKED because process is balanced is therefore doubtful. Terraform is vendor-neutral, but the rewrite is still a bounded tooling adaptation, so a small imbalance should link.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states pipelines, module structure and ways of working carry over as-is with cross-provider tooling; no stated process/tooling imbalance across targets, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response describes portable Terraform, pipelines, module structure, and ways of working carrying over; it does not state an organisational process or tooling capability gap across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says pipelines, module structure and the team's way of working carry over as-is. That shows no process or tooling imbalance across targets, so NOT LINKED as balanced is right. The only cost stated is rewriting resource blocks, which is F001's technology dimension.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states pipelines, module structure and the team's way of working carry over as-is; the only change is rewriting resource blocks — a code/schema (F001) fact. No organisational process/tooling imbalance is stated, so a technology fact is read as a capability gap; this should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] PASS: The Azure-specific IaC resource blocks are reusable deployment tooling that must be adapted for other providers, while AWS and GCP lack the stated accelerator in this question’s scope.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The only drag stated is technology (rewriting resource blocks), which is F001's dimension. The answer says pipelines, module structure and the team's way of working carry over as-is, so it states no process or tooling gap. The AI's reliance on AWS and GCP being unselected is not a process fact, so NOT LINKED was correct.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/DPQ_D009~>F008 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have compliance or controls requirements that can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Compliance here is SOC 2 and PCI-DSS — standard frameworks that all the major providers are certified against. The services in use (MediaConvert, Step Functions, Rekognition) sit within this provider's certification scope, and the equivalent services on other providers carry the same frameworks. There's nothing provider-exclusive about it, so on migration the work is operational: re-executing BAAs, reconfiguring the compliance-monitoring dashboards, and re-checking which specific services fall in scope for the new provider's attestations."}]}
**AI link decision for F008:** LINKED — AWS has SOC 2/PCI-DSS compliance monitoring in scope for its services with operational re-execution work needed on migration; Azure and GCP are not selected, so the controls re-execution effort is an imbalance in F008's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states standards-based controls met equivalently with nothing provider-exclusive — balanced across targets; the AI reads the unselected targets as a controls imbalance, but their 'No' only means no provider-exclusive requirement, not a portability gap.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly says the frameworks and equivalent services apply across major providers and nothing is provider-exclusive, so it indicates balanced controls rather than an Azure/GCP controls imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states concrete controls-portability work on migration: re-executing BAAs, reconfiguring compliance-monitoring dashboards and re-checking attestation scope. This bears on F008's dimension (re-attestation, evidence tooling) at the Small tier. The unselected targets lack what the question asks about, which is a controls question, so the imbalance is bound to scope. The AI's reason is true to the answer.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states SOC 2/PCI-DSS are standard frameworks all major providers carry equivalently with nothing provider-exclusive, so controls are comparable across targets; NOT LINKED with 'balanced across targets' is justified and true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response explicitly says the frameworks and equivalent services are available across major providers and nothing is provider-exclusive, so the controls position is balanced across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls-portability work on moving: re-executing BAAs, reconfiguring compliance-monitoring dashboards and re-checking attestation scope. That is a Small controls drag, and the question asks about controls, so unselected Azure and GCP lack the equivalent. The AI's 'balanced across targets' is wrong.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The stated operational controls rework (BAAs, dashboards, scope re-check) is a small controls-portability drag; LINKED rests on facts the answer states.
    - [us.openai.gpt-5.6-terra] PASS: The response states AWS compliance-monitoring dashboards and in-scope service attestations must be reconfigured and rechecked on migration, while Azure and GCP are unselected, supporting a controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states controls-portability work: re-executing BAAs, rebuilding compliance-monitoring dashboards and re-checking attestation scope. That is a controls and evidence drag in F008's dimension, and Azure and GCP are unselected. Small to Medium fits, so LINKED is right. The AI's reason is a little loose in citing the unselected targets but is grounded in the answer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states controls re-verification work (re-executing BAAs, reconfiguring compliance-monitoring dashboards, re-checking scope) on migration; this is a controls-portability drag and the reason is true to the answer, so LINKED is justified.
    - [us.openai.gpt-5.6-terra] FAIL: FAIL: The response expressly says SOC 2 and PCI-DSS are standard frameworks carried by equivalent services on other providers and that nothing is provider-exclusive; unselected targets do not establish a controls-portability gap here.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says SOC 2 and PCI-DSS are standard frameworks, nothing is provider-exclusive, and equivalent services on other providers carry the same frameworks. That points to balanced controls across targets, with at most a Small residual gap. The AI's reason treats Azure and GCP being unselected as an imbalance, but the answer states the controls are equivalent there. The answer does state the migration work (re-executing BAAs, reconfiguring dashboards, re-checking scope) in the controls dimension, which is a real Small drag and arguably justifies a link. However, the AI's stated reason rests on 'not selected' as the imbalance, which the rules reject for a question about provider-only compliance. Reason unsound.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states SOC 2/PCI-DSS are standard frameworks all providers hold equivalently with nothing provider-exclusive, so controls are portable and comparable; NOT LINKED 'balanced across targets' is justified.
    - [us.openai.gpt-5.6-terra] PASS: The response explicitly says SOC 2 and PCI-DSS are standard frameworks held by major providers and equivalent services carry the same frameworks, supporting a balanced-across-targets conclusion.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states controls-dimension migration work: re-executing BAAs, reconfiguring compliance dashboards and re-checking attestation scope. That is a Small re-attestation and reconfiguration drag, and a small gap still counts as a link. The AI's 'balanced across targets' reason ignores this stated work, so NOT LINKED is wrong.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/DPQ_O002~>F008 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 3):**

**Question:** Does the workload sit within a business unit whose workloads are scoped to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "There's a $1.2M/year savings plan with a year left. The BU has standardised on this provider — approved architectural standards and a FinOps chargeback model built around its cost structure — but there's no dedicated platform team and no compliance certification evidenced against its controls. Adding a second provider would mean reworking the governance and cost-management practices the BU already runs."}]}
**AI link decision for F008:** LINKED — AWS has approved architectural standards and a FinOps chargeback model built around its cost structure; Azure and GCP are not selected, showing a governance-process imbalance in the controls dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer explicitly states no compliance certification evidenced against its controls and describes only governance/FinOps standardisation; no controls-portability drag stated, so NOT LINKED is correct and reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The response does not state provider-specific controls, evidence chains, control mappings, or re-attestation requirements; the absence of evidenced certification does not itself establish a controls-portability drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no controls are tied to AWS's vocabulary, and no control artefacts, evidence chains or re-attestation. 'No compliance certification evidenced' is an absence, not a controls-portability drag. The governance and FinOps content belongs to F003, so NOT LINKED is right.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer explicitly states no compliance certification evidenced against the provider's controls, so it describes no controls-portability drag in F008's dimension; the governance/FinOps facts belong to F003, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response does not state provider-specific security or operational control artefacts, evidence chains, or re-attestation requirements; lack of evidenced certification does not itself establish a controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only that no compliance certification is evidenced against AWS controls. That shows no controls tied to AWS's control vocabulary and no controls-portability drag. The rest of the answer concerns BU governance and FinOps standardisation, which is F003's dimension. NOT LINKED is correct and the AI's reason is true to the answer.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer states governance and cost practices plus 'no compliance certification evidenced against its controls'; no controls-portability or evidence-chain facts, so NOT LINKED is correct and reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: NOT LINKED is correct because no controls-portability gap is stated, but the reason inaccurately says there are no compliance-controls facts despite stating no compliance certification is evidenced against its controls.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says only that no compliance certification is evidenced against AWS's controls, and describes governance and FinOps standardisation. It states nothing about controls tied to a provider's vocabulary, so there is no controls-portability drag. NOT LINKED is right, and the reason is accurate.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states 'no compliance certification evidenced against its controls', so there is no controls estate tied to AWS; the link rests on governance/FinOps facts (F003's dimension), not controls portability.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not state that security or compliance controls are written in AWS-specific control vocabulary or require remapping; governance and FinOps practices alone do not establish a controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The linked reason relies on architectural standards and a FinOps chargeback model, which are governance and cost process (F003), not controls portability. The answer's only controls fact is that no compliance certification is evidenced against AWS's controls. That points to no controls tied to one provider, so no controls-portability drag is stated. The question also concerns BU provider scoping, not controls, so the unselected targets do not show a controls imbalance. NOT LINKED is correct.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer's only controls fact is 'no compliance certification evidenced against its controls' (no AWS-bound controls estate); AI reads FinOps/governance process facts as a controls-vocabulary imbalance, so the link rests on an F003 fact misread as controls — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state provider-specific security or compliance controls, control evidence, or re-attestation work; general architectural standards and FinOps governance do not establish a controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states architectural standards and FinOps chargeback (process/cost governance), not security or compliance controls written in AWS's vocabulary. It also says no compliance certification is evidenced against AWS controls. The AI's reason, 'reworking governance practices', is F003's multicloud process and FinOps dimension, not controls portability, so it should be NOT LINKED.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/DPQ_O003~>F008 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU has Enterprise Support with a media vertical SA, and its infrastructure is defined entirely in CloudFormation — including a library of roughly 40 CloudFormation modules covering MediaConvert job templates, Elemental channel configurations, Rekognition pipeline stacks, and Step Functions workflow definitions, all adopted org-wide. These modules encode domain-specific media processing patterns and wrap the provider's native resource schemas directly; recreating equivalent functionality on another provider would require ground-up reauthoring of every module against a different resource model."}]}
**AI link decision for F008:** LINKED — AWS has a library of ~40 CloudFormation modules wrapping provider-native resource schemas for media pipeline controls, requiring ground-up reauthoring on any other provider — a controls-artefact portability imbalance in F008's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The modules are media-processing IaC with no compliance/controls vocabulary; correctly NOT LINKED as not a controls-portability drag, reason true to answer.
    - [us.openai.gpt-5.6-terra] PASS: The response describes media-processing IaC accelerators and native resource schemas, but states no security, compliance, audit-evidence, or controls-portability fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer describes IaC modules for media processing and states nothing about controls, compliance, evidence or attestation. NOT LINKED is correct and the AI's reason matches the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The modules are media processing infrastructure (MediaConvert/Rekognition/Step Functions), not security/compliance controls; the AI invents 'media pipeline controls' — a fact the answer does not state — to force an F008 controls-portability link.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes infrastructure and media-processing IaC modules, not security, compliance, audit, or operational control artefacts; calling them media pipeline controls is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The modules cover MediaConvert, Elemental, Rekognition and Step Functions, which are technology artefacts, not security or compliance controls. The answer states no controls, audit or evidence fact, so the reason's phrase 'media pipeline controls' is fabricated and this should be NOT LINKED.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states media-processing IaC modules, not security/compliance control artefacts; correctly NOT LINKED as no controls-portability fact is stated.
    - [us.openai.gpt-5.6-terra] PASS: The answer describes media-processing IaC modules and provider-native schemas, but states no security, compliance, audit, or controls-governance fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: NOT LINKED is correct. The answer describes IaC modules and states nothing about compliance controls, evidence, attestation or audit, so there is no consequence in the controls dimension. The AI's reason matches this.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The modules are media-processing patterns, not security/compliance controls or control vocabulary; the answer states no controls fact, so a controls-portability imbalance is fabricated — should be NOT LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes infrastructure modules and media-processing patterns, not security or operational controls, compliance artefacts, evidence, or provider-specific control vocabulary.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The modules cover MediaConvert, Elemental, Rekognition and Step Functions templates. The answer states nothing about security or compliance controls, evidence or re-attestation. The link rests on a technology fact and the unselected targets, which does not bear on controls portability.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The modules encode media processing patterns, not security/compliance controls; no controls-governance imbalance is stated, so NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: The answer states infrastructure and reusable-code artefacts but no security, compliance, audit, or controls-governance facts, so it does not establish an F008 imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states nothing about controls, compliance, audit or evidence. CloudFormation modules for media processing are technology artefacts, so NOT LINKED is correct and the reason is true to the answer.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/WCQ007~>F004 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The observability stack is built on AWS-proprietary tooling throughout. Application code is instrumented with the AWS X-Ray SDK for distributed tracing, which requires re-instrumentation to migrate to an open standard like OpenTelemetry. Log querying and alerting are built on CloudWatch Logs Insights with a substantial library of saved queries and alert rules written in CloudWatch's proprietary query language — accumulated over years of tuning the media processing pipeline — that would need to be recreated in any target platform's query language. CloudWatch dashboards and composite alarms are tightly coupled to CloudWatch-native metrics and namespaces. There is no OpenTelemetry instrumentation in place today. Migrating observability would require re-instrumenting tracing across the transcoding and orchestration services, rewriting the saved-query and alerting library, and rebuilding dashboards — representing months of rework alongside the broader migration effort."}
**AI link decision for F004:** LINKED — Deep AWS-proprietary observability expertise (years of CloudWatch tuning, X-Ray instrumentation) with no equivalent on any other target: a skills imbalance requiring months of rework to replicate.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states no people/skills fact; the reason infers a team-expertise imbalance from the proprietary technology alone, which the rules forbid.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-native observability technology and years of tuning do not by themselves state a team expertise gap across targets, and the reason invents deep AWS expertise and target-specific absence of it.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only technology facts and no people/skills consequence for any team or provider; NOT LINKED is correct and the reason is true to the answer.
    - [us.openai.gpt-5.6-terra] PASS: No statement describes team skills, experience, training, or provider-specific personnel expertise, so technology facts alone do not establish a skills imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states only technology facts and no skills, people or team-expertise facts. A skills gap cannot be inferred from technology alone, so NOT LINKED is correct.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only technology facts about AWS-proprietary observability and no people/skills consequence across targets, so NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response gives no facts about team expertise, training, production experience, or a skills imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer gives only technology facts and states nothing about team skills or expertise on any target. A skills gap cannot be inferred from technology alone, so NOT LINKED is right and the reason is true.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states no team-expertise fact; F004 is people-dominant and the factor explicitly leaves proprietary observability to F001/F006, so inferring a skills imbalance from technology alone is forbidden.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology rework and years of tuning a query library, but does not state team expertise, production experience, or a people-skills imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no team expertise or skills fact. The reason invents deep AWS expertise and no equivalent on other targets from technology facts alone. 'Years of tuning' refers to the queries, not to people's skills.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer states only technology facts and no team-skills fact; NOT LINKED is correct and the reason faithfully notes technology alone is not a skills imbalance.
    - [us.openai.gpt-5.6-terra] PASS: The answer contains no stated or plainly implied fact about team skills, hands-on expertise, or an imbalance in expertise across providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no people or skills fact. A technology fact alone does not show a skills imbalance, so NOT LINKED is right.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vendor-lockin-escape/WCQ010~>F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier to modifying the workload, but there's a real capability gap: the team only knows AWS and has no hands-on experience with alternative platforms or open-source equivalents like FFmpeg-based transcoding or open-source CV pipelines. The org has acknowledged this and committed to retraining, but that structured training has to happen before the team can confidently do the migration work — months of lead time on top of the 18-month timeline. On top of that, the $1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down."}
**AI link decision for F003:** LINKED — A $1.2M AWS savings plan with a year remaining creates a dual-cost period during migration; no target has any FinOps or spend-restructuring practice to absorb it.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The $1.2M AWS savings plan with a year left, plus no cross-provider experience, plausibly implies a single-provider FinOps/commitment practice to restructure — a process imbalance; LINKED with the inference stated.
    - [us.openai.gpt-5.6-terra] FAIL: A process link could be inferred from no alternative-platform experience, but the stated reason improperly infers no FinOps practice from that experience gap; the savings plan and dual-running cost do not establish absent FinOps practice.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer says the team has no hands-on experience on other platforms. F003 lets that imply no operating practice on the targets. The $1.2M single-provider commitment is a provider-shaped cost fact. The AI labels its FinOps point as an inference, so LINKED is defensible.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The $1.2M AWS savings plan with a year left implies the org's FinOps/spend-restructuring practice is wired to AWS and absent on targets — a process-dimension imbalance; the LINKED reason is true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although the AWS-only skills statement could support an inferred operating-practice gap, the stated reason fabricates that no target has FinOps or spend-restructuring practice.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A link could be defended through inference: a team with no experience on other platforms implies no operating practice there. But the AI's stated reason is the savings plan plus 'no target has any FinOps or spend-restructuring practice', and the answer never says that, so the reason rests on a fabricated fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The $1.2M AWS savings plan with a year left implies no cross-provider FinOps practice to restructure the single-provider commitment — a process/FinOps gap in F003's dimension; LINKED is defensible and reason true to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: A process gap may be inferred from the stated lack of alternative-platform experience, but the AI's reason fabricates that all targets lack a FinOps practice; the answer states no such practice.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI's reason says all targets lack a FinOps practice, which the answer never states. The savings plan is a commercial fact, and the answer says nothing about FinOps or governance process. A process gap could arguably be inferred from the team's no-experience-beyond-AWS statement and the retraining, but the AI relied on the fabricated FinOps fact, so the reason is unsound.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Team has no experience on alternative platforms, plausibly implying no operating practice on any non-AWS target, plus a $1.2M single-provider spend commitment — a FinOps/process imbalance; LINKED is justified.
    - [us.openai.gpt-5.6-terra] FAIL: The skills gap can infer absent operating practice on non-AWS targets, but the stated AWS savings plan does not establish a FinOps process gap.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states that the team has no experience on alternative platforms and that structured retraining must come first. It also states the $1.2M AWS commitment with a year remaining. These plausibly imply no operating practice on the targets and a FinOps/commitment process drag, and the AI's reasoning marks the practice gap as inferred. LINKED is defensible.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The $1.2M AWS savings plan with a year left is a FinOps/procurement commitment wired to one provider that keeps drawing down during migration — an org-process imbalance against the targets, correctly LINKED.
    - [us.openai.gpt-5.6-terra] FAIL: Although the stated AWS-only skills could support an inferred operating-practice gap, the AI's reason wrongly treats an AWS savings commitment as evidence that FinOps/procurement processes are wired to AWS.
    - [us.anthropic.claude-sonnet-5-5] PASS: LINKED is right: the single-provider $1.2M savings plan with a year left, plus a team with no experience on other platforms, implies no operating practice on the targets. The AI's FinOps/procurement framing stretches the savings-plan fact slightly but is a defensible inference.

---

### DOSSIER — Factor links (readiness) — Link decision justified — vmware-renewal-dc-exit/WCQ005~>F008 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use networking approaches that are not based on industry-standard protocols or broadly supported patterns?
**Answer:** {"workload_answer": "The estate relies on VMware NSX micro-segmentation: east-west traffic between the ~600 VMs is controlled by hundreds of distributed-firewall rules written against NSX security groups and tags rather than IP ranges. Those rules carry the security posture of the contact-centre and back-office tiers. A cloud provider's security groups or NSGs match traffic differently, so the rules can't simply be copied across — each one has to be rewritten in the target's firewall model and re-tested to confirm it still allows and blocks the same traffic, with security sign-off before cutover. That is months of work."}
**AI link decision for F008:** NOT LINKED — The response describes NSX firewall-rule rewriting effort — a networking/technology portability drag — not a controls-governance or compliance-evidence imbalance in F008's dimension.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response states a technology/networking migration task with no fact about controls portability or an imbalance between azure and gcp in compliance governance; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response describes technical firewall-rule migration and security testing, but does not establish provider-specific compliance governance, audit evidence, control artefacts, or a controls capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the NSX rules 'carry the security posture' and need rewriting, re-testing and security sign-off before cutover. That is a controls fact: controls written in one provider's vocabulary, which both targets lack and must re-implement and re-validate. This is an imbalance against the current estate, so NOT LINKED is wrong.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The response states firewall-rule rewriting effort (technology/networking), not controls written in one provider's vocabulary nor an imbalance across targets; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that hundreds of NSX security-group/tag firewall rules carry the workload’s security posture and require security sign-off after target reimplementation, which is a provider-specific controls-portability imbalance against the targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The firewall rules are the security controls, written in NSX vocabulary, and they 'carry the security posture'. They must be rewritten and re-tested with security sign-off on every target, which is a controls-portability drag. Calling it purely technology is wrong, so it should be linked.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The answer describes firewall-rule rewriting as a networking/technology portability effort with security sign-off, not controls written in a provider's control vocabulary or an evidence imbalance across targets; NOT LINKED is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response states networking-rule translation, validation, and security sign-off, but does not establish provider-specific controls governance, compliance evidence, or a controls capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rules 'carry the security posture' and are written in NSX's own vocabulary. They need rewriting, re-testing and security sign-off on the targets, so this is a controls-portability fact, not only technology. Every target lacks it, so not linking is wrong.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The response states networking firewall-rule rework, not controls governance/evidence chains written in a provider's control vocabulary; NOT LINKED with an accurate reason is correct.
    - [us.openai.gpt-5.6-terra] PASS: The response describes technology-level firewall-rule translation and security sign-off, but does not state provider-specific controls governance, compliance artefacts, audit evidence, or a controls capability imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer does state controls facts. The NSX rules 'carry the security posture' and are written in NSX's own vocabulary. Each must be rewritten, re-tested and given security sign-off before cutover. That is a controls-portability drag against both targets, so it should be LINKED.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The dominant fact is rewriting firewall rules in the target's networking model — a technology/networking migration task; the response states no compliance-governance/control-vocabulary imbalance (only a 'security sign-off' validation step), so NOT LINKED is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The response explicitly describes hundreds of security controls carrying the estate's security posture in NSX-specific groups and tags, requiring control rewriting, re-testing, and security sign-off on targets; this supports a controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states that the rules 'carry the security posture' and need re-testing and security sign-off. That is a controls fact: hundreds of controls written in NSX's vocabulary that every target lacks. Calling it purely technology and not linking is wrong.

---
