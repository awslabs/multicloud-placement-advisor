# Analysis Eval — Factors (readiness)

**Generated**: 2026-11-25T10:34:55.840352+00:00  
**Gate model**: `us.anthropic.claude-sonnet-4-6`  
**Judge panel**: us.anthropic.claude-opus-4-8, us.openai.gpt-5.6-terra, us.anthropic.claude-sonnet-5-5  
**Runs per scenario (N)**: 5  
**Commit**: `0ac0feac`  

> Every analysis-AI decision is tested twice: guardrails (mechanical, every live run) and decision quality (blind judge panel, majority per run, then fail-fraction across runs → PASS ≤20% fail / FAIL ≥70% / CHECK between). A disputed run (tie or no verdict) is not counted. A non-live run is a failure.

[Back to the overview](consolidated_report.md)

## Per-test predominance (column totals)

| Stage | Test | Band | Pass% | Judged runs |
|---|---|---|---|---|
| Factors (readiness) | Factor tier justified | **PASS** | 90% | 2491 |
| Factors (readiness) | Factor value justified | **PASS** | 91% | 2491 |
| Factors (readiness) | Reasoning faithful | **PASS** | 94% | 2491 |

## Factors (readiness) — per-answer grid (band + pass% across N runs)

| Scenario / unit | Factor tier justified | Factor value justified | Reasoning faithful | **Row** |
|---|---|---|---|---|
| aws-gcp-azure-concentration-risk/DPQ_D002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_G006->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-gcp-azure-concentration-risk/DPQ_O003->F003 | PASS 80% | PASS 80% | PASS 80% | **PASS 80%** |
| aws-locked-legacy-migration/DPQ_D003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D007->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D009->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_D009->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G002->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| aws-locked-legacy-migration/DPQ_G003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G005->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_G006->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O001->F003 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| aws-locked-legacy-migration/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O002->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O003->F003 | FAIL 0% | FAIL 0% | FAIL 20% | **FAIL 7%** |
| aws-locked-legacy-migration/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/DPQ_O005->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ001->F001 | CHECK 40% | CHECK 60% | PASS 100% | **CHECK 67%** |
| aws-locked-legacy-migration/WCQ001->F007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ002->F002 | CHECK 40% | PASS 80% | CHECK 40% | **CHECK 53%** |
| aws-locked-legacy-migration/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ003->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ004->F001 | CHECK 60% | PASS 80% | PASS 100% | **PASS 80%** |
| aws-locked-legacy-migration/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ005->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ005->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006->F003 | CHECK 60% | CHECK 60% | PASS 100% | **CHECK 73%** |
| aws-locked-legacy-migration/WCQ006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ006->F008 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| aws-locked-legacy-migration/WCQ007->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ007->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ007->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ008->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ008->F004 | FAIL 0% | FAIL 0% | FAIL 0% | **FAIL 0%** |
| aws-locked-legacy-migration/WCQ008->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ010->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| aws-locked-legacy-migration/WCQ010->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_C001->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D001->F001 | FAIL 0% | FAIL 25% | CHECK 50% | **FAIL 25%** |
| azure-regulatory-mandate/DPQ_D001->F006 | CHECK 75% | CHECK 75% | PASS 100% | **PASS 83%** |
| azure-regulatory-mandate/DPQ_D001->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D007->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_D012->F007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G001->F005 | CHECK 50% | PASS 100% | CHECK 50% | **CHECK 67%** |
| azure-regulatory-mandate/DPQ_G002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G002->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G003->F006 | CHECK 50% | CHECK 50% | PASS 100% | **CHECK 67%** |
| azure-regulatory-mandate/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_G006->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O001->F003 | FAIL 0% | FAIL 25% | PASS 100% | **CHECK 42%** |
| azure-regulatory-mandate/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O002->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O003->F003 | CHECK 75% | CHECK 75% | CHECK 75% | **CHECK 75%** |
| azure-regulatory-mandate/DPQ_O003->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O004->F006 | CHECK 75% | CHECK 75% | CHECK 75% | **CHECK 75%** |
| azure-regulatory-mandate/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/DPQ_O005->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ001->F007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ002->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ006->F002 | PASS 100% | PASS 100% | CHECK 75% | **PASS 92%** |
| azure-regulatory-mandate/WCQ006->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ006->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ008->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| azure-regulatory-mandate/WCQ008->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_G001->F001 | FAIL 0% | CHECK 40% | FAIL 20% | **FAIL 20%** |
| best-of-breed-manufacturing/DPQ_G001->F003 | PASS 100% | CHECK 67% | FAIL 0% | **CHECK 56%** |
| best-of-breed-manufacturing/DPQ_G001->F005 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| best-of-breed-manufacturing/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| best-of-breed-manufacturing/DPQ_O005->F008 | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| claims-sql-estate-ea-renewal/DPQ_C001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C001->F003 | PASS 100% | PASS 100% | CHECK 75% | **PASS 92%** |
| claims-sql-estate-ea-renewal/DPQ_C001->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_C007->F003 | CHECK 60% | PASS 80% | CHECK 60% | **CHECK 67%** |
| claims-sql-estate-ea-renewal/DPQ_G001->F001 | CHECK 60% | PASS 80% | PASS 100% | **PASS 80%** |
| claims-sql-estate-ea-renewal/DPQ_G001->F003 | FAIL 0% | FAIL 0% | FAIL 0% | **FAIL 0%** |
| claims-sql-estate-ea-renewal/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G004->F001 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| claims-sql-estate-ea-renewal/DPQ_G004->F002 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| claims-sql-estate-ea-renewal/DPQ_G004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_G005->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/DPQ_O005->F003 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| claims-sql-estate-ea-renewal/DPQ_O005->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| claims-sql-estate-ea-renewal/WCQ010->F001 | FAIL 20% | PASS 80% | PASS 100% | **CHECK 67%** |
| claims-sql-estate-ea-renewal/WCQ010->F003 | FAIL 25% | CHECK 50% | CHECK 50% | **CHECK 42%** |
| cost-arbitrage-portable/DPQ_C007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cost-driven-multi-commit/DPQ_G001->F005 | PASS 80% | PASS 100% | CHECK 60% | **PASS 80%** |
| cross-cloud-analytics-split/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| cross-cloud-analytics-split/DPQ_G006->F005 | FAIL 0% | CHECK 40% | CHECK 60% | **CHECK 33%** |
| dc-exit-microsoft-estate/DPQ_C001->F001 | FAIL 0% | FAIL 0% | CHECK 60% | **FAIL 20%** |
| dc-exit-microsoft-estate/DPQ_C001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C001->F006 | FAIL 0% | FAIL 0% | CHECK 60% | **FAIL 20%** |
| dc-exit-microsoft-estate/DPQ_C002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_C002->F003 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| dc-exit-microsoft-estate/DPQ_C002->F006 | PASS 80% | PASS 80% | PASS 80% | **PASS 80%** |
| dc-exit-microsoft-estate/DPQ_C002->F007 | CHECK 40% | CHECK 40% | FAIL 20% | **CHECK 33%** |
| dc-exit-microsoft-estate/DPQ_C007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_G001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| dc-exit-microsoft-estate/DPQ_G001->F005 | CHECK 60% | PASS 80% | PASS 100% | **PASS 80%** |
| dc-exit-microsoft-estate/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| dc-exit-microsoft-estate/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| dc-exit-microsoft-estate/DPQ_O004->F003 | PASS 100% | PASS 100% | CHECK 67% | **PASS 89%** |
| dc-exit-microsoft-estate/DPQ_O004->F006 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| dc-exit-microsoft-estate/DPQ_O004->F008 | CHECK 60% | CHECK 60% | PASS 80% | **CHECK 67%** |
| dc-exit-microsoft-estate/DPQ_O005->F003 | CHECK 60% | PASS 80% | PASS 100% | **PASS 80%** |
| dc-exit-microsoft-estate/WCQ002->F001 | FAIL 0% | FAIL 20% | PASS 100% | **CHECK 40%** |
| dc-exit-microsoft-estate/WCQ002->F006 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| dc-exit-microsoft-estate/WCQ010->F001 | CHECK 40% | PASS 80% | PASS 100% | **CHECK 73%** |
| dc-exit-microsoft-estate/WCQ010->F003 | CHECK 40% | PASS 100% | CHECK 60% | **CHECK 67%** |
| gcp-ml-data-gravity/DPQ_D004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_D006->F006 | PASS 100% | FAIL 0% | PASS 100% | **CHECK 67%** |
| gcp-ml-data-gravity/DPQ_D006->F007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G002->F005 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| gcp-ml-data-gravity/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G003->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G003->F006 | PASS 100% | PASS 100% | CHECK 40% | **PASS 80%** |
| gcp-ml-data-gravity/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| gcp-ml-data-gravity/DPQ_G004->F006 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| gcp-ml-data-gravity/DPQ_G005->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_G006->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O002->F003 | CHECK 60% | CHECK 60% | PASS 100% | **CHECK 73%** |
| gcp-ml-data-gravity/DPQ_O002->F008 | FAIL 0% | FAIL 0% | PASS 100% | **CHECK 33%** |
| gcp-ml-data-gravity/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O003->F003 | FAIL 20% | CHECK 40% | PASS 100% | **CHECK 53%** |
| gcp-ml-data-gravity/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/DPQ_O005->F008 | FAIL 20% | CHECK 40% | PASS 80% | **CHECK 47%** |
| gcp-ml-data-gravity/WCQ001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ001->F007 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ002->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ003->F002 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| gcp-ml-data-gravity/WCQ003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ005->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ005->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ006->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ008->F001 | CHECK 40% | CHECK 60% | PASS 100% | **CHECK 67%** |
| gcp-ml-data-gravity/WCQ008->F003 | PASS 100% | PASS 80% | PASS 80% | **PASS 87%** |
| gcp-ml-data-gravity/WCQ008->F006 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| gcp-ml-data-gravity/WCQ010->F001 | FAIL 0% | FAIL 0% | PASS 100% | **CHECK 33%** |
| gcp-ml-data-gravity/WCQ010->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| gcp-ml-data-gravity/WCQ010->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_D006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G001->F005 | PASS 100% | PASS 100% | FAIL 0% | **CHECK 67%** |
| hybrid-on-prem-aws/DPQ_G002->F005 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| hybrid-on-prem-aws/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G003->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_G005->F005 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| hybrid-on-prem-aws/DPQ_G006->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O002->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O003->F003 | FAIL 0% | FAIL 0% | CHECK 60% | **FAIL 20%** |
| hybrid-on-prem-aws/DPQ_O003->F008 | FAIL 0% | FAIL 0% | FAIL 0% | **FAIL 0%** |
| hybrid-on-prem-aws/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/DPQ_O005->F008 | PASS 80% | CHECK 40% | PASS 100% | **CHECK 73%** |
| hybrid-on-prem-aws/WCQ001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ001->F007 | CHECK 75% | FAIL 25% | CHECK 75% | **CHECK 58%** |
| hybrid-on-prem-aws/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ002->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ003->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ004->F006 | CHECK 40% | CHECK 60% | PASS 100% | **CHECK 67%** |
| hybrid-on-prem-aws/WCQ005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ005->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ005->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ007->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ007->F003 | CHECK 60% | PASS 80% | PASS 80% | **CHECK 73%** |
| hybrid-on-prem-aws/WCQ007->F006 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| hybrid-on-prem-aws/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ008->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ008->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| hybrid-on-prem-aws/WCQ010->F001 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| hybrid-on-prem-aws/WCQ010->F004 | FAIL 0% | CHECK 33% | CHECK 33% | **FAIL 22%** |
| mainframe-channels-lease-exit/DPQ_C007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D001->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D001->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D009->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_D009->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_G004->F006 | FAIL 20% | CHECK 40% | PASS 80% | **CHECK 47%** |
| mainframe-channels-lease-exit/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/DPQ_O001->F004 | PASS 100% | FAIL 20% | PASS 100% | **CHECK 73%** |
| mainframe-channels-lease-exit/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ005->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ009->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| mainframe-channels-lease-exit/WCQ009->F006 | PASS 100% | CHECK 40% | PASS 100% | **PASS 80%** |
| media-analytics-colo-exit/DPQ_C007->F003 | CHECK 60% | PASS 100% | PASS 100% | **PASS 87%** |
| media-analytics-colo-exit/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G003->F005 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| media-analytics-colo-exit/DPQ_G003->F006 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| media-analytics-colo-exit/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G004->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_G006->F005 | CHECK 50% | PASS 100% | PASS 100% | **PASS 83%** |
| media-analytics-colo-exit/DPQ_O001->F003 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| media-analytics-colo-exit/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| media-analytics-colo-exit/WCQ009->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-azure-compliance/DPQ_O005->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_G002->F005 | FAIL 20% | CHECK 40% | PASS 100% | **CHECK 53%** |
| migrate-to-gcp-analytics/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| migrate-to-gcp-analytics/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_C001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_C001->F003 | CHECK 60% | PASS 100% | CHECK 60% | **CHECK 73%** |
| on-prem-legacy-migration/DPQ_C001->F006 | PASS 100% | CHECK 60% | PASS 100% | **PASS 87%** |
| on-prem-legacy-migration/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| on-prem-legacy-migration/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_G004->F005 | FAIL 0% | FAIL 0% | PASS 100% | **CHECK 33%** |
| on-prem-legacy-migration/DPQ_G004->F006 | FAIL 0% | FAIL 0% | PASS 100% | **CHECK 33%** |
| on-prem-legacy-migration/DPQ_G006->F005 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| on-prem-legacy-migration/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O003->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ001->F001 | FAIL 0% | FAIL 20% | PASS 100% | **CHECK 40%** |
| on-prem-legacy-migration/WCQ001->F007 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| on-prem-legacy-migration/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ007->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ008->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ008->F006 | FAIL 0% | FAIL 0% | FAIL 25% | **FAIL 8%** |
| on-prem-legacy-migration/WCQ010->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| on-prem-legacy-migration/WCQ010->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_C007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_D002->F003 | PASS 100% | CHECK 60% | PASS 100% | **PASS 87%** |
| payments-dora-exit-plan/DPQ_G001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| payments-dora-exit-plan/WCQ008->F006 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| post-merger-analytics-consolidation/DPQ_C007->F003 | FAIL 0% | CHECK 33% | PASS 100% | **CHECK 44%** |
| post-merger-analytics-consolidation/DPQ_G001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G001->F003 | FAIL 0% | FAIL 0% | CHECK 50% | **FAIL 17%** |
| post-merger-analytics-consolidation/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_G003->F006 | CHECK 50% | CHECK 75% | PASS 100% | **CHECK 75%** |
| post-merger-analytics-consolidation/DPQ_O001->F003 | PASS 80% | PASS 80% | PASS 80% | **PASS 80%** |
| post-merger-analytics-consolidation/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/DPQ_O005->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ003->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ007->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ007->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-analytics-consolidation/WCQ007->F004 | CHECK 67% | PASS 100% | CHECK 67% | **CHECK 78%** |
| post-merger-analytics-consolidation/WCQ007->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_G005->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O001->F003 | CHECK 40% | PASS 80% | PASS 100% | **CHECK 73%** |
| post-merger-aws-azure/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| post-merger-aws-azure/DPQ_O005->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D001->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D001->F008 | FAIL 0% | FAIL 0% | FAIL 0% | **FAIL 0%** |
| public-sector-sovereign-case-management/DPQ_D009->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_D009->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G002->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| public-sector-sovereign-case-management/WCQ006->F002 | FAIL 0% | PASS 80% | PASS 100% | **CHECK 60%** |
| public-sector-sovereign-case-management/WCQ006->F006 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| regulated-bank-concentration-exit/DPQ_D002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G003->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_G003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O001->F003 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| resilience-active-active/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O002->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| resilience-active-active/DPQ_O005->F008 | PASS 80% | PASS 80% | PASS 80% | **PASS 80%** |
| resilience-active-active/WCQ006->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G001->F003 | PASS 100% | PASS 100% | FAIL 20% | **CHECK 73%** |
| retail-personalisation-on-bigquery/DPQ_G001->F005 | PASS 100% | PASS 100% | CHECK 60% | **PASS 87%** |
| retail-personalisation-on-bigquery/DPQ_G003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G005->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_G006->F005 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| retail-personalisation-on-bigquery/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ003->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| retail-personalisation-on-bigquery/WCQ008->F003 | FAIL 0% | CHECK 40% | FAIL 0% | **FAIL 13%** |
| retail-personalisation-on-bigquery/WCQ008->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_C007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G001->F001 | FAIL 20% | CHECK 60% | PASS 100% | **CHECK 60%** |
| shadow-it-loyalty-platform/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O001->F003 | CHECK 60% | CHECK 60% | PASS 80% | **CHECK 67%** |
| shadow-it-loyalty-platform/DPQ_O001->F004 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| shadow-it-loyalty-platform/DPQ_O002->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O004->F006 | PASS 100% | CHECK 60% | PASS 100% | **PASS 87%** |
| shadow-it-loyalty-platform/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ001->F001 | CHECK 60% | CHECK 60% | PASS 100% | **CHECK 73%** |
| shadow-it-loyalty-platform/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ002->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ003->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ003->F006 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| shadow-it-loyalty-platform/WCQ006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ006->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| shadow-it-loyalty-platform/WCQ008->F003 | FAIL 0% | FAIL 0% | CHECK 60% | **FAIL 20%** |
| shadow-it-loyalty-platform/WCQ008->F006 | FAIL 0% | FAIL 20% | PASS 100% | **CHECK 40%** |
| single-provider-skills-gap/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O002->F003 | PASS 100% | PASS 80% | PASS 100% | **PASS 93%** |
| single-provider-skills-gap/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O003->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| single-provider-skills-gap/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_C007->F003 | CHECK 75% | CHECK 75% | CHECK 50% | **CHECK 67%** |
| vendor-lockin-escape/DPQ_D003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D009->F006 | PASS 80% | PASS 100% | PASS 100% | **PASS 93%** |
| vendor-lockin-escape/DPQ_D009->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D012->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_D012->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G001->F005 | PASS 100% | PASS 100% | CHECK 40% | **PASS 80%** |
| vendor-lockin-escape/DPQ_G002->F005 | PASS 80% | PASS 100% | PASS 80% | **PASS 87%** |
| vendor-lockin-escape/DPQ_G004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_G006->F005 | CHECK 60% | PASS 80% | PASS 100% | **PASS 80%** |
| vendor-lockin-escape/DPQ_O001->F003 | CHECK 40% | PASS 80% | PASS 100% | **CHECK 73%** |
| vendor-lockin-escape/DPQ_O001->F004 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| vendor-lockin-escape/DPQ_O002->F003 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| vendor-lockin-escape/DPQ_O002->F008 | CHECK 50% | CHECK 50% | PASS 100% | **CHECK 67%** |
| vendor-lockin-escape/DPQ_O003->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O003->F003 | FAIL 0% | FAIL 20% | CHECK 60% | **FAIL 27%** |
| vendor-lockin-escape/DPQ_O003->F008 | FAIL 0% | FAIL 0% | FAIL 0% | **FAIL 0%** |
| vendor-lockin-escape/DPQ_O004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O004->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/DPQ_O005->F008 | FAIL 20% | FAIL 20% | PASS 100% | **CHECK 47%** |
| vendor-lockin-escape/WCQ001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ002->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ002->F002 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| vendor-lockin-escape/WCQ002->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ003->F001 | CHECK 40% | PASS 80% | PASS 100% | **CHECK 73%** |
| vendor-lockin-escape/WCQ003->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ003->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ004->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ004->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ005->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ005->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006->F002 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006->F003 | FAIL 20% | FAIL 20% | CHECK 40% | **FAIL 27%** |
| vendor-lockin-escape/WCQ006->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ006->F008 | PASS 80% | PASS 80% | PASS 100% | **PASS 87%** |
| vendor-lockin-escape/WCQ007->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ007->F003 | PASS 80% | PASS 80% | CHECK 60% | **CHECK 73%** |
| vendor-lockin-escape/WCQ007->F004 | FAIL 0% | FAIL 0% | FAIL 0% | **FAIL 0%** |
| vendor-lockin-escape/WCQ007->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vendor-lockin-escape/WCQ008->F003 | FAIL 20% | FAIL 20% | FAIL 20% | **FAIL 20%** |
| vendor-lockin-escape/WCQ008->F006 | PASS 100% | PASS 100% | PASS 80% | **PASS 93%** |
| vendor-lockin-escape/WCQ010->F003 | CHECK 60% | CHECK 60% | CHECK 60% | **CHECK 60%** |
| vendor-lockin-escape/WCQ010->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C001->F003 | CHECK 40% | CHECK 60% | PASS 100% | **CHECK 67%** |
| vmware-renewal-dc-exit/DPQ_C001->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_C007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D004->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D009->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_D009->F008 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_G001->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_G001->F005 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O001->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O001->F004 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/DPQ_O005->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ004->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ004->F002 | CHECK 60% | PASS 80% | PASS 100% | **PASS 80%** |
| vmware-renewal-dc-exit/WCQ005->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ005->F002 | FAIL 20% | CHECK 60% | PASS 100% | **CHECK 60%** |
| vmware-renewal-dc-exit/WCQ005->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ007->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ007->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ007->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ008->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ008->F003 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ008->F006 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ009->F001 | PASS 100% | PASS 100% | PASS 100% | **PASS 100%** |
| vmware-renewal-dc-exit/WCQ009->F006 | PASS 100% | PASS 80% | FAIL 20% | **CHECK 67%** |
| **Column total** | **PASS 90%** | **PASS 91%** | **PASS 94%** | — |

## Guardrails (mechanical, every live run) — runs with a violation / live runs

| Scenario | Factors: tier valid | Factors: value in band | Factors: sign kept | Factors: rationale within hard limit | Factors: every pair AI-sized |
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

## Drift from the oracle band vs the judges' verdict (per scenario)

EXPECTED is whether the scenario's band matches its oracle.md (code); JUDGES is this stage's pooled verdict for the scenario. A miss the judges PASS is a TEST QUALITY issue: the oracle or the scoring maths, not this stage's AI.

| CLASS | SCENARIOS |
|---|---|
| WORKING | 25 |
| STAGE FAILURE | 0 |
| TEST QUALITY: ORACLE OR SCORING | 0 |
| TEST QUALITY: CRITERIA | 0 |
| MIXED | 2 |

| SCENARIO | BAND MATCHES ORACLE | JUDGES | CLASS |
|---|---|---|---|
| cross-cloud-analytics-split | YES | CHECK | **MIXED** |
| dc-exit-microsoft-estate | YES | CHECK | **MIXED** |

## Diagnostic dossiers (one per non-PASS cell)

### DOSSIER — Factors (readiness) — Reasoning faithful — aws-locked-legacy-migration/DPQ_O003->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU keeps a big internal library of CloudFormation modules and reusable stack templates — networking, compute, security baselines, data-pipeline patterns — and all 12 engineers use them. They have got years of deployment know-how baked in using CloudFormation-native bits like nested stacks, custom resources and macros, all tied to the provider's resource schemas, so none of it would carry over to another provider — the modules would have to be written again."}]}
**AI for F003:** tier Large, value 8.0 — AWS has a BU-wide CloudFormation module library with nested stacks and custom resources tied to provider schemas while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale labels a CloudFormation module library as 'entire deployment governance' — the answer states reusable code/templates, not organisational governance process, a mischaracterisation of the stated fact.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes a BU CloudFormation module library, not the entire deployment governance or a confirmed absence of any portable equivalent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts 'entire deployment governance in provider-native tooling with no portable equivalent'. The response never states this; it is the Large tier's own wording presented as a fact about the workload.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites AWS's own words, correctly notes Azure/GCP not selected, and infers the from-scratch rebuild reasonably from 'none would carry over'.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says a library of modules and templates must be rewritten, but does not state that the entire IaC/deployment process or deployment governance must be rebuilt from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims the 'entire IaC/deployment process must be rebuilt from scratch'. The response only says the modules would be rewritten. It also credits the response with the Large row's 'entire deployment governance' wording.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'entire deployment governance in provider-native tooling', a fact the answer does not state — it describes reusable IaC modules, not deployment governance.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes an internal CloudFormation module library and deployment know-how, but does not state that the entire deployment governance is in provider-native tooling.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'entire deployment governance in provider-native tooling', which is the Large row's wording. The response never mentions governance, approval workflows or multi-account orchestration; it mentions only modules, templates and know-how.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes are from the aws entry and the response, and azure/gcp are correctly identified as not selected.
    - [us.openai.gpt-5.6-terra] PASS: AWS's provider-tied CloudFormation library and the need to write modules again are stated, and Azure and GCP being unselected supports that those targets lack the specified accelerators.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words come from the AWS entry. The note that Azure and GCP were not selected is correct. The need to rewrite the IaC baseline is a fair inference from 'none of it would carry over'.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites AWS's words and correctly notes Azure and GCP not selected, comparing targets as required for a cross-provider factor.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes a reusable CloudFormation library, but does not state that AWS has the entire deployment governance in provider-native tooling or that such a complete organisational apparatus lacks a portable equivalent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale cites 'entire deployment governance in provider-native tooling with no portable equivalent', which is the tier description's wording. The response only describes module libraries and templates, with no mention of governance, approval workflows or multi-account orchestration. It also treats Azure and GCP being unselected as a stated fact about their processes.

---

### DOSSIER — Factors (readiness) — Factor tier justified — aws-locked-legacy-migration/DPQ_O003->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU keeps a big internal library of CloudFormation modules and reusable stack templates — networking, compute, security baselines, data-pipeline patterns — and all 12 engineers use them. They have got years of deployment know-how baked in using CloudFormation-native bits like nested stacks, custom resources and macros, all tied to the provider's resource schemas, so none of it would carry over to another provider — the modules would have to be written again."}]}
**AI for F003:** tier Large, value 8.0 — AWS has a BU-wide CloudFormation module library with nested stacks and custom resources tied to provider schemas while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response describes IaC/code reusable modules (technology), not the org's governance/deployment-process apparatus; F003 process rules forbid inferring a process build from a technology fact alone, so this should not support Large.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence best matches Medium: provider-specific reference patterns and reusable deployment templates must be rewritten, but it does not establish that the entire deployment-governance apparatus must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes a reusable IaC module library and deployment know-how that must be rewritten for another provider. That matches Medium's 'reference-architecture templates ... must be rewritten', not a net-new governance layer built from scratch (Large). Azure and GCP being unselected raises placement within Medium but does not change the tier.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: A broad, provider-native IaC/deployment library with no portable equivalent, absent entirely on unselected Azure/GCP, plausibly matches Large (build from scratch); Medium is adjacent and fits roughly equally.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports a provider-shaped template/tooling capability needing bounded rewrite, which fits Medium; it does not establish a net-new parallel organisational governance or deployment apparatus required for Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the reusable modules and templates must be rewritten, which is the Medium example of provider templates that must be rewritten. It does not describe building a parallel governance, FinOps or landing-zone layer from scratch, so Large over-reads it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only IaC/reusable-code (technology) tied to AWS; rewriting provider templates is Medium, not a net-new organisational governance layer (Large), and F003 forbids inferring a process gap from technology alone.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports provider-shaped reference templates and deployment tooling needing adaptation, which is Medium; it does not establish a net-new parallel organisational governance layer required for Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes reusable IaC modules and templates that must be rewritten for another provider. That matches Medium (provider reference templates and constructs that must be rewritten), not a net-new parallel governance apparatus. The response states no governance, approval workflow or FinOps layer.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: BU-wide deployment module library used by all 12 engineers, wired to AWS with two targets lacking any equivalent, fits Large's 'BU built around one provider / IaC standards with no portable equivalent'.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports a Medium provider-shaped deployment-tooling gap: the reference templates and modules need rewriting, but it does not establish that a whole parallel governance, FinOps, or organisational foundation layer must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes provider-specific reusable templates and stack modules that must be rewritten. This matches Medium's 'provider reference-architecture templates and solution constructs ... must be rewritten' better than Large. It states no governance, FinOps or landing-zone apparatus that would have to be built from scratch.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide CloudFormation-native deployment tooling with no portable equivalent and both Azure/GCP lacking it entirely supports Large; Medium adjacent but Large is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports substantial adaptation of provider-shaped reference templates and reusable deployment tooling, which is Medium; it does not establish that the entire deployment-governance apparatus must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes reusable IaC modules and templates, which are provider-shaped tooling that must be rewritten. That is Medium (reference-architecture templates that must be rewritten), not a net-new parallel governance, FinOps or deployment apparatus. Large overstates it.

---

### DOSSIER — Factors (readiness) — Factor value justified — aws-locked-legacy-migration/DPQ_O003->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU keeps a big internal library of CloudFormation modules and reusable stack templates — networking, compute, security baselines, data-pipeline patterns — and all 12 engineers use them. They have got years of deployment know-how baked in using CloudFormation-native bits like nested stacks, custom resources and macros, all tied to the provider's resource schemas, so none of it would carry over to another provider — the modules would have to be written again."}]}
**AI for F003:** tier Large, value 8.0 — AWS has a BU-wide CloudFormation module library with nested stacks and custom resources tied to provider schemas while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: If Large were accepted, value 8 is mid-band (7-10) consistent with 'middle' placement; value placement itself is internally sensible.
    - [us.openai.gpt-5.6-terra] FAIL: The stated provider-shaped template library supports a Medium-band placement, so Large-band value 8 is materially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 is in the Large band. The evidence fits Medium, about 5-6, so 8 is 2 or more points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS capability is deep and organisation-wide (whole BU, all 12 engineers, multiple domains) while Azure/GCP have none; value 9 is a sensible high/middle placement in Large 7-10.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 places the evidence near the top of Large, but the stated reusable CloudFormation library and templates support at most upper-Medium adaptation effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 is out of range for the Medium I judge fits (4-6). Even within Large, 9 is not 'middle' placement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 9 (high Large) is 4+ points above the correct Medium placement (~5) the IaC-rewrite evidence supports.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 is high Large, whereas the stated reusable-template and provider-native tooling gap would sit in the Medium band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 with high placement in Large claims nearly every element of the Large row. The evidence is a bounded template rewrite, so it sits at Medium or at most the bottom of Large, which makes 9 far too high.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is in the Large band (7-10), middle placement, supported by two targets lacking it entirely.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence fits the upper end of the Medium band, around 6, so Large-band value 8 is at least two points above the supported placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band. I place the evidence at Medium, roughly 5-6, so 8 is 2 or more points away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 high in Large band fits two targets lacking entirely and a deep org-wide capability used by all 12 engineers.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 places the evidence high in Large, whereas the stated template and accelerator gap is better placed near the upper part of the Medium band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 9 is high in the Large band. The correct Medium band is 4-6, so 9 is well over 2 points away.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — aws-locked-legacy-migration/WCQ008->F004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes. Deployment is entirely AWS-native. Infrastructure is defined in CloudFormation and AWS CDK, including L3 constructs and our own custom patterns, and the pipeline runs on CodePipeline with CodeBuild. Multi-account and multi-region rollouts go through CloudFormation StackSets, and the serverless bits deploy via SAM transforms."}
**AI for F004:** tier Medium, value 5.0 — "Infrastructure is defined in CloudFormation and AWS CDK, including L3 constructs and our own custom patterns, and the pipeline runs on CodePipeline with CodeBuild" — provider-native deployment expertise with custom patterns to rebuild meets Medium 'provider-native deployment expertise that must be rebuilt', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'provider-native deployment expertise' as a fact, but the answer states tooling only, never any team expertise.
    - [us.openai.gpt-5.6-terra] FAIL: Provider-native tools and custom deployment patterns do not themselves state or reasonably establish the team's provider-native expertise or a need to rebuild it.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts 'provider-native deployment expertise ... to rebuild', but the answer says nothing about team expertise. This is a skills claim drawn from technology alone.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — aws-locked-legacy-migration/WCQ008->F004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes. Deployment is entirely AWS-native. Infrastructure is defined in CloudFormation and AWS CDK, including L3 constructs and our own custom patterns, and the pipeline runs on CodePipeline with CodeBuild. Multi-account and multi-region rollouts go through CloudFormation StackSets, and the serverless bits deploy via SAM transforms."}
**AI for F004:** tier Medium, value 5.0 — "Infrastructure is defined in CloudFormation and AWS CDK, including L3 constructs and our own custom patterns, and the pipeline runs on CodePipeline with CodeBuild" — provider-native deployment expertise with custom patterns to rebuild meets Medium 'provider-native deployment expertise that must be rebuilt', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology facts; F004 forbids inferring a skills gap from technology alone, so Medium rests on a forbidden technology-to-people inference.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes technology and deployment tooling only; it provides no team-expertise, operating-experience, training, or skills facts from which a cross-provider people imbalance can be scored.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only technology (CloudFormation, CDK, CodePipeline) and nothing about team skills or experience. A skills gap cannot be inferred from technology alone, so the lowest tier or no link applies, not Medium.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — aws-locked-legacy-migration/WCQ008->F004 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes. Deployment is entirely AWS-native. Infrastructure is defined in CloudFormation and AWS CDK, including L3 constructs and our own custom patterns, and the pipeline runs on CodePipeline with CodeBuild. Multi-account and multi-region rollouts go through CloudFormation StackSets, and the serverless bits deploy via SAM transforms."}
**AI for F004:** tier Medium, value 5.0 — "Infrastructure is defined in CloudFormation and AWS CDK, including L3 constructs and our own custom patterns, and the pipeline runs on CodePipeline with CodeBuild" — provider-native deployment expertise with custom patterns to rebuild meets Medium 'provider-native deployment expertise that must be rebuilt', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No people-dimension fact supports any Medium value; the tier itself is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: Without evidence of any team skills gap, the Medium band has no supported placement, so value 5 is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium 5 is two or more points above where the evidence sits. With no people facts stated, Small (1-3) is the ceiling.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — azure-regulatory-mandate/DPQ_D001->F001 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "HITRUST CSF certification is required by our insurer contracts, and the specific services this workload depends on here — Azure Healthcare APIs, FHIR integrations, and Blob Storage for medical imaging — are within this provider's HITRUST-certified scope, with the HITRUST CSF inheritance package built on it. Moving the workload would mean re-verifying service-level HITRUST scope on the target and rebuilding that compliance evidence from scratch. No law forces this provider; it is where the certified implementation currently sits."}]}
**AI for F001:** tier Medium, value 5.0 — "re-verifying service-level HITRUST scope on the target and rebuilding that compliance evidence from scratch" meets Medium bounded adaptation needing a test/audit cycle; one bounded project, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The drag is re-verifying HITRUST scope and rebuilding compliance evidence — a controls/audit effort, not the workload's own technology (code, data model, identity, networking) being rewritten; no core modification is stated, so Small fits better than Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes compliance-scope re-verification and evidence rebuilding, not workload code, architecture, data model, integration, identity, networking, or compute modification required by F001.
    - [us.anthropic.claude-sonnet-5-5] PASS: Re-verifying service-level HITRUST scope and rebuilding evidence is a bounded project needing an audit cycle, which fits Medium. Small (a review with no architectural change) is an adjacent tier that fits about as well.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response explicitly states 'No law forces this provider', denying the certification/sovereign barrier the AI relied on; the drag is compliance-evidence rebuild, not a core code/architecture rewrite, so Large is wrong for F001's technology dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes re-verifying HITRUST scope and rebuilding compliance evidence, not core workload code, architecture, or a certification barrier that prevents deployment elsewhere.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no legal or physical bar on running elsewhere ('No law forces this provider'), and no code or architecture rewrite. It describes re-verifying HITRUST scope and rebuilding evidence, which is a bounded, audit-type adaptation (Medium at most), so Large overstates it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response describes HITRUST scope re-verification and compliance-evidence rebuilding — a controls/compliance drag, not modification of the workload's own code, data model, networking or identity; F001 counts technology modification effort, which the response barely states, so Small (not Medium) fits.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes re-verification and rebuilding compliance evidence, not modification of the workload's code, architecture, integrations, data model, identity, networking, or compute.
    - [us.anthropic.claude-sonnet-5-5] PASS: Re-verifying service-level HITRUST scope and rebuilding evidence is a bounded adaptation with an audit cycle, which fits Medium. The response states no core rewrite and no bar on running elsewhere, so Large is not supported.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response explicitly says 'No law forces this provider' and describes re-verifying scope and rebuilding evidence — a bounded, engineerable adaptation (Medium), not a barrier that voids deployment (Large/ceiling).
    - [us.openai.gpt-5.6-terra] FAIL: The response describes re-verification and rebuilding compliance evidence, not a core workload rewrite or a certification barrier that prevents deployment elsewhere.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no code, data-model or architecture rewrite and no bar on running elsewhere. It says moving means re-verifying HITRUST scope and rebuilding compliance evidence, and that no law forces the provider. That is at most a small modification effort, not Large.

---

### DOSSIER — Factors (readiness) — Factor value justified — azure-regulatory-mandate/DPQ_D001->F001 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 1):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "HITRUST CSF certification is required by our insurer contracts, and the specific services this workload depends on here — Azure Healthcare APIs, FHIR integrations, and Blob Storage for medical imaging — are within this provider's HITRUST-certified scope, with the HITRUST CSF inheritance package built on it. Moving the workload would mean re-verifying service-level HITRUST scope on the target and rebuilding that compliance evidence from scratch. No law forces this provider; it is where the certified implementation currently sits."}]}
**AI for F001:** tier Large, value 7.0 — "HITRUST CSF certification is required by our insurer contracts" with inheritance package built on Azure services, requiring "rebuilding that compliance evidence from scratch", meets Large sovereign/accreditation mandate, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is middle of the Medium band (4-6), consistent with the chosen tier.
    - [us.openai.gpt-5.6-terra] PASS: If treated as a bounded validation project, value 5 is a reasonable middle placement in the Medium band.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 is the middle of Medium 4-6, which matches a single bounded adaptation.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 sits in the Large band, but the correct tier is far lower (Small/Medium), so the value is in the wrong band entirely.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 7 presumes at least a low Large portability drag, but the stated compliance-evidence work does not support the Large modification effort band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 7 sits at the bottom of Large. The evidence fits Medium (about 4-5), so the value is 2 or more points away.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: If the tier should be Small, value 5 sits in the wrong band; even granting Medium, the evidence for F001's own technology dimension is thin and the placement overstated.
    - [us.openai.gpt-5.6-terra] FAIL: A midpoint Medium value is unsupported because the response does not establish an F001 workload-modification adaptation project.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 sits in the middle of the Medium band (4-6), which matches the evidence.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 8 sits in the Large band; the evidence supports Medium (4-6), so the value is in the wrong band entirely.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 places the evidence well into Large, but the stated facts do not establish a Large portability modification effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 sits in the Large band, while the evidence supports Small or at most low Medium (about 1-4). That is far from 8.

---

### DOSSIER — Factors (readiness) — Factor tier justified — azure-regulatory-mandate/DPQ_O001->F003 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "8 healthcare cloud specialists certified here; expertise is spread across the team with no key-person concentration or deep production troubleshooting dependency on any single individual."}]}
**AI for F003:** tier Large, value 7.0 — Azure has "8 healthcare cloud specialists certified here" while AWS and GCP are not selected — no production operation on those targets implies no operating practice or runbooks there (inferred), meeting Large 'parallel governance/foundation apparatus that does not exist today', low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets (AWS, GCP) not selected implies no operating practice/runbooks there at all; inferred net-new foundation on two providers fits Large low, adjacent to Medium but defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes Azure specialist certification and that AWS and GCP lack significant experience, but does not establish that organisational governance, runbooks, or foundation tooling must be built from scratch; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only certified specialists on Azure. It says nothing about governance, landing zones, FinOps or tooling. AWS and GCP lacking operating practice is inferred, and bringing them up is bounded runbook and process adaptation, which is Medium or at most Small. Large (building a parallel apparatus from scratch) overreaches.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The only fact is 8 certified Azure specialists; inferring 'no operating practice' on AWS/GCP supports a bounded Medium process build, not a load-bearing net-new organisational layer — Large overreaches with no apparatus detail stated.
    - [us.openai.gpt-5.6-terra] PASS: Azure-only significant operational capability leaves AWS and GCP without corresponding operating practice; this supports a low-Large second-provider process gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The only fact is 8 certified Azure specialists spread across the team. Inferring that AWS and GCP have no operating practice does not show a from-scratch, load-bearing governance build-out, which is what Large needs. The effort fits Medium (bounded, structured) or Small better.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: No skills on AWS/GCP plausibly implies no operating practice/runbooks there; building a parallel foundation on two unselected targets fits Large, and the inference is flagged as inferred.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes Azure certifications and an absence of selected significant capability on AWS and GCP, but does not establish a missing parallel governance, FinOps, deployment, or foundation apparatus required for Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives only a skills fact (8 certified specialists on Azure) and says nothing about governance, landing zones, FinOps or pipelines. Inferring that AWS and GCP lack operating practice supports a bounded, structured effort (Medium), not a net-new load-bearing organisational layer (Large).
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: No skills/production on AWS/GCP plausibly implies no operating practice exists there at all, a net-new org layer — Large fits (adjacent Medium also defensible); inference is flagged.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes Azure certifications and a skills imbalance, but does not establish a missing parallel governance, foundation, FinOps, or process apparatus that would support Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives only a people fact: 8 certified specialists on Azure, with AWS and GCP not selected. At most that implies no operating practice or runbooks on two targets, which is a bounded stand-up effort (Medium, or Small). The response states no provider-native governance layer or net-new build, so Large is an overreach.

---

### DOSSIER — Factors (readiness) — Factor value justified — azure-regulatory-mandate/DPQ_O001->F003 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "8 healthcare cloud specialists certified here; expertise is spread across the team with no key-person concentration or deep production troubleshooting dependency on any single individual."}]}
**AI for F003:** tier Large, value 7.0 — Azure has "8 healthcare cloud specialists certified here" while AWS and GCP are not selected — no production operation on those targets implies no operating practice or runbooks there (inferred), meeting Large 'parallel governance/foundation apparatus that does not exist today', low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 7 is the bottom of the Large band (7-10), matching the 'low in the tier' placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence is more consistent with a mid-range Medium adaptation gap than a Large-band value of 7, placing the value at least two points above the supported strength.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 7 is the bottom of Large. For the Medium tier I would choose, with only an inferred process gap, I would place the value around 4-5. A 7 is 2 or more points away.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 7 is the low edge of the Large band matching the 'low in tier' placement; placement within band is internally consistent.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 is appropriately at the low end of Large because two targets lack the capability, but no detailed governance or tooling apparatus is described.
    - [us.anthropic.claude-sonnet-5-5] PASS: 7 is the lowest value in Large and matches the AI's own 'low' placement. The tier is the problem, not the value within it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Large band 7-10; both targets lack it entirely (stronger), so 8 in the upper-middle sits sensibly within the band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 materially overstates the process/tooling evidence, which does not show a deep or organisation-wide process layer needing a Large-scale rebuild.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band. The evidence fits Medium (about 4-6), so 8 is 2 or more points above a Medium placement.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack it entirely is a stronger condition; value 8 sits in the middle/upper of the Large band (7-10), consistent placement.
    - [us.openai.gpt-5.6-terra] FAIL: Value 8 places the evidence solidly within Large, while the stated certification/skills evidence does not substantiate a Large process-and-tooling build-out.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band. For the Medium tier I would choose about 4-5, so 8 is 3 or more points away.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — best-of-breed-manufacturing/DPQ_G001->F001 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The predictive-maintenance ML reads 18 months of sensor telemetry — about 400TB — that already lives in BigQuery, along with the feature store and training datasets. It's not just touched at retraining: the feature pipelines, model-monitoring and scoring jobs hit BigQuery all day, and we've got dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables. Retraining runs several times a week straight against BigQuery."}]}
**AI for F001:** tier Large, value 8.0 — "dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables" and "feature pipelines, model-monitoring and scoring jobs hit BigQuery all day" meets Large core datastore with embedded logic woven into application code, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'embedded logic woven into application code' which the answer does not state — the answer describes governance tags and jobs querying BigQuery, not procedural logic in code.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states frequent BigQuery access and governance policies, but does not state that datastore logic is embedded or woven into application code as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the response. The 'woven into application code' link is an overreach, but it is a mild inference and not an invented fact.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'embedded logic woven into application code' which the answer does not state; it states jobs hit BigQuery, not embedded procedural logic.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale treats the datastore as having embedded logic woven into application code, which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words (pipelines hitting BigQuery all day, policy tags, row-level policies, retraining against BigQuery) are in the answer. The 'embedded logic woven into application code' phrase is tier wording, which overreaches slightly but is not a concrete fabrication.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'constructs woven into application logic', which the response never states; naming BigQuery states only use (3.8).
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that provider-specific constructs are embedded or woven into application logic; it states catalog, policy, and access-policy use over BigQuery tables.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words (catalog entries, policy tags, row-level policies, jobs hitting BigQuery all day) are all in the answer. The 'woven into application logic' framing is a stretch but is an interpretation, not a fabricated fact.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts data model 'woven into application code', which the answer does not state and is not a reasonable inference from catalog/policy tags.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states frequent BigQuery access and governance metadata, but does not state that the data model is woven into application code.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted catalog, policy-tag and daily-usage facts are in the answer. Calling them 'woven into application code' is a stretch but a plausible inference.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted words are in the gcp entry; the woven-into-code claim is a reasonable inference from all-day pipeline hits and governance constructs.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims provider-specific constructs are woven into application code, but the answer does not state embedded constructs, application-code coupling, or a required rewrite.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the answer. Calling them provider-specific constructs is a reasonable inference. The 'woven into application code' wording is borrowed from the tier row and overreaches, but it is not a concrete fabricated fact.

---

### DOSSIER — Factors (readiness) — Factor tier justified — best-of-breed-manufacturing/DPQ_G001->F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The predictive-maintenance ML reads 18 months of sensor telemetry — about 400TB — that already lives in BigQuery, along with the feature store and training datasets. It's not just touched at retraining: the feature pipelines, model-monitoring and scoring jobs hit BigQuery all day, and we've got dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables. Retraining runs several times a week straight against BigQuery."}]}
**AI for F001:** tier Large, value 8.0 — "dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables" and "feature pipelines, model-monitoring and scoring jobs hit BigQuery all day" meets Large core datastore with embedded logic woven into application code, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states BigQuery datasets, catalog entries, policy tags and ML jobs hitting it, but no embedded procedural logic woven into application code or core-logic rewrite; this is at most Medium (API/policy-translation work), not Large core-datastore-rewrite.
    - [us.openai.gpt-5.6-terra] FAIL: The answer shows a heavily used datastore, but does not state embedded procedural logic, a provider-specific data model, or a core architectural rewrite; Medium adaptation is better supported than Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says pipelines, monitoring and scoring jobs use BigQuery, plus catalog entries, policy tags and row-level policies. That is a bounded retarget and policy-translation effort, which fits Medium. It does not state procedural logic embedded in application code or a rebuilt data model, so Large is not supported.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: BigQuery is load-bearing, hit by pipelines/scoring/monitoring/retraining all day; Large (or high-Medium) is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: Frequent BigQuery use establishes data dependence, but not that core logic, data model, or architecture must be rebuilt as required for Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states heavy BigQuery use plus catalog entries, policy tags and row-level policies. It does not state embedded procedural logic or a rebuild of core logic, so Large is not supported. This reads as a bounded retarget-and-validate effort, which is Medium.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states use of BigQuery and jobs hitting it, but no embedded procedural logic woven into application code or core rewrite; retargeting data access is Medium, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: Frequent BigQuery use and associated policies show a load-bearing data dependency, but do not establish that core application logic or architecture must be rebuilt, as Large requires.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states BigQuery access from pipelines and jobs, plus catalog entries, policy tags and row-level policies. It states no embedded procedural logic or rewrite of the core data model, so the facts fit a bounded retarget-and-validate effort (Medium) better than a core rebuild (Large).
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: A provider-managed datastore with all-day feature/scoring pipeline coupling plausibly supports Large or adjacent Medium; the tier fits about as well as my pick.
    - [us.openai.gpt-5.6-terra] FAIL: Frequent BigQuery use makes the datastore load-bearing, but the answer does not state that core logic, code, or the data model must be rebuilt; Medium bounded retargeting fits better than Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response names BigQuery plus catalog entries, policy tags and row-level policies, but states no embedded procedural logic or rebuilt data model. That is policy translation and retargeting, which fits Medium better than Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Daily pipeline/scoring dependency on BigQuery plus embedded governance supports a load-bearing coupling; Large fits about as well as Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes a heavily used BigQuery datastore and access policies, but does not state that core logic, data model, or architecture must be rebuilt; Large is not supported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says pipelines, monitoring and scoring jobs read BigQuery and that catalog entries, policy tags and row-level policies exist. That points to retargeting data access and translating policies, which is a bounded Medium adaptation. It does not state a rebuild of the core data model or logic, nor procedural logic embedded in code, so Large is not supported.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — best-of-breed-manufacturing/DPQ_G001->F003 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The predictive-maintenance ML reads 18 months of sensor telemetry — about 400TB — that already lives in BigQuery, along with the feature store and training datasets. It's not just touched at retraining: the feature pipelines, model-monitoring and scoring jobs hit BigQuery all day, and we've got dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables. Retraining runs several times a week straight against BigQuery."}]}
**AI for F003:** tier Medium, value 6.0 — GCP has '400TB … already lives in BigQuery … feature pipelines, model-monitoring and scoring jobs hit BigQuery all day' while AWS and Azure are not selected — two targets lack migration-programme practice for this dataset, meeting Medium 'large co-located dataset … migration-programme practice that exists for one provider only', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'migration-programme practice that exists for one provider only' as a fact, but the answer states only technology facts and no organisational process, and does not flag this as inferred.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that GCP has migration-programme practice or that AWS and Azure lack it; it only states that data is hosted and accessed in BigQuery.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'two targets lack migration-programme practice'. The response states no process or practice facts. The unselected AWS and Azure entries only mean they lack the data, which is not a process fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: All cited facts (BigQuery, 400TB, all-day jobs) are in the GCP entry; AWS/Azure correctly stated as not selected.
    - [us.openai.gpt-5.6-terra] FAIL: The answer never states that GCP has co-located-data migration practice or that AWS and Azure lack such practice; it only states that GCP hosts and is frequently accessed for the data.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says AWS and Azure lack any co-located-data migration practice. That rests only on 'not selected' for a data-access question, so it is not a process fact the answer states, and the rationale does not mark it as inferred.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale compares GCP's stated BigQuery facts against unselected AWS/Azure using the answer's own words.
    - [us.openai.gpt-5.6-terra] FAIL: AWS and Azure being unselected establishes only that they lack the question's frequent hosted-data access, not that they lack migration-programme practice.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says AWS and Azure lack 'migration-programme practice', which the answer never states. It reads unselected targets as lacking process practice, though they only lack the data access the question asks about.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Reasoning faithful — claims-sql-estate-ea-renewal/DPQ_G001->F003 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The claims transactional database is about 12 TB of SQL Server running on self-managed Amazon EC2 instances with synchronous replication to a standby in a second Availability Zone, and the associated document-imaging object store holds roughly 45 TB in S3 with lifecycle tiering from Standard to Infrequent Access to Glacier and cross-region replication to a DR region. Ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints, so relocating the data would mean rebuilding the tiering and replication configuration and rewiring those pipelines. The volume sits in the tens of terabytes rather than petabyte scale, and there is no continuously querying analytics warehouse layered on top, so the pull is substantial coordination and rework rather than an economically prohibitive move."}]}
**AI for F003:** tier Medium, value 4.0 — AWS has "ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints" requiring rebuild and rewiring; Azure is not selected — one target needs material bounded pipeline and replication rework, meeting Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts a technology fact (pipelines hardcode S3 paths) as organisational process/tooling rework, an inference not supported in F003's dimension.
    - [us.openai.gpt-5.6-terra] PASS: AWS's hardcoded paths and required rebuild/rewiring are stated, and Azure is indeed not selected; the rationale does not fabricate a concrete workload fact, though it applies those facts to the wrong factor.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale infers that Azure needs 'material bounded pipeline and replication rework' as a process drag, but the answer states no process or tooling facts. It applies a technology fact to a process factor and treats Azure's non-selection as a process gap.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS pipeline/process facts are from the AWS entry, Azure's absence is a stated No, and the inference of AWS-only process is attributed correctly.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that migration-programme process exists only for AWS; it only describes AWS data configuration and pipelines.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims migration-programme process exists only for AWS. The response never states this. It also treats Azure's non-selection as a process gap, though the question asks about data, not process.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale asserts a provider-shaped organisational process needing adaptation, inferred from technology facts alone, which the answer does not state about process/tooling.
    - [us.openai.gpt-5.6-terra] FAIL: Azure being unselected means it lacks the question's data-access characteristic, not that it lacks any organisational process, and the AWS statements do not establish a process capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says Azure 'lacks any such process' and that hardcoded pipelines are a provider-shaped process. The answer states no process facts; it describes technology and gives no Azure entry that says anything about process.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale infers 'process rework on AWS' from a technology fact (pipeline rewiring), which is not stated as a process/tooling fact in the response.
    - [us.openai.gpt-5.6-terra] FAIL: Azure being unselected only establishes it lacks the question's data-access condition; it does not establish Azure has no organisational process capability or that AWS's technical pipeline work is process rework.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale invents 'process rework on AWS vs. nothing on Azure'. The answer says nothing about processes on either provider, and Azure's non-selection does not show a process gap on a data-access question.

---

### DOSSIER — Factors (readiness) — Factor tier justified — claims-sql-estate-ea-renewal/DPQ_G001->F003 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The claims transactional database is about 12 TB of SQL Server running on self-managed Amazon EC2 instances with synchronous replication to a standby in a second Availability Zone, and the associated document-imaging object store holds roughly 45 TB in S3 with lifecycle tiering from Standard to Infrequent Access to Glacier and cross-region replication to a DR region. Ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints, so relocating the data would mean rebuilding the tiering and replication configuration and rewiring those pipelines. The volume sits in the tens of terabytes rather than petabyte scale, and there is no continuously querying analytics warehouse layered on top, so the pull is substantial coordination and rework rather than an economically prohibitive move."}]}
**AI for F003:** tier Medium, value 4.0 — AWS has "ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints" requiring rebuild and rewiring; Azure is not selected — one target needs material bounded pipeline and replication rework, meeting Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The tier rests on pipeline/S3 technology facts, not an organisational process/tooling imbalance; F003 is process-dominant and a process gap cannot be inferred from technology alone.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload data, storage configuration, and pipeline rewiring, not organisational governance, FinOps, deployment processes, or process tooling; Azure being unselected for data access does not establish a process maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only technology and data facts (hardcoded paths, tiering, replication). It states no organisational process, tooling or experience gap on Azure, and Azure's unselected status says nothing about processes here. The link should be invalid or at most Small; Medium is not supported.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has migration-programme-shaped pipelines/process while Azure is not selected (No), matching the Medium example of migration-programme practice existing for one provider only.
    - [us.openai.gpt-5.6-terra] FAIL: The response states workload technology configuration, not organizational governance, FinOps, deployment, or operating processes; technology facts alone cannot establish a cross-provider process gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only data volume, tiering and hardcoded pipeline paths. It says nothing about organisational process, tooling or multicloud practice on any target. At most a weak Small fits, so Medium is not supported.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Medium rests on inferring an organisational process gap from purely technology facts (hardcoded pipelines, S3 paths, replication); the response states no process/tooling fact, and a technology fact alone cannot establish a process imbalance.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes workload technology and data migration rework, not organisational processes or tooling on either target, so no cross-provider process imbalance is established.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only technology facts (data volumes, hardcoded paths, replication) and nothing about organisational process, tooling or governance on either target. A process gap cannot be inferred from technology alone, so at most the lowest tier fits, not Medium.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states only technology facts (hardcoded pipelines, replication config); F003 forbids inferring an org process/tooling gap from technology alone, so no supported process imbalance exists for Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload technology and data relocation work, not an organisational process or tooling capability imbalance between AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology and data facts: hardcoded paths, tiering, replication and volume. It states no organisational process, tooling or experience gap on any target. Azure's absence is a 'No' to a data question, not a process imbalance, so Medium is unsupported and the lowest tier or no link applies.

---

### DOSSIER — Factors (readiness) — Factor value justified — claims-sql-estate-ea-renewal/DPQ_G001->F003 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The claims transactional database is about 12 TB of SQL Server running on self-managed Amazon EC2 instances with synchronous replication to a standby in a second Availability Zone, and the associated document-imaging object store holds roughly 45 TB in S3 with lifecycle tiering from Standard to Infrequent Access to Glacier and cross-region replication to a DR region. Ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints, so relocating the data would mean rebuilding the tiering and replication configuration and rewiring those pipelines. The volume sits in the tens of terabytes rather than petabyte scale, and there is no continuously querying analytics warehouse layered on top, so the pull is substantial coordination and rework rather than an economically prohibitive move."}]}
**AI for F003:** tier Medium, value 4.0 — AWS has "ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints" requiring rebuild and rewiring; Azure is not selected — one target needs material bounded pipeline and replication rework, meeting Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: If Medium were accepted, value 4 sits low in the 4-6 band consistent with one bounded adaptation.
    - [us.openai.gpt-5.6-terra] FAIL: No F003 process/tooling capability or cross-provider maturity gap is evidenced, so a low-Medium process-maturity value of 4 is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: There is no process evidence, so the value should be in Small (1-3) if linked at all. Value 4 is outside that band and 2 or more points from the right placement.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 sits low in the Medium band (4-6), consistent with one target lagging — a reasonable placement.
    - [us.openai.gpt-5.6-terra] FAIL: No supported F003 process imbalance is established, so a Medium-band value is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Evidence in this factor's dimension is minimal. My placement is low Small (about 1-2), so 4 is 2 or more points away.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is mid-band for Medium, consistent with the stated middle placement had the tier been valid.
    - [us.openai.gpt-5.6-terra] FAIL: There is no stated process/tooling capability gap to place within the Medium band; the response should not be linked to this factor.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium 5 is 3 or more points from a Small-band placement (about 1-2), and it rests on no stated process fact.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No org-process imbalance is established, so a value in the Medium band is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: No supported F003 process-maturity tier is established, so a middle-Medium value is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 sits in the middle of Medium. With no process evidence the value should be at most 1-2 (Small), so it is 3 or more points off.

---

### DOSSIER — Factors (readiness) — Factor tier justified — claims-sql-estate-ea-renewal/WCQ010->F001 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The SQL Server Enterprise and Windows Server licences sit under a Microsoft EA with active Software Assurance, and the EA terms set which clouds we can bring them to and how cores are counted. Before any re-platform went live we'd need a formal licence compliance review to confirm BYOL rights, Software Assurance currency and per-core conversion on the target, and some legacy .NET Framework components still pin parts of the estate to Windows hosts. None of that stops a change, but it adds a licence review, procurement and change-approval cycle on top of the technical work — weeks to a few months running alongside."}
**AI for F001:** tier Medium, value 4.0 — "a formal licence compliance review to confirm BYOL rights, Software Assurance currency and per-core conversion" meets Medium "bounded adaptation project you must work through and validate", low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Licence review plus .NET-Windows pinning and a procurement/change cycle sit between Small (review, no redesign) and Medium (bounded adaptation); Medium-low is defensible as adjacent.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes a licence review and Windows-host constraint for parts of the estate, but no bounded technical retargeting project requiring validation; this fits Small more closely.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes a licence compliance review (BYOL, Software Assurance, per-core conversion) and says none of it stops a change. That matches the Small example 'licence review with no architectural change'. The .NET Framework hosts are a minor point, so Medium is a stretch.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response describes a licence compliance review with no architectural redesign and states the change is not barred, matching Small's 'licence review with no redesign' example.
    - [us.openai.gpt-5.6-terra] PASS: The stated licence review, BYOL confirmation and per-core conversion are procedural review work with no stated workload redesign or core re-platforming.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response gives a licence compliance review with no redesign, and says 'None of that stops a change'. That matches Small. The .NET Framework pinning to Windows hosts is not a stated rewrite, so Medium or Large is not supported.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response's core fact is a licence compliance review with no redesign, which the Small tier lists explicitly ('a copyleft/licence review with no architectural change'); the answer says none of it stops the change, so Small fits clearly better than Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes a licence/compliance review and administrative approval cycle with no stated redesign or validation project; this fits Small procedural effort better than Medium adaptation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says none of the licensing or Windows-host pinning stops a change and describes only a licence compliance review. That matches the Small example 'a copyleft/licence review with no architectural change'. No code or architecture modification is stated, so Medium overstates the modification effort.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Licence review with validation of BYOL/SA/per-core on target is borderline Small/Medium; Medium is a defensible adjacent fit given the confirm-on-target validation step.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing review, procurement and approval work, with no stated workload retargeting or validation project; this fits Small procedural/review effort better than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says licence terms don't stop a change and the legacy .NET components only pin parts of the estate to Windows hosts. The stated work is a licence review plus procurement and change-approval, which is a Small 'licence review with no architectural change'. The AI's Medium (bounded adaptation with validation) overstates it.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The .NET pinning to Windows hosts implies retargeting work (Medium bounded adaptation); Small (licence review) also fits, so adjacent Medium-low is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes a licence/compliance review and Windows-host constraint, but no bounded workload retargeting or adaptation project; this best fits Small procedural review effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes a licence compliance review, procurement and change-approval cycle, and says 'None of that stops a change'. That matches the Small example 'a copyleft/licence review with no architectural change'. The .NET Framework pin to Windows hosts implies no stated code adaptation, so Medium (a bounded adaptation project with validation) overstates the drag.

---

### DOSSIER — Factors (readiness) — Factor tier justified — claims-sql-estate-ea-renewal/WCQ010->F003 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The SQL Server Enterprise and Windows Server licences sit under a Microsoft EA with active Software Assurance, and the EA terms set which clouds we can bring them to and how cores are counted. Before any re-platform went live we'd need a formal licence compliance review to confirm BYOL rights, Software Assurance currency and per-core conversion on the target, and some legacy .NET Framework components still pin parts of the estate to Windows hosts. None of that stops a change, but it adds a licence review, procurement and change-approval cycle on top of the technical work — weeks to a few months running alongside."}
**AI for F003:** tier Medium, value 4.0 — WCQ010 states a BYOL/licence-compliance review and procurement cycle needed before any re-platform; secondary from DPQ_C001: 'we'd enrol them in the Hybrid Benefit programme, re-procure the managed-service tier...redo the core-counting' — single-provider licence restriction with no cross-provider FinOps/procurement practice meets C32 Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states a general licence/BYOL/procurement review tied to no target; a routine procurement/paperwork review fits F003 Small, and no process imbalance between aws and azure is actually established for Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The workload-level answer does not state a process or tooling capability tied to one target or current provider, so it establishes no cross-target process imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The licence review plus procurement and change-approval cycle, running weeks to months, fits Medium (compliance re-assessment with approval gating). Small (routine paperwork) is arguable, so Medium low is acceptable.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Licence/BYOL restriction plus a procurement and change-approval cycle is a provider-shaped process needing bounded adaptation, matching Medium; adjacent Small also plausible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a general licence-review and procurement process but does not establish an imbalance in organisational process or tooling between AWS and Azure, as required for this cross-provider factor.
    - [us.anthropic.claude-sonnet-5-5] PASS: The licence review, procurement and change-approval cycle running weeks to months sits between Small (routine procurement paperwork, several reviews) and Medium (an approval gate adding months). Small arguably fits slightly better, but Medium is an acceptable adjacent tier.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: A licence/procurement/change-approval review is administrative paperwork with nothing to rebuild, matching Small ('routine procurement/support-agreement paperwork'); no net-new process build or material process adaptation is stated, so Medium overstates the effort.
    - [us.openai.gpt-5.6-terra] FAIL: No provider-specific process capability is stated for either target, so the response does not establish the required cross-target process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response describes a licence review, procurement and change-approval cycle running weeks to a few months. This resembles the Medium examples of a change-advisory gate and a single-provider BYOL restriction needing process adaptation. Small is arguable, but Medium fits at least as well.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No imbalance between targets aws and azure is established; the EA/licence process is tied to no specific target, so no cross-provider process gap supports Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The workload-level answer does not tie a process or tooling capability to either target provider, so it establishes no cross-target process imbalance to size as Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response states a licence review, procurement and change-approval cycle taking weeks to a few months. This matches the Medium examples of a compliance re-assessment with change-advisory gating and a BYOL restriction. Small (routine paperwork) is a close alternative, so Medium is acceptable.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — cross-cloud-analytics-split/DPQ_G006->F005 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The raw operational data comes off the production application and lands continuously in an S3 data lake — roughly 60TB a month of new event data, with about two years retained — and the analytics pipeline here queries that lake continuously in place through the provider's managed query service before curating it into the warehouse. The pattern is standard and could be rebuilt elsewhere, but it runs through those managed services rather than a simple file transfer."}]}
**AI for F005:** tier Medium, value 5.0 — "roughly 60TB a month of new event data, with about two years retained" queried continuously in place meets Medium material bounded friction from data volume needing planned migration, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 60TB/month retained ~2 years is ~1.4PB actively growing in S3 — petabyte-scale actively-growing volume matches Large better than Medium's tens-to-hundreds of TB.
    - [us.openai.gpt-5.6-terra] FAIL: Two years of retained data growing by roughly 60TB monthly is petabyte-scale and actively growing, fitting Large data-mass drag better than Medium's tens-to-hundreds-of-TB bounded migration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: About 60TB a month with about two years retained is roughly 1.4PB, and the data keeps growing and is queried continuously in place. That is petabyte-scale and actively growing, which fits the Large example better than Medium's tens-to-hundreds of TB. The note that the pattern could be rebuilt elsewhere only places it low in Large.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: ~60TB/month growing fast with ~2 years retained (approaching PB-scale, actively growing) queried continuously in place supports Large or at least Medium, not Small's 'well below tens-to-hundreds of TB'.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes roughly 1.44PB retained, 60TB monthly growth, and continuous in-place analytics consumption, which fits Large data-mass and co-location drag rather than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: About 60TB a month retained for two years is roughly 1.4PB of actively growing data in S3, queried continuously in place. That matches Large (petabyte-scale, growing, heavy egress). It is at least Medium, never Small.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: ~60TB/month retained two years is hundreds-of-TB to low-PB; Medium (tens-to-hundreds of TB, bounded friction) fits well and Large is adjacent but the response states no weeks-long transfer or heavy egress, so Medium is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: 60TB of new data monthly with two years retained implies roughly petabyte-scale, actively growing data that better matches Large data-mass friction than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 60TB a month with about two years retained is roughly 1.4PB, found by one-step arithmetic. The data is actively growing, sits in S3, and is queried continuously in place. That matches the Large example (petabyte-scale, growing, heavy egress) better than Medium's tens-to-hundreds of TB. The mitigating note that the pattern could be rebuilt elsewhere only moves placement within Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 60TB/month retained ~2 years is well over 1PB and actively growing in S3 — matching Large's 'petabyte-scale data in provider storage, actively growing', not Medium's tens-to-hundreds of TB.
    - [us.openai.gpt-5.6-terra] FAIL: Two years of 60TB monthly intake implies a petabyte-scale, actively growing retained dataset with continuously co-located analytics, fitting Large better than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: About 60TB a month retained for two years is roughly 1.4PB, actively growing and queried continuously in place. That fits the Large row (petabyte-scale, growing, weeks of transfer, heavy egress) better than Medium's tens-to-hundreds of TB.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: ~60TB/month retained two years is large ongoing volume; Medium fits the tens-to-hundreds-of-TB/replication-tiering row and is defensibly adjacent to Large given the standard rebuildable pattern.
    - [us.openai.gpt-5.6-terra] FAIL: Two years of retention at roughly 60TB of new data per month is petabyte-scale and actively growing, which fits Large data-mass drag better than Medium's tens-to-hundreds-of-TB bounded migration friction.
    - [us.anthropic.claude-sonnet-5-5] FAIL: About 60TB a month with two years retained is roughly 1.4PB, which is petabyte-scale and actively growing. That matches the Large row (weeks of transfer, heavy egress), and the continuous in-place querying adds to the pull. The 'standard pattern' note only mitigates it. Medium understates the volume.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/DPQ_C001->F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI for F001:** tier Large, value 8.0 — "the licences effectively pin the Windows estate here" and "no equivalent grant exists on the other providers" meets Large licence term that voids deployment benefit elsewhere, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states licences still work on AWS (just licence-included cost), no code/architecture rebuild — a Small admin/re-procurement step, not a Large deployment bar.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licensing, pricing, and re-procurement steps, not a core workload rewrite or a bar on deployment; this is at most Small procedural portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The licences still work on AWS (licence-included pricing), so nothing bars or voids deployment elsewhere. The effort is licence re-procurement and billing, not a rebuild of the workload's code, data model or compute. That fits Small, or at most Medium, not Large.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: AWS entry states licences still work and migration just means paying a higher bill and re-procuring — a cost/admin adjustment, Small, not a Large 'prohibits deployment elsewhere' bar.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that Windows can still run on AWS using licence-included pricing, so this is a licensing/procurement adjustment rather than a Large portability barrier requiring core workload rebuild or prohibiting deployment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The licences do not void or prohibit deployment elsewhere. The AWS entry says 'The licences still work here', with Licence Mobility for SQL Server and licence-included Windows. The effort is re-procurement and metering, which is Small at most Medium, not a Large rebuild or barrier.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response says licences still work on AWS at higher cost (no deployment bar, no code/architecture rebuild); Large needs a term that prohibits/voids deployment elsewhere — this is a Small licence/procurement adjustment.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says Windows can still move using licence-included pricing, so it establishes cost and procurement effects rather than a Large portability barrier requiring workload architecture or logic to be rebuilt.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Large needs a licence term that bars or voids running elsewhere. The AWS entry says 'The licences still work here', and the cost is a licence-included bill plus re-procurement, not a rewrite. No code, data model or architecture change is stated, so Small or at most Medium fits better.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response says licences 'still work here' and migration 'just means paying the licence-included Windows bill' — a cost/re-procurement step, not a prohibition or core rebuild; this is Small, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states Windows can still run on AWS using licence-included pricing and SQL can be re-procured through Licence Mobility; it does not establish a core workload rebuild or a prohibition on deployment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AWS entry says 'The licences still work here' and only the cost changes, so no licence term bars or voids deployment elsewhere. Little of the workload's code or architecture must change, so this is Small at most (a licence or procurement step), not Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer says licences still work on AWS (just licence-included pricing), so no term bars deployment; this is a licence-count/pricing adjustment = Small, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says Windows can still run on AWS using licence-included pricing, so it establishes licensing cost and re-procurement rather than a prohibition or core workload rebuild required for Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Large needs a rewrite or a licence term that bars deployment elsewhere. The AWS entry says 'The licences still work here' and the Windows estate only moves to licence-included pricing. The effort is procurement and cost, with no code or architecture change, so Small or at most Medium fits.

---

### DOSSIER — Factors (readiness) — Factor value justified — dc-exit-microsoft-estate/DPQ_C001->F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI for F001:** tier Large, value 8.0 — "the licences effectively pin the Windows estate here" and "no equivalent grant exists on the other providers" meets Large licence term that voids deployment benefit elsewhere, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in Large; evidence supports Small (1-3), far outside and in the opposite region of the scale.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 is in the Large band, whereas the stated administrative licensing changes would sit near the Small band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the middle of Large. The evidence supports Small or low Medium (about 2-4), so the value is 2 or more points too high.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band; the facts support Small (1-3), far more than 2 points and in the wrong tier entirely.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports at most a Small procedural or commercial adjustment, so value 8 is far above a sensible placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the middle of the Large band. A sensible placement is about 2-5 in Small or Medium, so this is well over 2 points away.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in Large band; the correct tier is Small, so the value lands far outside the evidence-supported placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 is unsupported because the evidence does not establish a Large modification-effort drag for F001.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits mid-Large. The evidence supports Small, roughly 1-3, so the value is far from a sensible placement.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band; correct tier Small has band 1-3, so the value is far from where evidence sits.
    - [us.openai.gpt-5.6-terra] FAIL: An 8 is a middle-to-high Large placement, but the stated licensing and procurement steps do not support a Large portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 is far above the Small band (1-3) where the evidence sits, so it is well off any sensible placement.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in Large band; correct tier is Small (1-3), so value is far from where evidence sits.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 is far above the supportable placement because the stated impact is a licensing and pricing adjustment, not a Large portability barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band. The facts support Small or low Medium (about 2-4), so 8 is far off.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/DPQ_C001->F006 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI for F006:** tier Large, value 8.0 — "The licences effectively pin the Windows estate here" because "only Azure Hybrid Benefit preserves the existing SA investment" and "no equivalent grant exists on the other providers" meets a licence exclusivity that bars running elsewhere at cost-equivalence, middle in Large.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Dependency is a licensing/commercial cost on commercial software the targets run, with licences working elsewhere — a Small BYOL/licence-count adjustment, not Large exclusivity barring deployment.
    - [us.openai.gpt-5.6-terra] FAIL: The licences still work on AWS with licence-included pricing, so the answer does not show a provider-exclusive service dependency or licence term barring operation elsewhere; it supports at most Small licensing adjustment drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the licences work elsewhere, with licence-included capacity at a higher cost on AWS and the other providers. The Azure Hybrid Benefit coupling is commercial and licence-related, closer to Medium or Small than to a licence exclusivity that bars running elsewhere (Large).
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states licences still work on AWS at higher cost (licence-included) — a BYOL/per-core cost adjustment matching Small, not a Large exclusivity that bars running elsewhere.
    - [us.openai.gpt-5.6-terra] FAIL: Azure Hybrid Benefit is a provider-specific licensing-cost advantage, but the estate can still operate on other providers with licence-included capacity; it does not establish a Large proprietary service dependency or absolute exclusivity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Azure Hybrid Benefit is a provider-specific licensing grant, but the other targets offer licence-included Windows and Licence Mobility for SQL Server. This is a commercial or licensing adjustment, Small to Medium, with no load-bearing service to rebuild and no exclusivity barring other providers.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Licences work on AWS at higher cost (not barred); this is a commercial BYOL/per-vCPU licence adjustment (Small), not a Large BYOL exclusivity that forbids running elsewhere or a load-bearing service to re-author.
    - [us.openai.gpt-5.6-terra] FAIL: Azure Hybrid Benefit is a provider-specific licensing advantage, but the answer expressly says the estate can run elsewhere on licence-included capacity, so it does not establish a Large exclusive service or licence barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Large needs exclusivity that bars running elsewhere or a rebuilt service layer. The answer says Windows moves to licence-included pricing on AWS and the licences still work there. The dependency is a licensing and pricing adjustment, which fits Small or Medium rather than Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: SQL Server/Windows run on both providers and licences 'still work here'; the gap is a per-core/BYOL cost adjustment, which is Small, not a Large exclusivity that bars running elsewhere.
    - [us.openai.gpt-5.6-terra] FAIL: Azure Hybrid Benefit is a provider-specific commercial grant, but the answer says Windows can still run on AWS with licence-included pricing, so it does not establish a Large exclusivity that bars running elsewhere.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Windows moves to licence-included capacity on AWS and the licences still work there, so no exclusivity bars running elsewhere. The dependency is a licensing or cost adjustment, which is Small to Medium, not Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states licences work on AWS via licence-included pricing, so there is no exclusivity barring running elsewhere; this is a BYOL/licence-count adjustment = Small, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly says the licences still work on AWS under licence-included pricing, so it does not support Large licence exclusivity barring operation elsewhere; at most it supports a licensing adjustment or re-procurement path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The licences are not barred elsewhere: SQL Server mobility works on AWS and Windows moves to licence-included pricing. This is closer to a licence-count or billing adjustment (Small) or a bounded re-procurement (Medium) than a licence that prohibits deployment on any alternative.

---

### DOSSIER — Factors (readiness) — Factor value justified — dc-exit-microsoft-estate/DPQ_C001->F006 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI for F006:** tier Large, value 8.0 — "The licences effectively pin the Windows estate here" because "only Azure Hybrid Benefit preserves the existing SA investment" and "no equivalent grant exists on the other providers" meets a licence exclusivity that bars running elsewhere at cost-equivalence, middle in Large.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 is in Large; evidence supports Small (1-3), far from and opposite the correct placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 substantially overstates the administrative licensing and pricing changes described, which fit the Small band rather than Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 in Large is too high. A Medium placement would be about 4-6, so 8 is 2 or more points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 is in Large band; the stated facts (cost-only, deployment still possible) support Small, two tiers away.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 is not justified where the stated issue is a licensing and metering adjustment rather than a Large service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 in Large is far from where this evidence sits, about 2-5 in Small or Medium.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in Large; the facts support Small, so the value is in the wrong half of the scale entirely.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 materially overstates the evidence: the stated licensing conversion and pricing difference are not a Large service-dependency drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 is mid-Large, but the evidence sits in Small or Medium, so it is 2 or more points off.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 is in the Large band; correct Small band is 1-3, so it is far outside where the evidence sits.
    - [us.openai.gpt-5.6-terra] FAIL: An 8 is unsupported because the answer describes alternative licensing and re-procurement paths rather than a Large proprietary-service dependency or deployment barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 is in the Large band; the evidence supports roughly 2-5, so it is two or more points away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 is in Large band; correct tier Small (1-3), so value is multiple points away and in the wrong band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 materially overstates evidence that describes an available, albeit costlier, AWS licensing route rather than a Large exclusive-service or absolute licence barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band. The evidence supports roughly 2-5, so 8 is far off.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — dc-exit-microsoft-estate/DPQ_C002->F007 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which are only supported for BYOL (Bring Your Own License) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Bringing Windows Server and SQL Server here under BYOL runs through Azure Hybrid Benefit. It needs active Software Assurance, each licence enrolled under the benefit, and a core-based conversion from our on-premises processor licences. The estate's licences qualify, but claiming the benefit means assigning roughly 400 SQL cores under the programme and tracking usage so we don't assign more cores than we're entitled to."}]}
**AI for F007:** tier Medium, value 5.0 — "a core-based conversion from our on-premises processor licences" and "assigning roughly 400 SQL cores under the programme" meets BYOL processor-core-factor conversion forcing a deployment model change, middle in the Medium tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted phrases (core-based conversion from on-premises processor licences, ~400 SQL cores) are stated verbatim in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that the licence conversion forces a deployment-model change, as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the conversion forces a deployment model change. The answer does not say this; the wording comes from the Magnitude Test, not the response.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites the answer's 'core-based conversion' and '400 SQL cores' wording faithfully.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully quotes the core-based conversion and roughly 400 SQL cores, without inventing a hardware fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted phrases are in the response. The Medium row match is an over-reading that belongs to the tier verdict, not a fabricated fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Cites the answer's 'core-based conversion' and '400 SQL cores' wording directly.
    - [us.openai.gpt-5.6-terra] FAIL: The response states a core-based licence conversion but does not state that it forces a deployment-model change, as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the conversion forces a deployment model change. The answer states no such change, so this takes the tier description's wording as a fact about the workload.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes 'core-based conversion from our on-premises processor licences' and 'roughly 400 SQL cores', both stated in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The response states a core-based licence conversion and 400-core assignment, but does not state that this forces a deployment-model change.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims the core conversion forces a 'deployment model change'. The response never states this; the wording comes from the Magnitude Test example, not from the answer.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'forcing a deployment model change', which the answer never states — an unsupported fabrication.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims the conversion forces a deployment model change, but the answer states only a core-based licence conversion and does not state any deployment change.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the conversion forces a deployment model change, which the response never states. That wording comes from the Magnitude Test example, not from the answer.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/WCQ002->F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "About 15 percent of the back-office business rules sit in T-SQL stored procedures and SQL Agent jobs in the finance and order databases. Moving to SQL Server on any cloud keeps them working unchanged; only a move to a different database engine would require rewriting them, which is not planned."}
**AI for F001:** tier Large, value 7.0 — "15 percent of the back-office business rules sit in T-SQL stored procedures" meets the Large core-datastore embedded procedural logic criterion, but statement 2 limits scope, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states moving to SQL Server on any cloud keeps procedures working unchanged and a rewrite is not planned, so modification effort is minimal (Small), not the core rewrite Large requires.
    - [us.openai.gpt-5.6-terra] PASS: Embedded T-SQL procedures and SQL Agent jobs containing business rules would require rewriting for a database-engine move, matching a limited-scope Large rebuild case.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the T-SQL procedures and SQL Agent jobs keep working unchanged on SQL Server on any cloud, and only a different engine would force a rewrite, which is not planned. No rebuild is needed for the AWS or Azure targets, so Large is clearly wrong. Small at most fits.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states SQL Server moves to any cloud unchanged and no engine change is planned, so no core rewrite is needed; that is Small, not Large.
    - [us.openai.gpt-5.6-terra] PASS: The answer explicitly says embedded T-SQL procedures and jobs would require rewriting for a different database engine; this is a low-end Large rebuild, limited to 15 percent of business rules.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the T-SQL procedures and SQL Agent jobs keep working unchanged on SQL Server on any cloud, and a rewrite is needed only for a different engine, which is not planned. Little or no modification is needed for AWS or Azure, so Small fits and Large clearly does not.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response says the T-SQL procs keep working unchanged on SQL Server on any cloud and a rewrite only applies to an unplanned engine change, so stated facts support Small, not Large.
    - [us.openai.gpt-5.6-terra] PASS: Embedded T-SQL business rules and SQL Agent jobs require rewriting for a different engine, matching the Large rebuild shape despite covering only 15 percent of rules.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the T-SQL procedures keep working unchanged on SQL Server on any cloud, and a rewrite would only follow a database-engine change that is not planned. No rebuild is needed, so Large is not supported. At most Small fits, and only about 15% of the rules are involved.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states the procedures move to SQL Server on any cloud unchanged, needing a rewrite only for a different engine that is not planned; modification effort is minimal, supporting Small, not Large.
    - [us.openai.gpt-5.6-terra] PASS: T-SQL procedures and SQL Agent jobs contain 15 percent of business rules and would require rewriting for a different engine, fitting a limited-scope Large rebuild.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the T-SQL procedures and SQL Agent jobs keep working unchanged on SQL Server on any cloud, so moving to AWS or Azure needs no rewrite. Only a change of database engine would, and that is not planned. Large (core logic must be rebuilt) clearly overstates this; at most Small fits.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states moving to SQL Server on any cloud keeps the procedures working unchanged with no rewrite, so modification effort is Small, not Large; the AI picked Large from the strongest phrase and ignored statement 2's no-rewrite fact (3.13).
    - [us.openai.gpt-5.6-terra] PASS: T-SQL procedures contain 15 percent of business rules and would require rewriting on a different engine, matching a limited-share rebuild at the low end of Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the T-SQL logic keeps working unchanged on SQL Server on any cloud, and rewriting is needed only for a different engine, which is not planned. That is little or no modification effort for the AWS and Azure targets, so Small fits and Large does not. Only about 15% of the rules are affected.

---

### DOSSIER — Factors (readiness) — Factor value justified — dc-exit-microsoft-estate/WCQ002->F001 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "About 15 percent of the back-office business rules sit in T-SQL stored procedures and SQL Agent jobs in the finance and order databases. Moving to SQL Server on any cloud keeps them working unchanged; only a move to a different database engine would require rewriting them, which is not planned."}
**AI for F001:** tier Large, value 7.0 — "15 percent of the back-office business rules sit in T-SQL stored procedures" meets the Large core-datastore embedded procedural logic criterion, but statement 2 limits scope, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 sits in Large; the evidence supports Small, so the value is in the wrong band entirely.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 appropriately places the evidence at the low end of Large because the affected rules are explicitly limited to about 15 percent of back-office logic.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 7 is the bottom of Large. The evidence sits at the bottom of Small (about 1), so the value is far off and in the wrong tier band.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 sits in the Large band, but the facts support Small, so the value is in the wrong band for the evidence.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 is appropriately at the lower edge of Large because the rewrite applies to a limited back-office share and same-engine cloud moves work unchanged.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 7 is the bottom of the Large band. The evidence sits at the low end of Small (about 1-2), well outside 1 point of 7.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 7 is low in the Large band, but the tier itself is wrong; placement is moot given the tier error.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 is appropriately low in the Large band because the stated embedded logic is limited to 15 percent of back-office rules.
    - [us.anthropic.claude-sonnet-5-5] PASS: Judged inside the chosen Large band, 7 is the bottom of the band, which matches the weak evidence of a small share and no planned rewrite.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 sits in the Large band, but the evidence supports Small; it is far from the correct placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 is at the low end of Large, appropriately reflecting that the embedded logic covers only 15 percent of business rules.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 7 is the bottom of Large. The evidence supports roughly 1-2 in Small, so the value is far off.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 sits in Large band; the correct tier is Small (1-3), so the value is far outside where the evidence sits.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 is the low end of the Large band, appropriate because the stated rewrite affects only 15 percent of back-office rules.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 7 sits at the bottom of Large, but the evidence belongs in Small (about 1-2), so it is far outside the right band.

---

### DOSSIER — Factors (readiness) — Factor value justified — gcp-ml-data-gravity/DPQ_D006->F006 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does a provider have unique, proven solutions in a technology domain that is critical to the workload requirements?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "Vertex AI with custom containers, TPU v4 pods. The training code is written in JAX and compiled through XLA specifically for TPU v4, with custom Pallas kernels and TPU pod-slice sharding built into the models; those compiled artifacts and kernels do not run on GPUs or any other provider's accelerators, and no other cloud offers TPUs, so leaving this provider would mean rewriting and re-validating the whole training pipeline rather than just moving it."}]}
**AI for F006:** tier Large, value 10.0 — "compiled artifacts and kernels do not run on GPUs or any other provider's accelerators, and no other cloud offers TPUs, so leaving this provider would mean rewriting and re-validating the whole training pipeline" meets Large no-equivalent-exists capability that bars running elsewhere, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: No-equivalent capability requiring full rebuild places value high in Large; 10 is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 10 is unsupported because the answer does not establish an F006 proprietary-service dependency, much less an absolute no-equivalent service barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the ceiling, reserved for legal or functionally inseparable barriers. The response says the pipeline can be rewritten, and the service anchor is weak because the real dependency is the hardware. Around 7-8 fits, so 10 is 2 or more points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 'No other cloud offers TPUs' places evidence at the high end; 10 is within 1 point of that placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 10 is unsupported because the response does not establish an F006 proprietary-service dependency, much less an absolute no-equivalent service barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The ceiling is reserved for legal or functional inseparability. The answer itself says a rewrite and re-validation is possible, and the dependency is mostly silicon rather than a software service, so about 8 fits and 10 is 2 points away.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: No-equivalent capability barring running elsewhere supports high placement; 10 is within 1 of high.
    - [us.openai.gpt-5.6-terra] FAIL: A top-of-Large value is not supported for F006 because the evidence concerns accelerator exclusivity rather than a proprietary service interaction layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 10 is the ceiling, which is reserved for legal or functional inseparability. The answer says the pipeline can be rewritten, so it is engineerable at cost and the placement should be about 7-8, not 10.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: No-equivalent-exists framing with whole-pipeline rebuild supports high placement; 10 is within one point of that.
    - [us.openai.gpt-5.6-terra] FAIL: A top-of-Large value is unsupported for F006 because the response does not establish a proprietary service dependency, much less an absolute no-equivalent service barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The ceiling is reserved for dependencies that are legally or functionally inseparable. This response says the pipeline can be rewritten, and the anchor is mostly hardware rather than a software service, so I would place it around 7-8. A 10 is 2 or more points too high.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: No-equivalent-exists capability stated supports high placement; 10 within acceptable range.
    - [us.openai.gpt-5.6-terra] FAIL: A maximum Large value is unsupported for F006 because the answer does not establish a load-bearing proprietary service dependency at all.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The ceiling is reserved for legal or functionally inseparable dependencies. Here the dependency is mainly silicon, and Vertex AI use is only named. The service is re-engineerable with a rewrite, so about 7-8 fits. 10 is 2 or more points too high.

---

### DOSSIER — Factors (readiness) — Factor tier justified — gcp-ml-data-gravity/DPQ_O002->F008 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Question:** Does the workload sit within a business unit whose workloads are scoped to a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The ML engineering team sits in a platform org aligned to this provider. The BU has standardised on approved service catalogues here — Vertex AI, BigQuery, Cloud Spanner — with architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework ($3.5M/year for TPU and compute). Bringing in a second provider would mean reworking that governance and cost-management setup rather than starting over. It's really about cost and keeping one consistent way of working across the ML workloads — the BU consolidated here to get the most out of its committed spend."}]}
**AI for F008:** tier Medium, value 5.0 — GCP has "architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework" and "reworking that governance and cost-management setup" while aws and azure are not selected — governance re-architecture meets Medium 'mandates reference provider-specific implementation patterns that must be re-architected', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states governance/FinOps/cost facts (explicitly F003's dimension, excluded from F008) and nothing about security/compliance control vocabulary, so Medium controls-portability is judged on the wrong dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes governance, architectural standards, and FinOps cost management, but states no security or compliance controls, control vocabulary, audit evidence, policy artefacts, or re-attestation burden required for F008.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes architectural standards, service catalogues and FinOps chargeback. It states nothing about security or compliance controls, control artefacts or re-attestation. With almost nothing in the controls dimension, the lowest tier (Small) fits better than Medium.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — gcp-ml-data-gravity/DPQ_O002->F008 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Question:** Does the workload sit within a business unit whose workloads are scoped to a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The ML engineering team sits in a platform org aligned to this provider. The BU has standardised on approved service catalogues here — Vertex AI, BigQuery, Cloud Spanner — with architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework ($3.5M/year for TPU and compute). Bringing in a second provider would mean reworking that governance and cost-management setup rather than starting over. It's really about cost and keeping one consistent way of working across the ML workloads — the BU consolidated here to get the most out of its committed spend."}]}
**AI for F008:** tier Medium, value 5.0 — GCP has "architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework" and "reworking that governance and cost-management setup" while aws and azure are not selected — governance re-architecture meets Medium 'mandates reference provider-specific implementation patterns that must be re-architected', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within 1 point of a defensible placement inside the Medium band for the weak evidence cited.
    - [us.openai.gpt-5.6-terra] FAIL: No supported F008 controls-portability tier exists from this answer, so a middle-of-Medium value is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 is mid-Medium. Weak controls evidence would sit around 1-3 in the Small band.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — gcp-ml-data-gravity/DPQ_O003->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The team has built a lot of native tooling for this provider: a big library of Terraform modules for its resources (Vertex AI pipelines, BigQuery datasets, Cloud Spanner instances, Dataflow jobs, TPU node pools), internal Python wrapper libraries around the AI Platform and Vertex AI SDKs, and custom Cloud Build pipeline templates for ML training and deployment. All of it bakes in how the team does things — feature engineering patterns, TPU training job configs, BigQuery ML integration — and it's written straight against the provider's resource schemas and APIs. Standing up the equivalent on another provider would mean rebuilding both the IaC module library and the SDK wrappers more or less from scratch, since the Vertex AI abstractions and TPU-specific configs have no direct analogue elsewhere. The team also has Premium Support with a dedicated ML specialist team."}]}
**AI for F003:** tier Large, value 9.0 — GCP has "a big library of Terraform modules... internal Python wrapper libraries... custom Cloud Build pipeline templates" all "written straight against the provider's resource schemas and APIs" while AWS and Azure are not selected — "rebuilding both the IaC module library and the SDK wrappers more or less from scratch" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response describes workload-level IaC/SDK/pipeline tooling (a technology fact), not the organisation's deployment governance apparatus; F003 is process-dominant and a technology fact alone cannot imply an org process gap, so Large (entire deployment governance in provider-native tooling) is not supported — this should sit at most Medium or be unlinked.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes substantial provider-shaped deployment tooling for one team/workload, but not an entire organisational governance, FinOps, compliance, or foundation layer; this fits Medium bounded adaptation rather than Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes reusable Terraform modules, SDK wrappers and Cloud Build templates that must be rewritten. That matches Medium ('templates and constructs must be rewritten for the target'). It does not describe a parallel governance, FinOps or foundation apparatus built from scratch, so Large overstates it.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: GCP deployment tooling (Terraform library, Cloud Build templates) in native tooling with AWS/Azure not selected supports Large net-new build; Medium arguable but Large fits.
    - [us.openai.gpt-5.6-terra] FAIL: The answer shows provider-shaped team tooling and templates needing recreation, which fits a material Medium adaptation, not a whole parallel organisational governance or foundation layer built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes GCP-shaped IaC modules, wrapper libraries and pipeline templates that must be rewritten on another provider. That matches Medium (provider reference templates that must be rewritten). It states no governance, FinOps or landing-zone apparatus and no absence of multicloud process, so Large is overstated.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: GCP's IaC/CI-CD deployment tooling with no portable equivalent, while AWS and Azure are not selected (lack it entirely), supports a net-new deployment-apparatus build = Large; Medium is adjacent-acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: GCP's provider-native deployment tooling versus no selected AWS or Azure capability supports a substantial Medium process/tooling adaptation, but not a Large net-new entire deployment-governance apparatus.
    - [us.anthropic.claude-sonnet-5-5] PASS: Only GCP is selected, so AWS and Azure have none of the Terraform module library, wrapper libraries or Cloud Build ML pipeline templates. That is a provider-native deployment tooling gap with nothing equivalent on the other targets, which fits Large. Medium is arguable because the tooling is rewritten rather than a new governance layer, but Large is acceptable.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Terraform modules, Python wrappers and Cloud Build pipeline templates are provider-native deployment tooling (process embodied in tooling) only on gcp with aws/azure not selected, matching Large net-new build of a parallel deployment-governance layer.
    - [us.openai.gpt-5.6-terra] FAIL: GCP-only provider-shaped templates and tooling create a target imbalance, but the response does not establish that an entire load-bearing governance or organisational deployment layer must be built; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes reusable Terraform modules, SDK wrappers and Cloud Build templates that must be rewritten. That is bounded, provider-shaped tooling needing rework, which fits Medium (templates to rewrite). It does not state a missing governance, FinOps or landing-zone layer, so Large overstates it.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Provider-native deployment/CI-CD tooling (Cloud Build templates, Terraform library) with aws and azure unselected matches Large's 'deployment governance in provider-native tooling with no portable equivalent'.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports provider-shaped deployment tooling/templates requiring material adaptation, which is Medium; it does not establish an entire load-bearing deployment-governance apparatus requiring a Large net-new organisational build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response is about reusable IaC modules, SDK wrappers and Cloud Build templates that would be rewritten for a target. That matches Medium (provider reference templates that must be rewritten). It states no governance, FinOps or landing-zone apparatus, or regulatory build-out, so it does not reach Large (a net-new load-bearing organisational layer).

---

### DOSSIER — Factors (readiness) — Factor tier justified — gcp-ml-data-gravity/DPQ_O005->F008 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "This is our only provider. The foundation is a mature, deeply customised organisation hierarchy with multiple projects organised under a resource hierarchy that encodes business-unit and environment boundaries, custom Organisation Policies enforcing data residency and TPU usage controls, a hub-and-spoke VPC design with centralised egress and Private Google Access for BigQuery and Vertex AI, federated IAM using Workload Identity Federation tied to the ML engineering team's identity provider, and Dedicated Interconnect links providing private hybrid connectivity for on-premises data ingestion pipelines. Compliance evidence (SOC 2, data governance audit trails) is generated natively through Cloud Audit Logs and integrated into the organisation's GRC tooling. No equivalent foundation exists on any other provider."}]}
**AI for F008:** tier Large, value 9.0 — GCP has "compliance evidence (SOC 2, data governance audit trails) generated natively through Cloud Audit Logs and integrated into the organisation's GRC tooling" and "custom Organisation Policies enforcing data residency" while AWS and Azure are not selected — two targets lack this controls estate entirely, meets Large auditor-accepted evidence chains and provider-specific policy artefacts requiring rebuild, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Custom Org Policies enforcing residency plus SOC 2/audit evidence generated natively via Cloud Audit Logs and wired into GRC tooling, with no equivalent elsewhere, matches Large's wholesale provider-native policy artefacts and evidence chains to rebuild.
    - [us.openai.gpt-5.6-terra] PASS: Custom GCP Organisation Policies and natively generated compliance evidence, with no equivalent foundation elsewhere, support at least a substantial provider-specific controls reimplementation and reasonably fit Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states custom Organisation Policies and evidence generated through Cloud Audit Logs into GRC tooling. It does not state a wholesale provider-native rule library, auto-remediation, retention-locked evidence or regulator re-validation. This reads as Medium (provider-specific implementation patterns needing bounded re-architecture), not Large.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: GCP's custom Organisation Policies and native auditor-accepted evidence chains (SOC 2, Cloud Audit Logs in GRC) are provider-specific artefacts needing rebuild, matching the Large controls row; AWS/Azure lack them entirely.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports provider-specific custom policies and native audit evidence, but does not establish a wholesale end-to-end compliance estate requiring the ground-up Large-tier reimplementation; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states custom Organisation Policies for residency and TPU usage, SOC 2 evidence from Cloud Audit Logs, and GRC integration. It does not state a wholesale provider-native control estate, hundreds of rules, regulator-accepted evidence chains or retention-locked evidence. This fits Medium (provider-specific policy and evidence mechanisms to re-map, with bounded equivalents) better than Large.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Custom Organisation Policies enforcing residency plus native SOC 2 evidence chains via Cloud Audit Logs with no equivalent elsewhere is a wholesale provider-specific compliance estate needing ground-up re-implementation — Large.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports provider-specific custom policies and native audit evidence, but does not establish an end-to-end or wholesale compliance estate requiring ground-up reimplementation; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states SOC 2 evidence generated through Cloud Audit Logs and a couple of org policies (data residency, TPU usage). That is a bounded rework of provider-specific evidence and policy mechanisms, which is Medium. It does not state a wholesale provider-native rule library, auto-remediation or locked evidence under retention obligations, so Large is not supported.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Custom Organisation Policies and native compliance evidence (SOC 2, Cloud Audit Logs) in GCP's control vocabulary that must be rebuilt for unselected targets supports Large; Medium also plausible, so acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: Custom Organisation Policies and native audit evidence show provider-shaped controls and evidence mechanisms, but the response does not establish an end-to-end compliance estate or wholesale ground-up reimplementation required for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a few custom Organisation Policies (data residency, TPU usage) and SOC 2 evidence generated through Cloud Audit Logs and GRC tooling. It does not state wholesale provider-native control libraries, auto-remediation pipelines or locked evidence under retention. That fits Medium, with provider-specific implementations needing bounded re-mapping, better than Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Custom Org Policies and native Cloud Audit Logs evidence chains in GRC tooling would need ground-up re-implementation on targets — Large controls-portability drag.
    - [us.openai.gpt-5.6-terra] FAIL: Custom Organisation Policies and native Cloud Audit Logs evidence show provider-shaped controls, but the response does not establish an end-to-end wholesale compliance estate, extensive rule library, locked evidence retention, or regulator re-validation required for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The controls are Org Policies for data residency and TPU usage, plus Cloud Audit Logs evidence feeding GRC tooling. That is provider-native, but the response states no wholesale compliance estate, no hundreds of rules, no auto-remediation and no retention-locked evidence. The SOC 2 evidence and the GRC tooling point to Medium, with re-mapping and re-attestation bounded. Large overstates this.

---

### DOSSIER — Factors (readiness) — Factor tier justified — gcp-ml-data-gravity/WCQ010->F001 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier that blocks changing the workload, but there is real overhead. The 10 ML engineers are certified on GCP and have no hands-on experience on another platform, so any re-platforming would need a structured retraining programme first. The $3.5M/year committed use discount on TPU and compute keeps billing whatever we do, so moving compute off-platform during the term means paying on both sides. And the TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere. None of it stops a change outright; it adds months of training and remediation and a period of double spend."}
**AI for F001:** tier Small, value 2.0 — "TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere" meets Small single documented procedure / configuration adjustment, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: TPU v4 proprietary-accelerator training jobs needing reworking before running elsewhere match Medium (retarget/validate) or even Large accelerator examples, not a Small single-config step.
    - [us.openai.gpt-5.6-terra] FAIL: The stated TPU v4 jobs and pod configurations in Vertex AI pipelines needing rework are a bounded re-platforming adaptation, fitting Medium better than Small's documented mechanical step.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says TPU v4 training jobs and pod configurations inside the Vertex AI pipelines need reworking, and that the change adds months of remediation. That is a bounded adaptation needing validation (Medium), or even Large for accelerator-specific code. It is not a single documented configuration step with nothing to validate (Small).
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — gcp-ml-data-gravity/WCQ010->F001 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier that blocks changing the workload, but there is real overhead. The 10 ML engineers are certified on GCP and have no hands-on experience on another platform, so any re-platforming would need a structured retraining programme first. The $3.5M/year committed use discount on TPU and compute keeps billing whatever we do, so moving compute off-platform during the term means paying on both sides. And the TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere. None of it stops a change outright; it adds months of training and remediation and a period of double spend."}
**AI for F001:** tier Small, value 2.0 — "TPU v4 training jobs and pod configurations inside the Vertex AI pipelines would need reworking before they could run elsewhere" meets Small single documented procedure / configuration adjustment, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 2 sits sensibly in the Small band chosen, but the tier itself is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a middle Medium placement for a multi-step rework effort, not value 2 in the Small band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 2 sits in the Small band. The evidence points to Medium (about 4-6), so the value is 2 or more points away.
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Reasoning faithful — hybrid-on-prem-aws/DPQ_G001->F005 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "8TB in Timestream and S3"}]}
**AI for F005:** tier Small, value 3.0 — "8TB in Timestream and S3" meets Small infrequently-accessed/modest-volume dataset with budgetable egress, high in the tier as 8TB is at the upper end of Small.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'infrequently-accessed' which the answer does not state nor reasonably imply; it is lifted from the Small tier description as a fact about the workload.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only that 8TB is in Timestream and S3; it does not state that the data is infrequently accessed or that egress is budgetable.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale describes the data as 'infrequently-accessed' and says egress is 'budgetable'. The answer states neither; the question actually asks about frequent access. It also rests 'high in the tier' on 8TB being 'at the upper end of Small', which the response does not state.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's exact words '8TB in Timestream and S3' and ties them to Small's modest-volume description with no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states 8TB in Timestream and S3, but does not state that the dataset is infrequently accessed.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the data 'infrequently-accessed', which the response never states (the question implies frequent access). It also copies Magnitude Test wording as if it were a fact about the workload.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'infrequently-accessed' and 'budgetable egress' as facts, but the answer states only volume and services, giving no access-frequency or egress information.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only that 8TB is in Timestream and S3; it does not state that the dataset is infrequently accessed or has budgetable egress.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale describes the data as 'infrequently-accessed' with 'budgetable egress'. The response states neither, and the question's frequent-access premise points the other way. These are tier-description words presented as facts about the workload.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'infrequently-accessed' and 'budgetable egress', neither stated nor a one-step inference from the bare '8TB in Timestream and S3'.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only "8TB in Timestream and S3"; it does not state that the data is infrequently accessed or that egress is budgetable.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the data is 'infrequently-accessed' with 'budgetable egress'. The answer is a Yes to frequent access and states nothing about egress budgeting. This misstates the response's facts.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's exact words and introduces no fabricated figure, product or service; characterisations tie the stated 8TB to the Small tier.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only 8TB in Timestream and S3; it does not state that the data is infrequently accessed or that egress is budgetable.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'infrequently-accessed' and 'budgetable egress', but the answer states neither. The question asks about frequent access, so the first claim runs against the question. Both are unsupported claims about the workload.

---

### DOSSIER — Factors (readiness) — Factor tier justified — hybrid-on-prem-aws/DPQ_O003->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "We're on Enterprise Support with an IoT specialist SA, and the team has built up a big library of CloudFormation modules — covering Greengrass component deployments, Outposts networking, IoT Core rule pipelines and Timestream ingestion — accumulated over four factory rollouts and now used org-wide. The modules bake in the sub-10ms latency configurations and the SCADA integration patterns, all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up."}]}
**AI for F003:** tier Large, value 9.0 — AWS has a large org-wide CloudFormation module library covering all deployment patterns; Azure and GCP not selected; modules "written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide AWS CloudFormation deployment-tooling library with no portable equivalent, with Azure/GCP unselected, matches Large 'entire deployment governance in provider-native tooling'.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS-only, org-wide provider-native module library creates a cross-target process/tooling gap, but rewriting provider-shaped reference patterns is Medium; the response does not establish an entire deployment-governance apparatus requiring a Large net-new organisational layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes a reusable CloudFormation module library that must be rebuilt on another provider. That matches Medium (provider reference templates and constructs rewritten for the target). It does not state an entire governance, FinOps or deployment apparatus built from scratch, so Large overstates it.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: A reusable CloudFormation module library that must be rewritten matches Medium 'templates/constructs that shaped the deployment and must be rewritten', not Large's net-new parallel governance apparatus.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS-only, provider-shaped module library supports a substantial provider-template/tooling adaptation gap, which fits Medium; it does not establish that an entire deployment-governance apparatus must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes a reusable IaC module library that must be rebuilt on Azure and GCP. That matches Medium ('provider templates and constructs that must be rewritten'), not a net-new governance, FinOps or foundation layer built from scratch, so Large overshoots.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide CloudFormation/IaC deployment tooling only on AWS with Azure/GCP not selected matches Large 'entire deployment governance in provider-native tooling with no portable equivalent'.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-only, org-wide provider-shaped deployment modules support a material template/tooling adaptation effort, but do not establish that the entire deployment-governance apparatus must be built from scratch; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes a reusable IaC module library that would need rebuilding on another provider. That fits Medium ('provider reference-architecture templates... must be rewritten'). It does not state that the entire deployment governance, approval workflows or FinOps apparatus is provider-native with no portable equivalent, so Large overreaches.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: An org-wide CloudFormation IaC library that must be rewritten is Medium (provider reference-architecture templates shaped deployment), not a net-new parallel governance layer; Large overshoots.
    - [us.openai.gpt-5.6-terra] FAIL: The org-wide provider-specific reference and IaC module library supports Medium provider-shaped deployment tooling requiring adaptation, not Large evidence of an entire governance or foundation apparatus built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes a reusable IaC module library and reference patterns tied to one provider. That matches Medium's 'provider reference-architecture templates ... must be rewritten'. It does not describe an entire governance, landing-zone or FinOps apparatus to build from scratch, so Large overshoots.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide provider-native deployment tooling (CloudFormation library) with Azure/GCP not selected matches Large 'deployment governance in provider-native tooling with no portable equivalent'.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports at most Medium provider-shaped reference templates/tooling requiring adaptation; it does not establish a net-new, load-bearing parallel organisational governance layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes reusable IaC modules and reference patterns that must be rebuilt, which matches Medium's 'reference-architecture templates ... must be rewritten'. It states no provider-native governance, landing zone or FinOps apparatus with no portable equivalent, so Large overreaches.

---

### DOSSIER — Factors (readiness) — Factor value justified — hybrid-on-prem-aws/DPQ_O003->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "We're on Enterprise Support with an IoT specialist SA, and the team has built up a big library of CloudFormation modules — covering Greengrass component deployments, Outposts networking, IoT Core rule pipelines and Timestream ingestion — accumulated over four factory rollouts and now used org-wide. The modules bake in the sub-10ms latency configurations and the SCADA integration patterns, all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up."}]}
**AI for F003:** tier Large, value 9.0 — AWS has a large org-wide CloudFormation module library covering all deployment patterns; Azure and GCP not selected; modules "written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 is high in band 7-10; two targets lack it and the capability is org-wide, supporting high placement.
    - [us.openai.gpt-5.6-terra] FAIL: Value 9 is high in the Large band, while the stated evidence more reasonably supports a middle-to-upper Medium adaptation effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 is high in the Large band. The evidence fits Medium (4-6), so the value is 3 or more points above where it belongs.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 9 is high in a Large band that the facts do not reach; evidence sits in Medium, so placement is off.
    - [us.openai.gpt-5.6-terra] FAIL: The stated organisation-wide provider-native library could support an upper-Medium assessment, but value 9 is in the Large band and materially overstates the evidenced process/tooling gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 9, high in Large, is far from a Medium placement. The evidence sits around Medium middle-to-high (5-6), well over 2 points away.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack it entirely and the capability is deep and org-wide, supporting high placement; value 9 in band 7-10 is apt.
    - [us.openai.gpt-5.6-terra] FAIL: For the better-supported Medium tier, the evidence would sit near the upper part of the 4–6 band, so Large-band value 9 is materially overstated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 sits near the top of Large. The evidence supports roughly mid-to-high Medium, about 5-6, so the value is 3 or more points off.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 9 is high in Large, while the evidence best supports Medium (around 5), well outside the correct band.
    - [us.openai.gpt-5.6-terra] FAIL: A strong Medium assessment would sit around the upper Medium band, whereas value 9 is materially too high and belongs to an unsupported Large tier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 (high Large) is far from a Medium placement of about 5, which is where the evidence sits.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is middle of the 7-10 band; two targets lacking it entirely supports stronger/middle placement.
    - [us.openai.gpt-5.6-terra] FAIL: Within the better-supported Medium tier, the evidence would sit around the middle of the 4–6 band, not at Large-band value 8.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 sits in Large. With Medium (4-6) as the better tier, 8 is at least 2 points above that band and does not fit.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — hybrid-on-prem-aws/DPQ_O003->F008 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "We're on Enterprise Support with an IoT specialist SA, and the team has built up a big library of CloudFormation modules — covering Greengrass component deployments, Outposts networking, IoT Core rule pipelines and Timestream ingestion — accumulated over four factory rollouts and now used org-wide. The modules bake in the sub-10ms latency configurations and the SCADA integration patterns, all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up."}]}
**AI for F008:** tier Large, value 8.0 — AWS has 'a big library of CloudFormation modules… all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up' while Azure and GCP are not selected — org-wide provider-native control artefacts needing ground-up rebuild meets Large 'compliance estate expressed wholesale in provider-specific policy artefacts', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale recasts deployment CloudFormation modules as 'provider-native control artefacts'/'compliance estate', a fact the answer does not state and not a one-step inference.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents provider-native control artefacts and a compliance estate, neither of which is stated or reasonably implied by the CloudFormation module library.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the CloudFormation modules 'org-wide provider-native control artefacts'. The response never describes them as controls or compliance artefacts, so this is a fabrication.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts infrastructure CloudFormation modules as 'provider-native policy artefacts' to re-author, a fact the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents wholesale provider-native policy artefacts and a controls re-authoring burden; the answer only describes CloudFormation modules for deployment, networking, IoT, latency, and SCADA patterns.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the CloudFormation modules 'org-wide provider-native policy artefacts'. The response describes deployment and integration modules and states no policy or compliance artefacts, so this is fabricated.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts deployment IaC modules as a 'compliance estate… provider-specific policy artefacts', a controls characterisation the answer never states.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates a compliance estate and provider-specific policy artefacts; the answer only describes CloudFormation modules for workload deployment and integration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale treats the CloudFormation module library as a 'compliance estate expressed wholesale in provider-specific policy artefacts'. The response mentions no compliance estate or policy artefacts, so this is a fabrication.

---

### DOSSIER — Factors (readiness) — Factor tier justified — hybrid-on-prem-aws/DPQ_O003->F008 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "We're on Enterprise Support with an IoT specialist SA, and the team has built up a big library of CloudFormation modules — covering Greengrass component deployments, Outposts networking, IoT Core rule pipelines and Timestream ingestion — accumulated over four factory rollouts and now used org-wide. The modules bake in the sub-10ms latency configurations and the SCADA integration patterns, all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up."}]}
**AI for F008:** tier Large, value 8.0 — AWS has 'a big library of CloudFormation modules… all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up' while Azure and GCP are not selected — org-wide provider-native control artefacts needing ground-up rebuild meets Large 'compliance estate expressed wholesale in provider-specific policy artefacts', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes deployment/IaC infrastructure modules, not security/compliance controls; it states no control artefacts, evidence chains or compliance posture, so Large on F008's controls dimension is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes deployment accelerators and provider resource schemas, but states no security, compliance, audit-evidence, or controls implementation facts; it does not support a controls-portability tier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response mentions no compliance controls, policy artefacts, evidence chains or audit requirements. The modules hold latency configurations and SCADA integration patterns. Large ('compliance estate expressed wholesale in provider-specific policy artefacts') is clearly unsupported, and at most a very low tier would fit.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states deployment/infra IaC modules, not security/compliance controls, policy artefacts or evidence chains; nothing supports a controls-portability Large tier.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes deployment accelerators and infrastructure modules, but states no security or compliance controls, policy artefacts, evidence chains, or control re-attestation burden.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states nothing about compliance controls, audit evidence or re-attestation. It covers IaC modules, latency configurations and SCADA integration patterns, so it states no controls drag. The lowest tier, or no link, is right, not Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes deployment/infrastructure IaC (Greengrass, networking, latency, SCADA), not security/compliance controls, policy artefacts or evidence chains; it states nothing in F008's controls dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology configuration modules, but no security controls, compliance artefacts, evidence chains, audit requirements, or control vocabulary; Large controls portability is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no compliance, audit, evidence or control-vocabulary facts. It covers IaC modules, latency configurations and SCADA patterns, which are technology facts. Large is unsupported, and the pair should be unlinked or at the lowest tier.

---

### DOSSIER — Factors (readiness) — Factor value justified — hybrid-on-prem-aws/DPQ_O003->F008 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "We're on Enterprise Support with an IoT specialist SA, and the team has built up a big library of CloudFormation modules — covering Greengrass component deployments, Outposts networking, IoT Core rule pipelines and Timestream ingestion — accumulated over four factory rollouts and now used org-wide. The modules bake in the sub-10ms latency configurations and the SCADA integration patterns, all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up."}]}
**AI for F008:** tier Large, value 8.0 — AWS has 'a big library of CloudFormation modules… all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up' while Azure and GCP are not selected — org-wide provider-native control artefacts needing ground-up rebuild meets Large 'compliance estate expressed wholesale in provider-specific policy artefacts', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: With no stated controls facts the evidence does not support any controls tier, let alone value 8 in the Large band.
    - [us.openai.gpt-5.6-terra] FAIL: Because no controls-portability drag is established for F008, a Large-band value of 8 has no justified within-band placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 in Large is far from the evidence, which at most supports a low-band Small or Medium value.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 rests on a mischaracterized controls drag; no controls facts are stated, so the evidence does not sit in Large.
    - [us.openai.gpt-5.6-terra] FAIL: No controls-portability tier is supported by the response, so a Large-band value of 8 is not sensibly placed.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 is in Large, while the stated controls facts support at most the Small band (1-3).
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No controls fact exists, so a Large value 8 is unsupported; the lowest tier or no link would apply if judged only on stated controls facts.
    - [us.openai.gpt-5.6-terra] FAIL: Because no controls-portability tier is supported by the stated facts, Large-band value 8 cannot be sensibly justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 in Large has no controls evidence behind it. Any justified placement would be in the lowest band (1-3), or the pair would be unlinked.

---

### DOSSIER — Factors (readiness) — Factor value justified — hybrid-on-prem-aws/WCQ001->F007 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 1):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The compute layer has a few things tying it to specific infrastructure. AWS Outposts racks provide local compute in two of the four factories — that's physically AWS hardware running AWS APIs, so there's no other provider's kit we could drop straight in. The edge runs AWS IoT Greengrass, with its own execution model and device SDK, so moving to another edge runtime would mean refactoring the Greengrass component definitions, the Lambda invocations and the local messaging config. SageMaker runs the predictive-maintenance models — the models themselves are probably portable, but the training and inference pipelines are built against SageMaker's APIs and execution environment. And the Direct Connect link with its sub-10ms requirement to the factory floor limits where compute can sit, since any alternative would need the same dedicated low-latency connectivity. It's all standard compute rather than custom silicon, but each piece — the edge model, the ML pipeline, the connectivity — would need per-provider refactoring and revalidation to run elsewhere."}
**AI for F007:** tier Medium, value 5.0 — "each piece — the edge model, the ML pipeline, the connectivity — would need per-provider refactoring and revalidation to run elsewhere" meets Medium bounded adaptation path requiring revalidation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: With standard-compute facts the evidence belongs in the Small band, not mid-Medium at 5.
    - [us.openai.gpt-5.6-terra] FAIL: There is no stated hardware-specific adaptation path supporting a middle-Medium value of 5; the cited evidence concerns general portability rather than F007 hardware specificity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 5 is mid-Medium. On the Small tier I would pick about 2-3, so 5 is 2 or more points away.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits middle of Medium band 4-6, reasonable for a standard-compute hardware-locality dependency.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not establish a hardware-specificity tier at all, a Medium-band value of 5 is not sensibly supported.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 5, middle of the Medium band, is reasonable given the mixed hardware evidence: Outposts is provider hardware, but there is no custom silicon.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The only hardware fact is Outposts in one component on otherwise 'standard compute'; evidence sits low/middle (~4), so 6 is 2+ points too high.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 6 is high Medium, but the stated evidence does not support a Medium hardware-specificity drag and would sit, if linked at all, near the Small band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The only hardware-specific fact is Outposts racks, with no recompilation, re-tuning or accelerator dependency stated and the compute described as standard. That sits at the low end of Medium, around 4, so a high-in-tier 6 is 2 points too strong.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Outposts 'no other provider's kit' hardware bind plus re-validation supports an upper-middle placement; 6 is within acceptable tolerance of my placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 6 is high Medium, but the response does not substantiate a Medium hardware-specific adaptation effort and at most describes limited platform-hardware dependence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 6 is the top of Medium. With no stated accelerator, recompilation or re-tuning need and an explicit 'not custom silicon', the evidence sits at the bottom of Medium or in Small, around 3-4. The AI's 6 is 2 or more points too high.

---

### DOSSIER — Factors (readiness) — Factor tier justified — hybrid-on-prem-aws/WCQ010->F004 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The workload is deeply integrated with proprietary SCADA and OT systems from industrial vendors, whose licence agreements are tied to specific certified hardware and software configurations. Changing the implementation — abstracting the historian databases, say, or re-platforming the edge compute — would mean fully revalidating the safety and operational certifications on those SCADA systems, which typically runs 12–18 months and has to be done before anything goes live on the factory floor. On top of that, the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack, and because the architecture is so tightly coupled there are no automated integration tests over the SCADA-to-cloud data paths — so there's no way to confirm a change hasn't broken a critical control loop short of manual re-certification."}
**AI for F004:** tier Large, value 8.0 — AWS has "the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack" while no other target is mentioned — every target lacks this operational depth, meeting Large "sustained hands-on operation to replicate", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only that the team 'hasn't worked hands-on' outside AWS — a target-platform skills gap closed by structured retraining (Medium); it does not state years of embedded instinct, key-person risk or a BU monoculture that Large requires.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes no hands-on experience outside AWS, but does not establish deeply embedded, years-long AWS operational expertise or another Large-tier people concentration; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says only that the team has not worked hands-on outside the AWS Outposts and Direct Connect stack. It states no years of embedded operations, no key-person dependency and no BU-wide monoculture. That is a target-platform skills gap, which fits Medium, not Large.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Team has no hands-on experience outside the AWS stack; 'nobody has experience on another provider' is a Large stronger condition and azure/gcp are unselected, supporting Large (Medium adjacent-acceptable).
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes an AWS-focused hands-on skills gap, but does not establish years of deeply embedded operational expertise, key-person concentration, or a prolonged people-rebuild; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says only that the team hasn't worked hands-on outside the AWS Outposts/Direct Connect stack. That is a target-platform skills gap, which fits Medium. It states no years of embedded expertise, key-person dependency, BU-wide monoculture or clearance gate, which Large needs.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Team has no hands-on experience outside current AWS stack; azure/gcp unselected (No), so nobody has experience on another provider — a Large stronger-condition; Medium arguable but adjacent, so acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes AWS-only hands-on experience and no experience on other platforms, but does not establish years of deep operational instinct, key-person concentration, or a structural monoculture required for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The only skills fact is that the team 'hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack'. It states no years of embedded operations, no key-person dependency, no BU-wide monoculture and no clearance gate. That is a target-platform skills gap closed by structured multi-month retraining, which is Medium, not Large.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — mainframe-channels-lease-exit/DPQ_G004->F006 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The channel layer exchanges non-real-time work with the mainframe core (statement requests, standing-order updates, queued payment instructions) through an IBM MQ queue-manager tier and a CICS transaction gateway hosted on-premises next to the core. The business logic and message contracts are decoupled and owned by the application, but the routing and delivery layer (queue managers, channel and transmission queue definitions, mainframe-side adapters) is infrastructure that only exists on-premises. Moving the channels to a cloud would mean bridging and rebuilding this intermediary layer across the boundary, which is significant adaptation rather than a configuration change, but it does not require re-architecting the data layer or identity plane."}]}
**AI for F006:** tier Large, value 8.0 — "routing and delivery layer...only exists on-premises" and "bridging and rebuilding this intermediary layer...significant adaptation rather than a configuration change" meets Large load-bearing rebuild, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response decouples logic/contracts and rebuilds only one delivery layer, not core logic/data — this is Medium (substitution project), not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports Medium: on-premises messaging and transaction-gateway infrastructure must be substituted or mediated, but the business logic and message contracts are decoupled and no wholesale re-authoring of a load-bearing proprietary interaction layer is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Messaging middleware (MQ and a CICS gateway) is a provider-specific service in a category with equivalents, and the response calls the work significant adaptation. It also says the logic is decoupled and no data or identity re-architecture is needed, so Medium fits better than a wholesale-rebuilt load-bearing service (Large).
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer frames MQ/CICS as an intermediary needing significant adaptation, logic decoupled, no core re-authoring — that is Medium, not Large's wholesale-rebuild load-bearing service.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports a Medium provider-specific messaging and integration substitution project, not a Large wholesale rebuild of a load-bearing proprietary service interaction layer; logic and contracts are explicitly decoupled.
    - [us.anthropic.claude-sonnet-5-5] FAIL: MQ queue managers and a CICS gateway form a messaging/transaction intermediary whose integration surface must be rebuilt. The response says business logic is decoupled, the effort is 'significant adaptation', and the data layer and identity plane are untouched. That matches Medium (provider-specific messaging in a category available elsewhere). It does not match Large, where a load-bearing service carrying most of the logic or data is rebuilt wholesale.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: IBM MQ/CICS messaging intermediary is a provider-specific service in a category available elsewhere needing systematic rebuild and validation; logic decoupled keeps it off Large, so Medium is reasonable.
    - [us.openai.gpt-5.6-terra] PASS: The response establishes dependency on an on-premises MQ/CICS intermediary layer that must be rebuilt across the boundary, while application business logic and message contracts remain decoupled, supporting Medium substitution effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: IBM MQ and CICS are on-premises mainframe middleware, and the response says they must be bridged and rebuilt. That is a systematic rebuild of the interaction layer. It does not bar moving and does not rewrite the data layer, so Medium fits better than Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes bounded rebuilding of a routing/delivery intermediary, not wholesale re-authoring of load-bearing logic; it excludes data/identity rework — Medium, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports a Medium provider-specific messaging and transaction intermediary substitution: contracts and business logic are decoupled and no core data or identity re-architecture is required, not a wholesale Large interaction-layer rebuild.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The dependency is an MQ and CICS-gateway messaging/routing layer, a service category that exists elsewhere. The response says the logic and contracts are decoupled and that the data and identity layers do not need re-architecting. That is a substitution project (Medium), not a wholesale rebuild of a load-bearing service (Large).
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response says logic/contracts are decoupled and only the intermediary layer rebuilt, not re-architecting data/identity — a category-available substitution = Medium, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The response better supports Medium: provider-specific queue and gateway infrastructure requires a significant substitution and validation project, but the business logic and message contracts are decoupled and no wholesale load-bearing service re-authoring is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response calls this 'significant adaptation', says the application's business logic and message contracts are decoupled, and says no re-architecture is needed. That is a bounded substitution of a queueing and gateway layer in a category available elsewhere, which is Medium. It does not show a wholesale rebuild of a load-bearing service, so Large overstates it.

---

### DOSSIER — Factors (readiness) — Factor value justified — mainframe-channels-lease-exit/DPQ_O001->F004 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The core and middleware team is about 30 people, 15 to 20 years each on the mainframe, CICS, IBM MQ and Db2 the channels depend on, and every core incident is handled by this on-premises team. The hard-won knowledge — transaction tuning, MQ channel recovery, batch scheduling, failover — sits with a handful of senior people who have never been cross-trained and have no cloud experience. It would take years to grow that depth again, and none of it carries over to a cloud provider's tooling."}, {"provider": "aws", "response": "The digital-channels squad is about 12 engineers, all certified on this provider, and they already run the existing channel front-ends here with CloudWatch and CodePipeline. It is current, hands-on channel operations, and the know-how is spread across the squad. Pointing them at the core-facing channel workload is a few weeks to a couple of months of ramp-up."}, {"provider": "gcp", "response": "Only two engineers have any hands-on experience on this provider, from a small analytics project a while back, and nobody runs anything here in production today. The wider squad runs production on another cloud, so there's cross-provider experience in the team, but with no certification base here, getting operations going would mean a standard training programme for the rest of the team."}]}
**AI for F004:** tier Medium, value 6.0 — AWS has "12 engineers, all certified…already run the existing channel front-ends" while GCP has "only two engineers…no certification base here, getting operations going would mean a standard training programme" — one target needs a structured multi-month programme, meets Medium, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 is within 1 point of a middle (5) placement; one target lagging with partial experience keeps it in-band.
    - [us.openai.gpt-5.6-terra] FAIL: Only one target lags and it has partial hands-on experience, so the Medium evidence sits nearer the low end of the band than value 6 in its upper part.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 6 with 'high' placement is too strong. Only one target lags and it has partial capability: two engineers with hands-on GCP experience and a wider squad with cross-provider experience. That points to low or middle (about 4 to 5), so 6 is about 2 away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 (high in Medium 4-6) is supported by 'a standard training programme for the rest of the team' (most of the team); within 1 point of a reasonable 5-6 placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence indicates one target with partial adjacent experience and a standard training need, placing Medium nearer the low end than value 6 in the high end.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 6 is the top of the band. Only one target lags, it has two engineers with hands-on experience, the wider squad has other-cloud experience, and the training is described as 'standard'. That points to low-to-middle placement, about 4-5.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 is within 1 of my middle placement (~5): the retraining spans most of the team (pushes up) but partial capability and cross-provider experience exist (pushes down), so upper-middle is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The gap affects only one target that already has two experienced engineers and calls for standard training, so it sits in the low-to-middle Medium range rather than value 6 high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 6 with 'high' placement is too strong. Only one target lags, GCP has two engineers with hands-on experience, and the wider squad has cross-provider experience. Those facts point to low-middle, around 4-5.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: My placement is middle (~5) since only one target lags and GCP has partial/cross-provider capability; AI's 6 is within 1 point, still in the upper-middle of the 4-6 band.
    - [us.openai.gpt-5.6-terra] FAIL: A high Medium value of 6 overstates the evidence: only one target lags and it has two engineers with some prior hands-on experience, supporting lower-to-middle Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 6 is the top of the band, labelled high. Only GCP lags, it already has two hands-on engineers, and the team has experience on another cloud, which points to low or middle (about 4-5).
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 at top of Medium reflects training for most of the team (stronger), within 1 point of a defensible middle-to-high placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 6 is within one point of a reasonable middle-to-upper Medium placement given the large AWS-versus-GCP capability gap, despite GCP retaining limited partial experience.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 6 is the top of the Medium band. Only one target lags and it has partial capability: two engineers with GCP experience and a squad experienced on another cloud. Those point to the low or middle part of the band (about 4-5), so 6 is too high.

---

### DOSSIER — Factors (readiness) — Factor tier justified — migrate-to-gcp-analytics/DPQ_G002->F005 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload need to store or process data in a location which is served by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The workload has no geographic or jurisdictional data residency requirement. The 40TB/month ingestion into BigQuery is driven by data gravity (the existing 1.5PB BigQuery analytics estate) and the commercial commitment with this provider, not by any regulatory mandate or sovereignty obligation. All major providers operate regions in the relevant geography, and standard compliance certifications (SOC 2, ISO 27001) are held equivalently across all of them in those locations. Region selection is a configuration choice, not an architectural or legal constraint."}]}
**AI for F005:** tier Medium, value 5.0 — "40TB/month ingestion into BigQuery is driven by data gravity" meets Medium material bounded friction requiring planned migration; "region selection is a configuration choice" keeps it from Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states a 1.5PB BigQuery estate growing 40TB/month — petabyte-scale and actively growing — which the Magnitude Test places in Large, not Medium (tens-to-hundreds of TB); the data mass clearly supports Large.
    - [us.openai.gpt-5.6-terra] FAIL: The stated 1.5PB analytics estate with ongoing 40TB/month ingestion is petabyte-scale, actively growing data gravity, which fits Large better than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states an existing 1.5PB BigQuery estate growing by 40TB/month through data gravity. That is petabyte-scale, actively growing data, which matches the Large example. The AI rated it Medium and treated the lack of a residency constraint as a reason to stay below Large, but the data mass alone decides the tier.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a 1.5PB BigQuery estate, actively growing via data gravity — petabyte-scale, actively-growing storage matches Large; the AI anchored on the 40TB/month ingestion rate and ignored the 1.5PB mass.
    - [us.openai.gpt-5.6-terra] FAIL: The stated existing 1.5PB BigQuery analytics estate plus ongoing 40TB/month ingestion indicates petabyte-scale, actively growing data gravity, which fits Large better than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states an existing 1.5PB BigQuery estate growing by 40TB/month, driven by data gravity. That is petabyte-scale and actively growing, which matches the Large example. The AI ignored the 1.5PB and sized on the 40TB/month figure alone, so Medium undersizes it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states a 1.5PB BigQuery estate growing 40TB/month — petabyte-scale, actively-growing data in provider storage — which matches the Large archetype; the AI anchored Medium only on the 40TB figure and ignored the 1.5PB mass, understating the data-gravity drag.
    - [us.openai.gpt-5.6-terra] FAIL: The stated existing 1.5PB analytics estate plus 40TB/month ingestion and explicit data gravity better matches Large petabyte-scale, actively growing data mass than Medium bounded friction.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states a 1.5PB existing BigQuery analytics estate with 40TB/month ongoing ingestion. That matches Large (petabyte-scale, actively growing, heavy egress and weeks of transfer), not Medium's tens-to-hundreds of TB. The no-residency statement only shows there is no legal bar. It does not lower the data-mass tier.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The 1.5PB actively-growing BigQuery analytics estate with data-gravity pull matches Large's petabyte-scale co-located estate; residency is absent but the data-mass pathway independently supports Large.
    - [us.openai.gpt-5.6-terra] PASS: The stated 1.5PB analytics estate and 40TB/month ingestion explicitly driven by data gravity support a Large data-mass and co-location drag, albeit at the low end.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a 1.5PB BigQuery estate growing by 40TB/month and attributes the ingestion to data gravity. That is petabyte-scale, actively growing data, which matches Large. The residency side is only a configuration choice, so it adds nothing.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states a 1.5PB actively-growing BigQuery estate — petabyte-scale data in provider storage, which matches the Large row, not Medium's tens-to-hundreds of TB; the AI sized only the 40TB/month figure and missed the dominant data-mass fact.
    - [us.openai.gpt-5.6-terra] FAIL: The stated existing 1.5PB BigQuery analytics estate plus ongoing 40TB/month ingestion driven by data gravity better matches Large petabyte-scale data-mass and co-location dependency than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states an existing 1.5PB BigQuery estate growing by 40TB/month, driven by data gravity. That matches the Large example of petabyte-scale, actively growing data. The absence of a residency mandate only removes the legal route to Large. The AI's Medium understates the data-mass drag.

---

### DOSSIER — Factors (readiness) — Factor tier justified — on-prem-legacy-migration/DPQ_G004->F005 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "tightly coupled to a shared on-prem Oracle database instance via direct JDBC connections, where the same database instance is used by multiple workloads including the nightly batch processing and the ERP system; separating these workloads would require re-architecting the data layer to split the shared schema. This coupling is driven primarily by engineering resilience and operational consolidation decisions made when the system was originally built on-premises."}]}
**AI for F005:** tier Medium, value 5.0 — "separating these workloads would require re-architecting the data layer to split the shared schema" meets material, bounded friction requiring a planned migration project, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states schema re-architecture, not data mass/volume/egress/residency; no data-gravity friction stated, so Medium overstates — Small at most.
    - [us.openai.gpt-5.6-terra] FAIL: The answer gives no data volume, transfer cost, location, latency, replication, or residency fact, so it does not support Medium data gravity.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer gives no volume or egress facts, only a shared-database co-location affinity. Medium bounded friction is a defensible reading, with Small as the adjacent alternative.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — on-prem-legacy-migration/DPQ_G004->F005 — **FAIL (0% pass, 0/1 runs)**

**What was judged (run 2):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "tightly coupled to a shared on-prem Oracle database instance via direct JDBC connections, where the same database instance is used by multiple workloads including the nightly batch processing and the ERP system; separating these workloads would require re-architecting the data layer to split the shared schema. This coupling is driven primarily by engineering resilience and operational consolidation decisions made when the system was originally built on-premises."}]}
**AI for F005:** tier Medium, value 5.0 — "separating these workloads would require re-architecting the data layer to split the shared schema" meets material, bounded friction requiring a planned migration project, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Evidence sits at the low/no end of data-gravity; 5 is two-plus points above a Small placement my read supports.
    - [us.openai.gpt-5.6-terra] FAIL: With no stated data-gravity evidence, a Medium-band value of 5 is materially above the minimal placement the facts could support.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 is the middle of the Medium band for modest data-gravity evidence.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — on-prem-legacy-migration/DPQ_G004->F006 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 1):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "tightly coupled to a shared on-prem Oracle database instance via direct JDBC connections, where the same database instance is used by multiple workloads including the nightly batch processing and the ERP system; separating these workloads would require re-architecting the data layer to split the shared schema. This coupling is driven primarily by engineering resilience and operational consolidation decisions made when the system was originally built on-premises."}]}
**AI for F006:** tier Medium, value 6.0 — "re-architecting the data layer to split the shared schema" meets Medium "integration surface must be systematically rebuilt and validated", high in the tier as the service sits in the core data path.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Oracle is a commercial DB every target offers as a managed equivalent, which the factor says is NOT a dependency; no provider-unique service is stated, so Medium clearly overstates it.
    - [us.openai.gpt-5.6-terra] FAIL: The response names an on-premises Oracle database but does not establish that it is unique to that estate or unavailable to targets as required for a proprietary-service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response names a shared on-prem Oracle database but no feature unique to a provider. F006 says a commercial database the targets offer as it is is not a dependency. The stated drag is shared-schema coupling, so at most Small fits, not Medium.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Oracle is a commercial DB targets offer as managed equivalents, explicitly NOT a dependency for F006; schema work is not provider-uniqueness, so Medium 6 overstates.
    - [us.openai.gpt-5.6-terra] FAIL: Naming an on-premises Oracle database and a shared schema does not establish a service unique to the current provider or unavailable on targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: An on-prem Oracle database is a commercial database the targets offer as is, so it is not a provider-unique service dependency. The answer states no unique service, and the re-architecting is F001's concern. The lowest tier (Small) fits, not Medium.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — on-prem-legacy-migration/DPQ_G004->F006 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 1):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "tightly coupled to a shared on-prem Oracle database instance via direct JDBC connections, where the same database instance is used by multiple workloads including the nightly batch processing and the ERP system; separating these workloads would require re-architecting the data layer to split the shared schema. This coupling is driven primarily by engineering resilience and operational consolidation decisions made when the system was originally built on-premises."}]}
**AI for F006:** tier Medium, value 6.0 — "re-architecting the data layer to split the shared schema" meets Medium "integration surface must be systematically rebuilt and validated", high in the tier as the service sits in the core data path.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: With no provider-unique dependency, the correct tier is at most Small, so value 6 is well outside the supportable band.
    - [us.openai.gpt-5.6-terra] FAIL: Value 6 presumes a high-Medium provider-specific service substitution project, but no provider-specific feature, lack of equivalent, or target unavailability is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 6 is the top of Medium and sits well above the Small band (1-3) that the evidence supports. It is at least 2 points away.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 6 is high Medium; the stated facts support at most Small (shallow), two-plus points away.
    - [us.openai.gpt-5.6-terra] FAIL: Without evidence of a provider-specific service dependency, value 6 in the upper Medium band is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 6 is the top of Medium, placed 'high'. With the evidence at Small (1-3), the value is 3 or more points off.
- run 3 → **disputed / no verdict**
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — on-prem-legacy-migration/WCQ001->F001 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The compute layer runs on VMware vSphere VMs managed with Ansible playbooks written for bare-metal servers. Moving to cloud means converting the VM images from vSphere's VMDK format to cloud-compatible formats, remapping the local SAN storage paths, and rebuilding the Ansible automation to target cloud instances. It is plain virtual machines — nothing compiled for a specific chip and no special accelerators — so the work is image conversion and re-tooling the automation. The Ansible rebuild is the real effort given how much of the VMware networking is baked into it."}
**AI for F001:** tier Small, value 3.0 — "converting the VM images from vSphere's VMDK format to cloud-compatible formats, remapping the local SAN storage paths" meets Small VM image-format conversion and device-path renaming, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response names the Ansible/networking rebuild as 'the real effort' with VMware networking 'baked into it' — a bounded adaptation needing re-tooling and validation, which is Medium; Small was chosen on the mildest sentence (image conversion) alone, ignoring the stated principal effort.
    - [us.openai.gpt-5.6-terra] FAIL: The stated rebuilding of Ansible automation with VMware networking baked into it is a bounded retargeting/reconfiguration project, fitting Medium better than a purely mechanical Small procedure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the Ansible automation must be rebuilt for cloud instances and calls that 'the real effort' because VMware networking is baked into it. That is a bounded adaptation project needing validation, which fits Medium better than the single-procedure Small chosen.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response names rebuilding the Ansible automation with VMware networking baked in as 'the real effort' — a bounded retarget/reconfigure project to validate, which is Medium; the AI used only the mild image/path conversion facts.
    - [us.openai.gpt-5.6-terra] FAIL: The stated rebuild of Ansible automation targeting cloud instances, with VMware networking baked into it, supports a bounded multi-step retargeting project better than Small procedural conversion alone.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response goes beyond image conversion and path remapping. It says the Ansible automation must be rebuilt for cloud instances and that this 'is the real effort' because VMware networking is baked into it. That is a bounded adaptation project needing validation, which fits Medium better than Small.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response is image conversion, path remapping and automation re-tooling with no core rewrite (plain VMs, nothing compiled); Small fits, Medium is at most adjacent.
    - [us.openai.gpt-5.6-terra] FAIL: The stated rebuild of Ansible automation with VMware networking baked into it is a bounded retargeting/reconfiguration project, fitting Medium better than solely mechanical image and path conversion.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response goes beyond image conversion and path remapping. It says the Ansible automation must be rebuilt for cloud instances and calls that 'the real effort' because VMware networking is baked into it. That is a bounded adaptation project needing validation, which fits Medium better than Small.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states the Ansible rebuild with VMware networking 'baked into it' is 'the real effort' — retargeting/reconfiguring automation that needs validation supports Medium, not the AI's Small.
    - [us.openai.gpt-5.6-terra] FAIL: The image and path changes are Small, but rebuilding Ansible automation with VMware networking baked into it is a bounded retargeting/reconfiguration project, fitting Medium better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says rebuilding the Ansible automation is 'the real effort' because VMware networking is baked into it. That is a bounded retargeting and re-tooling project that needs validation, which fits Medium better than Small's single documented step. The VMDK conversion and SAN path remapping are only the minor part.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states the Ansible rebuild (VMware networking 'baked into it') is 'the real effort'; rebuilding provider-specific networking automation with retargeting to cloud instances is a bounded adaptation project needing validation — Medium, not Small; AI sized only on the mildest facts (image/path conversion), against 3.13.
    - [us.openai.gpt-5.6-terra] FAIL: The stated rebuilding of Ansible automation with VMware networking baked into it is a bounded retargeting/reconfiguration project, fitting Medium better than a purely mechanical Small procedure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the Ansible automation must be rebuilt for cloud instances and calls it 'the real effort', with VMware networking baked in. That is a bounded adaptation project that needs validation, which is Medium. Small covers only a single documented step with nothing to validate, so the AI's Small tier ignores the main effort.

---

### DOSSIER — Factors (readiness) — Factor value justified — on-prem-legacy-migration/WCQ001->F001 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The compute layer runs on VMware vSphere VMs managed with Ansible playbooks written for bare-metal servers. Moving to cloud means converting the VM images from vSphere's VMDK format to cloud-compatible formats, remapping the local SAN storage paths, and rebuilding the Ansible automation to target cloud instances. It is plain virtual machines — nothing compiled for a specific chip and no special accelerators — so the work is image conversion and re-tooling the automation. The Ansible rebuild is the real effort given how much of the VMware networking is baked into it."}
**AI for F001:** tier Small, value 3.0 — "converting the VM images from vSphere's VMDK format to cloud-compatible formats, remapping the local SAN storage paths" meets Small VM image-format conversion and device-path renaming, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 3 sits at the top of the Small band, but the evidence supports Medium (band 4-6), so the value lies in the wrong band relative to the tier the facts support.
    - [us.openai.gpt-5.6-terra] FAIL: Within the better-supported Medium tier, the combined image, storage-path, and automation rebuild evidence supports roughly the middle of the 4–6 band, not value 3.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium would sit around 4-6, probably 5. A value of 3 is about 2 points below that and in the wrong band.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 3 sits at top of Small, but the evidence (automation rebuild) supports Medium (4-6), the opposite band from the chosen value.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 3 is in the Small band, while the stated automation rebuild and network retargeting support Medium-tier effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium is the better tier, so a value of 3 sits below the 4-6 band. It is about 2 points from a placement of roughly 5.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 3 is top of Small, supported by several separate config/procedural steps (image conversion plus SAN path remapping) before cutover.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits in the Medium band because automation must be rebuilt and retargeted; a Small-band value of 3 materially understates that effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The evidence sits in Medium, about 4-5 (the automation rebuild with networking baked in), while the AI gave 3. That is 2 or more points away and in a different tier's band.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen Small band, value 3 (high) is defensible given the extra Ansible rebuild step beyond mere conversion.
    - [us.openai.gpt-5.6-terra] FAIL: A Medium-strength adaptation project would sit around the middle of the 4–6 band; value 3 materially understates the stated automation rebuild.
    - [us.anthropic.claude-sonnet-5-5] PASS: The value 3 is the top of the Small band, which is a sensible placement within the tier chosen. It is also within 1 point of the bottom of Medium, where I would place this response.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen Small band, value 3 (high) is a sensible placement given several conversion steps, though the tier itself is misjudged.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a middle Medium placement for multiple migration adaptations, so value 3 materially understates the supported magnitude.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium evidence would sit around 4-6, probably about 5. The AI's value of 3 is two or more points away.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — on-prem-legacy-migration/WCQ008->F006 — **FAIL (25% pass, 1/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Provisioning is done with Ansible playbooks against bare-metal servers, and VMware vSphere handles the virtualisation and cluster networking — both portable tools, nothing tied to a cloud provider's own IaC or CI/CD. The catch is the playbooks are written around bare-metal and vSphere, so the resource definitions and inventory logic would all have to be reworked for cloud infrastructure. It is a systematic rewrite of those definitions and provisioning logic, not just swapping a step here and there."}
**AI for F006:** tier Large, value 7.0 — "a systematic rewrite of those definitions and provisioning logic, not just swapping a step here and there" meets the Large interaction layer must be rebuilt wholesale, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts a portable-IaC rewrite as a proprietary-service 'interaction layer' rebuild, contradicting the answer's statement that nothing is tied to a provider's own service.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully quotes the claimed systematic rewrite of definitions and provisioning logic, even though those facts do not establish the proprietary-service premise required by this factor.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale treats the playbook rewrite as a wholesale rebuild of a proprietary service's interaction layer. The answer states no proprietary service interaction layer, and calls the tools portable.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts a definitions rewrite as a proprietary service's 'integration surface' rebuild, which the answer contradicts by denying any provider tie.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes the stated systematic rewrite of definitions and provisioning logic, even though that fact is insufficient to prove proprietary-service reliance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale puts Magnitude Test wording ('integration surface, configuration model must be systematically rebuilt and validated') in quotes as though it described the workload. The response states no service substitution or validation.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts a provisioning-rewrite (a portability drag) as a proprietary-service-dependency the answer explicitly denies, misattributing it to F006's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: Although systematic rewrite is stated, the rationale adds that an integration surface must be rebuilt and validated, neither of which is established as a proprietary service dependency or validation requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words appear in the response, so nothing is fabricated. The rationale does stretch them onto a service-dependency criterion, and the response never mentions validation, but this is a mapping error rather than an invented fact.
- run 3 → **disputed / no verdict**
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale reuses the rewrite quote to assert a proprietary service dependency the answer does not state and in fact denies ('nothing tied to a cloud provider's own IaC').
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully quotes the stated systematic rewrite of definitions and provisioning logic, although that fact does not by itself establish the proprietary-service dependency required by F006.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words 'systematic rewrite of those definitions and provisioning logic' are in the response. The rationale cites no invented facts and makes no direction argument. The Medium row it matches to is a mapping error, which the tier verdict covers.

---

### DOSSIER — Factors (readiness) — Factor tier justified — on-prem-legacy-migration/WCQ008->F006 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Provisioning is done with Ansible playbooks against bare-metal servers, and VMware vSphere handles the virtualisation and cluster networking — both portable tools, nothing tied to a cloud provider's own IaC or CI/CD. The catch is the playbooks are written around bare-metal and vSphere, so the resource definitions and inventory logic would all have to be reworked for cloud infrastructure. It is a systematic rewrite of those definitions and provisioning logic, not just swapping a step here and there."}
**AI for F006:** tier Large, value 7.0 — "a systematic rewrite of those definitions and provisioning logic, not just swapping a step here and there" meets the Large interaction layer must be rebuilt wholesale, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer explicitly states the tools are portable and nothing is tied to a provider's own service; there is no proprietary provider-unique service dependency, so Large (interaction layer rebuilt wholesale) is wrong for F006's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The response expressly calls Ansible and vSphere portable tools and does not state reliance on a provider-unique service, API, or unavailable feature, so it does not support a Large proprietary-service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the tools are 'both portable tools, nothing tied to a cloud provider's own IaC'. It states no proprietary service dependency, and Ansible is portable. vSphere is a commercial product, but the targets offer equivalents. The reworking of playbooks is a portability matter (F001), not reliance on a unique service. Large (a load-bearing proprietary service rebuilt wholesale) is clearly unsupported. At most Small, or the link is invalid.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states the tools are portable and 'nothing tied to a cloud provider's own IaC or CI/CD' — no provider-unique service dependency exists; the rewrite is a F001 drag, not F006.
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly calls Ansible and vSphere portable tools and does not establish a proprietary provider-unique service unavailable on targets, so it does not support a Medium service-dependency tier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the tools are portable and nothing is tied to a provider's own services. There is no provider-unique service dependency, only playbooks written around bare-metal and vSphere. This is at most Small, not Medium.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer explicitly uses portable tools (Ansible, vSphere) with nothing tied to a provider's own services; no provider-unique service dependency exists, so Medium is unsupported for F006.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that Ansible and vSphere are portable tools and does not establish reliance on a provider-unique service, API, or feature unavailable on targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the tools are portable and nothing is tied to a cloud provider's own services. The rewrite it describes is of IaC definitions (a portability drag, F001), not a service dependency. At most Small fits, not Medium.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states tools are portable and 'nothing tied to a cloud provider's own IaC or CI/CD' — no provider-unique service dependency exists, so Medium service-dependency is unsupported; the drag is modification effort (F001), not a proprietary service.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes portability rework for bare-metal and vSphere-oriented provisioning, but does not establish reliance on a provider-unique service, proprietary extension, or unavailable equivalent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says both tools are portable and 'nothing tied to a cloud provider's own IaC'. It states no reliance on a service unique to the current provider that targets lack. Ansible and vSphere are not provider-unique services, and the rework is a portability issue (F001). The dependency is at most a shallow Small one, so Medium is too high.

---

### DOSSIER — Factors (readiness) — Factor value justified — on-prem-legacy-migration/WCQ008->F006 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Provisioning is done with Ansible playbooks against bare-metal servers, and VMware vSphere handles the virtualisation and cluster networking — both portable tools, nothing tied to a cloud provider's own IaC or CI/CD. The catch is the playbooks are written around bare-metal and vSphere, so the resource definitions and inventory logic would all have to be reworked for cloud infrastructure. It is a systematic rewrite of those definitions and provisioning logic, not just swapping a step here and there."}
**AI for F006:** tier Large, value 7.0 — "a systematic rewrite of those definitions and provisioning logic, not just swapping a step here and there" meets the Large interaction layer must be rebuilt wholesale, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 sits in a tier (Large) that the facts do not support for this factor; evidence at most supports a very low drag or no dependency.
    - [us.openai.gpt-5.6-terra] FAIL: Without an established proprietary-service dependency for F006, the Large-band value of 7 is unjustified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 7 is the Large floor. The evidence sits at Small at most (1-3), so the value is well off.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No service-dependency facts support any F006 band, so value 5 has no basis.
    - [us.openai.gpt-5.6-terra] FAIL: Without an established proprietary service dependency, Medium value 5 has no justified placement in F006's band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 is in the Medium band. The evidence supports at most 1-3 in Small, so the value is 2 or more points off.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No valid F006 dependency is stated, so no value within any F006 tier band is justified.
    - [us.openai.gpt-5.6-terra] FAIL: A middle-Medium value is unsupported because the response does not establish any proprietary-service dependency to place within the F006 band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 sits in the Medium band. With the evidence at most Small (1-3), it is 2 or more points off.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is low-band for Medium as placement claims, consistent within the chosen tier though the tier itself is unjustified.
    - [us.openai.gpt-5.6-terra] FAIL: A low-Medium value is not justified because the response does not establish an F006 proprietary-service dependency to size within the Medium band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 4 sits in the Medium band, but the evidence supports at most Small (1-3), so the value is too high.

---

### DOSSIER — Factors (readiness) — Factor tier justified — post-merger-analytics-consolidation/DPQ_C007->F003 — **FAIL (0% pass, 0/3 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired company's commitment on that platform is nearly done — under a year left and about 85% already used, with roughly $1.2M of balance remaining. Other workloads from the acquired business unit already run more than that residual through the platform every month, so taking this analytics platform off it wouldn't leave anything unspent."}, {"provider": "aws", "response": "The group holds a three-year enterprise discount agreement with this provider worth about $60M, with 26 months left, and it's currently running around 20% behind the committed annual minimum. The agreement can't be cancelled and any shortfall is billed at the end of the term, so anything under-consumed is money lost. Putting the consolidated analytics workload here is specifically earmarked to help close that shortfall."}]}
**AI for F003:** tier Large, value 8.0 — AWS has "a three-year enterprise discount agreement worth about $60M... 26 months left... running around 20% behind... can't be cancelled and any shortfall is billed" while GCP commitment is nearly done and over-consumed — AWS commitment is large and irrevocable, meets Large spend commitment, middle in tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Large requires a large irrevocable commitment AND no FinOps practice; the earmarking of the workload to close the shortfall shows active FinOps management, so this is a provider-shaped FinOps commitment needing bounded adaptation — Medium, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The large irrevocable AWS commitment evidences a provider-shaped FinOps/procurement constraint, but Large also requires a net-new organisational layer or no FinOps practice to restructure it, neither of which is stated; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The Large row needs an irrevocable single-provider commitment AND no FinOps practice to restructure it. The response states no missing FinOps or process capability, so Large is not supported. Medium or Small fits better, as procurement or FinOps adaptation with the commitment tied to AWS.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Large's spend clause requires a large irrevocable commitment AND no FinOps practice to restructure it; the response shows active FinOps management (shortfall deliberately steered, workload earmarked to close it), so the provider-shaped FinOps adaptation fits Medium better than Large.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS commitment creates a substantial provider-shaped FinOps/procurement constraint, but the response shows active management of it and does not establish the absence of FinOps practice or a net-new organisational layer required for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The Large row for a spend commitment needs an irrevocable single-provider commitment AND no FinOps practice to restructure it. The response states the commitment but says nothing about FinOps practice. The commitment is also a procurement matter that points toward AWS, not a missing process layer, so Small or Medium fits better than Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Large requires a large irrevocable commitment AND no FinOps practice to restructure it; the response describes active commitment management and earmarking the workload to close the shortfall, implying an existing FinOps practice, so facts support Medium (single-provider discount-programme FinOps to rebuild), not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The commitments show a provider-shaped procurement/FinOps imbalance, but Large requires a large irrevocable commitment plus no FinOps practice; the response does not state that no such practice exists, so Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The Large row needs a large irrevocable commitment AND no FinOps practice to restructure it. The response states no missing FinOps or process apparatus, and the AWS commitment is earmarked to be helped by this move. This reads as a Small or at most Medium procedural or administrative drag, not a net-new organisational build.

---

### DOSSIER — Factors (readiness) — Factor tier justified — post-merger-analytics-consolidation/DPQ_G001->F003 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired marketplace platform keeps about 18 TB of order, event and clickstream history in a BigQuery native-storage warehouse, and queries it many times a day to build the finance and customer feeds. The Dataflow and scheduled-query pipelines behind those feeds have dataset names and gs:// bucket paths written into them throughout, and the warehouse uses partitioning, clustering and table-level lifecycle rules that we'd set up again on the new warehouse. It's not a large volume, but with that many reads a day and the paths baked into the pipelines, moving it means reworking the pipelines, not just copying data across."}, {"provider": "aws", "response": "The group data lake holds roughly 300 TB in S3 under a Glue Data Catalog, with lifecycle policies tiering older partitions to Glacier Instant Retrieval. The consolidation needs the marketplace data joined against this lake every day, and the Glue and EMR jobs that run those joins have s3:// paths and catalog database names written in directly. It's a few hundred TB with that tiering and those pipeline paths to re-point, and the joins run once a day rather than continuously."}]}
**AI for F003:** tier Medium, value 5.0 — GCP has "pipelines... paths baked into the pipelines" on 18 TB with many daily reads; AWS has "Glue and EMR jobs... s3:// paths and catalog database names written in directly" on 300 TB with daily joins — both targets need pipeline rework, AWS larger in scale, meets Medium bounded adaptation, middle in tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The cited facts are technology/pipeline rework (Dataflow, Glue, EMR paths), which F003 forbids as evidence of an organisational process/tooling imbalance; the response states no governance/FinOps/operating-practice gap between targets, so Medium is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload data and pipeline technology, not organisational processes or tooling, and does not establish a cross-provider process-maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes pipeline paths and data, which is technology. It states no governance, FinOps or process apparatus, and the target roles imply no organisational process gap, so any imbalance is unstated. Medium is not supported, and the link is doubtful at best (Small at most).
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F003 sizes an imbalance (effort to bring weaker target up to strongest); the rationale shows both targets symmetrically have provider-shaped pipelines, not a gap one lacks, so the imbalance basis for Medium is not established.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload technology and data-pipeline paths, not an imbalance in organisational processes, governance, or operational tooling across targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only data and pipeline facts, with nothing on organisational process, tooling, governance or FinOps. Hardcoded paths are technology, which the rules say not to turn into a process gap, so the link is weak at best and Small is the most this could support. Medium overstates it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets' pipeline tooling (Dataflow/scheduled-query, Glue/EMR) has provider-shaped paths needing re-implementation — provider-shaped process needing bounded adaptation, Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes data locations and hardcoded technical pipeline paths, not organisational processes or tooling; it does not establish a cross-provider process-maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives only technology facts (hardcoded paths in pipelines) and no organisational process, governance, FinOps or multicloud-practice facts. No target process gap is stated, so the lowest tier, Small, fits better than Medium.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response shows both targets with comparable provider-shaped pipeline processes, i.e. roughly balanced in kind; no imbalance (one target lacking what another has) is established, so Medium overstates the cross-provider effort — balanced/Small is the better read.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states workload technology dependencies in pipelines, not organisational processes or tooling, and both targets have comparable provider-specific path dependencies rather than a process-maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes data pipelines with hard-coded paths, which is technology, and says nothing about governance, FinOps, landing zones or operating practice. Both targets carry comparable pipeline coupling, so the imbalance is at most a small residual gap, which is Small rather than Medium.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — post-merger-analytics-consolidation/DPQ_G001->F003 — **FAIL (0% pass, 0/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired marketplace platform keeps about 18 TB of order, event and clickstream history in a BigQuery native-storage warehouse, and queries it many times a day to build the finance and customer feeds. The Dataflow and scheduled-query pipelines behind those feeds have dataset names and gs:// bucket paths written into them throughout, and the warehouse uses partitioning, clustering and table-level lifecycle rules that we'd set up again on the new warehouse. It's not a large volume, but with that many reads a day and the paths baked into the pipelines, moving it means reworking the pipelines, not just copying data across."}, {"provider": "aws", "response": "The group data lake holds roughly 300 TB in S3 under a Glue Data Catalog, with lifecycle policies tiering older partitions to Glacier Instant Retrieval. The consolidation needs the marketplace data joined against this lake every day, and the Glue and EMR jobs that run those joins have s3:// paths and catalog database names written in directly. It's a few hundred TB with that tiering and those pipeline paths to re-point, and the joins run once a day rather than continuously."}]}
**AI for F003:** tier Medium, value 5.0 — GCP has "pipelines... paths baked into the pipelines" on 18 TB with many daily reads; AWS has "Glue and EMR jobs... s3:// paths and catalog database names written in directly" on 300 TB with daily joins — both targets need pipeline rework, AWS larger in scale, meets Medium bounded adaptation, middle in tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Given the chosen Medium tier, value 5 is mid-band consistent with the middle placement claimed.
    - [us.openai.gpt-5.6-terra] FAIL: A Medium process-maturity band placement is unsupported because the response provides no evidence of provider-specific governance, operating practice, or organisational tooling.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 5 sits in Medium, but the evidence supports at most Small (1-3). The value is 2 or more points above that.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: If linked at Medium, 6 is in-band; placement is not the primary defect here.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not establish a valid F003 process-maturity imbalance, a high-Medium value cannot be justified for this factor.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 6 at 'high' in Medium is too strong for evidence that is only technology and no process facts.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 mid-band fits an even imbalance where each target's provider-shaped tooling needs adaptation.
    - [us.openai.gpt-5.6-terra] FAIL: A Medium value of 5 is unsupported because no valid F003 process/tooling imbalance is established by this answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A Small placement would be around 2-3. Value 5 is two or more points above that and in the wrong tier band.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits in the middle of the Medium band, consistent with the AI's chosen tier.
    - [us.openai.gpt-5.6-terra] FAIL: A Medium-band value is unsupported because the response does not establish any cross-provider organisational process or tooling gap to place within that band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 is more than 2 points above the Small band (1-3) where I place this evidence.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Reasoning faithful — public-sector-sovereign-case-management/DPQ_D001->F008 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The contracting authority's procurement framework — mandatory for this agency's case data from the next contract award in 14 months — requires the highest level of the national sovereign cloud qualification, which assesses the operator's legal jurisdiction and ownership as well as technical controls. For the services this workload needs (container hosting, managed PostgreSQL, object storage and customer-held key management), this provider's partner-operated sovereign cloud, run by a domestically controlled operator, holds that qualification, and the workload must run there once the framework applies."}]}
**AI for F008:** tier Large, value 8.0 — GCP has a "mandatory" national sovereign qualification with "legal jurisdiction and ownership as well as technical controls" while Azure is not selected — bringing Azure up requires full sovereign accreditation, meeting Large 'ground-up re-implementation plus regulator/auditor re-validation', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts qualification assessment criteria ('legal jurisdiction and ownership...technical controls') as the workload's controls being provider-tied, which the answer does not state.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reports the qualification, its legal-jurisdiction and technical-controls assessment, and that Azure was not selected, although those facts do not justify F008.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts that bringing Azure up needs 'ground-up re-implementation plus regulator/auditor re-validation'. The response states no controls re-implementation or re-validation, so this is an unsupported claim.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts an 'accredited sovereign controls estate inseparable from one provider' which the response does not state — it states a placement/eligibility mandate, not provider-specific control artefacts or evidence chains.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says GCP's stack holds a qualification assessed partly on technical controls, but it does not state that GCP has an accredited sovereign controls estate or that Azure lacks such a controls estate.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts an 'accredited sovereign controls estate' and a 'compliance estate inseparable from one provider'. The response states neither; it states only a placement requirement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts the sovereign accreditation makes controls inseparable from one provider's architecture, a controls claim the response never states (it describes placement, not control vocabulary).
    - [us.openai.gpt-5.6-terra] FAIL: Although GCP's qualification and Azure's non-selection are stated, the response never states that controls are inseparable from GCP's architecture, as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims "controls inseparable from one provider's architecture", which the response never states. It describes only a placement mandate and the qualification's scope.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts a 'sovereign controls regime' from a residency mandate; the response states where the workload must run, not that controls are inseparable from one provider's control architecture.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not state that Azure lacks a sovereign controls regime or that the qualification is a controls regime inseparable from GCP; it states only that GCP's stack holds the required qualification.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says Azure 'lacks this sovereign controls regime', which the response does not state. It also presents a 'sovereign controls regime inseparable from one provider' as a fact about the workload, using the tier description's own wording.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'ground-up re-implementation plus regulator/auditor re-validation' and that Azure 'lacks the sovereign controls posture', but the response states only a placement mandate, not that controls are tied to or re-implementable only in one provider's architecture.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says the qualification assesses legal jurisdiction, ownership, and technical controls, but does not state that Azure lacks a sovereign controls posture entirely or that ground-up controls reimplementation and regulator re-validation are required.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale presents 'ground-up re-implementation plus regulator/auditor re-validation' as the effort, but the response never states it. It also reads Azure's non-selection as a controls gap, although the question concerns placement.

---

### DOSSIER — Factors (readiness) — Factor tier justified — public-sector-sovereign-case-management/DPQ_D001->F008 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The contracting authority's procurement framework — mandatory for this agency's case data from the next contract award in 14 months — requires the highest level of the national sovereign cloud qualification, which assesses the operator's legal jurisdiction and ownership as well as technical controls. For the services this workload needs (container hosting, managed PostgreSQL, object storage and customer-held key management), this provider's partner-operated sovereign cloud, run by a domestically controlled operator, holds that qualification, and the workload must run there once the framework applies."}]}
**AI for F008:** tier Large, value 8.0 — GCP has a "mandatory" national sovereign qualification with "legal jurisdiction and ownership as well as technical controls" while Azure is not selected — bringing Azure up requires full sovereign accreditation, meeting Large 'ground-up re-implementation plus regulator/auditor re-validation', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: This is a residency/placement mandate ('must run there'), which F008 explicitly excludes; the answer never states the workload's controls are written in or evidenced only within one provider's control vocabulary, so Large is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider eligibility through a sovereign qualification, not provider-specific control artefacts, evidence chains, control vocabulary, or re-attestation work; F008 explicitly excludes placement eligibility.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states a placement and eligibility mandate (jurisdiction, ownership and who holds the qualification). F008 says this is not a controls drag. It states nothing about control artefacts, evidence chains or provider-specific policy code, so a ground-up re-implementation is unsupported and the tier should be Small at most.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F008 explicitly excludes residency/placement mandates; the response states only a qualification assessing jurisdiction/ownership/technical controls, not controls that can only be evidenced inside one provider's control architecture, so it does not meet Large.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes a provider-placement and qualification eligibility requirement, not controls artefacts, evidence chains, or provider-specific control architecture that would create an F008 controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F008 treats residency or eligibility mandates that fix where a workload runs as placement, not a controls drag. The response states no policy artefacts, evidence chains or re-attestation tied to one provider's control vocabulary, so Large is not supported.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F008 excludes residency/placement mandates; the response states a sovereign qualification about where it may run, not that controls can only be evidenced in one provider's control architecture, so Large is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes provider eligibility and placement under a procurement qualification, not provider-specific control artefacts, evidence chains, re-attestation, or controls architecture; F008 should not be linked.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F008 says residency eligibility or a placement mandate is not a controls drag. Large needs a stated statement that controls can only be evidenced inside one provider's control architecture, and the response states none. Tier Large is not supported.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states a residency/'where it must run' sovereign mandate, which F008 explicitly excludes as a controls drag; it states nothing about controls tied to one provider's control vocabulary, so Large is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes a sovereign hosting and qualification eligibility requirement, not provider-specific control artefacts, evidence chains, re-attestation, or controls architecture portability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states a placement mandate: the workload must run on one provider's sovereign cloud. F008 says residency or eligibility requirements are not a controls drag. The response states nothing about control artefacts, evidence chains or re-attestation, so Large is unsupported.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: F008 explicitly excludes residency/placement mandates requiring a specific provider; the response states a placement mandate, not controls written in one provider's vocabulary or evidenced only inside it, so Large is unsupported — at most a small residual controls gap.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider eligibility based on a sovereign qualification, not controls artefacts, evidence chains, provider-specific control vocabulary, or re-attestation work; F008 should not be linked.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The factor says a residency or sovereign placement mandate is not a controls drag and that naming a law does not meet a tier. The response states nothing about provider-specific control artefacts, evidence chains or re-attestation, so Large is not supported and the pair is arguably not linked.

---

### DOSSIER — Factors (readiness) — Factor value justified — public-sector-sovereign-case-management/DPQ_D001->F008 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The contracting authority's procurement framework — mandatory for this agency's case data from the next contract award in 14 months — requires the highest level of the national sovereign cloud qualification, which assesses the operator's legal jurisdiction and ownership as well as technical controls. For the services this workload needs (container hosting, managed PostgreSQL, object storage and customer-held key management), this provider's partner-operated sovereign cloud, run by a domestically controlled operator, holds that qualification, and the workload must run there once the framework applies."}]}
**AI for F008:** tier Large, value 8.0 — GCP has a "mandatory" national sovereign qualification with "legal jurisdiction and ownership as well as technical controls" while Azure is not selected — bringing Azure up requires full sovereign accreditation, meeting Large 'ground-up re-implementation plus regulator/auditor re-validation', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 follows an unsupported Large tier; the response states no controls-portability drag to size.
    - [us.openai.gpt-5.6-terra] FAIL: No controls-portability drag is established, so a middle-to-high Large value is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band, but the evidence supports at most the Small band (1-3), so it is far from the right placement.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The tier itself is unsupported, so an 8 within Large cannot stand; the stated facts do not place a controls-inseparability imbalance in Large.
    - [us.openai.gpt-5.6-terra] FAIL: Because the stated facts do not support a linked F008 controls drag or a Large tier, value 8 is not sensibly placed within a supported band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 in Large is far from where the evidence sits. At most it supports a low-tier value of about 1–3, because the response says nothing about the controls themselves.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No controls-portability imbalance is stated, so a value 8 in Large is not supportable.
    - [us.openai.gpt-5.6-terra] FAIL: A Large-band value is not justified because the stated target imbalance is a sovereign-provider eligibility gap rather than a controls-portability effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no controls-portability drag, so the evidence sits at Small at most, or the pair is unlinked. A value of 8 in the Large band is far from that.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen (Large) band the value 8 is sensibly placed; the tier itself is the defect.
    - [us.openai.gpt-5.6-terra] FAIL: No supported F008 controls-portability tier is established; the evidence is a placement qualification requirement rather than a Large controls reimplementation or evidencing burden.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Little or nothing is stated in the controls dimension, so the value should be at most low-band (Small or low Medium). A Large value of 8 is far above that.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 rests on a Large placement not supported; evidence sits far lower, in the opposite half from where any genuine controls imbalance lies.
    - [us.openai.gpt-5.6-terra] FAIL: Since the response does not establish an F008 controls-portability imbalance or a Large controls implementation burden, value 8 is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The Large tier is unsupported, so the value of 8 has no basis. At most a Small-band value would fit, which is 2 or more points away.

---

### DOSSIER — Factors (readiness) — Factor tier justified — public-sector-sovereign-case-management/WCQ006->F002 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "Authentication and authorisation are tied to the agency's on-premises directory service: the case management application integrates directly against that directory's proprietary LDAP schema, Kerberos realm, and group-based entitlements rather than against a standards-based federation layer. The coupling is contained rather than pervasive: all directory calls go through a single authentication and authorisation module in the application, the entitlement model is a bounded set of about thirty directory groups mapped to a handful of case-worker roles, the custom security extensions are two schema attributes used for case-access scoping, and the audit identity is taken from that same module. Service accounts use a dozen directory-issued credentials hard-wired into the application configuration. Because the identity plane is bound to the local directory instead of OIDC or SAML federation, moving to a cloud provider requires re-implementing that one module against a cloud identity provider, re-mapping the entitlements, and re-issuing all service credentials, following documented procedures and without re-architecting the application itself. This is a moderate effort of several months, including a security re-accreditation of the new identity flows before go-live."}
**AI for F002:** tier Large, value 7.0 — "integrates directly against that directory's proprietary LDAP schema, Kerberos realm...rather than against a standards-based federation layer" meets provider-native inter-workload identity with no external identity plane, low in the Large tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states coupling is contained to one module, re-implementable without re-architecting — a bounded Medium adaptation, not Large; it is an on-prem directory, not cloud provider-native identity with no external plane.
    - [us.openai.gpt-5.6-terra] PASS: Direct integration with a proprietary LDAP schema and Kerberos realm rather than federation establishes a provider-scoped identity plane requiring a new bridge or integration mechanism.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The coupling is between the application and a directory through one module, not an inter-component or inter-workload mechanism that only resolves in one provider. The answer calls it contained and procedural, so Medium at most fits; Large overstates it.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states contained coupling through one module, documented procedures, no re-architecting — a bounded mediation (Medium), not a structural interoperability break requiring a new bridge (Large).
    - [us.openai.gpt-5.6-terra] PASS: The proprietary directory schema and Kerberos identity realm, used instead of federation, create an identity/trust integration mechanism that must be rebuilt before cross-platform interoperability is established, supporting low Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The coupling is app-to-directory, confined to one module with a documented path and no re-architecting. That is a bounded intermediary replacement (Medium or less), not the Large inter-workload identity plane with no external identity. The chosen Large overstates it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: One app integrating against a directory via a single contained module with a documented re-implementation path is a bounded Medium adaptation, not a Large provider-scoped inter-component fabric.
    - [us.openai.gpt-5.6-terra] PASS: The application directly uses a proprietary directory schema and Kerberos realm rather than a standards-based federation layer, establishing a provider-scoped identity/trust integration that needs a new identity bridge.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The coupling is to one directory via a single module, with documented procedures. It is not provider-native inter-workload identity. A bounded adaptation with validation fits Medium better than Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer describes one contained auth module re-implementable per documented procedure with no re-architecting — not a structural interoperability break needing a new bridge; facts support Medium at most, not Large.
    - [us.openai.gpt-5.6-terra] PASS: The application’s identity integration relies directly on a proprietary directory schema and Kerberos realm rather than federation, supporting a structural identity/trust-plane interoperability break requiring a bridge or replacement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the coupling is contained: one module, about 30 groups, documented procedures, no re-architecting. That fits a bounded Medium adaptation with validation, not Large, which needs a provider-scoped interface fabric that must be re-authored.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response is a single contained module re-implementable via documented procedures, not an inter-component fabric needing a new bridge; facts support Medium, not Large.
    - [us.openai.gpt-5.6-terra] PASS: The application directly relies on a proprietary directory schema and Kerberos realm rather than a standards-based federation layer, creating an identity/trust-plane integration break requiring a new implementation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says the coupling is contained in a single module, with documented procedures and no re-architecture. That is a bounded adaptation of the identity mechanism, so Medium or at most Small fits. It is not a structural break where inter-workload identity only resolves in one provider, so Large is too high.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — retail-personalisation-on-bigquery/DPQ_G001->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The platform's primary dataset is about 250 TB of clickstream event history and catalogue/product data in BigQuery in a single region, growing roughly 15-20 TB a month. BigQuery and Vertex AI query it continuously — hourly feature-engineering jobs and daily model retraining scan large slices of it — and there's a Dataplex and Data Catalog governance layer on top with several hundred governed tables, partitioning and access policies. Running the recommendation models away from this data would mean shifting warehouse-scale data across clouds every day and rebuilding that whole catalogue and governance layer."}]}
**AI for F003:** tier Medium, value 6.0 — GCP has "warehouse-scale data" with "Dataplex and Data Catalog governance layer" requiring daily cross-cloud shifts and rebuilding the governance layer; Azure not selected — migration practice exists for GCP only, meets Medium C31 large co-located dataset, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Cites GCP warehouse-scale data and Dataplex/Data Catalog from the answer, names Azure as not selected, and flags the migration practice as inferred.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates that migration practice exists only for GCP; the response does not describe migration practice, nor does Azure's non-selection establish its absence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims 'migration practice exists for GCP only'. The response never states any migration programme or practice; that claim comes from the Magnitude Test example, not the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Cites warehouse-scale data and the Dataplex/Data Catalog governance layer for GCP and Azure's non-selection; migration practice is a reasonable inference.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates that migration-programme practice for cutover sequencing and governance exists only on GCP; the answer describes a GCP data estate and governance layer, not such organisational practice.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says migration-programme practice for cutover sequencing exists for GCP only. The response states no such practice, so this is a fabricated fact borrowed from the Magnitude Test's example.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale correctly credits the Dataplex/Data Catalog governance layer to GCP and notes Azure not selected, all per the answer; naming providers is correct for a cross-provider factor.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents that migration practice exists only for GCP; the answer describes a GCP data and governance technology layer, not organisation-wide migration practice.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says migration practice exists for GCP only. The response states no migration-programme practice, so that is an unstated fact imported from the criterion wording.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale compares providers by name (correct for cross-provider), cites GCP's stated facts, and notes Azure is not selected.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims migration-programme practice exists for only one provider, but the answer states no such practice for GCP or Azure.
    - [us.anthropic.claude-sonnet-5-5] PASS: The GCP details and Azure's non-selection are accurate to the answer. The Medium example wording is cited only as the criterion met.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Compares GCP's stated governance layer against unselected Azure; all cited facts are in the GCP entry and Azure's non-selection is given.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates that migration-programme practice exists only for GCP; the answer never states such practice or that Azure lacks it.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says migration-programme practice exists for GCP only. The response states no migration-programme, FinOps or cutover practice, so this is a fabricated fact borrowed from the Magnitude Test example.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — retail-personalisation-on-bigquery/WCQ008->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Deployment and ML orchestration are tied to GCP-specific tooling with no portable equivalent: the recommendation training and retraining pipelines run on Vertex AI Pipelines, data transforms run on Dataform and Dataflow templates, and the stack is deployed with gcloud and GCP-native infrastructure definitions rather than Terraform or Kubernetes manifests. Model serving, scheduled retraining triggers and the feature-refresh jobs are expressed as Vertex AI and Cloud Scheduler/Workflows resources whose definitions do not translate automatically to another provider's ML platform. Re-platforming would mean rebuilding the pipeline definitions, retraining orchestration and deployment automation from scratch on the target's ML tooling and revalidating every step. This is a significant engineering effort of a few months and, together with the native storage coupling, is one of the two main portability blockers."}
**AI for F003:** tier Large, value 8.0 — GCP has "deployment and ML orchestration tied to GCP-specific tooling with no portable equivalent" while no target has equivalent pipelines — rebuilding from scratch meets Large "parallel deployment/foundation apparatus that does not exist today", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale treats a technology coupling ('GCP-specific tooling with no portable equivalent') as a parallel organisational foundation/deployment apparatus, which the answer does not state — an inference from technology alone that F003 forbids.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims no target has equivalent pipelines, but GCP is itself a listed target and the answer says the workload uses GCP tooling; it also turns workload tooling into an unstated parallel organisational apparatus.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited facts come from the answer. The claim that no target has equivalent pipelines is a mild inference from the rebuild-from-scratch wording, and no direction argument is made.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts a 'parallel deployment/foundation apparatus' organisational-process gap not stated in the answer, inferred from technology.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale turns GCP-specific workload tooling into an unstated absence of a parallel organisational deployment/foundation apparatus on the targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The GCP-specific tooling claim is stated in the response. 'No target has equivalent pipelines' is a reasonable inference from the need to rebuild on the target's ML tooling. The quoted Large wording is used as the criterion met, not as something the response says.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale infers a 'parallel deployment/foundation apparatus' process gap from a pure technology coupling, which the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts that no target has equivalent pipelines and that a parallel deployment/foundation apparatus does not exist, neither of which the answer states as an organisational process fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: The GCP-tied tooling and 'rebuilding from scratch' are stated, and 'no target has equivalent pipelines' follows because the answer names no target tooling. The tier-description phrase is quoted loosely but no workload fact is invented.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale treats workload deployment tooling as building an organisational layer from scratch, a process consequence the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale treats provider-specific workload deployment tooling as a load-bearing organisational layer, but the answer does not state that organisational processes or tooling must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted GCP-tooling and rebuild-from-scratch claims are in the answer, and 'no target has equivalent pipelines' follows from the need to rebuild on the target.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts a missing organisational deployment/foundation apparatus inferred from technology coupling, which the response does not state in the process dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale incorrectly says no target has equivalent pipelines, although the answer ties the existing pipelines to GCP, which is itself a listed target; it also overstates a parallel foundation apparatus not stated.
    - [us.anthropic.claude-sonnet-5-5] PASS: The claims are stated in the answer or reasonably inferred. Azure, an unselected target, has no equivalent pipelines, which follows from the answer's description of rebuilding on the target's tooling.

---

### DOSSIER — Factors (readiness) — Factor tier justified — retail-personalisation-on-bigquery/WCQ008->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Deployment and ML orchestration are tied to GCP-specific tooling with no portable equivalent: the recommendation training and retraining pipelines run on Vertex AI Pipelines, data transforms run on Dataform and Dataflow templates, and the stack is deployed with gcloud and GCP-native infrastructure definitions rather than Terraform or Kubernetes manifests. Model serving, scheduled retraining triggers and the feature-refresh jobs are expressed as Vertex AI and Cloud Scheduler/Workflows resources whose definitions do not translate automatically to another provider's ML platform. Re-platforming would mean rebuilding the pipeline definitions, retraining orchestration and deployment automation from scratch on the target's ML tooling and revalidating every step. This is a significant engineering effort of a few months and, together with the native storage coupling, is one of the two main portability blockers."}
**AI for F003:** tier Large, value 8.0 — GCP has "deployment and ML orchestration tied to GCP-specific tooling with no portable equivalent" while no target has equivalent pipelines — rebuilding from scratch meets Large "parallel deployment/foundation apparatus that does not exist today", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states technology facts (GCP-specific pipelines/tooling, rebuilding automation) but no organisational process/tooling fact — no governance, FinOps, landing-zone or deployment-process capability is described; a process/tooling gap cannot be inferred from the technology alone, so this is weakly linked at most, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes workload technology coupling, not an organisational process, governance, FinOps, or deployment-foundation imbalance across targets; a Large F003 build-out is not supported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states technology and engineering rework of about a few months on the target's ML tooling. It states no missing organisational governance, FinOps or foundation layer to build from scratch. That is a bounded, provider-shaped tooling adaptation, which is Medium, not Large.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only technology/tooling facts; a process/foundation gap is inferred from technology alone, which the cross-provider rules forbid, so Large in the process dimension is not supported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload technology coupling, not an organisational process, governance, deployment-tooling, or foundation-capability imbalance across targets; it cannot support Large F003 maturity drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: Deployment and orchestration tooling is process tooling for F003, and the response says it is GCP-native with no portable equivalent and must be rebuilt from scratch. That fits Large. Medium is plausible given the bounded 'few months', so the choice is within tolerance.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology coupling (GCP-specific tooling); it states no organisational process/tooling fact, so a technology fact alone cannot support a Large process-maturity tier.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states provider-specific workload technology, not an organisational process, governance, or deployment-tooling capability imbalance across targets; it does not support Large F003 maturity drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response ties deployment and ML orchestration tooling to GCP-specific tools with no portable equivalent and nothing stated for Azure, which resembles the Large example of deployment governance in provider-native tooling. Medium is arguable because the work is bounded at a few months and is technology rather than organisational process, but the tiers are adjacent.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states only technology/deployment-tooling facts; F003 requires an organisational process/tooling imbalance, which cannot be inferred from technology alone, so Large is judged against the wrong dimension.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload technology and provider-native deployment resources, but does not state an organisational process, governance, FinOps, or operational-tooling imbalance; technology alone cannot establish F003.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only workload-level tooling facts (Vertex AI Pipelines, gcloud definitions) for one workload. It states no organisation-wide governance or FinOps layer to build, so this is closer to Medium (provider-shaped tooling that must be rewritten and validated) than Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer states only technology/tooling coupling, no organisational process/FinOps/governance gap; a Large parallel-apparatus build-out cannot be inferred from technology alone (3.2).
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-native deployment tooling and automation requiring rebuilding, but not a net-new parallel organisational governance or foundation apparatus; this fits Medium adaptation more clearly than Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: Deployment and orchestration tooling is GCP-native with no portable equivalent, and Azure has none stated. This matches the Large example of deployment governance in provider-native tooling. Medium (bounded adaptation of provider-shaped tooling) is also plausible, so the adjacent tier is acceptable.

---

### DOSSIER — Factors (readiness) — Factor tier justified — shadow-it-loyalty-platform/DPQ_G001->F001 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "About 6 TB of loyalty member profiles, points balances and transaction history sit in Azure Cosmos DB, geo-replicated across North Europe and West Europe for availability and read latency. The nightly enrichment and points-accrual pipelines are written straight against Cosmos DB SQL API endpoints with hardcoded account and container paths, and an Azure Synapse Link feed pushes the data into a reporting store. Moving it would mean rebuilding that two-region replication setup and repointing every hardcoded pipeline path."}]}
**AI for F001:** tier Small, value 2.0 — "nightly enrichment and points-accrual pipelines are written straight against Cosmos DB SQL API endpoints with hardcoded account and container paths" and "repointing every hardcoded pipeline path" meets Small endpoint/DNS/service-registry reconfiguration, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Repointing hardcoded pipeline paths and rebuilding two-region replication is a bounded, validated retargeting project — Medium, not a core rewrite (Large) or single step (Small).
    - [us.openai.gpt-5.6-terra] PASS: Hardcoded Cosmos DB pipeline paths and rebuilding the two-region replication setup describe a bounded but multi-step retargeting project rather than a core logic rewrite.
    - [us.anthropic.claude-sonnet-5-5] PASS: Pipelines written against Cosmos DB SQL API with hardcoded paths, plus a replication setup to rebuild, is a bounded adaptation that needs validating. Medium fits. Large (embedded logic woven into code) is arguable but not clearly better.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Stated effort is repointing hardcoded pipeline paths, a path/config adjustment matching Small endpoint/service reconfiguration; Medium is arguable but Small fits adjacent-well.
    - [us.openai.gpt-5.6-terra] FAIL: The direct Cosmos DB SQL API integration, hardcoded paths, Synapse feed, and required two-region replication rebuild indicate a bounded multi-step retargeting project, better matching Medium than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states pipelines written straight against Cosmos DB SQL API endpoints, a Synapse Link feed, and a two-region replication setup that must be rebuilt, plus repointing every hardcoded path. That is a bounded adaptation project needing validation, which fits Medium better than Small's single documented step with nothing to validate.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Nightly pipelines written straight against Cosmos DB SQL API with hardcoded paths plus Synapse Link feed are a bounded adaptation needing retargeting and validation (Medium: SDK/API wrapper, feature migration of provider-specific event schemas), not a mere documented endpoint reconfiguration; Small understates the rewrite of pipelines against a proprietary API.
    - [us.openai.gpt-5.6-terra] PASS: The stated hardcoded account/container paths and need to repoint every pipeline support multiple mechanical endpoint/path changes, fitting the upper end of Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The pipelines are coded directly against the Cosmos DB SQL API, a provider-specific data model, and the two-region replication must be rebuilt. Moving to AWS therefore means retargeting the code and validating it, which is at least Medium (arguably Large). It is not a Small endpoint repoint.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rebuilding a two-region replication setup plus repointing multiple hardcoded pipelines and a Synapse Link feed is a bounded multi-step adaptation needing re-test (Medium DR-redesign row), not a single documented endpoint reconfiguration (Small).
    - [us.openai.gpt-5.6-terra] FAIL: The direct Cosmos SQL API use, hardcoded paths, Synapse feed, and required rebuild of two-region replication describe a bounded multi-step replatforming effort, fitting Medium better than Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: The hardcoded paths repointing fits Small. The Cosmos DB SQL API coupling and the rebuilt two-region replication arguably push towards Medium, so the tiers are adjacent and Small is defensible.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Pipelines written straight against Cosmos DB SQL API with rebuild of two-region replication is a bounded adaptation needing validation (Medium: API/DR rework in core data path), not a single mechanical reconfiguration step; Small undercalls it.
    - [us.openai.gpt-5.6-terra] FAIL: Hardcoded Cosmos DB SQL API paths, a Synapse feed, and rebuilding two-region replication describe a bounded multi-step retargeting/reconfiguration effort, fitting Medium rather than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The pipelines are written directly against Cosmos DB SQL API endpoints, and a Synapse Link feed and a two-region replication setup would need rebuilding. Moving to AWS means retargeting code to a different data API and revalidating, which is a bounded adaptation (Medium) and not a single endpoint/DNS repoint (Small).

---

### DOSSIER — Factors (readiness) — Factor tier justified — shadow-it-loyalty-platform/WCQ008->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "The platform was largely stood up through the Azure portal and is now maintained with provider-native infrastructure-as-code: ARM/Bicep templates for infrastructure, with much of the original configuration created by hand in the console rather than captured as code. The ARM/Bicep templates and the click-ops configuration have no portable equivalent or automated translation path, so they would have to be rebuilt from scratch as portable IaC (e.g. Terraform) for another provider. CI/CD runs on Azure DevOps Pipelines; the pipeline tool itself is not provider-locked and can deploy to other providers, but its Azure service connections, ARM/Bicep deployment tasks and resource-specific steps are Azure-specific and would need to be reworked. The provider-native IaC and the hand-built portal state are the primary deployment lock-in and must be unwound before anything else can move, so this directly blocks portability. Rebuilding the IaC and re-pointing the pipeline is a substantial, largely from-scratch effort for the infrastructure layer."}
**AI for F003:** tier Large, value 8.0 — ARM/Bicep and click-ops portal state have "no portable equivalent" and "would have to be rebuilt from scratch" while Azure DevOps pipeline steps are Azure-specific — entire deployment governance in provider-native tooling with no portable equivalent meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Deployment governance (ARM/Bicep IaC, click-ops, Azure DevOps steps) tied to Azure with no portable equivalent, rebuilt from scratch for aws — matches Large 'entire deployment governance in provider-native tooling with no portable equivalent'; Medium adjacent but Large defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes Azure-shaped deployment tooling requiring rebuilding, but does not establish an entire load-bearing organisational deployment-governance apparatus; Medium fits better than Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes IaC and pipeline rework, which is provider-shaped tooling needing material but bounded adaptation (the answer itself says 'reworked'). That is Medium. Large needs a parallel governance apparatus built from scratch, and the answer does not describe governance, FinOps or landing zones. Large overshoots.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Provider-shaped IaC/pipeline needing material bounded adaptation (rewrite templates, rework pipeline) is Medium; Large requires a net-new parallel governance/foundation apparatus the response does not describe.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-shaped deployment tooling that must be rebuilt and adapted for another provider, which better fits Medium material adaptation than a net-new, load-bearing organisational governance layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Only deployment IaC is provider-native, and the pipeline tool is stated to be portable and needs rework only for its Azure connections and tasks. No governance, landing zone or FinOps apparatus is described. This is provider-shaped tooling needing material adaptation, which is Medium, not a net-new organisational layer.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure's deployment tooling (IaC/CI-CD) has no portable equivalent and AWS (not selected) has none, so bringing AWS up approximates rebuilding deployment governance — Large fits, Medium adjacent and acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-shaped deployment tooling requiring substantial rebuilding, but does not establish an entire organisational deployment-governance apparatus or a net-new parallel process layer; Medium fits better than Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes provider-shaped IaC and pipeline tooling that needs rework. It says the pipeline tool itself is portable and states no governance, approval-workflow or FinOps build-out. That is a bounded Medium adaptation, not a net-new load-bearing organisational layer (Large).
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Entire deployment IaC/CI-CD in provider-native tooling with no portable equivalent plus Azure-specific pipeline steps reasonably supports Large; Medium is adjacent and roughly equal, so acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes provider-shaped deployment tooling requiring material reconstruction for AWS, but does not establish an entire organisational governance, foundation, or deployment apparatus needing a net-new Large build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the CI/CD tool itself is not provider-locked and can deploy elsewhere. Only the Azure service connections, ARM/Bicep tasks and IaC need rework. That is provider-shaped tooling needing bounded adaptation (Medium), not an entire deployment governance with no portable equivalent (Large).
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Facts describe one workload's deployment tooling needing rewrite — Medium ('provider templates must be rewritten'), not a net-new parallel org governance layer required for Large.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-shaped deployment tooling requiring substantial rebuilding for this workload, but not an entire organisational deployment-governance apparatus or parallel process layer from scratch; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The pipeline tool is stated to be portable, with only the Azure connections and ARM/Bicep tasks needing rework. That is provider-shaped tooling needing bounded adaptation (Medium), not an entire deployment governance with no portable equivalent (Large). The response states no governance or approval apparatus.

---

### DOSSIER — Factors (readiness) — Factor value justified — shadow-it-loyalty-platform/WCQ008->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "The platform was largely stood up through the Azure portal and is now maintained with provider-native infrastructure-as-code: ARM/Bicep templates for infrastructure, with much of the original configuration created by hand in the console rather than captured as code. The ARM/Bicep templates and the click-ops configuration have no portable equivalent or automated translation path, so they would have to be rebuilt from scratch as portable IaC (e.g. Terraform) for another provider. CI/CD runs on Azure DevOps Pipelines; the pipeline tool itself is not provider-locked and can deploy to other providers, but its Azure service connections, ARM/Bicep deployment tasks and resource-specific steps are Azure-specific and would need to be reworked. The provider-native IaC and the hand-built portal state are the primary deployment lock-in and must be unwound before anything else can move, so this directly blocks portability. Rebuilding the IaC and re-pointing the pipeline is a substantial, largely from-scratch effort for the infrastructure layer."}
**AI for F003:** tier Large, value 8.0 — ARM/Bicep and click-ops portal state have "no portable equivalent" and "would have to be rebuilt from scratch" while Azure DevOps pipeline steps are Azure-specific — entire deployment governance in provider-native tooling with no portable equivalent meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is middle of the Large band, matching a middle placement for a from-scratch deployment-tooling build on the weaker target.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence is better placed near the upper Medium band for material adaptation, whereas value 8 is in the Large band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 sits in the Large band. My Medium placement would be about 5-6, so it is 2 or more points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band, but the evidence places this in Medium (4-6), the opposite region from the correct tier.
    - [us.openai.gpt-5.6-terra] PASS: Within the AI's selected Large band, 8 is not an implausible middle-low placement for the substantial native deployment-tooling gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band. Medium is the better tier, so a value around 5-6 fits and 8 is 2 or more points away.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 8 is middle of the Large band, matching the middle placement claimed.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a high Medium adaptation effort rather than an 8 in the Large band, so the value is materially above the supported placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 is in the Large band. The evidence fits Medium (about 5), so the value is 3 or more points away.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 8 sits mid-band in Large (7-10) matching the 'middle' placement for a one-workload scope.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence fits high Medium process/tooling adaptation, around 6, so Large-band value 8 is materially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 sits in the Large band. With Medium as the better tier, a placement of about 5 puts 8 well over 2 points away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in Large; evidence supports Medium band (4-6), so it is in the wrong band entirely.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence best fits a high Medium adaptation effort, whereas value 8 places it in the Large band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 sits mid-Large. At Medium the evidence would sit around 5-6, so 8 is more than 2 points away.

---

### DOSSIER — Factors (readiness) — Factor tier justified — shadow-it-loyalty-platform/WCQ008->F006 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "The platform was largely stood up through the Azure portal and is now maintained with provider-native infrastructure-as-code: ARM/Bicep templates for infrastructure, with much of the original configuration created by hand in the console rather than captured as code. The ARM/Bicep templates and the click-ops configuration have no portable equivalent or automated translation path, so they would have to be rebuilt from scratch as portable IaC (e.g. Terraform) for another provider. CI/CD runs on Azure DevOps Pipelines; the pipeline tool itself is not provider-locked and can deploy to other providers, but its Azure service connections, ARM/Bicep deployment tasks and resource-specific steps are Azure-specific and would need to be reworked. The provider-native IaC and the hand-built portal state are the primary deployment lock-in and must be unwound before anything else can move, so this directly blocks portability. Rebuilding the IaC and re-pointing the pipeline is a substantial, largely from-scratch effort for the infrastructure layer."}
**AI for F006:** tier Large, value 8.0 — "ARM/Bicep templates and the click-ops configuration have no portable equivalent...rebuilt from scratch" meets Large "interaction layer must be rebuilt wholesale to move — re-authored, not repointed", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response describes deployment/IaC/pipeline tooling, not a load-bearing proprietary service carrying workload logic woven into code; at most a provider-specific deployment service in a category available elsewhere — Medium, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: ARM/Bicep and Azure-specific deployment tasks are provider-specific tooling with a stated portable Terraform replacement, so this is a Medium substitution and rebuild project rather than a Large no-equivalent proprietary service dependency.
    - [us.anthropic.claude-sonnet-5-5] FAIL: ARM/Bicep IaC and click-ops state are deployment tooling and configuration, not a load-bearing proprietary service whose interaction layer is rebuilt wholesale. The answer names no service dependency. Portable equivalents like Terraform exist, so at most Small or Medium applies. Large is not supported.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: IaC templates and click-ops config are deployment tooling, not a load-bearing proprietary runtime service whose interaction layer is rebuilt wholesale; Large is the wrong tier for F006's service-dependency dimension.
    - [us.openai.gpt-5.6-terra] FAIL: ARM/Bicep, portal configuration, and Azure-specific pipeline tasks are provider-shaped deployment tooling with a stated portable Terraform alternative, fitting Medium substitution and rebuild work rather than a Large proprietary service interaction layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: ARM/Bicep is provider-specific tooling in a category available elsewhere (portable IaC such as Terraform), and the answer gives it a known rebuild path. That matches Medium, a substitution project, not Large's wholesale re-authoring of a load-bearing proprietary service.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: ARM/Bicep templates and portal config are deployment descriptors/tooling, not a load-bearing proprietary runtime service carrying workload logic/data; facts support at most Small (policy-format translation), so Large clearly overshoots.
    - [us.openai.gpt-5.6-terra] PASS: The deployment layer depends on provider-native ARM/Bicep and portal state with no portable equivalent or translation path, requiring a largely from-scratch rebuild before movement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: IaC and CI/CD are categories with equivalents elsewhere (Terraform, portable pipelines). The response describes a systematic rebuild and re-pointing, which fits Medium (provider-specific service in an available category). It does not describe a load-bearing proprietary service rebuilt wholesale or an exclusivity barrier, so Large is overstated.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes deployment IaC/pipeline tooling, not a load-bearing proprietary runtime service woven into the workload; Large overstates it — this is at most a lower-tier or process (F003) concern.
    - [us.openai.gpt-5.6-terra] FAIL: ARM/Bicep, portal configuration, and Azure-specific pipeline tasks are provider-shaped deployment dependencies with a known substitute path, which fits Medium substitution and rework rather than a Large proprietary service interaction-layer rebuild.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The dependency is Azure-native IaC and pipeline tasks, in a category with equivalents elsewhere (Terraform). It must be rebuilt, but it is not a load-bearing proprietary service carrying the workload's logic or data. That fits Medium (a substitution project with a known path) better than Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: ARM/Bicep are deployment IaC formats, not a load-bearing proprietary service carrying workload logic/data; facts do not support Large's 'interaction layer rebuilt wholesale'.
    - [us.openai.gpt-5.6-terra] FAIL: ARM/Bicep and Azure-specific pipeline tasks are provider-specific deployment tooling with a known portable substitute path, supporting Medium substitution and rework rather than a load-bearing proprietary service interaction layer rebuilt wholesale.
    - [us.anthropic.claude-sonnet-5-5] FAIL: IaC and pipeline tooling is a provider-specific service in a category with equivalents elsewhere (Terraform, other CI/CD) that must be rebuilt and validated. That is Medium, not a wholesale re-authoring of a load-bearing proprietary service.

---

### DOSSIER — Factors (readiness) — Factor value justified — shadow-it-loyalty-platform/WCQ008->F006 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "The platform was largely stood up through the Azure portal and is now maintained with provider-native infrastructure-as-code: ARM/Bicep templates for infrastructure, with much of the original configuration created by hand in the console rather than captured as code. The ARM/Bicep templates and the click-ops configuration have no portable equivalent or automated translation path, so they would have to be rebuilt from scratch as portable IaC (e.g. Terraform) for another provider. CI/CD runs on Azure DevOps Pipelines; the pipeline tool itself is not provider-locked and can deploy to other providers, but its Azure service connections, ARM/Bicep deployment tasks and resource-specific steps are Azure-specific and would need to be reworked. The provider-native IaC and the hand-built portal state are the primary deployment lock-in and must be unwound before anything else can move, so this directly blocks portability. Rebuilding the IaC and re-pointing the pipeline is a substantial, largely from-scratch effort for the infrastructure layer."}
**AI for F006:** tier Large, value 8.0 — "ARM/Bicep templates and the click-ops configuration have no portable equivalent...rebuilt from scratch" meets Large "interaction layer must be rebuilt wholesale to move — re-authored, not repointed", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in Large; evidence supports at most Medium, so the value is in the wrong band given the over-tiering.
    - [us.openai.gpt-5.6-terra] FAIL: A substantial provider-specific substitution effort would sit toward the upper part of Medium, while value 8 is in the Large band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 is in the Large band. At Small or Medium my placement would be about 3-5, so it is 3 or more points away.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 (low Large) is far above where this weak/ill-fitting service-dependency evidence sits, well more than 1 point from a correct placement.
    - [us.openai.gpt-5.6-terra] PASS: If assessed in the selected Large band, value 7 is the lowest-band placement and sensibly reflects that the stated dependency is limited to deployment and infrastructure tooling.
    - [us.anthropic.claude-sonnet-5-5] PASS: 7 is the bottom of Large. Relative to my Medium-high placement of about 6, it is within 1 point.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 8 sits in Large; evidence supports the Small band, far more than 2 points away.
    - [us.openai.gpt-5.6-terra] PASS: The dependency is substantial and load-bearing for infrastructure deployment but is not an absolute legal or functional bar, making 8 a sensible middle-Large value.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 is in the Large band. For a Medium placement of about 5, the value is 3 points off.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen Large band, 8 is placed sensibly middle consistent with the rationale.
    - [us.openai.gpt-5.6-terra] FAIL: A high Medium placement near 6 better reflects substantial provider-specific configuration and task rework; value 8 is too high for the supported tier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 is in the Large band. My placement is Medium, about 4-5, so 8 is 3 or more points away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 is Large-band; the weak service-dependency evidence sits no higher than Medium, so the value is in the wrong band.
    - [us.openai.gpt-5.6-terra] PASS: Although the tier is overstated, value 7 is only one point above the strongest supportable Medium placement and reflects substantial stated rework.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 7 is the bottom of Large. If Medium is correct, 7 is above the band and about 2 points from a mid-Medium placement of 5.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/DPQ_O003->F003 — **FAIL (0% pass, 0/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU has Enterprise Support with a media vertical SA, and its infrastructure is defined entirely in CloudFormation — including a library of roughly 40 CloudFormation modules covering MediaConvert job templates, Elemental channel configurations, Rekognition pipeline stacks, and Step Functions workflow definitions, all adopted org-wide. These modules encode domain-specific media processing patterns and wrap the provider's native resource schemas directly; recreating equivalent functionality on another provider would require ground-up reauthoring of every module against a different resource model."}]}
**AI for F003:** tier Large, value 9.0 — AWS has "a library of roughly 40 CloudFormation modules... all adopted org-wide" and "recreating equivalent functionality on another provider would require ground-up reauthoring of every module" while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS infrastructure defined entirely in CloudFormation with ~40 org-wide IaC modules and no portable equivalent, while azure and gcp lack any such apparatus, reasonably supports Large (net-new parallel layer); Medium is adjacent but the org-wide/entirely framing fits Large about as well.
    - [us.openai.gpt-5.6-terra] FAIL: The org-wide provider-specific module library requires material rebuilding on unselected Azure and GCP, but the response supports a bounded provider-shaped template/tooling adaptation project, which fits Medium rather than a net-new parallel governance layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states provider-shaped IaC modules adopted org-wide that must be rewritten. That matches the Medium example 'Provider reference-architecture templates... must be rewritten'. It states no approval workflows, multi-account orchestration or other governance layer to be built from scratch, so Large overreaches.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Infrastructure defined entirely in org-wide CloudFormation with no portable equivalent, Azure/GCP unselected — a deployment/foundation layer to build from scratch supports Large.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes provider-shaped IaC templates requiring reauthoring, which fits Medium bounded adaptation; it does not establish an entire deployment-governance apparatus or a net-new organisational layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states reusable IaC modules and templates, which match the Medium example 'reference-architecture templates... must be rewritten'. It states no governance apparatus, approval workflows or FinOps/process layer that would have to be built from scratch, so Large is not supported.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has org-wide deployment governance in provider-native CloudFormation with no portable equivalent while Azure and GCP are unselected (No), fitting Large's net-new parallel apparatus build on the weaker targets.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes provider-native, org-wide deployment templates requiring reauthoring, which fits Medium provider-shaped process/tooling adaptation better than a net-new parallel governance apparatus.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The stated fact is a library of reusable provider-specific IaC modules that must be rewritten. That matches Medium (provider reference templates rewritten for the target) better than Large. The response describes no missing governance, FinOps or foundation layer that would have to be built from scratch.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide deployment governance in provider-native IaC with no portable equivalent, Azure/GCP not selected, matches Large.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes provider-native reusable IaC modules and bounded reauthoring, which fits Medium provider-shaped deployment templates better than a Large net-new parallel governance or organisational-process layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes reusable provider-specific IaC modules and reference patterns that must be rewritten. That matches the Medium example 'reference-architecture templates... must be rewritten', not a net-new governance or landing-zone build.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Infrastructure defined entirely in CloudFormation with ~40 modules adopted org-wide (IaC/CI-CD standard in provider-native tooling) while Azure and GCP are unselected supports Large, which fits at least as well as Medium here.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports Medium: provider-shaped deployment templates/tooling must be materially recreated, but it does not establish that an entire governance, compliance, FinOps, or organisational foundation layer must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes reusable IaC modules and patterns, which are technology artefacts. It states no governance, FinOps, landing-zone or approval process. A reader would infer at most that module libraries and patterns need rebuilding, which is Medium ('reference-architecture templates... must be rewritten'). Large needs a net-new organisational layer that the response does not describe.

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/DPQ_O003->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU has Enterprise Support with a media vertical SA, and its infrastructure is defined entirely in CloudFormation — including a library of roughly 40 CloudFormation modules covering MediaConvert job templates, Elemental channel configurations, Rekognition pipeline stacks, and Step Functions workflow definitions, all adopted org-wide. These modules encode domain-specific media processing patterns and wrap the provider's native resource schemas directly; recreating equivalent functionality on another provider would require ground-up reauthoring of every module against a different resource model."}]}
**AI for F003:** tier Large, value 9.0 — AWS has "a library of roughly 40 CloudFormation modules... all adopted org-wide" and "recreating equivalent functionality on another provider would require ground-up reauthoring of every module" while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 is upper Large band (7-10); two targets (azure, gcp) lack it entirely, a 'stronger within tier' condition, supporting high placement.
    - [us.openai.gpt-5.6-terra] FAIL: A strong Medium placement would be around 5–6; value 9 is in the Large band and materially overstates the evidenced process/tooling gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 is in the Large band. With Medium as the better-fitting tier (4-6), 9 is 3 or more points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 high in Large fits two targets lacking it entirely and an org-wide provider-native apparatus.
    - [us.openai.gpt-5.6-terra] FAIL: The stated evidence fits high Medium, around 6, rather than a high-Large value of 9.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 is in the Large band. The evidence supports Medium (about 5-6), so 9 is 3 or more points away.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 (high) fits — more than one target (Azure and GCP) lacks the capability entirely and the AWS apparatus is org-wide, both 'stronger' conditions.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 is high Large, whereas the stated evidence supports a Medium bounded reimplementation effort, likely toward the upper part of the Medium band.
    - [us.anthropic.claude-sonnet-5-5] PASS: 9 is within 1 point of a middle-to-high placement in the Large band that the AI chose.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack it entirely and capability is org-wide, supporting high placement and value 10.
    - [us.openai.gpt-5.6-terra] FAIL: Value 10 places the evidence at the top of Large, whereas the stated evidence is not a Large organisational maturity gap and at most supports a mid-to-upper Medium adaptation effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 10 is the top of Large, which is reserved for a BU with no second-provider apparatus at all. Medium (4-6) is the better fit, so 10 is far off.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 in Large band (7-10) is high, justified by two targets lacking it entirely and the AWS capability being deep and org-wide.
    - [us.openai.gpt-5.6-terra] FAIL: Within the better-supported Medium band, the extensive org-wide module library would sit near the upper end around 6, making value 9 materially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 is near the top of the Large band. The evidence supports Medium at about 5-6, so 9 is far from that placement.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/DPQ_O003->F008 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU has Enterprise Support with a media vertical SA, and its infrastructure is defined entirely in CloudFormation — including a library of roughly 40 CloudFormation modules covering MediaConvert job templates, Elemental channel configurations, Rekognition pipeline stacks, and Step Functions workflow definitions, all adopted org-wide. These modules encode domain-specific media processing patterns and wrap the provider's native resource schemas directly; recreating equivalent functionality on another provider would require ground-up reauthoring of every module against a different resource model."}]}
**AI for F008:** tier Large, value 9.0 — AWS has "a library of roughly 40 CloudFormation modules...wrapping the provider's native resource schemas directly" while Azure and GCP are not selected — "recreating equivalent functionality...would require ground-up reauthoring of every module" meets Large wholesale rebuild, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts infrastructure/media modules as a controls-portability drag, a consequence the answer does not state about security/compliance controls.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately repeats that AWS has provider-native CloudFormation modules and that equivalent modules would require reauthoring, although those facts do not establish this controls factor.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale treats the CloudFormation modules as a wholesale compliance-control rebuild ('meets Large wholesale rebuild'). The response states no controls or compliance content, so this is an unsupported claim.
- run 2 → **disputed / no verdict**
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts CloudFormation infra modules as 'provider-specific policy artefacts', a controls claim the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale recasts CloudFormation media and infrastructure modules as wholesale provider-specific policy artefacts, but the answer never states that these modules implement security or compliance controls.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims the modules meet 'wholesale provider-specific policy artefacts', but the response states no policy, compliance or control artefacts. That is a fabricated consequence.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/DPQ_O003->F008 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU has Enterprise Support with a media vertical SA, and its infrastructure is defined entirely in CloudFormation — including a library of roughly 40 CloudFormation modules covering MediaConvert job templates, Elemental channel configurations, Rekognition pipeline stacks, and Step Functions workflow definitions, all adopted org-wide. These modules encode domain-specific media processing patterns and wrap the provider's native resource schemas directly; recreating equivalent functionality on another provider would require ground-up reauthoring of every module against a different resource model."}]}
**AI for F008:** tier Large, value 9.0 — AWS has "a library of roughly 40 CloudFormation modules...wrapping the provider's native resource schemas directly" while Azure and GCP are not selected — "recreating equivalent functionality...would require ground-up reauthoring of every module" meets Large wholesale rebuild, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The modules cover media processing/infrastructure (MediaConvert, Rekognition, Step Functions), not security/compliance controls; the response states nothing in F008's controls dimension, so Large is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes infrastructure modules and media-processing patterns, not security or operational controls, control evidence, compliance mappings, or a controls-portability imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states nothing about compliance controls, audit evidence, policy-as-code or re-attestation. CloudFormation IaC modules are not controls artefacts, so at most the lowest tier fits, not Large.
- run 2 → **disputed / no verdict**
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The modules are media-processing IaC patterns, not security/compliance controls or evidence chains; nothing in F008's controls dimension supports Large.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes infrastructure and media-processing modules, not security or compliance controls, policy artefacts, evidence chains, audits, or control vocabularies, so it does not support a Large controls-portability tier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says nothing about security or compliance controls, evidence or audit. It covers IaC modules for media processing, so Large is unsupported and a link at all is doubtful.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/DPQ_O003->F008 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU has Enterprise Support with a media vertical SA, and its infrastructure is defined entirely in CloudFormation — including a library of roughly 40 CloudFormation modules covering MediaConvert job templates, Elemental channel configurations, Rekognition pipeline stacks, and Step Functions workflow definitions, all adopted org-wide. These modules encode domain-specific media processing patterns and wrap the provider's native resource schemas directly; recreating equivalent functionality on another provider would require ground-up reauthoring of every module against a different resource model."}]}
**AI for F008:** tier Large, value 9.0 — AWS has "a library of roughly 40 CloudFormation modules...wrapping the provider's native resource schemas directly" while Azure and GCP are not selected — "recreating equivalent functionality...would require ground-up reauthoring of every module" meets Large wholesale rebuild, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: With no controls facts stated, no basis for value 9 high in Large; evidence does not sit in this band.
    - [us.openai.gpt-5.6-terra] FAIL: No controls-specific drag is established, so a high-Large controls value of 9 is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 is far above where the evidence sits. The response has no controls content, so the value should be at the bottom of the band at most.
- run 2 → **disputed / no verdict**
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 9 sits in Large; the response states no controls facts, so any linked value belongs far lower, not upper Large.
    - [us.openai.gpt-5.6-terra] FAIL: Value 9 is unsupported because no stated controls-portability evidence establishes any F008 tier, much less a high Large placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 (high Large) has no controls evidence behind it. At most the lowest tier would apply, so it is far from any sensible placement.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/DPQ_O005->F008 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "This is our only provider. The BU runs a multi-account AWS Organization (production, staging, sandbox, shared-services accounts) with a hub-and-spoke VPC topology on Transit Gateway for central routing, AWS SSO for federated identity with cross-account roles, AWS Config and Service Control Policies enforcing preventive guardrails, and AWS Direct Connect for dedicated hybrid connectivity to the on-premises edit suites. It's been refined over several years to support the media pipeline's compliance and operational needs, and there's no equivalent foundation on any other provider."}]}
**AI for F008:** tier Large, value 8.0 — AWS has "AWS Config and Service Control Policies enforcing preventive guardrails" in a multi-account org "refined over several years" while Azure and GCP are not selected and "there's no equivalent foundation on any other provider" — wholesale re-implementation of org-wide policy controls meets Large ground-up re-implementation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SCPs and AWS Config enforcing preventive guardrails are provider-native control artefacts (explicit Large-row examples) with no equivalent on azure/gcp, so controls need ground-up re-implementation; Large is defensible (Medium adjacent).
    - [us.openai.gpt-5.6-terra] FAIL: AWS Config and SCP preventive guardrails show provider-native controls, but the answer does not establish an end-to-end compliance estate, custom rule library, evidence chain, or audit re-validation required for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response names only AWS Config and SCPs as preventive guardrails. It states no custom rule library, no auto-remediation, no evidence chains and no regulator or auditor facts. That is provider-specific policy-as-code needing bounded re-architecture, which fits Medium better than a Large ground-up re-implementation.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Config and SCPs are provider-native policy artefacts enforcing guardrails that would need rebuilding; Large fits (adjacent Medium also plausible, roughly equal).
    - [us.openai.gpt-5.6-terra] FAIL: AWS Config and SCP preventive guardrails show provider-native controls, but the answer does not establish an end-to-end compliance estate, wholesale control artefacts, evidence chains, or re-validation needed for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response only says AWS Config and SCPs enforce preventive guardrails. It does not state a wholesale provider-specific compliance estate, custom rule libraries, evidence chains under retention, or a regulatory mandate. That fits Medium (provider-native tooling that must be re-mapped) better than Large.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states SCPs and Config preventive guardrails (provider-specific policy artefacts) with no stated custom rule library, auditor evidence chains or retention — Medium re-architecting fits better than Large.
    - [us.openai.gpt-5.6-terra] PASS: AWS Config and Service Control Policies are provider-specific control artefacts that would require bounded reimplementation on Azure and GCP, fitting Medium rather than a wholesale compliance-estate rebuild.
    - [us.anthropic.claude-sonnet-5-5] PASS: The only controls facts are AWS Config and SCPs enforcing preventive guardrails. That is provider-specific policy-as-code that needs re-architecting, which fits Medium. The response does not state a wholesale rule library, auto-remediation or locked evidence chains, so Large is not clearly supported.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: SCPs and Config enforcing preventive guardrails are provider-native control artefacts named in Large's row; Large fits about as well as Medium, so acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: AWS Config and SCP preventive guardrails indicate provider-native controls requiring reimplementation, but the answer does not establish a wholesale end-to-end compliance estate, evidence chain, or audit revalidation needed for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states SCP guardrails and AWS Config but gives no custom rule library, no auto-remediation, no retained evidence chain and no regulator or auditor re-validation. That is closer to Medium, provider-native controls to re-map, than to a wholesale compliance estate in Large.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Controls are expressed in AWS-native artefacts (SCPs, Config) refined over years for compliance, with no portable equivalent on the two unselected targets — a ground-up re-implementation; Large is defensible (Medium adjacent-acceptable).
    - [us.openai.gpt-5.6-terra] FAIL: AWS Config and SCP preventive guardrails show provider-native controls needing re-mapping, but the answer does not establish an end-to-end compliance estate, custom control library, evidence chain, or audit re-validation needed for Large; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The only controls facts are AWS Config and SCPs enforcing preventive guardrails. The response states no compliance rule library, auto-remediation pipelines, evidence chains under retention, or auditor re-validation. That is provider-native controls needing bounded re-mapping, which is Medium rather than Large ground-up re-implementation.

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/DPQ_O005->F008 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "This is our only provider. The BU runs a multi-account AWS Organization (production, staging, sandbox, shared-services accounts) with a hub-and-spoke VPC topology on Transit Gateway for central routing, AWS SSO for federated identity with cross-account roles, AWS Config and Service Control Policies enforcing preventive guardrails, and AWS Direct Connect for dedicated hybrid connectivity to the on-premises edit suites. It's been refined over several years to support the media pipeline's compliance and operational needs, and there's no equivalent foundation on any other provider."}]}
**AI for F008:** tier Large, value 8.0 — AWS has "AWS Config and Service Control Policies enforcing preventive guardrails" in a multi-account org "refined over several years" while Azure and GCP are not selected and "there's no equivalent foundation on any other provider" — wholesale re-implementation of org-wide policy controls meets Large ground-up re-implementation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The signal is a couple of native control services with no stated custom-rule library or regulator evidence chain, so middle placement; value 8 is in the lower-middle of the 7-10 band, within range.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a bounded provider-specific controls implementation rather than a Large-scale controls estate, so value 8 is materially above the likely Medium-band placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the middle of Large. The evidence supports roughly 5 in Medium, so the value is more than 2 points away and in the wrong tier's band.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Evidence is thinner than the ceiling but both targets lack it; 8 (middle of Large) is within range.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 places the evidence in Large, whereas the stated native guardrails support at most a middle-to-upper Medium controls-portability effect.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The evidence supports Medium at roughly 5. A Large value of 8 is two or more points outside the Medium band and is not justified.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is mid-band (4-6); limited stated controls justify middle placement rather than high, within range.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is a sensible middle-Medium placement: preventive guardrails are established on AWS, but the response does not state extensive custom control libraries, audit evidence chains, or regulator revalidation.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 5 is mid-Medium. The evidence is thin (two named controls mechanisms) while two targets lack the capability entirely, so 4-6 is reasonable.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Evidence is somewhat thin (SCPs/Config, no custom rule library or retention cited) but value 9 is within 1 point of a reasonable high/upper-middle placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 is far above the Medium-range strength supported by the stated native guardrails and no-equivalent foundation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: With Medium (4-6) as the better tier, a value of 9 (high in Large) is 3 or more points above any sensible placement in that band.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack the controls estate entirely and it is org-wide, supporting high placement; value 9 in the 7-10 band is within range of my placement.
    - [us.openai.gpt-5.6-terra] FAIL: Even if treated as Large, the limited stated controls evidence would sit near the lower end of that band rather than at value 9.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 is high Large, and my placement is about 5 in the Medium band (4-6), so it is more than 1 point away.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/WCQ006->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "The workload relies heavily on AWS-native security services throughout its architecture. IAM policies with complex cross-service trust chains govern access between MediaConvert, Rekognition, Step Functions, and S3, written in AWS-specific policy language. Encryption at rest uses AWS KMS-managed keys across the 30TB asset store and ongoing 10TB/month ingestion, meaning ciphertext is bound to AWS KMS and cannot be decrypted outside of AWS without a dedicated key migration effort. CloudFront distributions use AWS Certificate Manager for TLS, and compliance controls are implemented using AWS-native tooling tied to these services. Migrating to a provider-independent security posture would require re-authoring IAM policies into a different identity model, decrypting and re-encrypting the full data estate under portable key management, and rebuilding trust relationships across the orchestration and media processing pipeline from scratch."}
**AI for F003:** tier Large, value 8.0 — AWS has "re-authoring IAM policies into a different identity model, decrypting and re-encrypting the full data estate... and rebuilding trust relationships... from scratch" while no target has any equivalent — a parallel security-governance apparatus must be built from scratch, meeting Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Governance/compliance controls wholly in AWS-native tooling with no equivalent on azure/gcp plausibly needs a parallel org layer built — Large defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-specific security technology and controls, but does not establish an organisation-wide governance, FinOps, deployment, or operating-process apparatus that requires a Large parallel build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (IAM, KMS, ACM, AWS-native compliance tooling). It states no organisational process, governance or FinOps gap, so a net-new parallel organisational layer (Large) is not supported. Medium or lower is the most it supports.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS-native governance/compliance tooling with no second-provider apparatus (azure/gcp not selected) matches Large net-new build.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes workload technology and provider-native security implementation, not the organisation's governance, FinOps, deployment, or operating processes on AWS versus the targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only technology facts (AWS-native IAM, KMS, ACM, compliance tooling) and no organisational process, governance or deployment apparatus. Large needs a parallel organisational layer built from scratch, which is not stated. Medium or lower fits better.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS-native compliance/governance tooling with azure/gcp unselected supports a net-new parallel apparatus build; Large fits about as well as adjacent Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology and security-service dependencies, not organisational processes, governance apparatus, tooling maturity, or a cross-provider process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states technology facts (AWS-native IAM, KMS, ACM, 'compliance controls … AWS-native tooling'). It describes no net-new organisational governance or FinOps apparatus to build. That is provider-shaped tooling needing bounded adaptation, which is Medium, not Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The stated facts are technology/controls (IAM, KMS, trust relationships); no organisational process/tooling (governance, FinOps, pipelines) build-out is stated, so Large process-layer-from-scratch is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes workload technology and security controls, not organisational processes, governance, FinOps, deployment tooling, or operating maturity across targets; it does not establish a Large process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives technology facts: IAM, KMS and AWS-native compliance tooling. It states no governance, FinOps or deployment-process apparatus that would have to be built from scratch. Large overreaches; at most Medium or Small fits.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS-native compliance tooling/processes with no target equivalent, needing material bounded adaptation, fits Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes AWS-specific technology and controls, not organisational governance, FinOps, deployment, or operating processes; it does not support a Medium process-maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response states AWS-native compliance tooling and no target selected. Provider-shaped tooling needing bounded adaptation fits Medium, and Large would overstate the stated process facts.

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/WCQ006->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "The workload relies heavily on AWS-native security services throughout its architecture. IAM policies with complex cross-service trust chains govern access between MediaConvert, Rekognition, Step Functions, and S3, written in AWS-specific policy language. Encryption at rest uses AWS KMS-managed keys across the 30TB asset store and ongoing 10TB/month ingestion, meaning ciphertext is bound to AWS KMS and cannot be decrypted outside of AWS without a dedicated key migration effort. CloudFront distributions use AWS Certificate Manager for TLS, and compliance controls are implemented using AWS-native tooling tied to these services. Migrating to a provider-independent security posture would require re-authoring IAM policies into a different identity model, decrypting and re-encrypting the full data estate under portable key management, and rebuilding trust relationships across the orchestration and media processing pipeline from scratch."}
**AI for F003:** tier Large, value 8.0 — AWS has "re-authoring IAM policies into a different identity model, decrypting and re-encrypting the full data estate... and rebuilding trust relationships... from scratch" while no target has any equivalent — a parallel security-governance apparatus must be built from scratch, meeting Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 middle of Large fits no second-provider apparatus against two unselected targets.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 assumes strong Large-tier evidence, whereas the stated facts do not support a demonstrated Large process/tooling maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in Large, which is the wrong tier. A Medium or Small placement would be at most about 5.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lacking entirely supports stronger placement; 8 middle-to-high is within range.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not establish a cross-provider organisational-process or tooling maturity gap, a Large-band value of 8 is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 sits in the Large band, which is the wrong tier. At the likely Medium tier (4-6) it is 2 or more points too high.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 middle fits an org-wide single-provider apparatus with no second-provider process.
    - [us.openai.gpt-5.6-terra] FAIL: A Large value of 8 is unsupported because no evidence establishes a net-new parallel organisational governance or compliance process build-out.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 is in the Large band. The evidence sits at about 5 in Medium, so the value is more than 2 points away.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 rests on a Large tier the process facts do not support; at most a thin controls-tooling signal exists.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not substantiate a linked F003 process-maturity tier, a Large-band value of 8 is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 sits in the Large band, but the evidence supports at most a Medium value of about 4-5, which is 3 or more points lower.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 5 is middle of Medium band (4-6), fitting the bounded process adaptation described.
    - [us.openai.gpt-5.6-terra] FAIL: Because no supported F003 process tier is established, a middle-Medium value of 5 is not justified by the response.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 is a middle placement in the Medium band, which suits the thin process evidence.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/WCQ007->F004 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 0):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The observability stack is built on AWS-proprietary tooling throughout. Application code is instrumented with the AWS X-Ray SDK for distributed tracing, which requires re-instrumentation to migrate to an open standard like OpenTelemetry. Log querying and alerting are built on CloudWatch Logs Insights with a substantial library of saved queries and alert rules written in CloudWatch's proprietary query language — accumulated over years of tuning the media processing pipeline — that would need to be recreated in any target platform's query language. CloudWatch dashboards and composite alarms are tightly coupled to CloudWatch-native metrics and namespaces. There is no OpenTelemetry instrumentation in place today. Migrating observability would require re-instrumenting tracing across the transcoding and orchestration services, rewriting the saved-query and alerting library, and rebuilding dashboards — representing months of rework alongside the broader migration effort."}
**AI for F004:** tier Medium, value 6.0 — The team has "accumulated over years of tuning" CloudWatch expertise and "months of rework" to re-instrument tracing and rebuild dashboards, with no other target having this depth — deep proprietary-observability expertise that must be rebuilt meets Medium, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Expertise concentration is a one-step inference from years of tuning stated in the answer; no fabrication.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that the team has accumulated CloudWatch expertise or that other targets lack that expertise or depth.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims 'The team has accumulated over years of tuning CloudWatch expertise', but the answer says the saved-query library was accumulated over years of tuning. It states nothing about team expertise, so this is a fabricated inference.
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale uses the response's own words and correctly notes no other target is selected.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that the team has deep proprietary-observability expertise or that such expertise must be rebuilt on other targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Rationale asserts 'deep proprietary-observability expertise that must be rebuilt' and that no other target is selected. The answer states no expertise facts, and the 'years of tuning' library is not stated as team expertise, so this is an unsupported inference.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/WCQ007->F004 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 0):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The observability stack is built on AWS-proprietary tooling throughout. Application code is instrumented with the AWS X-Ray SDK for distributed tracing, which requires re-instrumentation to migrate to an open standard like OpenTelemetry. Log querying and alerting are built on CloudWatch Logs Insights with a substantial library of saved queries and alert rules written in CloudWatch's proprietary query language — accumulated over years of tuning the media processing pipeline — that would need to be recreated in any target platform's query language. CloudWatch dashboards and composite alarms are tightly coupled to CloudWatch-native metrics and namespaces. There is no OpenTelemetry instrumentation in place today. Migrating observability would require re-instrumenting tracing across the transcoding and orchestration services, rewriting the saved-query and alerting library, and rebuilding dashboards — representing months of rework alongside the broader migration effort."}
**AI for F004:** tier Medium, value 6.0 — The team has "accumulated over years of tuning" CloudWatch expertise and "months of rework" to re-instrument tracing and rebuild dashboards, with no other target having this depth — deep proprietary-observability expertise that must be rebuilt meets Medium, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Years of CloudWatch tuning implies concentrated proprietary-observability expertise needing structured retraining — matches Medium example, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes proprietary observability technology and migration work, not team expertise, training, production experience, or a skills imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no people or skills facts, only technology: proprietary tooling and rework. The rules say not to infer a skills gap from technology alone, and when nothing is stated in the factor's dimension the lowest tier applies. Medium is not supported, and the link is arguably invalid.
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Deep proprietary-observability expertise that must be rebuilt is a Medium example; a structured-retraining read is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes proprietary observability technology and migration work, but states no team expertise, production experience, training need, or skills imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no team skills, expertise, or training facts; it covers only technology rework. Per the rules a response with nothing in the people dimension should get the lowest tier (Small) or be unlinked, so Medium is too high.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/WCQ007->F004 — **FAIL (0% pass, 0/2 runs)**

**What was judged (run 0):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The observability stack is built on AWS-proprietary tooling throughout. Application code is instrumented with the AWS X-Ray SDK for distributed tracing, which requires re-instrumentation to migrate to an open standard like OpenTelemetry. Log querying and alerting are built on CloudWatch Logs Insights with a substantial library of saved queries and alert rules written in CloudWatch's proprietary query language — accumulated over years of tuning the media processing pipeline — that would need to be recreated in any target platform's query language. CloudWatch dashboards and composite alarms are tightly coupled to CloudWatch-native metrics and namespaces. There is no OpenTelemetry instrumentation in place today. Migrating observability would require re-instrumenting tracing across the transcoding and orchestration services, rewriting the saved-query and alerting library, and rebuilding dashboards — representing months of rework alongside the broader migration effort."}
**AI for F004:** tier Medium, value 6.0 — The team has "accumulated over years of tuning" CloudWatch expertise and "months of rework" to re-instrument tracing and rebuild dashboards, with no other target having this depth — deep proprietary-observability expertise that must be rebuilt meets Medium, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 high in Medium is defensible given depth of accumulated expertise with no other target holding it.
    - [us.openai.gpt-5.6-terra] FAIL: No stated people-dimension evidence supports a high-Medium skills placement or value of 6.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 6, high in Medium, rests on no stated team-expertise fact. The evidence at most supports Small, in the 1-3 band.
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 is top of Medium, consistent with 'years of tuning' depth and no other target selected.
    - [us.openai.gpt-5.6-terra] FAIL: Value 6 presumes a high Medium skills gap, whereas no people-dimension evidence supports placing this response in the F004 band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 6 is the top of Medium, with no people evidence; it is at least 3 points above a Small placement.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/WCQ008->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes. The workload uses AWS CloudFormation as its primary IaC tool, with Step Functions workflows defined in Amazon States Language for orchestrating the transcoding pipeline. Deployment is managed through AWS CodePipeline. None of these have portable equivalents or automated translation paths — CloudFormation templates must be rebuilt from scratch for any other provider, the Step Functions state machine definitions are AWS-proprietary and cannot be migrated directly, and CodePipeline has no cross-provider equivalent. Deployment tooling would need to be fully rebuilt to move this workload."}
**AI for F003:** tier Large, value 9.0 — AWS has "CloudFormation templates must be rebuilt from scratch... Step Functions state machine definitions are AWS-proprietary... CodePipeline has no cross-provider equivalent" while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale reframes workload tooling as 'entire deployment governance' org apparatus, an inference the answer does not state about the organisation's process.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates that the workload has an entire deployment-governance apparatus in provider-native tooling; the answer states only specific deployment and orchestration tools.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale cites AWS tooling and the lack of portable equivalents from the answer, and notes Azure and GCP are not selected, which the item states. 'Entire deployment governance' is a slight stretch but reasonable.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'entire deployment governance in provider-native tooling', an org-process generalisation inferred from workload deployment technology the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims an entire deployment-governance capability in provider-native tooling, but the answer only describes this workload's deployment tools and workflows.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted CloudFormation, Step Functions and CodePipeline claims come from the response. 'No target has any equivalent' follows from the response's 'no portable equivalents' and its statement that CodePipeline has no cross-provider equivalent. The rationale makes no good/bad argument.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts the workload's technology facts as 'entire deployment governance in provider-native tooling', an organisational-process claim the answer does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says all targets lack the tooling, but AWS is itself a listed target and the answer identifies AWS as using the tooling; it also overstates workload deployment tooling as entire deployment governance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The claims come from the answer. Treating the other targets as lacking the tooling follows from the AWS-tied workload answer and the statements that nothing is portable and the tooling must be fully rebuilt.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale names providers, correctly treats azure/gcp as unselected, and cites the deployment-tooling facts stated in the answer.
    - [us.openai.gpt-5.6-terra] PASS: AWS-native CloudFormation, Step Functions, and CodePipeline, their lack of portable equivalents, and the need to rebuild deployment tooling are all stated or reasonably inferred from the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The tooling facts and the 'fully rebuilt' quote come from the response. 'All targets lack these' is slightly loose, since AWS is both current and a target, but it is a reasonable inference from 'no portable equivalents'.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'entire deployment governance in provider-native tooling', an org-wide process claim the answer does not state—it only describes this workload's deployment tools.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale upgrades workload deployment tooling into an 'entire deployment governance' apparatus, which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale restates the answer: CloudFormation, Step Functions and CodePipeline with no portable equivalents. 'No target has any equivalent' is a reasonable inference from the answer and the unselected targets.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/WCQ008->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes. The workload uses AWS CloudFormation as its primary IaC tool, with Step Functions workflows defined in Amazon States Language for orchestrating the transcoding pipeline. Deployment is managed through AWS CodePipeline. None of these have portable equivalents or automated translation paths — CloudFormation templates must be rebuilt from scratch for any other provider, the Step Functions state machine definitions are AWS-proprietary and cannot be migrated directly, and CodePipeline has no cross-provider equivalent. Deployment tooling would need to be fully rebuilt to move this workload."}
**AI for F003:** tier Large, value 9.0 — AWS has "CloudFormation templates must be rebuilt from scratch... Step Functions state machine definitions are AWS-proprietary... CodePipeline has no cross-provider equivalent" while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states only workload technology (CloudFormation/Step Functions/CodePipeline), not the organisation's deployment governance process/tooling; a technology fact cannot alone establish an org-process imbalance, so Large is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-specific deployment technology, not organisational governance, operating processes, or process tooling across targets; technology alone cannot establish a Large F003 process imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: CloudFormation, Step Functions and CodePipeline are all AWS-native deployment tooling with 'no cross-provider equivalent'. That matches the Large example of deployment governance in provider-native tooling with no portable equivalent. Medium is adjacent and arguable.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states the workload's deployment tooling (technology), not an org-wide single-provider governance apparatus; a provider-shaped pipeline needing adaptation fits Medium, not a net-new org layer (Large).
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-specific workload technology, not an organisational governance, operating-process, or deployment-governance apparatus that must be built across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: CloudFormation IaC, Step Functions and CodePipeline all lack a portable equivalent, and the deployment tooling must be fully rebuilt. That is close to the Large example of deployment governance and CI/CD in provider-native tooling. Medium (templates rewritten) is adjacent and plausible.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states only technology facts (IaC, orchestration, pipeline tooling); F003 cross-provider rules forbid inferring an org process/governance gap from technology alone, so the Large process tier is unsupported.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-shaped deployment tooling for this workload, but not an entire organisational deployment-governance or foundation apparatus; Medium bounded process/tooling adaptation fits better than Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: The deployment tooling (CloudFormation, CodePipeline) has no portable equivalent and must be fully rebuilt on every target. That matches the Large example of deployment governance in provider-native tooling, and the answer implies no second-provider tooling exists.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Entire deployment/CI-CD tooling in provider-native constructs with no portable equivalent matches the Large row for F003 process/tooling.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes a workload-specific AWS-native deployment toolchain needing rebuild, but not an entire organisational governance, foundation, or deployment apparatus built from scratch; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response says the IaC, orchestration and CI/CD tooling has no portable equivalent and must be fully rebuilt. That plausibly matches the Large example of deployment governance in provider-native tooling. Medium is adjacent, so Large is acceptable.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response is a technology fact about this workload's IaC/tooling, not the organisation's deployment governance apparatus; inferring org-wide Large process from the technology alone is barred, so Large overstates the process imbalance.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes provider-native deployment tooling for this workload, but not an entire organisational deployment-governance or foundation apparatus; Medium provider-shaped tooling adaptation fits better than Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response says deployment tooling would need to be fully rebuilt and CodePipeline has no cross-provider equivalent, so the deployment apparatus is wired to AWS. Large fits the 'deployment governance in provider-native tooling with no portable equivalent' example. Medium is arguable, but Large is acceptable.

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/WCQ008->F003 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes. The workload uses AWS CloudFormation as its primary IaC tool, with Step Functions workflows defined in Amazon States Language for orchestrating the transcoding pipeline. Deployment is managed through AWS CodePipeline. None of these have portable equivalents or automated translation paths — CloudFormation templates must be rebuilt from scratch for any other provider, the Step Functions state machine definitions are AWS-proprietary and cannot be migrated directly, and CodePipeline has no cross-provider equivalent. Deployment tooling would need to be fully rebuilt to move this workload."}
**AI for F003:** tier Large, value 9.0 — AWS has "CloudFormation templates must be rebuilt from scratch... Step Functions state machine definitions are AWS-proprietary... CodePipeline has no cross-provider equivalent" while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: With no org-process fact established, the Large value 9 has no basis in this factor's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not establish a qualifying F003 process/tooling imbalance, the Large-band value of 9 is unsupported.
    - [us.anthropic.claude-sonnet-5-5] PASS: 9 is high in the Large band. A middle value of about 8 would be more cautious, but 9 is within 1 point of that.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 9 rests on the overstated Large tier; a Medium placement would be far lower.
    - [us.openai.gpt-5.6-terra] FAIL: There is no stated process-dimension imbalance to support a Large-band placement or a value of 9 for multicloud maturity.
    - [us.anthropic.claude-sonnet-5-5] PASS: Large with the whole deployment apparatus rebuilt suggests about 8-9. A 9 is within 1 point of that.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen tier's band and placement, value 9 sits in the upper part as placement 'high' names; judged independently of the tier error.
    - [us.openai.gpt-5.6-terra] FAIL: Even if treated as Large, the stated gap is limited to one workload's deployment tooling, which places the evidence nearer the lower Large range than value 9.
    - [us.anthropic.claude-sonnet-5-5] PASS: A 9 is on the high side, since the answer mentions tooling and not approval workflows or governance. It is still within 1 point of a middle-to-high Large placement of about 8.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets (azure, gcp) lack it entirely — more than one target lacking supports high placement, value 10.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 10 is the top of Large despite evidence limited to one workload's deployment tooling, rather than an organisation-wide parallel process and tooling build-out.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the very top of the band, which this factor's ceiling rule reserves for a net-new parallel organisational layer. The response only shows deployment tooling that needs rebuilding, so about 7-8 is right and 10 is 2 or more away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the AI's chosen Large band, 9 is consistent with its placement reasoning; value placement is not the defect here.
    - [us.openai.gpt-5.6-terra] FAIL: Given the bounded workload-specific tooling evidence, the evidence sits at most near the upper Medium band, so value 9 is substantially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 for 'high' overstates the evidence. The answer gives only deployment tooling and says nothing on governance, FinOps or a wider apparatus, nor on the state of azure or gcp. Middle (about 7-8) fits better, so 9 is 2 points off.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vmware-renewal-dc-exit/WCQ005->F002 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use networking approaches that are not based on industry-standard protocols or broadly supported patterns?
**Answer:** {"workload_answer": "The estate relies on VMware NSX micro-segmentation: east-west traffic between the ~600 VMs is controlled by hundreds of distributed-firewall rules written against NSX security groups and tags rather than IP ranges. Those rules carry the security posture of the contact-centre and back-office tiers. A cloud provider's security groups or NSGs match traffic differently, so the rules can't simply be copied across — each one has to be rewritten in the target's firewall model and re-tested to confirm it still allows and blocks the same traffic, with security sign-off before cutover. That is months of work."}
**AI for F002:** tier Large, value 8.0 — "hundreds of distributed-firewall rules written against NSX security groups and tags" that "can't simply be copied across — each one has to be rewritten" meets Large networking fabric that only resolves within one provider, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Group/tag-referenced firewall semantics resolving only within NSX supports Large networking-fabric interoperability break; defensible though the drag leans toward F001.
    - [us.openai.gpt-5.6-terra] PASS: The NSX-specific distributed-firewall and tag model governs east-west traffic across roughly 600 VMs and requires broad re-authoring in each target firewall model; Large is a defensible fit.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is about firewall rules that control east-west traffic, not an inter-component interface or integration mechanism. The components can still talk over standard protocols once the rules are rewritten. The answer states no provider-scoped identity, orchestration or event fabric, so Large is an overreach. At most Small or Medium fits, or the link is invalid.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer describes firewall-policy rewriting (segmentation/security posture), not an inter-component interface or trust/orchestration fabric that stops components interoperating until a bridge is built; Large overstates F002's dimension, which the stated facts support only weakly.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports a substantial bounded translation and validation project for firewall-policy semantics, better matching Medium than Large, which requires the inter-component interface or networking fabric itself to resolve only within one provider.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response is about firewall rule translation for security policy, not about how components interoperate over standard protocols. It does not state that any inter-component interface only resolves within one provider. At most it is a small or medium bounded mediation, so Large is not supported.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The NSX networking fabric reading supports a Large interoperability break; a lower tier is adjacent but Large fits roughly as well.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports a bounded, validated adaptation of firewall-policy semantics, which fits Medium better than Large's provider-scoped inter-component interface with no standard path until a bridge is built.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is about rewriting security-policy rules, not an inter-component interface that only resolves inside one provider. Components can still talk over standard protocols once the rules are rewritten and validated, which fits Medium (a bounded adaptation with validation) better than Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Firewall rules filter east-west traffic; they are not an inter-component interface that only resolves within one provider — components still talk over standard protocols, so Medium (connectivity substrate) fits better than Large.
    - [us.openai.gpt-5.6-terra] PASS: The provider-specific distributed-firewall security-group and tag model governs east-west component traffic and must be re-authored for the target model, reasonably fitting a Large networking-fabric interoperability break.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response is about rewriting firewall policy, not about components failing to interoperate. Nothing says the inter-component interface, identity or event fabric only resolves in one provider. At most this is Small or Medium, so Large overstates it.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: East-west firewall fabric across ~600 VMs framed as networking fabric only resolving within one provider fits Large; Medium also plausible, adjacent tiers acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports a Medium interoperability drag: differing firewall traffic models require bounded rule translation and validation, but it does not establish that component interfaces cannot interoperate until a new provider-scoped integration fabric is built.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is about rewriting firewall policy, not about components being unable to interoperate over standard protocols. Nothing states that the interface or identity plane resolves only inside one provider, so Large overstates it. At most a bounded Medium adaptation.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vmware-renewal-dc-exit/WCQ009->F006 — **FAIL (20% pass, 1/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include components where you lack access to the source code?
**Answer:** {"workload_answer": "The estate includes several closed-source vendor appliances delivered as sealed VMware virtual appliances, including a session border controller, a load balancer and a security inspection appliance, for which the organisation has no source code and only VMware-format images. The managed VMware targets run vSphere, so the images could in principle boot there, but the vendors certify and support these appliances only as on-premises vSphere virtual appliances and have not certified, supported or offered them on the managed VMware cloud services; there is no supported path and no cloud SKU to run the existing images as they are. Equivalents would have to be re-procured as the vendor's cloud offering or replaced with the provider's native service. Until that is resolved these appliances sit in the critical path for call routing, traffic distribution and inspection and cannot simply be moved. Removing the blocker means re-procuring or re-architecting each appliance and re-validating the traffic paths, a significant effort with vendor and licensing dependencies."}
**AI for F006:** tier Large, value 9.0 — "no supported path and no cloud SKU to run the existing images as they are" and appliances "sit in the critical path" meets Large load-bearing proprietary service with no equivalent that bars running elsewhere, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'no equivalent that bars running elsewhere', but the answer explicitly states equivalents exist (re-procure vendor's cloud offering or replace with native service), contradicting the 'no equivalent' claim.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims there is “no equivalent that bars running elsewhere,” but the answer explicitly states equivalents can be re-procured as the vendor cloud offering or replaced with provider-native services.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale describes a service 'with no equivalent that bars running elsewhere at all', but the response states equivalents can be re-procured or replaced. Only the images, not the capability, lack a supported path.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted words are in the answer and the critical-path claim is stated verbatim; no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims there is no equivalent that bars running elsewhere, but the answer expressly states equivalents could be re-procured as the vendor cloud offering or replaced with provider-native services.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims a 'no equivalent that bars running elsewhere'. The answer states equivalents exist (vendor cloud offering or native service), so this contradicts it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted phrases 'no supported path and no cloud SKU' and 'sit in the critical path' are in the answer; consequences are stated, no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims there is “no equivalent delivery path,” but the answer explicitly states possible equivalents: the vendor's cloud offering or the provider's native service.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims 'no equivalent delivery path', but the answer says equivalents could be re-procured as the vendor's cloud offering or replaced with the provider's native service.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes 'certify and support...only as on-premises vSphere', 'no supported path and no cloud SKU', 'critical path' are stated in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully cites the stated on-premises-only certification and support, lack of cloud SKU or supported path, and the appliances' critical-path role.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims the appliances are barred from running elsewhere, 'high in the tier'. The answer contradicts this by saying cloud equivalents can be re-procured or replaced, so the rationale overstates the facts.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'no-equivalent-exists...bars running elsewhere at all', which the answer contradicts by stating equivalents can be re-procured or replaced.
    - [us.openai.gpt-5.6-terra] FAIL: The answer explicitly describes vendor cloud offerings or provider-native replacements, so it does not establish a no-equivalent capability that bars running elsewhere at all.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the appliances meet a 'no-equivalent-exists capability that bars running elsewhere at all'. The answer states equivalents can be re-procured or replaced, so this misstates the workload.

---

### DOSSIER — Factors (readiness) — Factor tier justified — aws-locked-legacy-migration/WCQ001->F001 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The 200+ EC2 instances run on custom AMIs with EBS snapshots, so moving them means converting the images and remapping storage paths. The bigger issue is that the app pulls its credentials and instance identity straight from the EC2 metadata service at 169.254.169.254 — those calls are hardcoded and would have to be found and reworked for anywhere else. The Lambda functions also lean on high memory settings and long timeouts, and the CI/CD and monitoring that build and ship the compute artifacts are all AWS-native."}
**AI for F001:** tier Small, value 3.0 — "converting the images and remapping storage paths" and "calls are hardcoded and would have to be found and reworked" meet Small mechanical/config steps from a known playbook, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hardcoded metadata-service calls must be found and reworked plus AMI/EBS conversion and Lambda limits are bounded adaptation projects needing validation — Medium fits better than Small (more than config) or Large (no core rewrite).
    - [us.openai.gpt-5.6-terra] PASS: Hardcoded EC2 metadata identity calls needing discovery and rework, plus Lambda limit differences and AWS-native artifact tooling, support several bounded adaptation tasks rather than a core rewrite.
    - [us.anthropic.claude-sonnet-5-5] PASS: Hardcoded EC2 metadata calls to find and rework, Lambda memory and timeout settings, image conversion and AWS-native CI/CD add up to several bounded adaptations with the logic kept. That fits Medium, not a core rewrite and not a single procedure.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The hardcoded metadata/identity credential calls that must be found and reworked, plus AWS-native CI/CD and monitoring, are bounded adaptation needing code change and validation — Medium, not a no-validation Small playbook step.
    - [us.openai.gpt-5.6-terra] FAIL: Hardcoded EC2 metadata credential and identity calls that must be found and reworked describe a bounded code/API retargeting project, fitting Medium better than Small mechanical configuration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states more than one mechanical step. Hardcoded EC2 metadata calls that carry credentials and instance identity must be found and reworked in code. Lambda functions lean on high memory and long timeouts, which matches the Medium example of exceeding another provider's limits. The CI/CD and monitoring are AWS-native. Together these form a bounded adaptation project that needs validation, which is Medium rather than Small.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Hardcoded metadata-service identity calls to be found and reworked everywhere, Lambda hard limits and AWS-native CI/CD together describe a bounded adaptation needing validation — Medium — not a single playbook step; AI understated to Small.
    - [us.openai.gpt-5.6-terra] FAIL: Hardcoded EC2 metadata credential and identity calls that must be found and reworked are a bounded API/identity adaptation project, fitting Medium better than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states several separate adaptation items: image and storage conversion, hardcoded EC2 metadata credential and identity calls to find and rework, Lambda high-memory and long-timeout settings, and AWS-native CI/CD and monitoring. Together these are a bounded adaptation project needing validation, which is Medium (the Medium examples include serverless functions exceeding another provider's limits), not a single mechanical step.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Hardcoded metadata/identity calls that must be found and reworked plus Lambda execution-limit adaptation and AWS-native CI/CD are Medium-shaped validation projects; stated facts support Medium, not Small.
    - [us.openai.gpt-5.6-terra] FAIL: The hardcoded EC2 metadata credential and identity calls must be found and reworked, which is a bounded code/API adaptation project better fitting Medium than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states several adaptations. Image conversion and storage remapping are Small, but hardcoded EC2 metadata calls that must be found and reworked are a code and identity change. Lambda memory and timeout settings may exceed other providers' limits, which matches a Medium example. The CI/CD and monitoring are AWS-native. Together these point to Medium, not Small.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hardcoded metadata calls, image conversion, Lambda limits and AWS-native CI/CD are multiple bounded adaptations with validation — Medium, not a core rewrite (Large) or single step (Small).
    - [us.openai.gpt-5.6-terra] PASS: Hardcoded EC2 metadata credential and identity calls requiring discovery and rework support a bounded retargeting effort, and Medium fits better than a purely mechanical Small change.
    - [us.anthropic.claude-sonnet-5-5] PASS: The hardcoded EC2 metadata-service calls for credentials and identity, the Lambda memory and timeout settings, and the AWS-native CI/CD are bounded adaptations that keep the workload's logic. That fits Medium; none of it is a wholesale rebuild of a core layer, so Large does not fit.

---

### DOSSIER — Factors (readiness) — Factor value justified — aws-locked-legacy-migration/WCQ001->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The 200+ EC2 instances run on custom AMIs with EBS snapshots, so moving them means converting the images and remapping storage paths. The bigger issue is that the app pulls its credentials and instance identity straight from the EC2 metadata service at 169.254.169.254 — those calls are hardcoded and would have to be found and reworked for anywhere else. The Lambda functions also lean on high memory settings and long timeouts, and the CI/CD and monitoring that build and ship the compute artifacts are all AWS-native."}
**AI for F001:** tier Small, value 3.0 — "converting the images and remapping storage paths" and "calls are hardcoded and would have to be found and reworked" meet Small mechanical/config steps from a known playbook, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Several adaptations (metadata rework, image conversion, Lambda limits, AWS-native CI/CD) stack up, placing value high in the 4-6 band; 6 is within 1 point of a sensible placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 6 reasonably reflects the upper end of Medium because multiple concrete adaptation areas are stated.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 6 is the top of the Medium band. Several adaptation items support placing it high, though the response gives no validation cycle, so 5 would also be reasonable. This is within 1 point of my placement.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the Small band the AI's value 3 sits high, consistent with its placement reasoning (though the tier itself is misjudged).
    - [us.openai.gpt-5.6-terra] FAIL: The stated adaptation effort sits in the Medium band rather than at the top of Small, so value 3 materially understates the evidence.
    - [us.anthropic.claude-sonnet-5-5] PASS: Within the Small band, 3 (high) is a sensible placement for several separate steps. The mismatch is in the tier, not the value.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Evidence sits in Medium; value 3 at top of Small is in the wrong band relative to where the stated rework-and-validate effort places it.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a Medium-band placement for multiple adaptation tasks, so value 3 is materially below the supported range.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 3 sits at the top of the Small band. With Medium as the right tier, a value of about 5 is expected, so 3 is more than 1 point away and in the wrong band.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 3 is top of Small, but the evidence supports the Medium band; the chosen value sits in the wrong tier's band given the stronger facts.
    - [us.openai.gpt-5.6-terra] FAIL: The stated identity-call rework supports a Medium-band placement, so value 3 materially understates the supported effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: With Medium as the right tier, I would place the value around 4-5. A value of 3 is 2 points away and sits in the wrong band.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 sits high in the Medium band (4-6), justified since several adaptation projects run together, which the response states.
    - [us.openai.gpt-5.6-terra] PASS: Value 6 is reasonable at the upper end of Medium given the hardcoded identity integration alongside image, storage-path, Lambda-setting, and AWS-native delivery dependencies.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 6 (high in Medium) is defensible because several adaptation items run together: metadata calls, Lambda settings, CI/CD and image conversion. A placement of 5 or 6 is acceptable, and the AI is within 1 point.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — aws-locked-legacy-migration/WCQ002->F002 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "Yes. The RDS Postgres instances carry a lot of the ERP logic as PL/pgSQL stored procedures and triggers — order validation, inventory reconciliation and the financial posting all run inside the database rather than in the Java app. The DynamoDB side uses a single-table design where the partition and sort keys encode the entity relationships, and the data-access code sets consistency per call (strongly consistent for financial records, eventually consistent for reporting)."}
**AI for F002:** tier Small, value 3.0 — "PL/pgSQL stored procedures and triggers" and DynamoDB single-table design with per-call consistency meet database-specific features mediable through a standard interface, high in the Small tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites stored procedures and DynamoDB single-table per-call consistency, all stated in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although the database facts are stated, the rationale adds that they are mediable through a standard interface, which the answer never states or reasonably establishes.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts these features are 'mediable through a standard interface'. The answer does not state that. PL/pgSQL logic and a DynamoDB key design are not obviously mediable, so this is an unsupported claim.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts the features are 'mediable through a standard interface' with no rework, a claim the answer does not state and that its embedded stored-procedure logic contradicts.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that the database-specific features are mediable through a standard interface; that is an unsupported assertion.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says these features are 'mediable through a standard interface'. The answer does not state this, and stored procedures with a DynamoDB single-table design are not plainly mediable that way, so it is an unsupported claim.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts the features are 'mediable through a standard interface', a mediability claim the answer never states.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not establish that the PL/pgSQL and DynamoDB constructs are mediable through a standard interface with no rework or validation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claim that PL/pgSQL procedures and the DynamoDB single-table design are mediable through a standard interface is not stated in the answer and is not a reasonable inference. Stored procedures and triggers are not mediable without rework.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites single-table partition/sort key design and per-call consistency, all stated in the workload answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully cites the stored procedures, encoded partition/sort-key relationships, and per-call consistency settings stated in the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale cites the stored procedures and triggers, the partition and sort key design, and per-call consistency. All are in the answer, and the integration-path link is a reasonable inference.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both cited facts are stated in the answer; no fabricated claim or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale quotes the stated stored procedures, single-table design, relationship keys, and per-call consistency settings without inventing a concrete workload fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale cites the stored procedures, triggers and single-table design, all stated in the answer. The quote lightly paraphrases the key-encoding wording, which is acceptable.

---

### DOSSIER — Factors (readiness) — Factor tier justified — aws-locked-legacy-migration/WCQ002->F002 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the data layer use database-embedded business logic or database-specific features?
**Answer:** {"workload_answer": "Yes. The RDS Postgres instances carry a lot of the ERP logic as PL/pgSQL stored procedures and triggers — order validation, inventory reconciliation and the financial posting all run inside the database rather than in the Java app. The DynamoDB side uses a single-table design where the partition and sort keys encode the entity relationships, and the data-access code sets consistency per call (strongly consistent for financial records, eventually consistent for reporting)."}
**AI for F002:** tier Small, value 3.0 — "PL/pgSQL stored procedures and triggers" and DynamoDB single-table design with per-call consistency meet database-specific features mediable through a standard interface, high in the Small tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Proprietary query dialects and single-table key encoding are Medium ('proprietary query dialects, non-standard type systems'); the Small row's own note says proprietary features needing re-mapping are Medium, so Small undersizes.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not establish an inter-component interface, standard-protocol path, or that these database features are mediable without rework; it does not support Small interoperability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Stored procedures and a single-table key design are not an inter-component interface or integration mechanism that only resolves in one provider. Nothing in the answer bears on cross-platform interoperability, so the pair should be unlinked or sit at the lowest tier. Small is only defensible if it stays low.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response describes embedded logic/DB features rather than clear cross-platform component interoperation, so a low tier is defensible though Medium is arguable; adjacent and acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The DynamoDB key-encoded relationship model and per-call consistency settings in data-access code indicate a provider-specific data construct requiring bounded adaptation and validation, better fitting Medium than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states nothing about inter-component interfaces such as identity, events or orchestration. Database features (stored procedures, DynamoDB key design) are not provider-scoped interfaces. The link is weak, and any link would sit at Small or Medium, so the AI's Small is arguably acceptable, but the justification is thin.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Proprietary query dialects/type systems and DB-level logic in the data path fit Medium; Small is wrong since the test flags proprietary features needing re-mapping as Medium, not Small.
    - [us.openai.gpt-5.6-terra] FAIL: The DynamoDB data model and per-call consistency behavior are provider-specific data constructs in an application data-access path, better fitting a bounded Medium mediation and validation effort than Small configuration-only interoperability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer is about data-layer logic and data-model features, with nothing on component interoperability. The AI called the stored procedures and DynamoDB design 'mediable through a standard interface', which the answer does not support. DB-specific logic and the DynamoDB model fit Medium (proprietary dialects) better than Small.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Provider-specific data constructs (single-table keys, per-call consistency, proprietary dialect) in the integration path match Medium's standards-expressible-but-mediated row.
    - [us.openai.gpt-5.6-terra] PASS: The encoded DynamoDB entity relationships and per-call consistency choices are database-specific data constructs in an interaction path, fitting bounded Medium adaptation.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer only weakly bears on cross-platform interoperability. The DynamoDB key-encoded data model and per-call consistency fit the Medium 'proprietary data constructs in the path' row, and Small is an adjacent, roughly equal fit.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Proprietary data constructs (PL/pgSQL, single-table partition/sort encoding) in the path match Medium's proprietary-dialect/data-construct intermediary.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes embedded database logic and a DynamoDB data model, but does not establish a provider-specific inter-component interface or integration path requiring Medium interoperability mediation.
    - [us.anthropic.claude-sonnet-5-5] PASS: The stated facts are database-level constructs: stored procedures and a key-encoded data model. They imply bounded mediation work on the data path, which fits Medium. Small is arguable but Medium is acceptable. Nothing states an identity, event or orchestration fabric that is itself provider-scoped, so Large is not supported.

---

### DOSSIER — Factors (readiness) — Factor tier justified — aws-locked-legacy-migration/WCQ004->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use direct point-to-point service connections rather than industry-standard integration patterns?
**Answer:** {"workload_answer": "Step Functions runs the core business workflows. The state machine definitions call Lambda, DynamoDB and Kinesis directly as named steps, and the retry conditions, branching and error handling all live in the state machine JSON rather than in the application code. EventBridge rules route events on business fields like order status and customer tier. Lambdas sit directly on Kinesis streams and work with AWS specifics like shard iterators and sequence numbers throughout. None of it goes through an adapter layer — the wiring is straight AWS service calls."}
**AI for F001:** tier Medium, value 5.0 — "retry conditions, branching and error handling all live in the state machine JSON" and "Lambdas...work with AWS specifics like shard iterators and sequence numbers" meet Medium SDK/API wrapper work needing validation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Control-flow logic (retry/branching/error handling) living in state machine JSON with no adapter is core logic that must be rebuilt to move — Large.
    - [us.openai.gpt-5.6-terra] PASS: Core business workflow control flow, retries, branching, and error handling reside in AWS Step Functions state-machine definitions, supporting a Large architectural/control-flow rebuild effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: Core business workflow control flow (retry, branching, error handling) sits in state machine JSON, with Kinesis shard-level specifics throughout. That plausibly means a core logic rewrite, so Large fits. Medium is adjacent and fits about as well.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Medium is defensible as bounded retargeting; Large is arguable but adjacent tiers fit roughly equally.
    - [us.openai.gpt-5.6-terra] FAIL: Core business workflow control flow, retries, branching, and error handling reside in AWS Step Functions definitions, which supports a Large core-architecture/control-flow rebuild rather than bounded Medium retargeting.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The core business workflows' control flow (retries, branching, error handling) lives in Step Functions JSON, with Kinesis shard-level code throughout and EventBridge routing on top. That is several layers of core logic that must be rewritten, which fits Large better than a bounded Medium adaptation.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Control-flow logic in provider JSON and AWS specifics throughout could support Large, but Medium (SDK/wrapper retargeting) is adjacent and fits roughly as well.
    - [us.openai.gpt-5.6-terra] FAIL: The core business workflows, branching, retries, and error handling reside in AWS Step Functions JSON with direct AWS service wiring, which indicates core architecture/control-flow rework and fits Large better than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Core business workflows run in Step Functions, with retry, branching and error handling living in the state-machine JSON. Lambdas are also tied to Kinesis shard iterators and sequence numbers throughout. That is core control-flow logic to rebuild, which fits Large better than a bounded Medium adaptation.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Control-flow logic (retry, branching, error handling) embedded in provider-specific state machine JSON must be re-authored to move — Large core-logic rebuild.
    - [us.openai.gpt-5.6-terra] PASS: Core business workflows, branching, retries, and error handling reside in AWS Step Functions definitions, supporting a Large architectural/control-flow rework rather than a bounded retargeting task.
    - [us.anthropic.claude-sonnet-5-5] PASS: Retry, branching and error-handling logic lives in the Step Functions JSON for the core business workflows. That control-flow logic must be rebuilt on a target, which is the Large 'core logic rewritten' shape.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Control-flow logic (retry/branching/error handling) embedded in Step Functions JSON and Kinesis-specific coupling means core logic must be re-authored to move — Large.
    - [us.openai.gpt-5.6-terra] PASS: Core business workflows, branching, retries, and error handling reside in AWS Step Functions definitions, while Kinesis-specific handling is woven through Lambdas, supporting a Large architectural rewrite drag.
    - [us.anthropic.claude-sonnet-5-5] PASS: The Step Functions state machines hold the core control flow (retries, branching, error handling), and the Lambdas are tied to Kinesis shard iterators and sequence numbers throughout. Moving means rewriting that core logic, so Large fits. Medium would be arguable but is not clearly better.

---

### DOSSIER — Factors (readiness) — Factor tier justified — aws-locked-legacy-migration/WCQ006->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "Yes. Security is deep in AWS. IAM carries hundreds of policies with cross-service trust across Lambda, Step Functions, SageMaker and EC2, including cross-account trust relationships built up over 8+ years. The 50TB+ estate across S3, RDS, DynamoDB and EBS snapshots is encrypted with AWS KMS (both AWS-managed and customer-managed keys), and the ciphertext cannot be read outside AWS without decrypting and re-encrypting the whole estate. Compliance-as-code runs as AWS Config rules and Security Hub controls in AWS's own rule formats, and everything feeds CloudTrail."}
**AI for F003:** tier Large, value 9.0 — AWS has compliance-as-code in Config/Security Hub and KMS encryption woven across 50TB+ estate while no other target is named — implies no equivalent governance process elsewhere, meeting Large 'parallel governance/compliance apparatus that does not exist today', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS-native compliance-as-code governance tooling with no apparatus on azure/gcp (unselected) supports building a parallel governance layer — Large.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-native compliance tooling shows provider-shaped process/tooling, but the response does not establish a net-new parallel organisational governance layer; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] PASS: AWS-native compliance-as-code with no other target selected is a provider-shaped governance apparatus. It sits between Medium and Large, and Large is defensible as an adjacent call.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS governance (Config/Security Hub, KMS estate) with Azure/GCP unselected implies parallel apparatus built from scratch — Large.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-native compliance tooling and rule formats show provider-shaped organisational tooling, but the response does not establish a net-new, load-bearing parallel governance apparatus requiring the Large tier; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states AWS Config rules and Security Hub controls and nothing like a from-scratch parallel governance layer, a customised landing zone or auto-remediation. Provider-shaped tooling that needs adapting is Medium, not Large.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS-only compliance-as-code governance (Config/Security Hub/CloudTrail) with azure/gcp unselected implies a parallel governance apparatus to build from scratch — Large.
    - [us.openai.gpt-5.6-terra] FAIL: Provider-native compliance tooling may require material adaptation, but the answer does not establish a net-new parallel organisational governance or compliance apparatus, so Medium fits better than Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: Medium is arguably the closer fit, since compliance-as-code in AWS rule formats is provider-shaped process that needs adapting. Large is defensible because no other target has any equivalent, so the tiers are roughly equal and the stated facts do not clearly favour Medium.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has compliance-as-code process/tooling; azure and gcp unselected = No equivalent, so a parallel apparatus is net-new — Large.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-native compliance tooling supports provider-shaped process/tooling requiring bounded adaptation, closer to Medium than a net-new parallel organisational layer required for Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: Compliance-as-code in AWS-native Config and Security Hub formats feeding CloudTrail is a provider-shaped process and tooling layer, and the answer ties it to AWS only. Medium and Large both fit about equally, so Large is acceptable.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS-only compliance/governance apparatus with Azure/GCP unselected implies a net-new parallel layer — Large fits.
    - [us.openai.gpt-5.6-terra] FAIL: AWS-native compliance tooling indicates provider-shaped organisational tooling, but the response does not establish that an entire parallel governance or operating apparatus must be built from scratch; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states provider-native compliance-as-code and encryption but no governance apparatus, landing zone or deployment pipeline. A provider-shaped process needing adaptation is Medium; Large (a net-new parallel organisational layer) is overstated.

---

### DOSSIER — Factors (readiness) — Factor value justified — aws-locked-legacy-migration/WCQ006->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "Yes. Security is deep in AWS. IAM carries hundreds of policies with cross-service trust across Lambda, Step Functions, SageMaker and EC2, including cross-account trust relationships built up over 8+ years. The 50TB+ estate across S3, RDS, DynamoDB and EBS snapshots is encrypted with AWS KMS (both AWS-managed and customer-managed keys), and the ciphertext cannot be read outside AWS without decrypting and re-encrypting the whole estate. Compliance-as-code runs as AWS Config rules and Security Hub controls in AWS's own rule formats, and everything feeds CloudTrail."}
**AI for F003:** tier Large, value 9.0 — AWS has compliance-as-code in Config/Security Hub and KMS encryption woven across 50TB+ estate while no other target is named — implies no equivalent governance process elsewhere, meeting Large 'parallel governance/compliance apparatus that does not exist today', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 middle sits reasonably within Large for a deep single-provider governance apparatus.
    - [us.openai.gpt-5.6-terra] FAIL: For the more supportable Medium process/tooling adaptation, 8 is far too high and sits in the Large band.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 as middle in Large is reasonable given the thin process detail in the answer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack it entirely and the AWS apparatus is deep/estate-wide, supporting high; 9 fits.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 places the evidence high in Large, whereas the stated provider-specific compliance tooling is more consistent with a bounded Medium adaptation effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 (high Large) is too strong for the thin process evidence. Medium at around 5-6 is the better placement.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 middle of Large band is sensible; targets lack it entirely but gap is governance-process scoped, mid placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 is in the Large band, whereas the stated provider-shaped compliance tooling supports a mid-Medium rather than Large placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is mid-band for Large. Given the tier choice, it is a reasonable placement.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: No second-provider process at all supports upper-middle; 8 middle is within range.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence is more reasonably mid-Medium; value 8 is in the Large band and substantially overstates the established process/tooling evidence.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 8 is in the middle of the Large band, and about 7 to 9 is reasonable for this evidence.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: More than one target lacks the apparatus entirely, supporting high placement; 9 fits.
    - [us.openai.gpt-5.6-terra] FAIL: For the better-supported Medium tier, the evidence sits around the middle or upper part of its 4-6 band, not at Large value 9.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9, high in Large, is far above the Medium band (4-6) where the evidence sits.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — azure-regulatory-mandate/DPQ_D001->F001 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 1):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "HITRUST CSF certification is required by our insurer contracts, and the specific services this workload depends on here — Azure Healthcare APIs, FHIR integrations, and Blob Storage for medical imaging — are within this provider's HITRUST-certified scope, with the HITRUST CSF inheritance package built on it. Moving the workload would mean re-verifying service-level HITRUST scope on the target and rebuilding that compliance evidence from scratch. No law forces this provider; it is where the certified implementation currently sits."}]}
**AI for F001:** tier Large, value 7.0 — "HITRUST CSF certification is required by our insurer contracts" with inheritance package built on Azure services, requiring "rebuilding that compliance evidence from scratch", meets Large sovereign/accreditation mandate, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's own words ('re-verifying service-level HITRUST scope ... rebuilding that compliance evidence from scratch') with no fabrication.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated need to re-verify HITRUST scope and rebuild compliance evidence from scratch.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words about re-verifying scope on the target and rebuilding compliance evidence are in the Azure entry, and the rationale adds no unstated facts.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts a 'sovereign/accreditation mandate' the response directly contradicts with 'No law forces this provider'.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale characterizes the answer as a Large sovereign/accreditation mandate, although the answer expressly says no law forces use of Azure.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted facts (insurer contract requirement, inheritance package, rebuilding evidence from scratch) are all in the response. Calling it a 'sovereign/accreditation mandate' is a stretch, but it is not a fabricated fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The quoted words ('re-verifying service-level HITRUST scope on the target' and 'rebuilding that compliance evidence from scratch') are stated in the answer, with no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes the stated need to re-verify HITRUST scope and rebuild compliance evidence from scratch.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words about re-verifying HITRUST scope and rebuilding compliance evidence appear in the response, and the rationale adds no unstated facts.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'a mandate that voids deployment elsewhere' but the response states the opposite ('No law forces this provider'), a mischaracterisation of the stated fact.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the mandate voids deployment elsewhere, while the answer explicitly says no law forces this provider and only requires target re-verification.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the mandate 'voids deployment elsewhere' and calls it a sovereign/accreditation mandate. The response states an insurer-contract requirement, says no law forces the provider, and says the workload can move after re-verification.

---

### DOSSIER — Factors (readiness) — Factor tier justified — azure-regulatory-mandate/DPQ_D001->F006 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "HITRUST CSF certification is required by our insurer contracts, and the specific services this workload depends on here — Azure Healthcare APIs, FHIR integrations, and Blob Storage for medical imaging — are within this provider's HITRUST-certified scope, with the HITRUST CSF inheritance package built on it. Moving the workload would mean re-verifying service-level HITRUST scope on the target and rebuilding that compliance evidence from scratch. No law forces this provider; it is where the certified implementation currently sits."}]}
**AI for F006:** tier Large, value 8.0 — "HITRUST CSF inheritance package built on" this provider's certified scope and "rebuilding that compliance evidence from scratch" meets non-portable compliance tooling and evidence pipelines that must be rebuilt and re-accredited, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance certification scope that differs and must be re-verified for in-scope services (Healthcare APIs, FHIR, Blob) is the explicit Medium process example; Medium is correct.
    - [us.openai.gpt-5.6-terra] PASS: Re-verifying provider-specific HITRUST-certified service scope and rebuilding associated evidence matches the Medium compliance-certification-scope re-verification example.
    - [us.anthropic.claude-sonnet-5-5] PASS: The Medium row names compliance certification scope that must be re-verified and evidence tooling that must be rebuilt, and the response states exactly that. Nothing states the exclusivity needed for Large.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Re-verifying HITRUST scope and rebuilding evidence on the target matches the Medium 'certification scope that differs and must be re-verified' row; Medium is correct.
    - [us.openai.gpt-5.6-terra] PASS: Provider-specific HITRUST-certified service scope and an Azure-built inheritance/evidence package requiring target re-verification match the Medium certification-scope and evidence-rebuild example.
    - [us.anthropic.claude-sonnet-5-5] PASS: Re-verifying service-level HITRUST scope on the target and rebuilding compliance evidence matches the Medium example of certification scope that differs and must be re-verified. It does not describe a bar on running elsewhere.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states HITRUST scope must be re-verified and evidence rebuilt — this matches the Medium example 'compliance certification scope that differs and must be re-verified, or evidence tooling that must be rebuilt' more closely than Large's load-bearing non-portable pipelines/re-accreditation; Medium fits better.
    - [us.openai.gpt-5.6-terra] FAIL: The stated compliance-scope re-verification and evidence rebuild fit the Medium certification/evidence rework example, not a Large load-bearing proprietary service or wholesale non-portable evidence pipeline.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response matches the Medium example of certification scope that must be re-verified and evidence tooling that must be rebuilt. It states no re-accreditation, no exclusivity and no barrier to running elsewhere (it says no law forces this provider), so Large overstates it.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Certification scope that differs and must be re-verified with evidence rebuilt matches Medium; HITRUST is a certification, services have equivalents, not a barring exclusivity.
    - [us.openai.gpt-5.6-terra] PASS: The Azure-specific HITRUST-certified service scope and required target re-verification/evidence rebuild fit the Medium certification-scope and compliance-tooling substitution effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: Compliance certification scope that must be re-verified on the target, plus evidence rebuilt, matches the Medium example. The services have equivalents elsewhere and nothing bars running elsewhere, so Large is not supported.

---

### DOSSIER — Factors (readiness) — Factor value justified — azure-regulatory-mandate/DPQ_D001->F006 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload have regulatory requirements which can only be met or evidenced by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "HITRUST CSF certification is required by our insurer contracts, and the specific services this workload depends on here — Azure Healthcare APIs, FHIR integrations, and Blob Storage for medical imaging — are within this provider's HITRUST-certified scope, with the HITRUST CSF inheritance package built on it. Moving the workload would mean re-verifying service-level HITRUST scope on the target and rebuilding that compliance evidence from scratch. No law forces this provider; it is where the certified implementation currently sits."}]}
**AI for F006:** tier Large, value 8.0 — "HITRUST CSF inheritance package built on" this provider's certified scope and "rebuilding that compliance evidence from scratch" meets non-portable compliance tooling and evidence pipelines that must be rebuilt and re-accredited, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 at the top of Medium (4-6) fits 'rebuilding evidence from scratch', a strong-within-tier re-verification.
    - [us.openai.gpt-5.6-terra] PASS: The insurer-required certification, several in-scope services, and target re-verification support a high-Medium value of 6.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 6 is the top of Medium. The response names several services in the core data path (Healthcare APIs, FHIR, Blob Storage), so 5 or 6 are both within 1 point of my placement.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is middle of the Medium band (4-6), fitting a bounded re-verification/rebuild project.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 sensibly places the stated scoped certification and evidence re-verification work in the middle of the Medium 4-6 band.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 is the middle of the Medium band 4-6, which fits the evidence.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band; if the correct tier is Medium (4-6), 8 is two or more points away and in the wrong band.
    - [us.openai.gpt-5.6-terra] FAIL: Value 8 is in the Large band, whereas the evidence supports a Medium-level service-certification and evidence re-verification effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 is in the Large band, while the evidence sits at Medium (about 5), so it is 3 points away and in a different tier.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is mid-band for Medium, consistent with a bounded re-verification plus evidence rebuild.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is a sensible middle-of-Medium placement for a stated re-verification and compliance-evidence rebuild without evidence of multiple deeply woven proprietary services.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 is the middle of the Medium band, which fits a bounded re-verification and evidence rebuild.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — azure-regulatory-mandate/DPQ_G001->F005 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "20TB patient records in Azure SQL and Cosmos DB"}]}
**AI for F005:** tier Small, value 3.0 — "20TB patient records in Azure SQL and Cosmos DB" meets Small infrequently-accessed/modest-volume dataset with budgetable egress, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's exact words with no fabrication, wrong-provider attribution, or direction argument.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states 20TB hosted in Azure, but does not state that it is a modest-volume dataset or supports a Small known-copy procedure.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale cites the 20TB and the Azure SQL and Cosmos DB hosting from the response. Calling 20TB 'modest-volume' is a debatable characterization, but it is not a fabricated fact and no direction argument is made.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale asserts 'infrequently-accessed' and 'budgetable egress' which the answer never states; the question in fact asks about frequent access, so these are unsupported fabrications.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states neither that the data is infrequently accessed nor that egress is budgetable, so those rationale claims are unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the dataset 'infrequently-accessed/modest-volume' with 'budgetable egress'. The answer states none of this, and the question is about frequent access. 20TB is not a modest volume.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer verbatim and makes no claim the answer does not state nor any good/bad direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites the stated 20TB patient records and their Azure SQL and Cosmos DB hosting, without fabricating workload facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the stated 20TB and the Azure SQL and Cosmos DB stores and invents no facts. Calling 20TB 'modest-volume' is a characterisation, not a fabrication.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'infrequently-accessed' and 'budgetable egress' as workload facts, but the answer states only 20TB in Azure SQL/Cosmos DB — neither access frequency nor egress is stated.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only the 20TB volume and storage services; it does not state that the data is infrequently accessed, modest-volume, or has budgetable egress.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the data 'infrequently-accessed/modest-volume' with 'budgetable egress'. The answer states none of this, and the question itself asks about frequent access, so these claims are fabricated.

---

### DOSSIER — Factors (readiness) — Factor tier justified — azure-regulatory-mandate/DPQ_G001->F005 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "20TB patient records in Azure SQL and Cosmos DB"}]}
**AI for F005:** tier Small, value 3.0 — "20TB patient records in Azure SQL and Cosmos DB" meets Small modest-volume data hosted in a provider, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 20TB with no stated multi-region/tiering/latency/residency friction lacks Medium's qualifying effort shape; bare modest-to-moderate volume supports Small (adjacent Medium fits about equally).
    - [us.openai.gpt-5.6-terra] FAIL: 20TB is a tens-of-TB dataset, which better supports Medium bounded data-migration friction than Small modest-volume copying.
    - [us.anthropic.claude-sonnet-5-5] PASS: 20TB sits on the Small/Medium boundary: it is tens of TB, but the response states no multi-region replication, tiering or cutover validation. Small and Medium fit about equally well, so Small is acceptable.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 20TB sits at the Small/Medium boundary; Small-high is defensible as an adjacent tier that fits roughly as well as Medium-low given no stated replication, tiering or validation.
    - [us.openai.gpt-5.6-terra] PASS: 20TB is substantial but no replication, tiering, cutover, latency, or transfer-duration facts are stated, so Small is a reasonable fit versus Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 20TB across two data stores (Azure SQL and Cosmos DB) with frequent access is in Medium's 'tens of TB' range. It is not a small, infrequently-accessed dataset, so it needs a planned and validated migration. Medium (low) fits better than Small.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Response states only 20TB volume and provider services with no multi-region replication, tiering, growth or validation markers; Small fits, and Medium (adjacent) fits only roughly, so the pick is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: 20TB is a tens-of-TB dataset and more closely supports Medium material, bounded data-migration friction than Small modest-volume copying.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states 20TB, which is 'tens of TB' and the Medium volume range. It sits in two live database engines (Azure SQL and Cosmos DB) that need consistency validation, and the question asks about frequent access. Small is for small, infrequently-accessed datasets 'well below' Medium volumes, so Medium at its low end fits better.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 20TB with no stated multi-region replication, tiering or cutover need sits between Small and Medium; Small is a defensible adjacent-tier call.
    - [us.openai.gpt-5.6-terra] FAIL: 20TB is a tens-of-terabytes dataset and more closely supports bounded Medium-scale data-migration friction than a modest Small-volume copy.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 20TB of patient records across two data stores, with the question asking about frequent access, falls in Medium's 'tens of TB' friction (planned, validated migration). Small is for small, infrequently-accessed datasets well below that volume.

---

### DOSSIER — Factors (readiness) — Factor tier justified — azure-regulatory-mandate/DPQ_G003->F006 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access from a service hosted by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Azure Healthcare APIs (FHIR Service): the platform ingests and transforms PHI using the provider's native FHIR R4 resources with custom Azure API Management policies, HL7 FHIR search parameter extensions, and SMART on FHIR authorization flows configured specifically within the provider's Cloud for Healthcare framework. The underlying patient data conforms to the HL7 FHIR R4 standard and is exportable as portable FHIR bundles; it is the operational configuration layer — the resource mappings, custom operation definitions, and API Management transformation policies — that constitutes proprietary artefacts requiring systematic rebuilding on any equivalent service. ExpressRoute provides <5ms connectivity to hospital networks. The dependency is compliance-driven: the HIPAA BAA with this provider and the HITRUST CSF certification are tied to the provider's Healthcare APIs specifically, making migration a regulatory re-certification event, not just a technical one."}]}
**AI for F006:** tier Large, value 9.0 — "HIPAA BAA with this provider and the HITRUST CSF certification are tied to the provider's Healthcare APIs specifically, making migration a regulatory re-certification event" and "resource mappings, custom operation definitions, and API Management transformation policies" requiring systematic rebuilding meet non-portable compliance tooling and a load-bearing proprietary service, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: HIPAA BAA and HITRUST CSF tied to the provider's Healthcare APIs making migration a regulatory re-certification event matches Large's non-portable compliance tooling that must be rebuilt and re-accredited.
    - [us.openai.gpt-5.6-terra] FAIL: The response more clearly supports Medium: a specialised provider service has an equivalent service, while proprietary extensions and compliance scope require systematic rebuilding and re-certification, not wholesale re-authoring or an absolute bar to running elsewhere.
    - [us.anthropic.claude-sonnet-5-5] FAIL: FHIR services are a category available elsewhere, and the response says the data is exportable and standards-based. The rebuild of the configuration layer plus certification re-verification matches the Medium rows, not a wholesale re-authoring or a bar on running elsewhere.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: FHIR Service is a provider-specific service in a category with cross-provider equivalents whose integration surface must be rebuilt and validated — Medium, not an absolute exclusivity barrier.
    - [us.openai.gpt-5.6-terra] PASS: Azure-native FHIR resources, API Management policies, extensions, and provider-specific authorization configuration describe a specialized provider service with an integration surface that must be rebuilt and re-verified.
    - [us.anthropic.claude-sonnet-5-5] PASS: A provider-specific Healthcare APIs service in a category with equivalents elsewhere, with its configuration and integration surface needing rebuild and re-certification, fits Medium. The response says the compliance ties are specific to this provider's Healthcare APIs, which could push toward Large. Medium is still a reasonable pick.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance certification tied to provider's Healthcare APIs as a re-certification event plus proprietary FHIR config artefacts supports Large; Medium also plausible, so acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes a specialised provider-specific service with proprietary configurations and a required regulatory re-certification, which fits Medium substitution, rebuilding, and validation rather than Large wholesale re-authoring or an absolute exclusivity barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The FHIR service is a specialised managed service in a category with cross-provider equivalents, and the data is exportable as portable FHIR bundles. The re-certification is a re-verification event, not a bar on running elsewhere, so Medium fits better than Large.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A provider-specific healthcare service in a category available elsewhere, with integration surface to rebuild and validate, matches Medium; Large is arguable but Medium fits the stated facts well.
    - [us.openai.gpt-5.6-terra] PASS: Azure-specific Healthcare APIs configuration, FHIR extensions, API Management policies, and SMART authorization flows describe a provider-specific service integration requiring substitution and rebuilding, which fits Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response describes a provider-specific managed healthcare API service in a category available elsewhere. Its extensions and policies must be rebuilt and validated, and certification scope must be re-verified. That matches the Medium rows.

---

### DOSSIER — Factors (readiness) — Factor value justified — azure-regulatory-mandate/DPQ_G003->F006 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access from a service hosted by a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Azure Healthcare APIs (FHIR Service): the platform ingests and transforms PHI using the provider's native FHIR R4 resources with custom Azure API Management policies, HL7 FHIR search parameter extensions, and SMART on FHIR authorization flows configured specifically within the provider's Cloud for Healthcare framework. The underlying patient data conforms to the HL7 FHIR R4 standard and is exportable as portable FHIR bundles; it is the operational configuration layer — the resource mappings, custom operation definitions, and API Management transformation policies — that constitutes proprietary artefacts requiring systematic rebuilding on any equivalent service. ExpressRoute provides <5ms connectivity to hospital networks. The dependency is compliance-driven: the HIPAA BAA with this provider and the HITRUST CSF certification are tied to the provider's Healthcare APIs specifically, making migration a regulatory re-certification event, not just a technical one."}]}
**AI for F006:** tier Large, value 9.0 — "HIPAA BAA with this provider and the HITRUST CSF certification are tied to the provider's Healthcare APIs specifically, making migration a regulatory re-certification event" and "resource mappings, custom operation definitions, and API Management transformation policies" requiring systematic rebuilding meet non-portable compliance tooling and a load-bearing proprietary service, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 is high in Large band (7-10); the regulatory re-certification tie plus proprietary config layer supports a high placement, consistent with my own.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits toward the upper end of Medium because several extensions and re-certification are stated, but value 9 is a high-Large placement and is materially above the supportable Medium range.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 is high in the Large band. With the tier at Medium (4-6), it is well outside the band, at least 3 points above the top.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 at top of Medium band is supported by multiple proprietary configuration objects to rebuild; within 1 of my placement.
    - [us.openai.gpt-5.6-terra] PASS: The answer identifies several proprietary artefacts requiring systematic rebuilding and a regulatory re-certification event, supporting a high-Medium value of 6.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 6 is the top of Medium. Rebuild plus a regulatory re-certification event plus the service sitting in the data path justify a high placement, so 6 is within 1 point of mine.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 high-band fits reinforcing facts (regulatory re-accreditation plus custom policies); within reasonable placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence fits the Medium band, likely toward its upper end because several proprietary artefacts and re-certification are stated; Large value 9 is therefore materially overstated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 9 is near the top of Large and implies a near-barrier. The evidence sits in Medium at about 5-6, which is 3 or more points away.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 is high in Medium band 4-6, supported by multiple proprietary extensions in the core PHI data/request path.
    - [us.openai.gpt-5.6-terra] PASS: Value 6 is justified at the high end of Medium because multiple proprietary extensions and configuration objects are stated, alongside a provider-tied regulatory re-certification event.
    - [us.anthropic.claude-sonnet-5-5] PASS: 6 is the top of Medium. The response states many extensions and configuration objects, a service in the core data path, and a new certification cycle, which supports high placement and is within 1 point of a reasonable pick.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — azure-regulatory-mandate/DPQ_O003->F003 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The BU has built extensive native IaC accelerators for this provider to support its HIPAA/HITRUST compliance requirements: a library of ARM templates and Bicep modules covering Azure Healthcare APIs, FHIR service configurations, Azure Policy definitions enforcing US data residency, and Blob Storage lifecycle policies for medical imaging data. These modules encode the organization's compliance baselines and are deployed org-wide through Azure DevOps pipelines with integrated HITRUST control validation steps. Recreating this library — including the compliance-encoded policy rules, the FHIR integration patterns, and the ExpressRoute connectivity templates — on another provider would require ground-up rebuilding of both the tooling and the embedded regulatory knowledge. The BU also holds Unified Support with a dedicated healthcare team supporting this environment."}]}
**AI for F003:** tier Large, value 9.0 — Azure has "a library of ARM templates and Bicep modules" with "compliance-encoded policy rules" deployed org-wide while AWS and GCP are not selected; "ground-up rebuilding of both the tooling and the embedded regulatory knowledge" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale rests on Azure's stated org-wide library and correctly notes AWS and GCP are not selected.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that Azure contains the entire deployment governance or that no portable equivalent exists; it describes an extensive accelerator library and pipelines.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale presents 'entire deployment governance in provider-native tooling with no portable equivalent' as if it matched the response, and uses the tier wording as a fact. The response states only IaC modules and org-wide Azure DevOps pipelines.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Cited phrases are from the Azure entry; correctly names AWS and GCP as not selected.
    - [us.openai.gpt-5.6-terra] PASS: The rationale correctly attributes the native accelerators and org-wide Azure DevOps deployment to Azure and correctly identifies AWS and GCP as unselected targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted phrases are all in the Azure entry, and AWS and GCP are correctly noted as not selected.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Claims rest on Azure's stated org-wide IaC accelerators; correctly notes AWS/GCP unselected.
    - [us.openai.gpt-5.6-terra] PASS: Azure’s native accelerators, org-wide deployment, and ground-up rebuilding are stated, and AWS and GCP being unselected correctly denotes their lack of the asked capability.
    - [us.anthropic.claude-sonnet-5-5] PASS: The claims about Azure's extensive native IaC accelerators, org-wide deployment, and AWS and GCP not being selected all match the answer. The Large wording is used only as the criterion met.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale faithfully names Azure's apparatus and AWS/GCP non-selection, all stated in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully attributes the library, org-wide compliance-baseline deployment, and ground-up rebuilding statement to Azure and correctly notes AWS and GCP were not selected.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's claims (the Azure library, org-wide deployment, AWS and GCP not selected, 'ground-up rebuilding of both the tooling and the embedded regulatory knowledge') are all in the answer.

---

### DOSSIER — Factors (readiness) — Factor tier justified — azure-regulatory-mandate/DPQ_O003->F003 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The BU has built extensive native IaC accelerators for this provider to support its HIPAA/HITRUST compliance requirements: a library of ARM templates and Bicep modules covering Azure Healthcare APIs, FHIR service configurations, Azure Policy definitions enforcing US data residency, and Blob Storage lifecycle policies for medical imaging data. These modules encode the organization's compliance baselines and are deployed org-wide through Azure DevOps pipelines with integrated HITRUST control validation steps. Recreating this library — including the compliance-encoded policy rules, the FHIR integration patterns, and the ExpressRoute connectivity templates — on another provider would require ground-up rebuilding of both the tooling and the embedded regulatory knowledge. The BU also holds Unified Support with a dedicated healthcare team supporting this environment."}]}
**AI for F003:** tier Large, value 9.0 — Azure has "a library of ARM templates and Bicep modules" with "compliance-encoded policy rules" deployed org-wide while AWS and GCP are not selected; "ground-up rebuilding of both the tooling and the embedded regulatory knowledge" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide deployment governance in Azure DevOps pipelines with no equivalent on unselected AWS/GCP matches Large 'entire deployment governance in provider-native tooling'.
    - [us.openai.gpt-5.6-terra] FAIL: The answer most directly supports Medium: provider-shaped reference templates, pipelines, and compliance tooling require substantial adaptation, but it does not establish that the entire organisational governance apparatus must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes IaC modules and compliance baselines that are Azure-shaped and need rebuilding, which is the Medium pattern (provider reference templates to rewrite). It does not state a missing governance, FinOps or landing-zone layer, so Large overstates it. The 'no portable equivalent' wording is not in the response.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure's org-wide deployment governance via Azure DevOps pipelines vs AWS/GCP not selected matches Large 'deployment governance in provider-native tooling with no portable equivalent'.
    - [us.openai.gpt-5.6-terra] PASS: Azure has an extensive, org-wide provider-native deployment and compliance tooling capability while both other targets lack the requested accelerators, implying a large parallel process/tooling build-out.
    - [us.anthropic.claude-sonnet-5-5] PASS: Org-wide Azure DevOps pipelines and compliance-encoded IaC, with AWS and GCP not selected, are plausibly a Large parallel deployment-governance build. The response also says 'ground-up rebuilding'. Medium (reference templates to rewrite) is arguable, but Large is defensible and the tiers are adjacent.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide deployment governance (Azure DevOps pipelines, IaC) in provider-native tooling with AWS/GCP not selected matches Large's parallel-apparatus build.
    - [us.openai.gpt-5.6-terra] PASS: Azure has an org-wide, provider-native compliance and deployment-tooling capability while both other targets lack the selected accelerator capability; rebuilding it from the ground up plausibly meets Large organisational tooling effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: Org-wide Azure DevOps pipelines and IaC compliance baselines exist only on Azure, and AWS and GCP are not selected, so a parallel deployment apparatus would have to be built. Large is defensible, and Medium (reference templates to rewrite) is adjacent.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide deployment governance (DevOps pipelines, HITRUST validation, policy baselines) in provider-native tooling with no portable equivalent, with AWS/GCP absent, matches Large.
    - [us.openai.gpt-5.6-terra] PASS: Azure has an extensive org-wide provider-native accelerator and deployment-validation apparatus while AWS and GCP lack the selected capability, supporting a large parallel process/tooling build-out.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts sit on the Medium/Large boundary. IaC templates 'must be rewritten' is a Medium example, but org-wide Azure DevOps pipelines with no second-provider apparatus (AWS and GCP not selected) and a 'ground-up' rebuild make Large defensible. Adjacent tiers fit about equally.

---

### DOSSIER — Factors (readiness) — Factor value justified — azure-regulatory-mandate/DPQ_O003->F003 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The BU has built extensive native IaC accelerators for this provider to support its HIPAA/HITRUST compliance requirements: a library of ARM templates and Bicep modules covering Azure Healthcare APIs, FHIR service configurations, Azure Policy definitions enforcing US data residency, and Blob Storage lifecycle policies for medical imaging data. These modules encode the organization's compliance baselines and are deployed org-wide through Azure DevOps pipelines with integrated HITRUST control validation steps. Recreating this library — including the compliance-encoded policy rules, the FHIR integration patterns, and the ExpressRoute connectivity templates — on another provider would require ground-up rebuilding of both the tooling and the embedded regulatory knowledge. The BU also holds Unified Support with a dedicated healthcare team supporting this environment."}]}
**AI for F003:** tier Large, value 9.0 — Azure has "a library of ARM templates and Bicep modules" with "compliance-encoded policy rules" deployed org-wide while AWS and GCP are not selected; "ground-up rebuilding of both the tooling and the embedded regulatory knowledge" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack it entirely and capability is deep/org-wide, supporting high placement; value 9 fits upper Large band.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence would sit near the high end of the Medium band, around 6, rather than at 9 in the Large band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 in Large is 2-3 points above where I would place it (Medium, about 5-6), and it assumes the wrong tier.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 (upper Large band 7-10) justified as two targets lack the apparatus entirely and the capability is deep and org-wide.
    - [us.openai.gpt-5.6-terra] PASS: Both AWS and GCP lack the capability, while Azure's capability is extensive and deployed org-wide, supporting a high Large-band value.
    - [us.anthropic.claude-sonnet-5-5] PASS: 9 is slightly high for a Large case where the response never says that no second-provider process exists. It is still within about 1 point of a reasonable 8.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 10 reflects deep, org-wide capability with both targets lacking it entirely; high placement is justified.
    - [us.openai.gpt-5.6-terra] PASS: The evidence describes extensive, organisation-wide native modules and integrated validation, with two targets lacking them, supporting a high Large value.
    - [us.anthropic.claude-sonnet-5-5] PASS: 10 is the very top of the band, which the ceiling rule reserves for a net-new parallel layer. Both AWS and GCP lack it, so a high placement of about 9 is right and 10 is within 1 point.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 high in Large band fits two targets lacking it entirely and a deep org-wide Azure capability.
    - [us.openai.gpt-5.6-terra] PASS: Value 9 sensibly reflects that both other targets lack a deep, organisation-wide Azure-native tooling and compliance-validation capability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 is high in Large. The response states only a rewrite of an IaC and pipeline library, with no regulated exit mandate or wholesale governance estate. My placement is Medium-high (6) or Large-low (7), so 9 is 2 or more points away.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — azure-regulatory-mandate/DPQ_O004->F006 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Epic and Cerner integrations come through the Azure Marketplace. HIPAA and HITRUST are enforced with Azure Policy's built-in regulatory compliance packs, Defender for Cloud's HITRUST/HIPAA initiative running continuous control checks, and Azure Policy assignments for US data residency — all mapped to HITRUST CSF through the provider's managed compliance tooling. Other providers have the equivalent managed baselines, but we'd have to set them up again, work through where they differ from HITRUST CSF, and re-validate the BAA and certification evidence."}]}
**AI for F006:** tier Large, value 7.0 — "Azure Policy's built-in regulatory compliance packs, Defender for Cloud's HITRUST/HIPAA initiative" and "re-validate the BAA and certification evidence" meets non-portable compliance tooling and evidence pipelines that must be rebuilt and re-accredited, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Cited phrases are taken verbatim from the Azure entry; no unstated facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale quotes the Azure-specific compliance tooling and the stated need to set up equivalents, reconcile HITRUST differences, and re-validate BAA and certification evidence.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words come from the response, and 'set them up again... re-validate the BAA and certification evidence' supports the claim that scope must be re-verified.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Cites 'enforced with Azure Policy' and the re-validate BAA/certification wording from the answer; no fabrication.
    - [us.openai.gpt-5.6-terra] PASS: The rationale relies on stated Azure compliance packs and the explicitly stated work to set up equivalents, reconcile HITRUST differences, and revalidate evidence.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words appear in the response, and the claim about re-verifying certification scope follows reasonably from it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'non-portable compliance tooling' while the answer states equivalents exist elsewhere, contradicting the response.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale claims non-portable compliance tooling and evidence pipelines must be rebuilt and re-accredited, but the answer states equivalent baselines exist and says they must be set up and evidence revalidated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the compliance tooling and evidence pipelines 'must be rebuilt and re-accredited', but the response states that equivalents exist and only re-validation is needed. Re-accreditation is overstated, and the Large criterion is applied as if the response said it.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer accurately on Azure enforcement and re-validation; no fabricated facts or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully uses the stated Azure tooling and the stated need to re-validate the BAA and certification evidence without inventing unsupported service details.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the answer. The rationale makes no fabricated claims and applies the compliance-certification-scope-differs row as the criterion met.

---

### DOSSIER — Factors (readiness) — Factor tier justified — azure-regulatory-mandate/DPQ_O004->F006 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Epic and Cerner integrations come through the Azure Marketplace. HIPAA and HITRUST are enforced with Azure Policy's built-in regulatory compliance packs, Defender for Cloud's HITRUST/HIPAA initiative running continuous control checks, and Azure Policy assignments for US data residency — all mapped to HITRUST CSF through the provider's managed compliance tooling. Other providers have the equivalent managed baselines, but we'd have to set them up again, work through where they differ from HITRUST CSF, and re-validate the BAA and certification evidence."}]}
**AI for F006:** tier Large, value 7.0 — "Azure Policy's built-in regulatory compliance packs, Defender for Cloud's HITRUST/HIPAA initiative" and "re-validate the BAA and certification evidence" meets non-portable compliance tooling and evidence pipelines that must be rebuilt and re-accredited, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance evidence tooling in a category available elsewhere that must be rebuilt and re-verified matches Medium 'certification scope that differs and must be re-verified'.
    - [us.openai.gpt-5.6-terra] PASS: The answer describes provider-specific managed compliance tooling with equivalent target baselines but required setup, framework mapping, and certification-evidence re-validation, matching a Medium substitution and validation effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: Compliance certification scope that differs and must be re-verified, with provider-managed tooling, matches the Medium example. The response says equivalents exist elsewhere, so it is not Large.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance certification scope differing and evidence tooling re-verified matches the Medium example exactly; equivalents exist so not Large.
    - [us.openai.gpt-5.6-terra] PASS: Azure Policy and Defender compliance tooling are provider-specific implementation surfaces, while the answer states equivalent managed baselines exist elsewhere but require setup and revalidation, fitting Medium substitution work.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure Policy compliance packs and the Defender initiative have equivalents elsewhere, and the response says certification evidence must be re-validated. That matches the Medium example of compliance certification scope that must be re-verified.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states equivalents exist ('equivalent managed baselines') — a portable substitution, squarely Medium's 'evidence tooling rebuilt/re-verified', not Large's non-portable row.
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly says other providers have equivalent managed baselines, so this supports a Medium substitution, setup, and validation effort rather than a Large wholesale rebuild of non-portable tooling.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response calls these 'equivalent managed baselines' elsewhere and says they only need to be set up again and re-validated. That is Medium: compliance certification scope that must be re-verified, or evidence tooling rebuilt. Large needs a load-bearing service with no equivalent that must be rebuilt wholesale, which the response does not state.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compliance certification/evidence tooling differs and must be re-verified with equivalents existing — Medium, not Large ceiling (no exclusivity barring elsewhere).
    - [us.openai.gpt-5.6-terra] PASS: The response states Azure-specific managed compliance tooling and differing certification scope requiring setup, mapping, and re-validation, matching the Medium compliance-evidence substitution path rather than a wholesale rebuild.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure Policy packs and Defender initiatives are provider-specific services with equivalents elsewhere. Re-setup and re-validation of the BAA and certification evidence match the Medium example of certification scope that must be re-verified.

---

### DOSSIER — Factors (readiness) — Factor value justified — azure-regulatory-mandate/DPQ_O004->F006 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Epic and Cerner integrations come through the Azure Marketplace. HIPAA and HITRUST are enforced with Azure Policy's built-in regulatory compliance packs, Defender for Cloud's HITRUST/HIPAA initiative running continuous control checks, and Azure Policy assignments for US data residency — all mapped to HITRUST CSF through the provider's managed compliance tooling. Other providers have the equivalent managed baselines, but we'd have to set them up again, work through where they differ from HITRUST CSF, and re-validate the BAA and certification evidence."}]}
**AI for F006:** tier Large, value 7.0 — "Azure Policy's built-in regulatory compliance packs, Defender for Cloud's HITRUST/HIPAA initiative" and "re-validate the BAA and certification evidence" meets non-portable compliance tooling and evidence pipelines that must be rebuilt and re-accredited, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 mid-band fits a bounded substitution with an audit/re-validation cycle.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is a sensible middle-Medium placement for several provider-specific compliance-tooling and certification-scope adaptation tasks.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 is mid-Medium and fits a known substitution path plus a new validation cycle.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 5 is mid-band Medium, consistent with a bounded re-verification effort.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is a sensible middle-of-Medium placement for provider-specific compliance tooling with known equivalents and a required validation cycle.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 is mid-band for Medium and fits: the response mentions Marketplace integrations and several Azure-specific tools, with equivalents available elsewhere.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 7 is Large's floor; the Medium band (4-6) is where the evidence sits, so 7 is in the wrong band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 7 is in the Large band, while the stated equivalent-baseline and revalidation work fits the Medium band around its middle or upper range.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Large 7 is the wrong band; the evidence sits at about Medium 4-5, so the value is 2 or more points off.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is mid-band and matches evidence of a bounded re-verification project with a new audit cycle.
    - [us.openai.gpt-5.6-terra] PASS: A middle Medium value is sensible because re-validation and evidence work are explicitly required, but the response also says equivalent managed baselines exist elsewhere.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 5 is mid-band for Medium and fits the bounded rework plus re-validation the answer describes.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — azure-regulatory-mandate/WCQ006->F002 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 2):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "The security is deeply tied to Azure across identity, encryption and compliance. Entra ID (Azure AD) handles identity using Azure's RBAC model, with role assignments and conditional access policies spanning the Healthcare APIs, FHIR service, Blob Storage and ExpressRoute — all authored in Azure's native format. Encryption uses Key Vault with customer-managed keys; the PHI ciphertext across Blob Storage (including the 5TB/month of medical imaging) and the FHIR datastores is bound to the Key Vault key hierarchy, so migrating means decrypting and re-encrypting the whole estate under a new KMS. Compliance runs as a large set of custom HIPAA/HITRUST initiative definitions in Azure Policy JSON, which would have to be re-authored on another platform, and the HIPAA BAA and HITRUST CSF scope sit specifically with Microsoft Cloud for Healthcare."}
**AI for F002:** tier Large, value 8.0 — "Entra ID handles identity using Azure's RBAC model...spanning the Healthcare APIs, FHIR service, Blob Storage and ExpressRoute — all authored in Azure's native format" meets Large provider-native inter-workload identity with no external identity plane, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted identity-plane words are copied verbatim from the answer; claim bears on cross-platform identity interoperability.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts provider-native inter-workload identity with no external identity plane, neither of which is stated or reasonably established by the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the answer. The 'inter-workload identity with no external identity plane' framing is the AI's inference, but it is tied to the stated Azure-native identity model and is a reasonable reading.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes identity facts stated verbatim in the workload answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states Azure-native identity and RBAC, but it does not state that there is no external identity plane, as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the answer. The 'no external identity plane' phrase is the criterion wording and a mild inference, not a fabricated workload fact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale uses the answer's exact wording about identity spanning the named services in Azure native format.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states Azure-native identity and RBAC, but does not state that there is no external identity plane or explicitly establish inter-workload identity.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts 'no external identity plane' and 'inter-workload identity'. The answer does not state either; it describes Entra ID RBAC role assignments, not workload-to-workload authentication.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The identity-plane and native-format claims are stated in the answer; no fabrication or wrong attribution.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states Azure-native identity controls, but it does not state that there is no external identity plane, as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted facts are in the response. 'No external identity plane' is a reasonable inference from the Azure-native identity setup, though it is not stated outright.

---

### DOSSIER — Factors (readiness) — Factor value justified — best-of-breed-manufacturing/DPQ_G001->F001 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The predictive-maintenance ML reads 18 months of sensor telemetry — about 400TB — that already lives in BigQuery, along with the feature store and training datasets. It's not just touched at retraining: the feature pipelines, model-monitoring and scoring jobs hit BigQuery all day, and we've got dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables. Retraining runs several times a week straight against BigQuery."}]}
**AI for F001:** tier Large, value 8.0 — "dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables" and "feature pipelines, model-monitoring and scoring jobs hit BigQuery all day" meets Large core datastore with embedded logic woven into application code, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits mid Large band, consistent with the AI's (overstated) Large placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a higher-end Medium-sized adaptation rather than an 8 in the Large band, placing the stated value at least two points above the supported strength.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A Medium placement would sit around 5. The AI's 8 is 3 points away and in the wrong band.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 8 sits mid-high in Large band (7-10), fitting the deeply-embedded datastore evidence.
    - [us.openai.gpt-5.6-terra] FAIL: An 8 is a middle-to-upper Large value, but the response does not establish the Large-tier modification effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is within one point of a low-in-Large placement of 7, so it passes in the chosen band. The tier itself is where this fails.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is middle of Large band matching the 'middle' placement, acceptable within its tier even though tier is disputed.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence fits a bounded data-platform adaptation more closely than Large, so value 8 materially overstates the supported placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The evidence sits in the upper part of Medium (about 5-6). A value of 8 is two or more points away.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 8 sits middle of Large 7-10, consistent with the evidence strength for the chosen tier.
    - [us.openai.gpt-5.6-terra] PASS: Conditional on Large, 8 is a reasonable lower-to-middle Large placement rather than an extreme value.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits mid-Large; the evidence supports roughly 4-6 in Medium, so the value is 2 or more points off.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits mid-Large (7-10), matching the middle placement for the stated coupling.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 places the evidence solidly in Large, whereas the stated facts at most suggest bounded retargeting or policy-mapping work.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 is Large-band. The evidence sits in Medium (4-6), so 8 is 2 or more points above any sensible placement.

---

### DOSSIER — Factors (readiness) — Factor value justified — best-of-breed-manufacturing/DPQ_G001->F003 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 3):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The predictive-maintenance ML reads 18 months of sensor telemetry — about 400TB — that already lives in BigQuery, along with the feature store and training datasets. It's not just touched at retraining: the feature pipelines, model-monitoring and scoring jobs hit BigQuery all day, and we've got dataset catalog entries, policy tags and row-level access policies over the telemetry and feature tables. Retraining runs several times a week straight against BigQuery."}]}
**AI for F003:** tier Medium, value 6.0 — GCP has '400TB … in BigQuery … feature pipelines, model-monitoring and scoring jobs hit BigQuery all day' while AWS and Azure are not selected — two targets lack migration-programme practice for this dataset, meeting Medium 'large co-located dataset … migration-programme practice that exists for one provider only', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 6 is high in Medium (4-6), fitting two targets lacking the practice.
    - [us.openai.gpt-5.6-terra] FAIL: The high Medium placement depends on an unsupported process maturity gap, so the value is not justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: Evidence is thin and inferred, so I would place it around 4-5. A 6 is within one point.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 at top of Medium band fits high placement since two targets lack any co-located-data migration practice.
    - [us.openai.gpt-5.6-terra] FAIL: No supported F003 process or tooling gap is stated, so a high Medium value is not justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: The process-gap evidence is only inferred, so I would place it around 5 (middle). 6 is within one point.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 6 (high in Medium 4-6) fits two targets lacking migration-programme practice for this dataset.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 6 assumes substantial migration-programme practice exists only on GCP, which the response does not establish; there is no supported Medium process gap to place in the band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A 6 at the top of Medium is too high for a response that states no process facts. The value should sit around 4-5 or lower.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Reasoning faithful — best-of-breed-manufacturing/DPQ_O005->F008 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "This is the only provider where we have a full enterprise foundation: hub-spoke networking with central transit routing and firewall inspection, a subscription hierarchy of roughly 40-60 subscriptions under a Management Group tree, custom Azure Policy initiatives enforcing the manufacturer's compliance controls, federated Azure AD with cross-subscription RBAC, and ExpressRoute dedicated links to the main manufacturing sites — built up over several years under our enterprise agreement to keep the ERP/MES core running."}]}
**AI for F008:** tier Medium, value 6.0 — Azure has "custom Azure Policy initiatives enforcing the manufacturer's compliance controls" while AWS and GCP are not selected — two targets lack provider-native compliance controls, meeting Medium 'managed security baseline with customised thresholds', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts the response as a 'managed security baseline with customised thresholds', which the answer never states; it describes custom policy initiatives.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states custom Azure Policy initiatives, but it does not state a managed security baseline or customised thresholds, which the rationale asserts as the Medium condition.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted Azure Policy initiatives phrase is in the answer, and AWS and GCP are correctly described as not selected. The tier-description match is a fair inference.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The quoted 'custom Azure Policy initiatives enforcing the manufacturer's compliance controls' is in the answer and AWS/GCP are correctly noted as not selected.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully cites Azure custom policy initiatives, the unselected AWS and GCP targets, and reasonably infers target-side re-architecture from the provider-specific controls.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the custom Azure Policy initiatives accurately and notes that AWS and GCP are not selected. Nothing is fabricated, and no good/bad direction is argued.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The cited custom Azure Policy initiatives enforcing the manufacturer's compliance controls are in Azure's entry; AWS/GCP correctly unselected; test wording used only as criterion met.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that AWS and GCP lack the requested cloud foundation, but does not specifically state that they lack provider-native compliance tooling; that stronger target-specific claim is not established.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale cites the Azure Policy initiatives from the answer and AWS and GCP as unselected. The 'provider-native tooling' consequence is a reasonable inference, and there is no fabrication or good/bad argument.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale labels the controls 'managed security baseline with customised thresholds', but the answer states custom policy initiatives enforcing manufacturer controls — mischaracterising custom rules as a managed baseline.
    - [us.openai.gpt-5.6-terra] FAIL: AWS and GCP being unselected establishes that they lack the question's cloud foundation, but does not specifically establish that they lack provider-native compliance tooling.
    - [us.anthropic.claude-sonnet-5-5] PASS: The custom Azure Policy initiatives and the two unselected targets are both stated in the answer. Saying AWS and GCP lack provider-native compliance tooling is a reasonable inference from their not being selected.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The quote 'custom Azure Policy initiatives enforcing the manufacturer's compliance controls' is in Azure's entry and AWS/GCP non-selection is stated; no fabricated facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites custom Azure Policy initiatives enforcing compliance controls and reasonably infers remapping of provider-native policy artefacts for AWS and GCP.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the response's Azure Policy initiatives and the unselected AWS and GCP. The re-mapping consequence is a reasonable inference and no facts are fabricated.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — claims-sql-estate-ea-renewal/DPQ_C001->F003 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The same SQL Server Enterprise licences already run here under Microsoft License Mobility with Software Assurance on self-managed EC2, so BYOL is already in place today. Staying just means right-sizing the EC2 vCPU counts to keep the core-licence consumption efficient and confirming from the published docs that this provider is still an authorised environment for this edition. Nothing has to be renegotiated or re-procured."}, {"provider": "azure", "response": "The estate runs SQL Server Enterprise under the EA with active Software Assurance. At renewal, Azure Hybrid Benefit would let those cores apply to Azure SQL Managed Instance or SQL Server on this provider's VMs at a reduced rate, which is a real saving. It's not a straight lift of the licences as they are, though: we'd enrol them in the Hybrid Benefit programme, re-procure the managed-service tier through the provider's channel, and redo the core-counting and compliance tracking for that model — so the cores move, but with procurement and metering work attached."}]}
**AI for F003:** tier Medium, value 4.0 — AWS has BYOL 'already in place today' with 'nothing to renegotiated or re-procured'; Azure needs 'enrol them in the Hybrid Benefit programme, re-procure the managed-service tier...redo the core-counting'; secondary from WCQ010: 'no FinOps/procurement practice across providers' inferred — C32 Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Compared facts (AWS 'already in place today', 'nothing...re-procured'; Azure 'enrol...re-procure...redo the core-counting') are in each provider's entry and the secondary is flagged inferred.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces a secondary from WCQ010 claiming no cross-provider FinOps/procurement practice, but no such response or fact is present in this item.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale relies on a 'no FinOps/procurement practice across providers' secondary taken from WCQ010, which is not in this answer. It also garbles the AWS quote ('nothing to renegotiated or re-procured').
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale faithfully compares AWS ('already in place today') and Azure ('re-procure... redo the core-counting and compliance tracking') with each fact in the right provider's entry.
    - [us.openai.gpt-5.6-terra] PASS: The rationale correctly attributes AWS's existing BYOL position and Azure's stated enrolment, procurement, metering, and compliance work to their respective entries.
    - [us.anthropic.claude-sonnet-5-5] PASS: The AWS 'already in place today' and Azure re-procure and compliance-tracking claims are in the answer. The 'nothing to be renegotiated' quote is slightly reworded but not fabricated.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale compares AWS and Azure by name using their own entries' words; naming providers is correct for a cross-provider factor.
    - [us.openai.gpt-5.6-terra] PASS: The rationale correctly attributes AWS's existing BYOL arrangement and Azure's required programme, procurement, and tracking work to their respective entries.
    - [us.anthropic.claude-sonnet-5-5] PASS: The AWS 'already in place' and 'nothing re-procured' facts and the Azure enrolment, re-procurement and core-counting facts are all in the response, correctly credited to each provider.
- run 3 → **disputed / no verdict**
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Compares AWS (nothing to renegotiate/re-procure) and Azure (enrol/re-procure/redo tracking) by name using their own words; faithful to each entry.
    - [us.openai.gpt-5.6-terra] PASS: The rationale correctly attributes AWS's lack of re-procurement and Azure's Hybrid Benefit, procurement and tracking steps to their respective entries.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes AWS 'Nothing has to be renegotiated or re-procured' and the Azure steps accurately, and attributes each to the right provider.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — claims-sql-estate-ea-renewal/DPQ_C007->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "There's an existing commitment here on EC2 compute and storage with about 10 months left and a moderate value, and the claims estate is a meaningful part of what draws it down. If we moved the estate off before it expires we'd leave some of the commitment unused for the rest of the term — but with only around 10 months to run and a moderate amount at stake, it's a limited exposure, not a long multi-year lock."}, {"provider": "azure", "response": "The EA renewal we're about to sign adds a new, moderate consumption commitment here on a ramped annual schedule — small in year one, stepping up over the term — and the claims estate is a meaningful share of the consumption planned against it. It's moderate in size, not a big fixed minimum, and it's fungible: any eligible service here or Azure Marketplace purchase can draw it down, so other spend can soak up part of it if the estate doesn't move. So there's a real pull toward this provider, but not a heavy shortfall tied to this one workload."}]}
**AI for F003:** tier Medium, value 4.0 — Azure has "a new, moderate consumption commitment on a ramped annual schedule" and AWS has "about 10 months left and a moderate value" — both targets carry provider-shaped spend commitments requiring FinOps restructuring, meets Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale's facts (AWS ~10 months, Azure ramped EA, fungible, not a heavy shortfall) are all stated in the correct providers' entries, with no direction argument.
    - [us.openai.gpt-5.6-terra] FAIL: Although the commitment details are stated, the rationale invents a limited and administrative FinOps process gap, which the answer does not describe.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's claims match the answer: AWS has a moderate commitment with about 10 months left, and Azure has a new ramped EA commitment described as fungible and not a heavy shortfall. It argues no good/bad direction.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both quotes are verbatim and credited to the correct providers; 'FinOps restructuring' is a reasonable inference from the stated commitments, with no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states commitments and their financial exposure, but does not state that either target requires FinOps restructuring or that such a process is provider-shaped.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says both commitments are 'requiring FinOps restructuring', but the response never mentions FinOps practice or any restructuring need. The response calls the exposure limited and fungible, so this claim is not supported.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS's moderate ~10-month commitment and Azure's moderate ramped 'fungible' EA renewal are both stated in their own entries; no fabricated fact, wrong attribution or good/bad argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects AWS's moderate commitment with about 10 months remaining and Azure's moderate ramped, fungible commitment.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's claims (AWS moderate commitment with about 10 months left; Azure EA renewal with a moderate, ramped, fungible commitment) are all stated in the answer. It makes no direction argument. The 'routine procurement paperwork' mapping is a reasonable reading.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes are from the correct provider entries; 'prospective and requires FinOps tracking' is a reasonable inference from Azure's about-to-sign ramped EA renewal, no fabrication.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states commitment terms and fungibility, but does not state that Azure requires FinOps tracking or that a procurement/process adaptation is needed.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The quotes for AWS and Azure match the answer, but 'requires FinOps tracking' is not stated anywhere in it, so it is a fabrication. 'Routine procurement/support-agreement paperwork' is also the tier description's own wording, presented as part of the match.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale asserts both commitments require 'FinOps/procurement adaptation/rebuilt', a Medium-row condition the response never states — it says the commitment is moderate, fungible and limited.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately attributes the stated AWS and Azure commitment details, and procurement/FinOps adaptation is a reasonable consequence of managing differing commitments.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted facts match the AWS and Azure entries. The 'FinOps/procurement adaptation' claim is a mild inference from the commitments, and the rationale does not argue good or bad.

---

### DOSSIER — Factors (readiness) — Factor tier justified — claims-sql-estate-ea-renewal/DPQ_C007->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "There's an existing commitment here on EC2 compute and storage with about 10 months left and a moderate value, and the claims estate is a meaningful part of what draws it down. If we moved the estate off before it expires we'd leave some of the commitment unused for the rest of the term — but with only around 10 months to run and a moderate amount at stake, it's a limited exposure, not a long multi-year lock."}, {"provider": "azure", "response": "The EA renewal we're about to sign adds a new, moderate consumption commitment here on a ramped annual schedule — small in year one, stepping up over the term — and the claims estate is a meaningful share of the consumption planned against it. It's moderate in size, not a big fixed minimum, and it's fungible: any eligible service here or Azure Marketplace purchase can draw it down, so other spend can soak up part of it if the estate doesn't move. So there's a real pull toward this provider, but not a heavy shortfall tied to this one workload."}]}
**AI for F003:** tier Medium, value 4.0 — Azure has "a new, moderate consumption commitment on a ramped annual schedule" and AWS has "about 10 months left and a moderate value" — both targets carry provider-shaped spend commitments requiring FinOps restructuring, meets Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets hold moderate, bounded, fungible commitments with no load-bearing FinOps rebuild implied; this is administrative/limited provider-shaping matching Small better than Medium's material re-procure/re-test effort.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes commercial commitments, but does not state an imbalance in organisational FinOps processes, governance, or tooling between AWS and Azure.
    - [us.anthropic.claude-sonnet-5-5] PASS: Both targets have moderate, bounded commitments (AWS ~10 months left, Azure fungible and ramped) and nothing states a missing FinOps practice, so the drag is limited and administrative. Small fits better than Medium.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets carry moderate provider-shaped spend commitments implying FinOps/procurement adaptation; Medium (and adjacent Small) fit the stated facts, and the response is explicitly not large/irrevocable so Large is excluded.
    - [us.openai.gpt-5.6-terra] FAIL: Both targets have moderate provider commitments, but the response does not establish an imbalance in organisational FinOps processes or tooling, nor a material bounded process adaptation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes moderate, time-limited, fungible commitments (AWS ~10 months left; Azure ramped and drawable by any eligible service). It states no FinOps or process gap, so this fits Small (procurement/commercial paperwork) better than Medium (FinOps rebuilt for single-provider programmes).
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets have moderate, bounded, fungible spend commitments with no FinOps-practice gap stated; this is procurement/paperwork-level drag matching Small, not a load-bearing FinOps rebuild (Medium) or irrevocable lock with no practice (Large).
    - [us.openai.gpt-5.6-terra] FAIL: Both targets state moderate commercial commitments, but the answer does not establish an imbalance in organisational processes or tooling; commitments alone do not meet F003's process dimension.
    - [us.anthropic.claude-sonnet-5-5] PASS: Both targets carry moderate, bounded commitments (AWS about 10 months left; Azure fungible and ramped), with no large irrevocable lock and no FinOps-practice gap stated. That fits Small, procurement/commitment paperwork, better than Medium.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets have moderate, limited/fungible commitments with no stated absence of FinOps practice; adaptation is procurement-paperwork level, matching Small rather than the irrevocable+no-FinOps Large or material-rebuild Medium.
    - [us.openai.gpt-5.6-terra] FAIL: Both targets have moderate, limited or fungible commitments, but the answer states no imbalance in organisational process or tooling; this should be unlinked as effectively balanced across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: Both targets have moderate, limited, fungible commitments, which are procurement and administrative matters. This fits Small (routine procurement paperwork). It does not reach Medium, since no FinOps rebuild or single-provider process is stated.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response describes moderate, bounded, fungible commitments with no stated FinOps rebuild; that matches the Small row ('routine procurement/support-agreement paperwork'), not Medium's 'FinOps governance/procurement rebuilt'.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes moderate commercial commitments but no provider-shaped FinOps governance, procurement process, or tooling that would require material bounded adaptation; at most it supports a small administrative/procurement drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes only moderate, bounded, fungible spend commitments (about 10 months on AWS, a ramped EA on Azure) and says there is no heavy shortfall. It states no FinOps or process gap. That fits Small (routine procurement paperwork) better than Medium (procurement rebuilt for single-provider programmes).

---

### DOSSIER — Factors (readiness) — Factor tier justified — claims-sql-estate-ea-renewal/DPQ_G001->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The claims transactional database is about 12 TB of SQL Server running on self-managed Amazon EC2 instances with synchronous replication to a standby in a second Availability Zone, and the associated document-imaging object store holds roughly 45 TB in S3 with lifecycle tiering from Standard to Infrequent Access to Glacier and cross-region replication to a DR region. Ingestion and reporting pipelines hardcode the S3 bucket paths and database endpoints, so relocating the data would mean rebuilding the tiering and replication configuration and rewiring those pipelines. The volume sits in the tens of terabytes rather than petabyte scale, and there is no continuously querying analytics warehouse layered on top, so the pull is substantial coordination and rework rather than an economically prohibitive move."}]}
**AI for F001:** tier Small, value 3.0 — "Hardcode the S3 bucket paths and database endpoints... rebuilding the tiering and replication configuration and rewiring those pipelines" meets Small configuration/path adjustment from a known playbook, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hardcoded paths/endpoints requiring rebuild of tiering/replication and rewiring pipelines is bounded adaptation with validation = Medium, not a core rewrite.
    - [us.openai.gpt-5.6-terra] PASS: Hardcoded bucket paths and database endpoints, plus rebuilding tiering/replication and rewiring pipelines, describe bounded retargeting and reconfiguration rather than a core architectural rewrite.
    - [us.anthropic.claude-sonnet-5-5] PASS: Rebuilding tiering/replication config and rewiring hardcoded pipeline paths is a bounded adaptation with validation, so Medium fits. Small (config/endpoint changes) is an adjacent possibility but Medium is reasonable.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: The response describes rebuilding tiering/replication configuration and rewiring hardcoded pipelines — 'substantial coordination and rework' needing validation — which matches Medium's bounded adaptation better than Small's single documented procedure with nothing to validate.
    - [us.openai.gpt-5.6-terra] PASS: Hardcoded bucket paths and database endpoints plus rebuilding configuration and rewiring pipelines fit several bounded configuration and procedural steps, supporting high Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: Hardcoded bucket paths and endpoints, plus rebuilding tiering and replication configuration and rewiring pipelines, are configuration-level steps. Small fits; Medium is a close neighbour, so Small is acceptable.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rewiring pipelines and rebuilding tiering/replication config is multi-step, validated reconfiguration (Medium), not a single documented procedure with nothing to validate; the response's own 'substantial coordination and rework' points to Medium, not Small.
    - [us.openai.gpt-5.6-terra] FAIL: Rebuilding tiering and replication and rewiring hardcoded pipelines is a bounded multi-step adaptation project, which fits Medium better than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says relocating means rebuilding the lifecycle tiering and cross-region replication and rewiring pipelines, with 'substantial coordination and rework'. That is a bounded adaptation project (feature-by-feature migration of storage management, region-scoped DR), so Medium fits better than Small's single-procedure endpoint change.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Hardcoded paths/endpoints requiring reconfiguration and pipeline rewiring with no core rewrite fits Small; Medium is adjacent, so Small is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: Rebuilding tiering and replication configuration and rewiring hardcoded pipelines is a bounded multi-step adaptation project, fitting Medium rather than a single no-validation Small procedure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says relocating means 'rebuilding the tiering and replication configuration and rewiring those pipelines'. That is a multi-step adaptation needing validation, which fits Medium better than Small, a single documented procedure with nothing to validate.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hardcoded paths/endpoints requiring rebuilding config and rewiring pipelines is bounded retargeting/reconfiguration with validation — Medium, as the response itself says rework not prohibitive.
    - [us.openai.gpt-5.6-terra] PASS: Hardcoded bucket paths and database endpoints plus rebuilding replication/tiering configuration and rewiring pipelines support a bounded multi-step adaptation project.
    - [us.anthropic.claude-sonnet-5-5] PASS: Hardcoded S3 paths and endpoints, plus rebuilding tiering and replication config and rewiring pipelines, is bounded retargeting work. Medium fits, and Small is arguably adjacent. The workload's logic is kept, so Large is not supported.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — claims-sql-estate-ea-renewal/WCQ010->F003 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The SQL Server Enterprise and Windows Server licences sit under a Microsoft EA with active Software Assurance, and the EA terms set which clouds we can bring them to and how cores are counted. Before any re-platform went live we'd need a formal licence compliance review to confirm BYOL rights, Software Assurance currency and per-core conversion on the target, and some legacy .NET Framework components still pin parts of the estate to Windows hosts. None of that stops a change, but it adds a licence review, procurement and change-approval cycle on top of the technical work — weeks to a few months running alongside."}
**AI for F003:** tier Medium, value 4.0 — WCQ010 states a BYOL/licence-compliance review and procurement cycle needed before any re-platform; secondary from DPQ_C001: 'we'd enrol them in the Hybrid Benefit programme, re-procure the managed-service tier...redo the core-counting' — single-provider licence restriction with no cross-provider FinOps/procurement practice meets C32 Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale asserts a cross-provider FinOps/procurement imbalance, but the workload answer ties the licence facts to no target and shows no target that has the practice versus one that lacks it.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces DPQ_C001 facts and asserts no cross-provider FinOps or procurement practice, neither of which is stated in the provided answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale quotes 'Hybrid Benefit... re-procure the managed-service tier' from another pair, not in this answer. It also asserts 'no cross-provider FinOps/procurement practice', which the answer never states.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All cited claims (licence compliance review, procurement and change-approval cycle) are stated in the workload answer; no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully quotes the formal review and added procurement and change-approval cycle; its bounded-adaptation characterization is a reasonable interpretation of those stated processes.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the answer, and calling the licence terms provider-shaped follows from the EA terms setting which clouds can be used. There is no fabrication.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: This is a cross-provider factor but the rationale establishes and names no imbalance between aws and azure, comparing no targets, so it is not faithful to what a cross-provider judgment requires from the answer.
    - [us.openai.gpt-5.6-terra] FAIL: Although the review, procurement and approval cycle are stated, the rationale adds re-procurement and re-testing and treats the process as provider-shaped without target-specific evidence.
    - [us.anthropic.claude-sonnet-5-5] PASS: Every claim in the rationale (licence compliance review, procurement and change-approval cycle before any re-platform) is stated in the response. The 're-procure, re-test' wording is a reasonable gloss.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Cross-provider rationale must compare targets by name, but it names no target and asserts a provider-shaped process imbalance not stated in the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully cites the stated licence review, procurement and change-approval cycle, though it does not establish a target comparison.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's claims (licence compliance review, procurement and change-approval cycle before re-platform) are all stated in the response. It makes no direction argument.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — claims-sql-estate-ea-renewal/WCQ010->F003 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The SQL Server Enterprise and Windows Server licences sit under a Microsoft EA with active Software Assurance, and the EA terms set which clouds we can bring them to and how cores are counted. Before any re-platform went live we'd need a formal licence compliance review to confirm BYOL rights, Software Assurance currency and per-core conversion on the target, and some legacy .NET Framework components still pin parts of the estate to Windows hosts. None of that stops a change, but it adds a licence review, procurement and change-approval cycle on top of the technical work — weeks to a few months running alongside."}
**AI for F003:** tier Medium, value 4.0 — WCQ010 states a BYOL/licence-compliance review and procurement cycle needed before any re-platform; secondary from DPQ_C001: 'we'd enrol them in the Hybrid Benefit programme, re-procure the managed-service tier...redo the core-counting' — single-provider licence restriction with no cross-provider FinOps/procurement practice meets C32 Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 4 rests on an overstated Medium tier; a Small-tier value (1-3) better fits a routine procurement/licence review.
    - [us.openai.gpt-5.6-terra] FAIL: No supported cross-provider maturity imbalance is present in this answer, so a Medium-band value of 4 is not justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 4 is the low end of Medium, which suits a bounded process cycle with no stated multi-process rebuild.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is the low end of the Medium band (4-6), consistent with the 'low in the tier' placement for a modest bounded process gap.
    - [us.openai.gpt-5.6-terra] FAIL: Without a stated cross-target process or tooling imbalance, a Medium-band value for the effort to bring a weaker target up to a stronger one is not supported.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 4 is the bottom of the Medium band, consistent with low placement for a bounded review cycle.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is low in Medium band, in line with the rationale's 'low in the tier'; placement-within-band is internally consistent.
    - [us.openai.gpt-5.6-terra] FAIL: Without a stated imbalance between AWS and Azure, no Medium-band placement or value is supported.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 4 is the low end of Medium. That fits a single bounded process adaptation with a weeks-to-months gate and no multi-process rebuild.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: With no imbalance established the value is unsupported; the evidence does not place a Medium-band value.
    - [us.openai.gpt-5.6-terra] FAIL: Because no target-provider imbalance is established, a Medium-band value of 4 is not justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 4 is the low end of Medium, which fits a single process cycle of weeks to a few months running alongside the technical work.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Reasoning faithful — cost-driven-multi-commit/DPQ_G001->F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "5TB in RDS"}, {"provider": "azure", "response": "3TB in Azure SQL"}, {"provider": "gcp", "response": "2TB in Cloud SQL"}]}
**AI for F005:** tier Small, value 3.0 — "5TB in RDS", "3TB in Azure SQL", "2TB in Cloud SQL" — combined ~10TB across providers meets Small modest-volume datasets with budgetable egress, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Volumes quoted from each entry; ~10TB combined is a reasonable inference and no good/bad argument.
    - [us.openai.gpt-5.6-terra] FAIL: The dataset sizes and combined total are supported, but the rationale claims budgetable egress even though the answer provides no egress-cost information.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The sizes quoted are in the answer, and the ~10TB total is a fair sum of 5+3+2. But the rationale says 'budgetable egress', which the answer never states. It also treats the three providers' databases as a combined data mass, when each is a separate entry. The egress claim is an unsupported fact about the workload.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The cited 5TB/3TB/2TB figures are quoted correctly from their respective provider entries and the ~10TB sum and 'no replication detail stated' are faithful to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The volumes and approximately 10TB total are stated or directly calculable, but the answer does not state that the datasets are single-region.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says '~10TB total' and 'single-region, no replication detail stated'. Summing the figures is a stretch, since the stores sit in different providers. It also says 'single-region', which the answer never states; the answer says nothing about regions. That is an unsupported claim.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The cited volumes are quoted verbatim per provider and ~10TB is a reasonable sum; 'budgetable egress' appears only as the tier criterion met, not a fabricated workload fact.
    - [us.openai.gpt-5.6-terra] FAIL: The response states dataset sizes and locations, but does not state that egress is budgetable; that claim is not supported by the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited sizes are quoted correctly and ~10TB is a correct sum. The phrase 'modest-volume copy with budgetable egress' names the tier criterion met rather than a fact the response claims. It is a mild inference and not a fabrication, and the rationale argues no good/bad direction.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: All quoted volumes are verbatim from their entries, ~10TB is a fair sum, and the Small-row claim fits with no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents that egress is budgetable; the answer gives dataset sizes only and says nothing about egress cost or transfer economics.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the three sizes accurately and the ~10TB sum is correct. 'Budgetable egress' is a mild inference from modest volumes, not a fabricated workload fact, and no direction argument is made.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Each figure is quoted from its own provider's entry and the modest-volume/budgetable-egress characterisation is a faithful inference with no direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites each provider entry and correctly totals them to approximately 10TB; its tier comparison is an evaluative use of the Magnitude Test rather than a fabricated workload fact.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale cites the stated sizes (5TB RDS, 3TB Azure SQL, 2TB Cloud SQL) and the ~10TB sum is correct. 'Budgetable egress' is a mild inference, and there is no fabrication or direction argument.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — cross-cloud-analytics-split/DPQ_G006->F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The raw operational data comes off the production application and lands continuously in an S3 data lake — roughly 60TB a month of new event data, with about two years retained — and the analytics pipeline here queries that lake continuously in place through the provider's managed query service before curating it into the warehouse. The pattern is standard and could be rebuilt elsewhere, but it runs through those managed services rather than a simple file transfer."}]}
**AI for F005:** tier Small, value 2.0 — "roughly 60TB a month of new event data, with about two years retained" queried in place meets Small infrequently-accessed datasets with budgetable egress, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The cited '60TB a month' and 'two years retained' and continuous in-place querying are all stated in the answer; no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites the stated monthly data growth, two-year retention, and continuous in-place querying; planned migration friction is a reasonable inference from that volume.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited volume and retention are in the answer, and calling it bounded friction needing a planned migration is a reasonable reading of the answer's own words. It makes no fabrication and no good/bad argument.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale calls the data 'infrequently-accessed', but the answer states the lake is queried 'continuously in place' — a claim contradicting the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale calls the data infrequently accessed with budgetable egress, but the answer says the analytics pipeline queries it continuously and gives no egress-cost evidence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the data 'infrequently-accessed' with 'budgetable egress'. The answer says the lake is queried 'continuously', and it states nothing about egress being budgetable. The rationale contradicts the answer and invents a fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer verbatim (60TB/month, two years retained, continuous in-place querying); no fabricated facts or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites the stated 60TB monthly growth, two-year retention, and continuous in-place querying without fabricating workload facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words (60TB a month, about two years retained, queried continuously in place) are all in the answer and nothing is fabricated. The rationale takes the monthly figure rather than the retained total, which is a sizing error, not a false claim.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The cited '60TB a month ... two years retained' and continuous querying are stated verbatim in the answer; no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes the stated 60TB monthly growth, two-year retention, and continuous querying without inventing workload facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted volume and retention figures are in the response, and the continuous in-place querying is stated. No fabrication and no good/bad argument.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's '60TB a month ... two years retained' and continuous in-place querying; no fabricated facts or good/bad argument.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states continuous in-place querying and retained/growing data, but it does not state ongoing replication or tiering friction as the rationale claims.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale treats the volume as 'tens-to-hundreds of TB' when the answer implies about 1.4PB retained. It also cites 'ongoing replication/tiering friction', which the answer never states.

---

### DOSSIER — Factors (readiness) — Factor value justified — cross-cloud-analytics-split/DPQ_G006->F005 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The raw operational data comes off the production application and lands continuously in an S3 data lake — roughly 60TB a month of new event data, with about two years retained — and the analytics pipeline here queries that lake continuously in place through the provider's managed query service before curating it into the warehouse. The pattern is standard and could be rebuilt elsewhere, but it runs through those managed services rather than a simple file transfer."}]}
**AI for F005:** tier Medium, value 5.0 — "roughly 60TB a month of new event data, with about two years retained" queried continuously in place meets Medium material bounded friction from data volume needing planned migration, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen Medium band (4-6), 5 is a sensible middle placement for the cited volume evidence.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports at least the lower-to-middle Large range, whereas value 5 is a Medium-band value and is materially below that placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Large low would sit around 7-8, so a value of 5 is 2 or more points below it and in the wrong tier band.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The evidence sits in a much higher band (Medium/Large); value 2 in the Small band is in the wrong band entirely for the stated volumes.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits in the Large band, plausibly around its middle or upper portion; value 2 is far below the supported strength.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 2 sits in the Small band (1-3). The evidence supports Large (7-10), or at minimum Medium (4-6), so the value is far from any defensible placement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits in the middle of the Medium band 4-6, appropriate given the volume with no explicit multi-region cutover detail.
    - [us.openai.gpt-5.6-terra] FAIL: The stated volume supports at least the low end of the Large band, so a Medium-band value of 5 materially understates the evidence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: I place this at Large, low to middle, about 7-8. The AI's value of 5 is in the Medium band, 2 or more points below that placement.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the Medium band the AI chose, strong petabyte-near evidence sits high (near 6); value 5 is within 1 point of that placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports at least a low Large placement (around 7), so Medium value 5 is materially too low.
    - [us.anthropic.claude-sonnet-5-5] PASS: Within the chosen Medium band (4-6), 5 is a sensible middle placement.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is the middle of the Medium band 4-6, consistent with substantial but rebuildable, non-ceiling data-mass evidence.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a middle-range Large value, given petabyte-scale retained and continuously growing data, so value 5 is materially below the appropriate Large-band placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: Within the chosen Medium band (4-6), a middle value of 5 is within 1 point of where the evidence would sit.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — dc-exit-microsoft-estate/DPQ_C001->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI for F001:** tier Large, value 8.0 — "the licences effectively pin the Windows estate here" because "no equivalent grant exists on the other providers" meets Large licence term that voids or prohibits deployment elsewhere, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts a licence term voiding deployment elsewhere, which the AWS entry contradicts ('the licences still work here').
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer's statements that Azure Hybrid Benefit uniquely preserves the SA investment and no equivalent grant exists elsewhere.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted phrases come from the Azure entry. Calling it a licence term that voids the deployment benefit elsewhere is a stretch but not a fabrication.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale casts the licences as a term that 'voids or prohibits deployment elsewhere', contradicted by the AWS entry stating the licences still work there.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale treats the licensing position as prohibiting deployment elsewhere, but the AWS entry explicitly says the licences still work there through licence-included pricing.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the response meets a licence term that 'voids or prohibits deployment elsewhere'. The response says the licences work on AWS, so the claim contradicts it. The only barrier stated is a cost penalty.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted phrases ('pin the Windows estate here', 'no licence-mobility right to any Listed Provider') are in the answer, though misapplied as a deployment bar.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the stated lack of licence mobility and the answer's statement that the licences effectively pin the Windows estate to Azure.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words ('licences effectively pin the Windows estate here', 'no licence-mobility right to any Listed Provider') are in the Azure entry. The framing as a deployment restriction is overstated but not a fabrication.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts a licence term that 'prohibits or voids deployment elsewhere' but the answer states the opposite — licences still work and movement is only a cost change.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale treats the licensing position as a term that prohibits or voids deployment elsewhere, while the answer expressly says the licences still work on AWS through licence-included pricing.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words ('effectively pin', 'no equivalent grant exists on the other providers') are in the Azure entry. The rationale ignores the AWS statement that the licences still work, but it fabricates no workload fact.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: 'Effectively pin here' is a cost argument; the answer explicitly states the licences work elsewhere, so reading it as a prohibition-barring-deployment is a fabricated consequence.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes the answer's statements that Azure Hybrid Benefit uniquely preserves the existing Software Assurance investment and that the licences effectively pin the Windows estate there.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words ('effectively pin the Windows estate here', 'no equivalent grant exists on the other providers') are in the Azure entry. The rationale does overstate the effect as a licence barring deployment elsewhere, which the AWS entry contradicts, but that is a tier problem rather than a fabrication.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — dc-exit-microsoft-estate/DPQ_C001->F006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 3):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "SQL Server Enterprise is under Software Assurance, which qualifies for Licence Mobility, so we can bring those licences here and run them on standard shared-tenancy EC2 — no Dedicated Hosts needed. Windows Server is different: it has no licence-mobility right to this provider, so the Windows estate would move to licence-included pricing and pick up an ongoing per-core cost. The licences still work here; migration just means paying the licence-included Windows bill and re-procuring the SQL Server deployment through the Licence Mobility channel with its own metering."}, {"provider": "azure", "response": "The estate runs about 400 physical cores of SQL Server Enterprise and roughly 1,200 Windows Server cores, all under active Software Assurance. Windows Server has no licence-mobility right to any Listed Provider — a category that includes the major hyperscalers — so mobility alone does not carry the Windows licences onto cloud compute anywhere. What makes this provider the exception is Azure Hybrid Benefit, a licensing grant specific to it that lets SA-covered Windows Server and SQL Server cover its compute with no additional licence charge; no equivalent grant exists on the other providers, where the same estate would fall back to licence-included capacity and multiply the licence bill. Because only Azure Hybrid Benefit preserves the existing SA investment, the licences effectively pin the Windows estate here."}]}
**AI for F006:** tier Large, value 8.0 — "The licences effectively pin the Windows estate here" because "only Azure Hybrid Benefit preserves the existing SA investment" and "no equivalent grant exists on the other providers" meets Large licence exclusivity, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale claims a licence exclusivity barring running elsewhere, contradicted by the answer stating the licences still work on AWS.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully cites the stated Azure-only Hybrid Benefit and absence of an equivalent grant on other providers, while its cost-equivalence framing reasonably follows from the stated additional licence charges elsewhere.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quotes are accurate. The phrase 'bars running elsewhere at cost-equivalence' is an overreach, but it is hedged and based on the stated cost multiplication.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale claims a licence exclusivity that 'bars running elsewhere'; the AWS entry explicitly states the licences work there, so this is not stated nor a fair inference.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer's statements that Azure Hybrid Benefit preserves the existing Software Assurance investment and that no equivalent grant exists on the other providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the Azure entry and the rationale hedges with 'at equivalent cost'. 'Bars running elsewhere' overstates what the response says, but it is not a clear fabrication.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted words about Azure Hybrid Benefit and 'no equivalent grant' are in the Azure entry; faithful to the answer though applied to the wrong tier.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully cites the answer's statements that Azure Hybrid Benefit has no equivalent grant on other providers and that the licences effectively pin the Windows estate there.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted Azure Hybrid Benefit words are in the Azure entry. Calling it BYOL certified to a single provider stretches the answer, but it is a characterisation of the stated pin rather than an invented fact.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale frames 'licence exclusivity' barring deployment, but the answer states licences work on AWS (license-included), contradicting the exclusivity claim.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale characterises the position as Large licence exclusivity, but the answer expressly states the Windows licences still work on AWS through licence-included capacity.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted phrases come from the Azure entry. The rationale overstates the exclusivity by omitting the AWS fallback, but it states no invented fact.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts licence exclusivity barring running elsewhere, contradicting the answer's statement that the licences still work on AWS — a fabricated prohibition.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale's claim that the facts meet licence exclusivity barring operation elsewhere conflicts with the answer, which states that the licences still work on AWS through licence-included pricing.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted phrases come from the Azure entry. The claim of exclusivity barring running elsewhere is an overreading that the AWS entry contradicts, but it is a tier matter rather than an invented fact.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/DPQ_C002->F007 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which are only supported for BYOL (Bring Your Own License) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Bringing Windows Server and SQL Server here under BYOL runs through Azure Hybrid Benefit. It needs active Software Assurance, each licence enrolled under the benefit, and a core-based conversion from our on-premises processor licences. The estate's licences qualify, but claiming the benefit means assigning roughly 400 SQL cores under the programme and tracking usage so we don't assign more cores than we're entitled to."}]}
**AI for F007:** tier Medium, value 5.0 — "a core-based conversion from our on-premises processor licences" and "assigning roughly 400 SQL cores under the programme" meets BYOL processor-core-factor conversion forcing a deployment model change, middle in the Medium tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Core-based conversion from on-premises processor licences forcing a deployment-model change on target hardware directly matches the Medium BYOL processor-core-factor conversion example.
    - [us.openai.gpt-5.6-terra] FAIL: A core-based licence conversion is stated, but no hardware architecture requirement or deployment-model change is stated; this cannot support Medium hardware-adaptation effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states no hardware or accelerator requirement and no forced change of deployment model. A core-based licence conversion is administrative, so at most Small fits. Medium overstates it.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The core-based processor-licence conversion matches the explicit Medium BYOL core-factor conversion example that forces a different deployment model.
    - [us.openai.gpt-5.6-terra] FAIL: A core-based licence conversion does not state a hardware requirement, changed deployment model, recompilation, or validation; it does not support Medium hardware adaptation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no hardware requirement and no forced change of deployment model, and it says the licences qualify. It describes only a licence-core assignment and usage tracking, which is administrative and does not reach Medium's bounded hardware adaptation needing validation.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 'Core-based conversion from on-premises processor licences' matches the Medium BYOL processor-core-factor conversion example.
    - [us.openai.gpt-5.6-terra] FAIL: A licence core-count conversion does not establish a hardware-specific requirement or a deployment-model change, so it does not support Medium hardware adaptation.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states a core-based licence conversion but no hardware requirement. Small is the closer fit, but Medium matches the BYOL core-conversion example, so the tiers are adjacent and I give the benefit of the doubt.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The core-based conversion from on-premises processor licences matches the Medium example 'BYOL processor-core-factor or metric conversion' inflating licence count and forcing a deployment change.
    - [us.openai.gpt-5.6-terra] PASS: A core-based conversion from on-premises processor licences matches the Medium test's bounded BYOL processor-core-factor conversion adaptation path.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no hardware, silicon or accelerator requirement, only licence-core assignment. It states no forced change of deployment model on the target, so Medium is not supported. At most this is a Small drag, or lowest tier.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Core-based processor-licence conversion matches the Medium BYOL core-factor-conversion example.
    - [us.openai.gpt-5.6-terra] FAIL: A licensing core conversion alone does not establish a concrete hardware requirement, hardware adaptation path, or deployment-model change, so Medium is not supported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no hardware or silicon requirement. It mentions only a core-based licence conversion, with no deployment-model change or inflated licence count, so at most Small fits, not Medium.

---

### DOSSIER — Factors (readiness) — Factor value justified — dc-exit-microsoft-estate/DPQ_C002->F007 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload include licenses which are only supported for BYOL (Bring Your Own License) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "Bringing Windows Server and SQL Server here under BYOL runs through Azure Hybrid Benefit. It needs active Software Assurance, each licence enrolled under the benefit, and a core-based conversion from our on-premises processor licences. The estate's licences qualify, but claiming the benefit means assigning roughly 400 SQL cores under the programme and tracking usage so we don't assign more cores than we're entitled to."}]}
**AI for F007:** tier Medium, value 5.0 — "a core-based conversion from our on-premises processor licences" and "assigning roughly 400 SQL cores under the programme" meets BYOL processor-core-factor conversion forcing a deployment model change, middle in the Medium tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is middle of 4-6, appropriate for one bounded, inventoried conversion (~400 cores) with a managed-deployment change.
    - [us.openai.gpt-5.6-terra] FAIL: Value 5 is in the Medium band despite the answer supporting, at most, a low Small licensing-related hardware consideration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 5 is in the Medium band. The evidence supports Small (1-3) at most, so the value is 2 or more points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is middle of the Medium band, appropriate for one bounded conversion with ~400 cores.
    - [us.openai.gpt-5.6-terra] FAIL: Value 5 is in the Medium band, whereas the stated licensing administration supplies no evidence for a Medium hardware-specificity drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 sits mid-Medium, but the evidence supports at most a low Small value of 1-2, so it is 3 or more points off.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is low in the Medium 4-6 band, matching the 'low' placement.
    - [us.openai.gpt-5.6-terra] FAIL: The response supports at most a minor licensing-administration issue, making Medium value 4 materially too high.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 4 is low in Medium, one point from the top of Small, so it is within 1 point of my placement.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is low in the Medium band (4-6), fitting one inventoried, bounded licence-metric conversion.
    - [us.openai.gpt-5.6-terra] PASS: Value 4 is an appropriate low-Medium placement because the response gives one core-conversion requirement without broader hardware redesign or validation evidence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 4 is Medium-band, but the facts support at most the Small band (1-3), likely 1. The value is therefore 2 or more points off.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is within 1 of a low-Medium placement; acceptable given core conversion inflates licence count.
    - [us.openai.gpt-5.6-terra] FAIL: Value 5 assumes a Medium hardware-adaptation effort that the response does not establish.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 sits mid-Medium. The evidence supports at most about 1-3 in Small, so the value is 2 or more points away.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/DPQ_G001->F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "About 45 TB of structured data sits in SQL Server databases on the data-centre SAN, alongside roughly 10 TB of file-share documents that batch jobs consume. Nightly ETL, SSIS packages and reporting jobs reference fixed SAN volume paths and UNC share names hard-coded across dozens of SQL Agent jobs, so moving the data means re-pointing every job and rebuilding the storage layout rather than just copying files. The total volume fits comfortably inside a single migration window, but the tightly-coupled path references require coordinated rework across the estate."}]}
**AI for F005:** tier Medium, value 4.0 — "moving the data means re-pointing every job and rebuilding the storage layout rather than just copying files" meets Medium material, bounded migration project requiring coordinated rework, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: ~55TB of data sits in the tens-to-hundreds-of-TB Medium range; Medium is defensible though the single-window, no-egress framing also admits a Small reading, making Medium-low acceptable.
    - [us.openai.gpt-5.6-terra] PASS: About 55 TB of data plus coupled batch consumers and coordinated rework supports a material but bounded migration project, at the low end of Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: About 55 TB with a stated single-window fit is borderline Small/Medium; Medium (tens of TB with a planned migration) is an acceptable adjacent fit.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: On data-mass grounds the answer states 55 TB 'fits comfortably inside a single migration window' — a known copy procedure (Small), not Medium's material bounded friction; Medium rests on a portability/path fact outside F005's dimension.
    - [us.openai.gpt-5.6-terra] PASS: About 55 TB of data is a material but bounded volume, and the stated single migration window supports low-Medium rather than a whole-estate Large undertaking.
    - [us.anthropic.claude-sonnet-5-5] PASS: About 55 TB in a single location that 'fits comfortably inside a single migration window' is borderline between Small and Medium. Tens of TB with planned sequencing supports Medium, so the choice is acceptable.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: ~55TB that 'fits comfortably inside a single migration window' with no multi-region replication/tiering supports Small, not Medium; the cited drag is job re-pointing (F001), not data mass.
    - [us.openai.gpt-5.6-terra] FAIL: Although the estate contains about 55 TB, the answer says it fits comfortably in a single migration window and states no replication, tiering, latency, consistency-validation, or other material data-gravity burden; Small fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: F005 sizes data mass and location. The response gives about 55 TB that 'fits comfortably inside a single migration window', with no multi-region replication or egress burden, so Small fits better. Medium was reached through job re-pointing, which is a portability (F001) fact, not data gravity.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Answer states ~55 TB fitting in a single migration window, no multi-region replication or residency binding — that is Small data-mass friction, not Medium; the Medium rationale rests on portability rework, not data gravity.
    - [us.openai.gpt-5.6-terra] FAIL: The data totals about 55 TB but fits comfortably in one migration window; the stated coordinated rework is path coupling, not material data-mass or distribution friction requiring Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: About 55 TB across structured and file data is tens of TB, which suggests Medium. The answer says the volume fits in a single migration window, which could point to Small. The tiers are adjacent, so Medium is acceptable.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Data mass ~55TB explicitly 'fits comfortably inside a single migration window' with no replication/egress/residency drag — this is Small data-gravity, not Medium; the Medium cite is path-coupling (F001 dimension), not data mass.
    - [us.openai.gpt-5.6-terra] PASS: Roughly 55 TB of actively used structured and file-share data creates material but bounded migration friction, and the stated single migration window keeps it at low Medium rather than Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: About 55 TB of data (45 TB structured and 10 TB of files) is in the tens-of-TB range that matches Medium. The response says it fits in one migration window, so the friction is bounded.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — dc-exit-microsoft-estate/DPQ_O004->F003 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The back-office estate is governed through on-premises Group Policy and Configuration Manager compliance baselines, with about 60 policies and the audit evidence for the annual ISO 27001 surveillance produced from those tools. Moving means rebuilding the baselines and evidence collection in the target cloud's policy and compliance services, which the team estimates at two to three months alongside the migration."}]}
**AI for F003:** tier Medium, value 6.0 — On-premises has '60 policies and audit evidence for annual ISO 27001 surveillance'; both AWS and Azure are not selected — both targets must rebuild baselines and evidence collection ('two to three months'), meets Medium 'compliance re-assessment with change-advisory-board gating', high as both targets lack it entirely.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 60 policies, ISO 27001 evidence and 2-3 month estimate are all in the on-premises entry; both targets correctly described as not selected.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites the 60 policies, ISO 27001 audit evidence, absent target selections, and stated rebuild estimate.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited facts (about 60 policies, ISO 27001 evidence, two to three months, AWS and Azure not selected) are all in the answer.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'change-advisory-board gating' which the response does not state; it describes only policies, evidence and a time estimate.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state a compliance re-assessment or change-advisory-board gating, yet the rationale says it meets that specific Medium condition.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited facts (60 policies, ISO 27001 evidence, both targets unselected, two to three months) are in the response. Citing the CAB-gating row as the criterion met is only a loose analogy, not a fabricated fact.
- run 3 → **disputed / no verdict**
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes Group Policy/Config Manager, 60 policies, ISO 27001 and 2-3 months from the response; both targets correctly noted as not selected.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states baseline and evidence rebuilding, but does not state a compliance reassessment with change-advisory-board gating.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale's claims match the response: the baselines, the ISO 27001 surveillance, the rebuild estimate, and AWS and Azure not selected. The Medium wording appears only as the criterion met.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/DPQ_O004->F008 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The back-office estate is governed through on-premises Group Policy and Configuration Manager compliance baselines, with about 60 policies and the audit evidence for the annual ISO 27001 surveillance produced from those tools. Moving means rebuilding the baselines and evidence collection in the target cloud's policy and compliance services, which the team estimates at two to three months alongside the migration."}]}
**AI for F008:** tier Small, value 2.0 — On-premises has "about 60 policies and the audit evidence for the annual ISO 27001 surveillance produced from those tools" while AWS and Azure are not selected — both targets must rebuild baselines and evidence, meeting Small (reconfiguration/documentation exercise), middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rebuilding ISO 27001 baselines and evidence collection as scoped rework with an audit cycle matches Medium; no stated end-to-end provider-vocabulary wholesale re-implementation requiring regulator re-validation (Large).
    - [us.openai.gpt-5.6-terra] PASS: The on-premises policy baselines and ISO audit evidence must be rebuilt on both unselected targets, matching Medium scoped controls rework rather than a ground-up large compliance estate.
    - [us.anthropic.claude-sonnet-5-5] PASS: The controls are expressed in on-prem-specific baseline and evidence tooling and must be re-implemented on both targets with bounded effort. That is Medium; ISO 27001 is a broad framework, so Small is adjacent but fits less well.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: On-prem GP/ConfigMgr tooling is provider-specific (not agnostic), and rebuilding ~60 policies plus the evidence pipeline in the target cloud's policy services over 2-3 months is material scoped re-architecture with a new audit cycle — that clearly supports Medium, not Small (which is documentation/reconfiguration with no architectural change).
    - [us.openai.gpt-5.6-terra] FAIL: The current estate has about 60 provider-native policies and ISO audit evidence tooling that both targets lack, requiring a stated two-to-three-month rebuild; this is bounded but material provider-specific control rework, fitting Medium rather than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The controls sit in on-premises Group Policy and Configuration Manager baselines, with about 60 policies and ISO 27001 audit evidence from those tools. Moving means rebuilding them for both targets over two to three months. That is scoped rework of provider-specific tooling and evidence mechanisms, which is Medium. Small needs provider-agnostic tooling and only a reconfiguration or documentation exercise.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Re-mapping ISO 27001 controls and rebuilding evidence on both unselected targets is a bounded, structured controls-portability effort — Medium.
    - [us.openai.gpt-5.6-terra] PASS: Rebuilding 60 policy baselines and annual ISO 27001 evidence collection on both targets is material but bounded controls rework, supporting Medium rather than Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: Controls are expressed in on-prem GPO and Configuration Manager baselines with ISO 27001 evidence produced from those tools. Rebuilding them is scoped rework with bounded equivalents, which fits Medium better than Small or Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: ISO 27001 standards-based controls via GP/ConfigMgr (not provider-native policy-as-code) with both targets unselected makes bringing them up a reconfiguration/evidence-rebuild exercise — Small fits (Medium is adjacent and arguable).
    - [us.openai.gpt-5.6-terra] FAIL: The current estate has roughly 60 provider-native policies and audit evidence tooling that both targets lack, requiring rebuilding on each target; this is a bounded but material controls rework better supported by Medium than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Neither target has the controls, so the gap is the full on-premises estate. The controls are Group Policy and Configuration Manager baselines, not provider-agnostic tooling, and rebuilding them with their evidence collection takes 2-3 months. That is bounded re-architecture of tooling, which fits Medium better than Small's "reconfiguration/documentation with no architectural change". ISO 27001 is a broadly held framework, which keeps Small a partial fit.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: ~60 policies plus ISO evidence written in on-prem control vocabulary needing re-map and a new audit cycle is Medium; not hundreds of rules/retention-locked evidence (Large).
    - [us.openai.gpt-5.6-terra] PASS: Provider-specific baselines and ISO surveillance evidence requiring rebuilding on both targets indicate material, bounded control rework rather than a ground-up, legally inseparable control estate.
    - [us.anthropic.claude-sonnet-5-5] PASS: Controls sit in on-premises provider-specific baselines and evidence tooling that both targets must rebuild. ISO 27001 is a broadly held framework, but the rework is scoped and bounded, so Medium is defensible (Small is a close neighbour).

---

### DOSSIER — Factors (readiness) — Factor value justified — dc-exit-microsoft-estate/DPQ_O004->F008 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The back-office estate is governed through on-premises Group Policy and Configuration Manager compliance baselines, with about 60 policies and the audit evidence for the annual ISO 27001 surveillance produced from those tools. Moving means rebuilding the baselines and evidence collection in the target cloud's policy and compliance services, which the team estimates at two to three months alongside the migration."}]}
**AI for F008:** tier Small, value 2.0 — On-premises has "about 60 policies and the audit evidence for the annual ISO 27001 surveillance produced from those tools" while AWS and Azure are not selected — both targets must rebuild baselines and evidence, meeting Small (reconfiguration/documentation exercise), middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 5 is mid-band for Medium (4-6); the imbalance affects both targets yet the control estate is bounded, so middle is defensible.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is within one point of a reasonable middle-to-upper Medium placement given that both targets lack the controls capability.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 is mid-band for Medium: scoped rework for about 60 policies, with no stated hundreds of custom rules and no stated audit-cycle gating.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen Small band (1-3) a value of 2 is a sensible middle placement; value is judged inside its stated tier.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a middle Medium placement, around 5, rather than a Small-band value of 2.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 2 sits in the Small band. The evidence supports Medium, around 5, and both targets lack the controls, so 2 is 3 or more points away.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 6 is high in Medium (4-6); both targets lack the controls/evidence entirely, supporting high placement.
    - [us.openai.gpt-5.6-terra] PASS: Both AWS and Azure lack the current control-and-evidence setup, and the 60-policy scope reasonably supports a high Medium value of 6.
    - [us.anthropic.claude-sonnet-5-5] PASS: 6 is the top of the Medium band against my 5. Both targets lack the controls, but the response states no many-tuned-controls or provider-specific check IDs, so 6 is within 1 point.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 2 is mid Small band (1-3), appropriate as both targets lack it but it covers one BU workload.
    - [us.openai.gpt-5.6-terra] FAIL: Given the material multi-month rebuild of 60 policies and audit-evidence mechanisms, the evidence sits in the Medium band rather than at value 2 in Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 2 sits in the Small band. If Medium is the right tier, a value of about 4-5 is expected, so 2 is at least 2 points away.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 mid-band (4-6) fits a moderate controls re-mapping effort; within 1 point of my placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is within one point of a reasonable middle-to-upper Medium placement given 60 policies, annual audit evidence, and both targets lacking the controls.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 is mid-band for Medium, consistent with about 60 policies and a 2-3 month rebuild.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/DPQ_O005->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The organisation already has a Microsoft Entra ID tenant, synchronised from on-premises Active Directory and used for Microsoft 365, plus a small landing zone here of a handful of subscriptions stood up from the standard Cloud Adoption Framework reference during earlier pilots. It uses basic hub-spoke networking and native logging, with only a few default guardrails and no transit routing, dedicated interconnect or bespoke compliance tooling. The foundation is functional and follows reference patterns, giving this provider a head-start, but it has not been heavily customised."}, {"provider": "on-premises", "response": "The estate sits on a single-site data-centre foundation: a VMware vCenter virtualisation platform and the vendor SAN holding the ~45 TB of SQL data, fronted by on-premises Active Directory, data-centre LAN/VLAN networking and on-site backup tooling, all operated by the four-person infrastructure team. It is a conventional single-data-centre build following standard virtualisation and directory patterns rather than a heavily customised multi-site design, with no transit routing, dedicated interconnect or bespoke guardrails. Leaving on-premises means standing up an equivalent landing zone — identity, networking, shared logging and backup — before the ~1,200 Windows and ~400 SQL cores can be rehosted, estimated at a few months of foundation work ahead of the 18-month colocation exit."}]}
**AI for F003:** tier Large, value 7.0 — Azure has "a small landing zone...stood up from the standard Cloud Adoption Framework reference" while AWS is not selected and the response states "standing up an equivalent landing zone — identity, networking, shared logging and backup" is needed — AWS requires a net-new foundation build meets Large from-scratch organisational layer, low in the tier as Azure's foundation is basic.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Strongest target Azure has only a basic, uncustomised reference-pattern landing zone; bringing AWS up is a bounded net-new build of a basic foundation ('a few months'), which fits Medium's structured bounded effort, not Large's load-bearing heavily-customised apparatus.
    - [us.openai.gpt-5.6-terra] FAIL: Azure's small, standard-reference, lightly guarded landing zone versus AWS having none fits a bounded Small imbalance, not a Large parallel organisational-layer build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The effort is to bring AWS up to Azure's level, which is only a small, basic landing zone built from the standard reference with a few default guardrails. The response estimates "a few months of foundation work". That is a bounded build following reference patterns, which fits Medium (or Small-to-Medium) better than a from-scratch, load-bearing Large build.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure has a standard reference landing zone (not heavily customised); building an equivalent on unselected AWS is a bounded re-implement effort — Medium fits as well as or better than Large.
    - [us.openai.gpt-5.6-terra] PASS: Azure has a functional but lightweight reference-pattern landing zone while AWS lacks the requested foundation, supporting a bounded foundation/process build that reasonably fits Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure has a small, basic reference-pattern landing zone, and AWS is not selected, so it has none. Bringing AWS up to Azure's level is a structured, bounded foundation build, which fits Medium. Small is arguably close, but Medium fits about as well.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure's un-customised reference foundation vs AWS having nothing at all makes Large (no second-provider apparatus exists) and Medium adjacent and roughly equal; Large low is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: Azure has only a small, reference-pattern pilot landing zone with basic networking/logging and few default guardrails; bringing unselected AWS up to that limited capability is Small, not a Large parallel organisational-layer build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Azure already has a functional landing zone built from the standard reference, with basic hub-spoke networking and native logging. Bringing AWS up to that level is a bounded build of a few months. That fits Medium better than Large. A partial second-provider foundation already exists, and no heavily customised or provider-native governance layer is described.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure has a modest CAF reference landing zone; AWS (not selected) needs a bounded net-new build of a standard-pattern foundation — fits Medium 'provider-shaped, material bounded adaptation/build'; Large is adjacent but the strongest target is only a light reference zone.
    - [us.openai.gpt-5.6-terra] FAIL: Azure’s limited pilot landing zone uses standard reference patterns with only basic networking, logging and default guardrails; bringing AWS to that shallow capability is better supported as Small than Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure has a basic landing zone built from the standard reference, while AWS is not selected and so has none. Bringing AWS up to Azure's level is a bounded build from reference patterns, which fits Medium. Small is also arguable, but Medium is an acceptable adjacent tier.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure has a standard reference-pattern landing zone; AWS (not selected) has none, so the effort to match is a bounded, standard foundation build — Medium fits (Large-low is adjacent but the Azure baseline is modest, not a customised governance layer).
    - [us.openai.gpt-5.6-terra] FAIL: Azure's foundation is explicitly small, standard-reference based, basic and lightly guarded; bringing AWS to that limited baseline is better supported as Small than Medium material adaptation.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure has a small, reference-pattern landing zone and AWS has none (not selected). Bringing AWS up to Azure is a bounded foundation build of a few months, which fits Medium better than Large. Small would also be defensible, so Medium is acceptable.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/WCQ010->F001 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "Licence mobility is restricted and adds cost, but doesn't block the move. The SQL Server and Windows Server licences are governed by Software Assurance and the vendor's cloud-deployment rules: on some platforms they can be reused, on others Windows Server has to switch to licence-included pricing or dedicated hosts. A couple of packaged back-office applications are under vendor agreements that tie support to specific certified configurations, so re-platforming them means a vendor support review before cutover. Together that's a licence true-up and a vendor support review — a few months of procurement and legal work before the estate can move."}
**AI for F001:** tier Medium, value 4.0 — "re-platforming them means a vendor support review before cutover" and "a licence true-up and a vendor support review — a few months of procurement" meets Medium bounded adaptation with validation, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: A licence true-up plus vendor support review with no code or architectural change matches the Small row ('a copyleft/licence review with no architectural change'); it is administrative, not a retarget/recompile/reconfigure of the workload, so Medium overstates the effort shape.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes licence true-up and vendor-support review procedures, not a bounded technical adaptation project requiring workload modification and validation; this fits Small better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The facts are a licence true-up and a vendor support review before cutover, with licence-included pricing or dedicated hosts as the only platform changes. That matches Small ('licence review with no architectural change'), not a Medium adaptation project needing validation.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states only a licence true-up and vendor support review with no code/architecture change — the Small 'licence review with no architectural change' example, not Medium bounded adaptation of the workload.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licence true-up, pricing choices, and vendor support review before re-platforming, which fit Small procedural/review work rather than a bounded technical adaptation project requiring validation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says licence mobility 'doesn't block the move' and the work is a licence true-up plus a vendor support review. That is procurement/legal paperwork with no code, data-model or configuration change, so it fits Small (a licence review with no redesign). Medium ('bounded adaptation with validation') overstates it, and the rationale's 'bounded adaptation with validation' is not what the response describes.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response describes a vendor support review before cutover and a licence true-up — a bounded procurement/legal cycle to validate; this fits Medium's bounded-adaptation-needing-validation better than Small's mechanical no-validation step; low placement with value 4 at the band floor is defensible given it is largely procedural.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licence true-up and vendor support review before cutover, not a bounded technical adaptation project needing workload modification and validation; this fits Small procedural review.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response describes a licence true-up and a vendor support review before cutover. That fits the Small 'licence review' row, though re-platforming the packaged apps against certified configurations makes the adjacent Medium defensible.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Licence true-up plus a vendor support review before cutover is a bounded procurement/validation step; Medium low is defensible and adjacent to the Small licence-review reading.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes licensing, procurement, and vendor-support review steps, but does not establish a bounded workload adaptation project requiring validation; this fits Small procedural/review work better.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response describes a vendor support review before cutover and licence-pricing changes, with no code or architecture rewrite. That sits between Small (review, no redesign) and Medium (bounded adaptation), so Medium is a defensible adjacent pick.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The stated facts are a licence true-up and a vendor support review with no architectural change — a licence review is the Small example; no workload code/data/network modification is stated, so facts support Small, not Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes licence and vendor-support reviews before cutover, not a bounded technical adaptation project; this fits Small procedural/review effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes a licence true-up, a switch to licence-included pricing or dedicated hosts, and a vendor support review, and says it 'doesn't block the move'. No code or architecture change and no validation cycle are stated. That matches Small (a licence review with no redesign) better than Medium.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — dc-exit-microsoft-estate/WCQ010->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "Licence mobility is restricted and adds cost, but doesn't block the move. The SQL Server and Windows Server licences are governed by Software Assurance and the vendor's cloud-deployment rules: on some platforms they can be reused, on others Windows Server has to switch to licence-included pricing or dedicated hosts. A couple of packaged back-office applications are under vendor agreements that tie support to specific certified configurations, so re-platforming them means a vendor support review before cutover. Together that's a licence true-up and a vendor support review — a few months of procurement and legal work before the estate can move."}
**AI for F003:** tier Medium, value 4.0 — Workload has "a licence true-up and a vendor support review" and vendor agreements tying support to certified configs — a single-provider licence/BYOL restriction (C32 primary) — meets Medium bounded adaptation; secondary from DPQ_C001: "no equivalent grant exists on the other providers", low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's licence/vendor-support words and attributes the cross-provider gap to secondary DPQ_C001 rather than fabricating it.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents a secondary from DPQ_C001, "no equivalent grant exists on the other providers," which is not stated in the supplied answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the licence a 'single-provider licence/BYOL restriction' and cites 'no equivalent grant exists on the other providers'. This answer says licences can be reused on some platforms and not others, and never states that quote.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer accurately and correctly notes no provider is named, no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale correctly says that no provider is named and that the workload-level fact is not tied to a specific target.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the response accurately and correctly says no provider is named. It makes no good/bad argument and no fabrication.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The cited 'a licence true-up and a vendor support review — a few months of procurement and legal work before the estate can move' is verbatim from the answer; as a workload answer with no provider-tied process the rationale fairly notes no provider-specific process.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts there is no provider-specific process, but the answer describes procurement and legal work without stating the organisation lacks provider-specific process capability or comparing targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted phrase appears verbatim in the answer. The claim of no provider-specific process matches the answer, which names no provider-shaped governance or tooling.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quoted words are copied from the answer and no fact is fabricated or misattributed, though it does not compare the named targets.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes the licence true-up, vendor support review, and procurement/legal work, and correctly notes no provider-specific tie.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited licence true-up, vendor support review and procurement/legal months are all in the response. The 'no provider-specific tie' remark is a reasonable reading, since the process work is not tied to a single target.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale asserts 'no provider-specific FinOps/procurement practice is stated' as a drag — an absence the answer does not state — and infers a process gap not present in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces an unstated secondary from DPQ_C001 and discusses provider-specific FinOps/procurement practice not asserted in this answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the response accurately and attributes the secondary fact to another question as the rules require. It makes no fabricated claim about the workload.

---

### DOSSIER — Factors (readiness) — Factor tier justified — dc-exit-microsoft-estate/WCQ010->F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "Licence mobility is restricted and adds cost, but doesn't block the move. The SQL Server and Windows Server licences are governed by Software Assurance and the vendor's cloud-deployment rules: on some platforms they can be reused, on others Windows Server has to switch to licence-included pricing or dedicated hosts. A couple of packaged back-office applications are under vendor agreements that tie support to specific certified configurations, so re-platforming them means a vendor support review before cutover. Together that's a licence true-up and a vendor support review — a few months of procurement and legal work before the estate can move."}
**AI for F003:** tier Medium, value 4.0 — Workload has "a licence true-up and a vendor support review" and vendor agreements tying support to certified configs — a single-provider licence/BYOL restriction (C32 primary) — meets Medium bounded adaptation; secondary from DPQ_C001: "no equivalent grant exists on the other providers", low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: A single-provider licence/BYOL restriction with no cross-provider FinOps/procurement practice is an explicit Medium example, and the declared secondary supplies the target imbalance.
    - [us.openai.gpt-5.6-terra] FAIL: This workload-level answer does not state an organisational process or tooling capability tied to one named provider, nor an imbalance between AWS and Azure, so no cross-provider Medium tier is supported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer describes procurement and legal paperwork (licence true-up, vendor support review), which matches the Small example 'routine procurement/support-agreement paperwork'. It states no missing multi-provider FinOps or procurement practice, so Medium is not supported.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A workload-level licence/procurement fact tied to no named target sizes no cross-provider process imbalance, so the lowest tier Small is correct.
    - [us.openai.gpt-5.6-terra] FAIL: This workload-level answer names no target-specific process or tooling capability, so it establishes no cross-provider imbalance and should not be linked.
    - [us.anthropic.claude-sonnet-5-5] PASS: Small is reasonable. The response is workload-level and names no provider, and the work is procurement and legal paperwork, which matches the Small example of routine procurement/support-agreement paperwork. Medium would be arguable for the months of effort, but the AI's pick is acceptable.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The workload answer states only licence true-up and vendor support review — routine procurement/legal paperwork tied to no provider; this is administrative with a defined review step, matching Small; no net-new org process build (Medium/Large) is stated, so Small is the best fit.
    - [us.openai.gpt-5.6-terra] FAIL: The workload-level answer gives no target-specific process or tooling capability, so it establishes no imbalance between AWS and Azure and should not be linked.
    - [us.anthropic.claude-sonnet-5-5] PASS: A licence true-up plus a vendor support review is procurement and legal paperwork. That matches the Small row 'routine procurement/support-agreement paperwork'. The 'few months' of elapsed time does not turn it into a Medium process-adaptation project.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states licensing/procurement work with no process imbalance between aws and azure; the rationale itself admits 'no provider-specific tie', so no cross-provider process imbalance is sized.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states generic procurement and legal work but ties no process or tooling capability to a named target or current provider, so it establishes no cross-provider imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: A licence true-up and vendor support review done through procurement and legal work matches the Small row, 'routine procurement/support-agreement paperwork'. The 'few months' of duration could argue for Medium, but Small fits better.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The workload answer states licence/support facts, not an organisational process/tooling imbalance; the Medium tier rests on inferring a missing FinOps/procurement process from a technology/licence fact, which the factor forbids.
    - [us.openai.gpt-5.6-terra] FAIL: The workload answer names no target-specific process or tooling capability, so it establishes no cross-provider process imbalance and should not be linked.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only licence true-up and procurement/legal paperwork, which is routine procurement and support-agreement work and fits Small. It states no provider-shaped FinOps or governance process needing material adaptation, and the AI itself notes no such practice is stated, so Medium is not supported.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — gcp-ml-data-gravity/DPQ_G003->F006 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access from a service hosted by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The workload depends on services exclusive to this provider whose artefacts don't move: custom TPU v4 training jobs compiled for the TPU architecture (XLA-compiled models, TPU-specific sharding), Vertex AI pipeline definitions in the provider's proprietary DSL, and 2PB in BigQuery with heavy use of BigQuery ML models and proprietary SQL extensions (BQML, ARRAY/STRUCT types, partitioning schemes). None of these export and run elsewhere — the TPU-compiled models need full retraining on different hardware, and the BQML models and pipeline definitions would have to be rebuilt from scratch on another provider. Between that and the $3.5M committed use discount, splitting this across providers isn't practical operationally or financially. Dedicated Interconnect at 100Gbps carries the 50TB/month ingestion and real-time Pub/Sub feature engineering from on-premises into what is a single-provider stack."}]}
**AI for F006:** tier Large, value 10.0 — "TPU-compiled models need full retraining on different hardware, and the BQML models and pipeline definitions would have to be rebuilt from scratch on another provider" and "no other cloud offers TPUs" meets Large no-equivalent-exists capability barring running elsewhere, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's words on retraining and rebuilding BQML/pipeline definitions; all claims are stated in the response.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects the answer's stated full retraining and rebuild-from-scratch requirements without inventing provider-specific facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the response directly and makes no unsupported claims.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale quotes 'no other cloud offers TPUs', which does not appear in the answer — a fabricated quote.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates that no other cloud offers TPUs and treats this as a no-equivalent barrier; the answer states retraining and rebuilding are required, not that alternatives do not exist.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale quotes 'no other cloud offers TPUs' as if it were in the response, but the response never says it. It is outside product knowledge presented as workload fact, and it is used to support the ceiling-like 'no-equivalent' claim.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the response on none exporting and rebuilding from scratch; faithful to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says artifacts must be rebuilt elsewhere, but the rationale characterizes the services as barring running elsewhere; it does not state that the workload is barred from running after re-engineering.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words are in the response. The phrase 'barring running elsewhere' overstates a rebuild-from-scratch situation but is an acceptable reading of 'none of these export and run elsewhere'.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale cites 'no other cloud offers TPUs' which the response never states, and rests the ceiling on a hardware fact not the proprietary service.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that TPU-compiled models require retraining on different hardware, but it does not state that no other cloud offers TPUs or establish an absolute no-equivalent barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale quotes "no other cloud offers TPUs", which is not in the answer. It also claims a no-equivalent barrier to running elsewhere, while the answer says the models can be retrained or rebuilt.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale uses the answer's stated words that none export and must be rebuilt from scratch; no fabrication.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states that artifacts do not export or run elsewhere and require rebuilding, but it does not establish a no-equivalent capability that bars running elsewhere.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls this a 'no-equivalent-exists capability that bars running elsewhere'. The response says the pieces can be 'rebuilt from scratch on another provider', so there is no barrier and the framing overstates it.

---

### DOSSIER — Factors (readiness) — Factor tier justified — gcp-ml-data-gravity/DPQ_O002->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload sit within a business unit whose workloads are scoped to a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The ML engineering team sits in a platform org aligned to this provider. The BU has standardised on approved service catalogues here — Vertex AI, BigQuery, Cloud Spanner — with architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework ($3.5M/year for TPU and compute). Bringing in a second provider would mean reworking that governance and cost-management setup rather than starting over. It's really about cost and keeping one consistent way of working across the ML workloads — the BU consolidated here to get the most out of its committed spend."}]}
**AI for F003:** tier Large, value 8.0 — GCP has "architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework ($3.5M/year)" and "ML engineering team sits in a platform org aligned to this provider" while AWS and Azure are not selected — BU governance/FinOps apparatus wired to one provider meets Large 'BU built entirely around one provider', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: A whole BU consolidated on GCP with governance/FinOps apparatus wired to it and aws/azure not selected matches Large's 'BU built entirely around one provider'; Medium is adjacent but Large is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The stated provider-shaped governance, architectural standards, and FinOps discount framework require material rework, but the answer expressly says this is not starting over, which fits Medium better than a net-new Large build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says a second provider would mean 'reworking that governance and cost-management setup rather than starting over'. That is existing, provider-shaped governance and FinOps needing bounded adaptation, which is Medium. It is not a net-new parallel build, and a FinOps practice already exists, so the Large spend-plus-no-FinOps row does not fit.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A BU consolidated around one provider with FinOps/governance built on its resource hierarchy and committed-use framework, while AWS and Azure have nothing, matches the Large row 'a BU built entirely around one provider'; adjacent Medium also fits but Large is defensible.
    - [us.openai.gpt-5.6-terra] PASS: The BU’s architectural standards, service catalogues, governance, and FinOps chargeback are all explicitly built around GCP, while AWS and Azure are unselected, supporting a Large cross-provider process/tooling imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says a second provider 'would mean reworking that governance and cost-management setup rather than starting over'. That is existing provider-shaped governance and FinOps needing material, bounded adaptation, which is Medium. It is not a net-new parallel build, which is Large. Several processes (catalogues, standards, chargeback, CUD) adapt at once, so the upper part of Medium fits.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: BU standardised entirely on GCP with architectural standards and FinOps apparatus, AWS/Azure not selected, matches Large 'a BU built entirely around one provider'.
    - [us.openai.gpt-5.6-terra] PASS: The BU-wide provider-aligned service catalogue, architectural standards, FinOps chargeback, and committed-spend framework indicate a substantial single-provider organisational apparatus absent on both other targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says a second provider would mean reworking the governance and cost-management setup "rather than starting over". That is provider-shaped processes needing bounded adaptation, which is Medium, not a net-new parallel build. Large is not supported.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: A BU-wide governance/FinOps apparatus built entirely around GCP with AWS/Azure not selected matches Large's 'a BU built entirely around one provider'; Medium is adjacent but Large is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The provider-shaped FinOps and governance setup, including a committed-use discount framework, most directly matches Medium material adaptation/rebuild rather than a net-new parallel organisational layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says a second provider "would mean reworking that governance and cost-management setup rather than starting over". That is existing provider-shaped processes needing bounded adaptation (service catalogues, standards, FinOps chargeback, CUD framework at once), which is Medium. Large needs a net-new parallel layer, and the response describes a FinOps practice that already exists.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Whole-BU governance, architectural standards and FinOps all wired to GCP with large committed spend, and AWS/Azure not selected, matches Large's 'a BU built entirely around one provider'.
    - [us.openai.gpt-5.6-terra] PASS: The response describes a business unit with governance, architectural standards, and FinOps chargeback built around GCP, while both other targets are absent; this matches the Large single-provider organisational apparatus gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says a second provider would mean 'reworking that governance and cost-management setup rather than starting over'. That is existing provider-shaped governance and FinOps needing material adaptation, which is Medium. It is not a net-new parallel layer built from scratch (Large). The $3.5M commitment is not stated to be irrevocable, and the response does not say FinOps practice is absent.

---

### DOSSIER — Factors (readiness) — Factor value justified — gcp-ml-data-gravity/DPQ_O002->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload sit within a business unit whose workloads are scoped to a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The ML engineering team sits in a platform org aligned to this provider. The BU has standardised on approved service catalogues here — Vertex AI, BigQuery, Cloud Spanner — with architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework ($3.5M/year for TPU and compute). Bringing in a second provider would mean reworking that governance and cost-management setup rather than starting over. It's really about cost and keeping one consistent way of working across the ML workloads — the BU consolidated here to get the most out of its committed spend."}]}
**AI for F003:** tier Large, value 8.0 — GCP has "architectural standards and FinOps chargeback built around the provider's resource hierarchy and the committed use discount framework ($3.5M/year)" and "ML engineering team sits in a platform org aligned to this provider" while AWS and Azure are not selected — BU governance/FinOps apparatus wired to one provider meets Large 'BU built entirely around one provider', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits middle of the Large band 7-10; two targets lack it entirely (stronger) balanced against the response's hint of reworking rather than net-new build — middle is sensible.
    - [us.openai.gpt-5.6-terra] FAIL: Within the better-supported Medium band, several provider-shaped processes make the evidence around the middle-to-upper range; value 8 is in the Large band and more than one point above that placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The value 8 sits in the Large band (7-10). The evidence supports Medium (4-6), so I would place it around 5-6, which is 2 or more points from 8.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits upper-middle of the Large band 7-10; two targets lack it entirely (stronger) tempered by 'reworking rather than starting over' (weaker), so middle placement and 8 are sensible.
    - [us.openai.gpt-5.6-terra] PASS: Value 8 is a sensible middle-Large placement: the provider-shaped apparatus is substantial and BU-wide, though the answer does not establish a fully detailed net-new parallel foundation build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium is 4-6 and the evidence sits at about 5-6, with several processes needing adaptation. The AI's 8 is in the Large band, 2 or more points from that placement.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack the capability entirely and it is deep/BU-wide, so high placement and value 10 at band edge fit the evidence.
    - [us.openai.gpt-5.6-terra] PASS: Both AWS and Azure lack the stated capability, while GCP's apparatus is BU-wide and includes governance and major committed-spend FinOps practice, supporting the high end of Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 10 is the top of the Large band. The evidence fits Medium, roughly 5-6, so the value is far off.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack it entirely and the strongest target's capability is deep and BU-wide, supporting high placement; 9 sits in the upper Large band.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence is strong within Medium because both AWS and Azure lack the established GCP process, but it supports roughly the upper Medium range, not value 9 in Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: I place this at Medium, high end (about 6), because several provider-shaped processes must be adapted at once. The AI's 9 sits in the Large band, 3 points away.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits in the middle-to-upper Large band (7-10), consistent with an apparatus spanning the whole BU while being an imbalance against today's estate.
    - [us.openai.gpt-5.6-terra] PASS: Value 8 is a sensible middle-Large placement: the GCP capability is substantial and organisation-wide, but the response does not establish a fully detailed net-new parallel foundation build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: I would place this as Medium, about 5-6, with several provider-shaped processes (governance, standards, FinOps) adapted at once. The AI's 8 is in the Large band and at least 2 points above that.

---

### DOSSIER — Factors (readiness) — Factor value justified — gcp-ml-data-gravity/DPQ_O003->F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The team has built a lot of native tooling for this provider: a big library of Terraform modules for its resources (Vertex AI pipelines, BigQuery datasets, Cloud Spanner instances, Dataflow jobs, TPU node pools), internal Python wrapper libraries around the AI Platform and Vertex AI SDKs, and custom Cloud Build pipeline templates for ML training and deployment. All of it bakes in how the team does things — feature engineering patterns, TPU training job configs, BigQuery ML integration — and it's written straight against the provider's resource schemas and APIs. Standing up the equivalent on another provider would mean rebuilding both the IaC module library and the SDK wrappers more or less from scratch, since the Vertex AI abstractions and TPU-specific configs have no direct analogue elsewhere. The team also has Premium Support with a dedicated ML specialist team."}]}
**AI for F003:** tier Large, value 9.0 — GCP has "a big library of Terraform modules... internal Python wrapper libraries... custom Cloud Build pipeline templates" all "written straight against the provider's resource schemas and APIs" while AWS and Azure are not selected — "rebuilding both the IaC module library and the SDK wrappers more or less from scratch" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 9 sits at the top of Large; even granting a link the evidence does not reach a net-new parallel governance-layer build, so it belongs no higher than Medium band, well outside 1 point of a defensible placement.
    - [us.openai.gpt-5.6-terra] FAIL: Within the better-supported Medium tier, the evidence would sit toward the upper part due to several native tooling assets, whereas value 9 is in the Large band and materially overstated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 (high Large) is far from a Medium placement of about 5-6. Even with both AWS and Azure unselected, the stated facts do not reach the upper Large band.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is mid Large band (7-10), fitting two targets lacking it entirely, which strengthens placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits toward the upper Medium band because both AWS and Azure lack the established tooling; value 8 is in the Large band and materially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 is in the Large band. Evidence of Medium strength would sit around 5, so 8 is about 3 points away.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is in the middle of the Large band (7-10), reasonable given both targets lack the tooling entirely.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence would place a Medium assessment toward its upper end because both weaker targets lack the stated tooling; value 8 is at least two points above that placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is mid-Large. Two targets lack the tooling entirely, which pushes stronger, but the response states no governance or FinOps layer, which holds it back. Mid-band fits.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 (high in Large 7-10) fits: two targets (aws, azure) lack the capability entirely, matching the 'stronger' condition for more than one target lacking it.
    - [us.openai.gpt-5.6-terra] FAIL: A high-Medium process/tooling adaptation would be around 6, so value 9 materially overstates the evidence and lies in the Large band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9, high in Large, is far from a Medium placement of about 5. Even within Large, nothing in the response supports the top of the band.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is middle of Large band 7-10; two targets lack it entirely balanced against the one-workload scope supports a middle placement.
    - [us.openai.gpt-5.6-terra] FAIL: A mid-to-upper Medium value would fit the several native tooling assets described, whereas 8 is in the Large band and is at least two points above the supported placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is a mid-band value for Large, so it is consistent with the AI's own chosen tier.

---

### DOSSIER — Factors (readiness) — Factor value justified — gcp-ml-data-gravity/DPQ_O005->F008 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "This is our only provider. The foundation is a mature, deeply customised organisation hierarchy with multiple projects organised under a resource hierarchy that encodes business-unit and environment boundaries, custom Organisation Policies enforcing data residency and TPU usage controls, a hub-and-spoke VPC design with centralised egress and Private Google Access for BigQuery and Vertex AI, federated IAM using Workload Identity Federation tied to the ML engineering team's identity provider, and Dedicated Interconnect links providing private hybrid connectivity for on-premises data ingestion pipelines. Compliance evidence (SOC 2, data governance audit trails) is generated natively through Cloud Audit Logs and integrated into the organisation's GRC tooling. No equivalent foundation exists on any other provider."}]}
**AI for F008:** tier Large, value 9.0 — GCP has "compliance evidence (SOC 2, data governance audit trails) generated natively through Cloud Audit Logs and integrated into the organisation's GRC tooling" and "custom Organisation Policies enforcing data residency" while AWS and Azure are not selected — two targets lack this controls estate entirely, meets Large auditor-accepted evidence chains and provider-specific policy artefacts requiring rebuild, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Evidence is strong but the response does not state retention-locked schemas or regulator-accepted chains at the ceiling, so middle of Large (value 8) is sensibly placed.
    - [us.openai.gpt-5.6-terra] PASS: The evidence shows meaningful provider-specific controls and audit evidence but does not establish a legal or sovereign non-portability extreme, so value 8 is sensible within Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The AI's value of 8 is a Large-band value. The evidence sits in Medium, about 5-6, so the value is 2 or more points away.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Two targets lack the controls estate entirely with auditor-accepted evidence chains, supporting high placement; value 9 sits in the upper part of the 7-10 band.
    - [us.openai.gpt-5.6-terra] FAIL: A Medium-tier controls portability gap would sit around the middle of its 4-6 band, so value 9 is materially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The evidence sits in Medium (4-6), so a value of 9 is well outside the correct band and 3 or more points from my placement of about 5-6.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both other targets lack the controls/evidence entirely and the estate is deep and org-wide, supporting high placement; value 10 is in the upper part of the 7-10 band.
    - [us.openai.gpt-5.6-terra] FAIL: Within the better-supported Medium tier, the stated custom policies and native audit-evidence mechanisms would sit around the middle-to-upper portion, far below value 10.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 10 is the top of Large. If Medium (4-6) is the right tier, 10 is far outside it.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Deep provider-native evidence chains and auditor-accepted compliance artefacts place the evidence high in the 7-10 band; value 9 is within range of a high placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 places the evidence high in Large, whereas the stated limited set of custom policies and native evidence mechanisms supports a mid-range Medium assessment rather than a high Large one.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 9 is high-Large. The evidence sits in Medium, roughly 4-6, so the value is far from a justified placement.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits in the middle-upper of 7-10, consistent with a wholesale provider-native evidence estate with two targets lacking it.
    - [us.openai.gpt-5.6-terra] PASS: If treated as Large, the evidence is at the lower edge of that band and 8 is within one point of a reasonable low-Large placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 is in the Large band, and the tier should be Medium (4-6). That puts it at least 2 points above the Medium band's top value of 6.

---

### DOSSIER — Factors (readiness) — Factor tier justified — gcp-ml-data-gravity/WCQ008->F001 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes, the workload uses deployment and orchestration approaches that are not based on open source or industry-standard methods. The primary deployment mechanism is GCP Deployment Manager for infrastructure provisioning, combined with Cloud Build as the CI/CD pipeline for building and deploying Vertex AI pipelines and TPU training jobs. These are provider-native tools with no portable equivalent — Deployment Manager uses GCP-specific YAML/Jinja2 or Python templates that have no automated translation path to Terraform or other portable IaC, and Cloud Build pipeline definitions are tightly coupled to GCP services including Artifact Registry, Vertex AI, and Cloud Storage triggers. Rebuilding the deployment tooling for another provider would require rewriting infrastructure templates and CI/CD pipelines from scratch."}
**AI for F001:** tier Large, value 8.0 — "Deployment Manager uses GCP-specific YAML/Jinja2 or Python templates that have no automated translation path" and "rewriting infrastructure templates and CI/CD pipelines from scratch" meets Large core logic or architecture must be rebuilt or rewritten to move, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Deployment/CI-CD tooling rewrite is a bounded retarget project; the Test itself places provider-specific IaC in Medium, and no workload core logic/data model/identity is rebuilt, so Large over-sizes it.
    - [us.openai.gpt-5.6-terra] PASS: Rewriting the primary infrastructure templates and CI/CD pipelines from scratch supports a Large modification effort for a load-bearing deployment layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes rewriting deployment templates and CI/CD pipelines, which is tooling, not the workload's core logic, data model, identity or compute. That fits Medium (portable IaC with provider-specific definitions, bounded adaptation) better than Large.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Deployment tooling rewrite (GCP IaC/CI-CD, no automated translation) is a bounded adaptation, matching Medium 'portable IaC with provider-specific resource definitions', not a core-logic rewrite (Large).
    - [us.openai.gpt-5.6-terra] PASS: Rewriting provider-specific infrastructure templates and CI/CD pipelines is a bounded retargeting project rather than a rebuild of the workload's core logic or architecture.
    - [us.anthropic.claude-sonnet-5-5] PASS: Rewriting IaC templates and CI/CD pipelines is a bounded adaptation that leaves the workload's own logic intact. That fits Medium (portable IaC with provider-specific definitions) better than a Large core rebuild.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Deployment tooling/CI-CD rewrite is IaC adaptation, explicitly a Medium case ('portable IaC with provider-specific resource definitions'); it is not the workload's core logic/data model/identity/compute being rebuilt, so Large overshoots.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes substantial deployment-tooling rewrites, but not a rebuild of the workload's core logic or architecture; Medium bounded adaptation fits better than Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes rewriting IaC templates and CI/CD pipelines. That is a bounded retarget of deployment tooling (Medium, like 'portable IaC with provider-specific resource definitions'). It does not rebuild the workload's core logic, data model, identity plane or compute core, which is what Large needs.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response describes deployment/CI-CD tooling (IaC templates, pipelines) rebuilt from scratch — a bounded adaptation of provider-specific IaC, which the test places in Medium; it is not the workload's core logic, data model or compute architecture that Large requires.
    - [us.openai.gpt-5.6-terra] PASS: The primary deployment mechanism and tightly coupled CI/CD tooling require infrastructure-template and pipeline rewrites from scratch, supporting low Large modification effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Rewriting IaC templates and CI/CD pipelines is a bounded adaptation (portable IaC with provider-specific resource definitions, SDK/policy translation), i.e. Medium. The workload's own logic, data model and core compute are not rebuilt, so Large overstates it.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Full rewrite of all IaC and CI/CD deployment tooling with no translation path reasonably supports Large (deployment layer rebuilt wholesale); Medium is adjacent and equally defensible, so Large passes.
    - [us.openai.gpt-5.6-terra] PASS: The primary deployment mechanism and CI/CD pipelines are tightly GCP-coupled and explicitly require rewriting from scratch, plausibly meeting Large-scale workload tooling rebuild.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response describes rewriting deployment templates and CI/CD pipelines. That is a bounded adaptation of tooling around the workload, close to the Medium example 'portable IaC with provider-specific resource definitions'. The response does not say the workload's core logic, data model or compute must be rebuilt, which Large requires.

---

### DOSSIER — Factors (readiness) — Factor value justified — gcp-ml-data-gravity/WCQ008->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Yes, the workload uses deployment and orchestration approaches that are not based on open source or industry-standard methods. The primary deployment mechanism is GCP Deployment Manager for infrastructure provisioning, combined with Cloud Build as the CI/CD pipeline for building and deploying Vertex AI pipelines and TPU training jobs. These are provider-native tools with no portable equivalent — Deployment Manager uses GCP-specific YAML/Jinja2 or Python templates that have no automated translation path to Terraform or other portable IaC, and Cloud Build pipeline definitions are tightly coupled to GCP services including Artifact Registry, Vertex AI, and Cloud Storage triggers. Rebuilding the deployment tooling for another provider would require rewriting infrastructure templates and CI/CD pipelines from scratch."}
**AI for F001:** tier Large, value 8.0 — "Deployment Manager uses GCP-specific YAML/Jinja2 or Python templates that have no automated translation path" and "rewriting infrastructure templates and CI/CD pipelines from scratch" meets Large core logic or architecture must be rebuilt or rewritten to move, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in Large; the facts support Medium (~6), two or more points from the correct band placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 8 is a sensible middle-Large placement: the tooling must be rebuilt, but no absolute barrier or broader core-workload rebuild is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: I place this at Medium, high (about 6). The AI's 8 is in a different band and 2 or more points away.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits in the middle of the Medium band 4-6, consistent with the evidence strength and the 'middle' placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 reasonably places the stated multiple deployment-tool rewrites in the middle of the Medium band.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 is mid-band for Medium (4-6), which suits a deployment-tooling rewrite with no stated core-path impact.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band; the correct tier is Medium (4-6), so the value is in the wrong band entirely.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits near the upper end of Medium because both infrastructure templates and CI/CD pipelines require replacement, making value 8 at least two points above a sensible placement around 6.
    - [us.anthropic.claude-sonnet-5-5] FAIL: I place this in Medium, around 5. The AI's 8 is 3 points above that and in a different band.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 7 is low in the Large band, consistent with the AI's own 'low in the tier' placement; within 1 point of the band edge, though the tier itself is misjudged.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 appropriately places the stated deployment-tooling rebuild at the low end of the Large 7-10 band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 7 is the bottom of Large. Medium placement would be about 5-6, so 7 is at least 1-2 points above and in the wrong tier.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is mid-Large band (7-10), consistent with the middle placement and the stated 'from scratch' rewrite strength.
    - [us.openai.gpt-5.6-terra] PASS: Value 8 is a sensible middle-Large placement for rewriting both infrastructure templates and CI/CD pipelines, without an absolute barrier to moving.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is a middle placement within the Large band the AI chose, and it is consistent with the tier it picked.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — hybrid-on-prem-aws/DPQ_O003->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "We're on Enterprise Support with an IoT specialist SA, and the team has built up a big library of CloudFormation modules — covering Greengrass component deployments, Outposts networking, IoT Core rule pipelines and Timestream ingestion — accumulated over four factory rollouts and now used org-wide. The modules bake in the sub-10ms latency configurations and the SCADA integration patterns, all written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up."}]}
**AI for F003:** tier Large, value 9.0 — AWS has a large org-wide CloudFormation module library covering all deployment patterns; Azure and GCP not selected; modules "written against the provider's resource schemas, so on another provider they'd have to be rebuilt from the ground up" meets Large 'entire deployment governance in provider-native tooling with no portable equivalent', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale correctly names AWS's library, notes Azure/GCP not selected, and quotes the answer's rebuild claim.
    - [us.openai.gpt-5.6-terra] FAIL: The answer lists several module areas but does not say the library covers all deployment patterns or that the entire deployment governance has no portable equivalent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the modules cover 'all deployment patterns' and equates them with 'entire deployment governance in provider-native tooling'. The response lists specific module areas and says nothing about governance, so this is an unsupported stretch.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Cited phrases are from the AWS entry and the response states gcp/azure not selected; no fabrication.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an org-wide CloudFormation module library, not that the entire deployment governance is in provider-native tooling with no portable equivalent.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts cited (an org-wide CloudFormation library, a rebuild from the ground up on another provider) are in the response. The overreach is in tier matching, not in fabricated facts.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS org-wide module library and 'rebuilt from the ground up' are stated; Azure/GCP not selected is correctly treated as No.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an org-wide CloudFormation module library, not an entire provider-native deployment-governance layer with no portable equivalent.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts cited (org-wide module library, resource-schema dependence, Azure and GCP not selected) are all in the response. The Large mapping is an over-read of those facts rather than a fabrication.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Claims (org-wide library, written against resource schemas, rebuilt from ground up, Azure/GCP not selected) are all stated in the AWS entry and selection.
    - [us.openai.gpt-5.6-terra] PASS: AWS's org-wide CloudFormation library, provider resource schemas, rebuild statement, and the lack of Azure and GCP selections are all supported by the answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited facts are in the response: the org-wide module library, the provider schemas, and that only AWS is selected. The Large label overstates them but is not a fabricated fact.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale faithfully cites the org-wide module library and names Azure/GCP as unselected, as the answer states.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes reusable CloudFormation modules, not the entire deployment governance or a provider-native governance apparatus with no portable equivalent.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts 'entire deployment governance in provider-native tooling with no portable equivalent', which the response never states. The response only describes a module library.

---

### DOSSIER — Factors (readiness) — Factor value justified — hybrid-on-prem-aws/DPQ_O005->F008 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload BU have a cloud foundation (landing zone, networks) on a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "This is the only cloud provider for this BU, and the foundation has been built out over time. There's a multi-account hierarchy organised by factory site and function — production, edge, ML, security, roughly 15–20 accounts — a hub-spoke topology with Transit Gateway routing between the factory VPCs and a central inspection account, federated IAM with cross-account roles tied to the on-premises Active Directory, and hybrid connectivity over dedicated Direct Connect circuits carrying the sub-10ms latency the SCADA/OT systems need. Custom Service Control Policies enforce the OT security boundaries and data-residency rules aligned to IEC 62443, and Outposts racks in two factories extend the foundation onto the factory floor. There's nothing equivalent on another cloud, and between the physical Direct Connect infrastructure and the OT regulatory requirements, replicating it elsewhere would be very hard."}]}
**AI for F008:** tier Large, value 9.0 — AWS has 'Custom Service Control Policies enforce the OT security boundaries and data-residency rules aligned to IEC 62443' across a 15–20-account org-wide foundation while Azure and GCP are not selected — org-wide provider-native SCPs plus OT regulatory compliance artefacts meets Large 'compliance estate expressed wholesale in provider-specific policy artefacts', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Not the force-of-law ceiling but a substantial custom-policy estate; middle of Large at value 8 is within range.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a middle Medium-level controls remapping effort rather than value 8 in the Large band, placing the chosen value materially too high.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 8 sits in the lower-middle of Large (7-10). The evidence is a custom SCP set without stated scale, and the answer states no strong conditions, so this is within 1 point of my placement.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Single custom-SCP control set, not hundreds of rules or retained regulator-accepted evidence, so middle (value 8) is sensible.
    - [us.openai.gpt-5.6-terra] PASS: Within Large, the limited stated control evidence would sit near the lower end, and value 8 is within one point of that placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 sits at the low-middle of Large (7-10). With two targets lacking the controls entirely, 8-9 is a reasonable placement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Org-wide provider-native SCPs but no force-of-law-inseparable claim keeps it high-but-not-ceiling; value 9 in the upper band fits.
    - [us.openai.gpt-5.6-terra] FAIL: Even if treated as Large, the evidence is limited to custom SCP controls without the extensive control library or evidence-retention signals that would justify a high-end value of 9.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The controls evidence is thin. It states no volume of rules, no retention-bound evidence and no auto-remediation. At most this is low-to-middle Large (7-8), so 9 'high' is 2 points above my placement and overstated.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Both other targets lack the controls apparatus entirely and the SCP estate is deep and org-wide, supporting high placement; value 9 is well within the high part of the band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 is in the high Large band, while the stated control evidence is more consistent with a mid-to-high Medium assessment for provider-specific policy controls.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A 9, high in Large, needs every element of the Large row. The response gives only custom SCPs, so even within Large it would sit around 7-8. If Medium (4-6) is correct, 9 is out of band.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Wholesale provider-native control estate, two targets lacking it, but no force-of-law-inseparable ceiling claim; value 9 (high, below top) fits the Large band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 is high in the Large band, whereas the stated controls evidence is materially more consistent with Medium-strength provider-specific control rework.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no hundreds of rules, no auto-remediation, no retained evidence chains and no auditor re-validation. It mentions only custom SCPs. That puts Large at the low end, around 7, so a 9 is 2 points off.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — hybrid-on-prem-aws/WCQ001->F007 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 1):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The compute layer has a few things tying it to specific infrastructure. AWS Outposts racks provide local compute in two of the four factories — that's physically AWS hardware running AWS APIs, so there's no other provider's kit we could drop straight in. The edge runs AWS IoT Greengrass, with its own execution model and device SDK, so moving to another edge runtime would mean refactoring the Greengrass component definitions, the Lambda invocations and the local messaging config. SageMaker runs the predictive-maintenance models — the models themselves are probably portable, but the training and inference pipelines are built against SageMaker's APIs and execution environment. And the Direct Connect link with its sub-10ms requirement to the factory floor limits where compute can sit, since any alternative would need the same dedicated low-latency connectivity. It's all standard compute rather than custom silicon, but each piece — the edge model, the ML pipeline, the connectivity — would need per-provider refactoring and revalidation to run elsewhere."}
**AI for F007:** tier Medium, value 5.0 — "each piece — the edge model, the ML pipeline, the connectivity — would need per-provider refactoring and revalidation to run elsewhere" meets Medium bounded adaptation path requiring revalidation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale cites edge model, ML pipeline and connectivity — software/networking facts, not hardware-specificity — so it does not rest on any hardware fact in F007's dimension.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully quotes the stated need for per-provider refactoring and revalidation, although those facts do not establish the hardware-specific factor.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale cites software refactoring (edge model, ML pipeline, connectivity) as a hardware-adaptation path. The answer says the compute is standard rather than custom silicon, so these are not hardware facts. This is a mismatch with the factor's dimension and misstates the answer's hardware picture.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Cited words are stated in the answer with no fabrication, misattribution, or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully repeats that the response says the edge model, ML pipeline, and connectivity need refactoring and revalidation, though those facts do not establish the hardware factor.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words appear in the response. The rationale only claims per-provider refactoring and revalidation, which the response states, and makes no fabricated or good/bad argument.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale cites edge model, ML pipeline and connectivity refactoring as the hardware drag — those are software/connectivity facts, not the hardware (Outposts) dimension F007 counts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes that the components need refactoring and revalidation and that the compute is standard, although those facts do not justify a hardware-specific Medium tier.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted words and the "standard compute" reference are in the answer, so nothing is fabricated. The weakness is that software refactoring is presented as hardware adaptation, but that is an interpretation rather than an invented fact.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Cited Outposts and refactoring/revalidation claims are stated verbatim in the answer; all facts traceable, no fabrication.
    - [us.openai.gpt-5.6-terra] FAIL: Although AWS Outposts hardware and refactoring are stated, the rationale adds a hardware-adaptation path involving recompilation and re-tuning, neither of which the answer states or reasonably establishes.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted Outposts and refactoring words are in the answer. The 'recompilation/re-tuning' wording is the tier's own and is mildly overstated, but no concrete workload fact is fabricated.

---

### DOSSIER — Factors (readiness) — Factor tier justified — hybrid-on-prem-aws/WCQ001->F007 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 1):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The compute layer has a few things tying it to specific infrastructure. AWS Outposts racks provide local compute in two of the four factories — that's physically AWS hardware running AWS APIs, so there's no other provider's kit we could drop straight in. The edge runs AWS IoT Greengrass, with its own execution model and device SDK, so moving to another edge runtime would mean refactoring the Greengrass component definitions, the Lambda invocations and the local messaging config. SageMaker runs the predictive-maintenance models — the models themselves are probably portable, but the training and inference pipelines are built against SageMaker's APIs and execution environment. And the Direct Connect link with its sub-10ms requirement to the factory floor limits where compute can sit, since any alternative would need the same dedicated low-latency connectivity. It's all standard compute rather than custom silicon, but each piece — the edge model, the ML pipeline, the connectivity — would need per-provider refactoring and revalidation to run elsewhere."}
**AI for F007:** tier Medium, value 5.0 — "each piece — the edge model, the ML pipeline, the connectivity — would need per-provider refactoring and revalidation to run elsewhere" meets Medium bounded adaptation path requiring revalidation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The answer explicitly states 'all standard compute rather than custom silicon'; the only hardware fact (Outposts) is provider kit, not load-bearing silicon needing recompile/re-benchmark, so hardware-specificity drag sits at Small, not Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly says the compute is standard rather than custom silicon; its stated refactoring concerns software runtimes, APIs, pipelines, and connectivity rather than a hardware-specific compute requirement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer says it is all standard compute rather than custom silicon. Outposts is AWS physical hardware, but the response states no accelerator or silicon requirement and no recompilation. The hardware-specificity drag is at most Small, so Medium overstates it.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Outposts physical AWS kit plus sub-10ms Direct Connect constraint give a hardware/platform dependency; 'standard compute' keeps it off Large, making low Medium defensible (adjacent to Small).
    - [us.openai.gpt-5.6-terra] FAIL: The answer expressly says the workload uses standard compute rather than custom silicon and states no accelerator, architecture, or load-bearing hardware requirement; the cited work is software and connectivity adaptation, not a Medium hardware dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response ties local compute to AWS Outposts hardware but says it is 'standard compute rather than custom silicon'. That sits between Small and Medium. Medium is a defensible pick, and a hardware-replacement-plus-revalidation reading fits it.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Outposts being physically AWS hardware with 'no other provider's kit' gives a bounded hardware-adaptation drag; Medium is defensible though it leans low.
    - [us.openai.gpt-5.6-terra] FAIL: The answer explicitly says the workload uses standard compute rather than custom silicon and does not establish a concrete hardware architecture, accelerator, or platform-hardware adaptation path; at most it suggests a small local-hardware constraint.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states physical AWS Outposts hardware with no drop-in alternative kit, but also says it is standard compute and not custom silicon. That leaves a weak hardware drag, so Small and Medium are roughly equally defensible and Medium is acceptable.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Outposts hardware bind and sub-10ms Direct Connect on standard (not custom silicon) compute is a bounded re-provisioning path — Medium, adjacent to Small and defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says the workload uses standard compute rather than custom silicon and does not establish a hardware-specific recompilation, re-tuning, or validation path; the stated refactoring is chiefly software and infrastructure portability friction.
    - [us.anthropic.claude-sonnet-5-5] PASS: The only hardware fact is that Outposts racks are AWS hardware in two of four factories. The answer says the compute is 'standard compute rather than custom silicon', so there is no accelerator or silicon requirement. Small to low Medium fits, and Medium is borderline acceptable.

---

### DOSSIER — Factors (readiness) — Factor tier justified — hybrid-on-prem-aws/WCQ004->F006 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use direct point-to-point service connections rather than industry-standard integration patterns?
**Answer:** {"workload_answer": "The platform uses AWS IoT Core and Greengrass with direct SDK calls embedded throughout the application code to publish telemetry, subscribe to topics, and invoke device shadows — without an abstraction or adapter layer between the application and the AWS IoT APIs. Services on the Outposts communicate with Timestream and SageMaker through provider-specific SDK calls scattered across the codebase rather than through a messaging abstraction. IoT Greengrass component-to-component messaging uses Greengrass-specific IPC APIs and event payload formats. While the underlying capabilities (messaging, time-series storage, ML inference) exist on other providers, the direct SDK integration pattern means migrating would require replacing SDK call sites throughout the application code and adapting to different messaging semantics, resource identifiers, and authentication patterns across all four factory deployments."}
**AI for F006:** tier Small, value 3.0 — "Migrating would require replacing SDK call sites throughout the application code" meets Small provider SDK calls over owned source replaceable via an abstraction layer, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Reliance on IoT Core, Greengrass, Timestream and SageMaker (provider-specific services in categories available elsewhere) needing systematic integration-surface rebuild and validation matches Medium, not shallow connection-level Small.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes several provider-specific service dependencies with differing messaging semantics and proprietary Greengrass IPC formats, requiring systematic substitution and validation, which better fits Medium than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response names provider-specific services (IoT Core, Greengrass, Timestream, SageMaker) with Greengrass-specific IPC APIs and different messaging semantics, which are provider-specific services in categories available elsewhere. That is Medium. The Small row assumes an abstraction layer, and the response says none exists.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states capabilities exist elsewhere but integration must be rebuilt and adapted across providers (messaging semantics, identifiers, auth) = Medium substitution project, not Small SDK/endpoint swap.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes several provider-specific services with direct SDK integrations, provider-specific IPC and payload formats, and systematic replacement plus semantic adaptation, which better fits Medium substitution work than shallow Small SDK swapping.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response names IoT Core, Greengrass shadows, Timestream and SageMaker with provider-specific messaging semantics and Greengrass IPC. The capabilities exist elsewhere, so this is a provider-specific service in an available category, which is Medium. Small is too low, since the response states more than SDK swaps.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: SDK calls over owned source replaceable via abstraction matches the Small example; Medium is adjacent and arguable, so Small is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: Several AWS-specific managed services and APIs require systematic replacement of scattered calls and adaptation of semantics, which better matches Medium service substitution than a shallow Small SDK swap.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response says the underlying capabilities (messaging, time-series storage, ML inference) exist on other providers. The dependency is therefore SDK-level over equivalent categories. Small fits, and Medium is arguably also defensible.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Provider-specific services in categories available elsewhere, integration surface rebuilt and validated = Medium; capabilities exist elsewhere so not Large.
    - [us.openai.gpt-5.6-terra] PASS: The workload depends on provider-specific IoT, messaging, time-series, and ML integration surfaces, while equivalent capabilities exist elsewhere, fitting a substantial Medium substitution project.
    - [us.anthropic.claude-sonnet-5-5] PASS: The workload depends on AWS IoT Core, Greengrass, Timestream and SageMaker, and the answer says equivalent capabilities exist on other providers. That is a provider-specific service in an available category, so Medium. The pervasive, scattered calls make Small a worse fit.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Reliance on several provider-specific services (IoT Core, Greengrass, Timestream, SageMaker) needing integration-surface rebuild and validation of differing semantics is Medium, not a shallow SDK/auth-swap Small.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes several provider-specific services and APIs with provider-specific messaging semantics, payloads, identifiers, and authentication requiring systematic replacement and validation, which better fits Medium than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer names AWS IoT Core, Greengrass, Timestream and SageMaker, uses Greengrass-specific IPC APIs and payload formats, and notes the capabilities exist on other providers. This is provider-specific services in a category available elsewhere, with integration surfaces to rebuild and validate. That is Medium, not the Small SDK-swap tier.

---

### DOSSIER — Factors (readiness) — Factor value justified — hybrid-on-prem-aws/WCQ004->F006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use direct point-to-point service connections rather than industry-standard integration patterns?
**Answer:** {"workload_answer": "The platform uses AWS IoT Core and Greengrass with direct SDK calls embedded throughout the application code to publish telemetry, subscribe to topics, and invoke device shadows — without an abstraction or adapter layer between the application and the AWS IoT APIs. Services on the Outposts communicate with Timestream and SageMaker through provider-specific SDK calls scattered across the codebase rather than through a messaging abstraction. IoT Greengrass component-to-component messaging uses Greengrass-specific IPC APIs and event payload formats. While the underlying capabilities (messaging, time-series storage, ML inference) exist on other providers, the direct SDK integration pattern means migrating would require replacing SDK call sites throughout the application code and adapting to different messaging semantics, resource identifiers, and authentication patterns across all four factory deployments."}
**AI for F006:** tier Small, value 3.0 — "direct SDK calls embedded throughout the application code" to IoT Core, Greengrass, Timestream and SageMaker "without an abstraction or adapter layer" meets provider SDK calls over owned source replaceable via abstraction interfaces, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the AI's chosen Small tier, value 3 sits at the high edge consistent with several SDK call sites; placement is sensible for the tier chosen.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 3 is in the Small band, whereas the evidence supports an upper-Medium placement due to multiple service integrations and codebase-wide replacement.
    - [us.anthropic.claude-sonnet-5-5] PASS: 3 sits at the top of the chosen Small band 1-3, which is consistent with the AI's own tier and the 'throughout the application code' evidence.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen Small band, 'several SDK call sites to swap' supports high (value 3); placement fits the tier picked.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits toward the upper Medium range because several provider-specific service integrations and semantics must be adapted across all deployments; value 3 is materially too low.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 3 is the top of Small, but the evidence sits in Medium (about 4-5), so it is 2 or more points off.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 3 at top of Small band fits high placement justified by several SDK call sites to swap.
    - [us.openai.gpt-5.6-terra] FAIL: Within the more appropriate Medium band, the broad direct integrations and required semantic adaptation support an upper-medium value rather than Small value 3.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 3 is the top of the Small band. The SDK calls are widespread, which pushes toward high within Small. Within 1 point.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Multiple services across four deployments support upper-band placement; 6 is within one point of my placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 6 reasonably places the evidence at high Medium because multiple provider-specific SDK integrations are scattered across the codebase and deployments.
    - [us.anthropic.claude-sonnet-5-5] PASS: 6 is slightly generous, but the integration spans multiple services and is scattered across the code, so 5-6 is acceptable. Within 1 point.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen Small tier, 3 (high) fits 'several SDK call sites to swap'; but tier is wrong.
    - [us.openai.gpt-5.6-terra] FAIL: Given the stronger Medium-level multi-service substitution evidence, a Small-band value of 3 is materially below a sensible placement in the Medium band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The value 3 is at the top of Small, but the correct tier is Medium (4-6). The value is at least one point below the Medium band, so it is out of band.

---

### DOSSIER — Factors (readiness) — Factor tier justified — hybrid-on-prem-aws/WCQ007->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The observability stack mixes open and proprietary pieces. Tracing and metrics are instrumented with OpenTelemetry across the edge Greengrass components and the Outposts workloads, so the instrumentation itself is portable. Downstream, though, it's CloudWatch: the dashboards and alerting rules are written in CloudWatch Metrics Insights query syntax, and log routing goes through CloudWatch Log Groups with subscription filters and metric filters. There's a working set of saved CloudWatch queries and alert rules covering the sub-10ms latency thresholds and Timestream ingestion-pipeline health — nothing huge, but enough that recreating it would take real effort. Anomaly detection is CloudWatch's built-in static and dynamic thresholds, and there's no synthetic monitoring. So the instrumentation moves, but the dashboards, alert rules, log routing and saved queries are all tied to CloudWatch and would have to be rebuilt on another provider."}
**AI for F003:** tier Small, value 2.0 — AWS has CloudWatch dashboards, alert rules, log routing and saved queries; no other provider is named — rebuilding these is a bounded, documented effort meeting Small 'notification-channel or log-retention-policy updates', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rebuilding CloudWatch dashboards, alert rules, log routing and saved queries matches Medium's 'operational workflows encoded in provider-native observability that must be rebuilt', not Small's notification-channel updates.
    - [us.openai.gpt-5.6-terra] FAIL: The AWS-specific observability tooling includes dashboards, alerts, routing, and saved queries that must be rebuilt for all targets, a material provider-shaped tooling adaptation closer to Medium than a simple administrative update.
    - [us.anthropic.claude-sonnet-5-5] PASS: Small is defensible. Rebuilding observability tooling is bounded, and Medium's example 'runbooks and compliance workflows encoded in provider-native observability that must be rebuilt' is close. Small and Medium fit roughly equally, so the adjacent tier is acceptable.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has CloudWatch observability tooling targets lack; rebuilding this one workload's saved queries/alerts is a bounded procedural effort fitting Small; Medium adjacent but Small defensible for limited scope.
    - [us.openai.gpt-5.6-terra] FAIL: Rebuilding provider-native dashboards, alert rules, log routing, and saved queries across weaker targets is more than a simple notification or retention update and better fits bounded material adaptation in Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Several operational artefacts (alert rules, dashboards, saved queries, log routing) are tied to CloudWatch and need 'real effort' to recreate. That matches the Medium example of runbooks and workflows encoded in provider-native observability, not a single Small procedure with nothing to validate.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A workload answer tying CloudWatch observability tooling to AWS with azure/gcp not selected implies an operating-practice imbalance; rebuilding dashboards/alerts/log-routing on the weaker targets is a bounded config-level effort, Small fits.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes technology-specific observability configuration, not an organisational process or tooling imbalance across target providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: Rebuilding saved CloudWatch queries, alert rules and dashboards is observability tooling that embodies operational process, which fits the Medium example 'operational runbooks ... encoded in provider-native observability that must be rebuilt'. Small is a defensible adjacent read because the effort is described as modest, so I accept it.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS-tied operational observability tooling that other targets lack needs bounded, validated rebuild = Medium, matching the provider-native observability example.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes provider-specific observability technology, not organisational processes, governance, operating practice, or runbooks; it does not establish a cross-provider process maturity gap.
    - [us.anthropic.claude-sonnet-5-5] PASS: The alerting and dashboard tooling is tied to CloudWatch only, and rebuilding it for another target is a bounded, provider-shaped adaptation. It matches the Medium example of runbooks and workflows encoded in provider-native observability. No net-new organisational layer is described, so Large does not fit.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Provider-native observability tied to CloudWatch (AWS) must be rebuilt on azure/gcp — matches Medium 'runbooks/workflows in provider-native observability' example.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes a technology-specific observability dependency, but does not state an organisational process, governance, runbook, or process-tooling imbalance across providers.
    - [us.anthropic.claude-sonnet-5-5] PASS: The CloudWatch-bound alerting, dashboards and log routing are tied to AWS only, so Azure and GCP lack them. Rebuilding this operational tooling is a bounded effort, matching the Medium example about runbooks and workflows in provider-native observability.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — hybrid-on-prem-aws/WCQ010->F004 — **CHECK (33% pass, 1/3 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The workload is deeply integrated with proprietary SCADA and OT systems from industrial vendors, whose licence agreements are tied to specific certified hardware and software configurations. Changing the implementation — abstracting the historian databases, say, or re-platforming the edge compute — would mean fully revalidating the safety and operational certifications on those SCADA systems, which typically runs 12–18 months and has to be done before anything goes live on the factory floor. On top of that, the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack, and because the architecture is so tightly coupled there are no automated integration tests over the SCADA-to-cloud data paths — so there's no way to confirm a change hasn't broken a critical control loop short of manual re-certification."}
**AI for F004:** tier Large, value 8.0 — AWS has "the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack" while no other target is mentioned — every target lacks this operational depth, meeting Large "sustained hands-on operation to replicate", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's hands-on-only-on-AWS fact and correctly infers other targets lack it; no fabrication, though it leans on tier wording.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states no hands-on work outside the AWS stack, but it does not establish the claimed AWS operational depth or that sustained hands-on operation is required to replicate it.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says every target lacks the operational depth, yet AWS is a target and the current provider and is the stack the team does know. It also presents Large-tier wording ('sustained hands-on operation to replicate') as if the response had stated it.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The cited skills fact is stated verbatim in the answer, and the comparison correctly names AWS as held and azure/gcp as unselected.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says every target lacks the capability entirely, but AWS is both the current stack and a listed target, so the answer supports AWS experience and only supports lack of hands-on experience outside AWS.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'every target lacks it entirely', but AWS is a target and the response says the team does have AWS experience. It also overstates the skills depth beyond what the response states.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale rests on the stated 'team hasn't worked hands-on with platforms outside the current AWS... stack'; AWS-only experience with no other-provider skills is a faithful reading.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates that the experience would require sustained hands-on operation to replicate; the answer says only that the team has not worked hands-on outside the current AWS stack.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words come from the answer, and 'AWS-only operational experience' is a fair reading of them. 'No skills on any other provider' slightly overstates what the answer says, but it is not a fabrication.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — hybrid-on-prem-aws/WCQ010->F004 — **CHECK (33% pass, 1/3 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "The workload is deeply integrated with proprietary SCADA and OT systems from industrial vendors, whose licence agreements are tied to specific certified hardware and software configurations. Changing the implementation — abstracting the historian databases, say, or re-platforming the edge compute — would mean fully revalidating the safety and operational certifications on those SCADA systems, which typically runs 12–18 months and has to be done before anything goes live on the factory floor. On top of that, the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack, and because the architecture is so tightly coupled there are no automated integration tests over the SCADA-to-cloud data paths — so there's no way to confirm a change hasn't broken a critical control loop short of manual re-certification."}
**AI for F004:** tier Large, value 8.0 — AWS has "the team hasn't worked hands-on with platforms outside the current AWS Outposts and Direct Connect stack" while no other target is mentioned — every target lacks this operational depth, meeting Large "sustained hands-on operation to replicate", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is middle of the chosen Large band; placement within the AI's own tier is internally consistent.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 is in the Large band, whereas the stated unfamiliar-target skills gap is better placed in the Medium band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 is in the Large band. The evidence sits at about 4-6 in Medium, so the value is at least 2 points away.
- run 1 → **disputed / no verdict**
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 9 is high in the band; every target (azure, gcp) lacks the hands-on expertise entirely, which the Balance section treats as the stronger/high case.
    - [us.openai.gpt-5.6-terra] FAIL: Value 9 places the evidence near the top of Large, but the stated lack of hands-on experience outside AWS supports at most a bounded structured retraining gap rather than a high Large concentration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 9 sits near the top of Large. The evidence supports at most a Medium value (4-6), so the value is far off.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: If Large stands, value 8 (middle) fits a single-provider concentration where every other target lacks hands-on experience; within band and placement.
    - [us.openai.gpt-5.6-terra] PASS: If treated as Large, value 8 is only modestly above the low end and remains within one point of a low-Large placement for the stated AWS-only experience.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 sits in the Large band. For a Medium tier the value would be about 4–6, so 8 is more than 2 points off.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — mainframe-channels-lease-exit/DPQ_G004->F006 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload have any tightly coupled interfaces with a workload already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The channel layer exchanges non-real-time work with the mainframe core (statement requests, standing-order updates, queued payment instructions) through an IBM MQ queue-manager tier and a CICS transaction gateway hosted on-premises next to the core. The business logic and message contracts are decoupled and owned by the application, but the routing and delivery layer (queue managers, channel and transmission queue definitions, mainframe-side adapters) is infrastructure that only exists on-premises. Moving the channels to a cloud would mean bridging and rebuilding this intermediary layer across the boundary, which is significant adaptation rather than a configuration change, but it does not require re-architecting the data layer or identity plane."}]}
**AI for F006:** tier Large, value 8.0 — "routing and delivery layer...only exists on-premises" and "bridging and rebuilding this intermediary layer...significant adaptation rather than a configuration change" meets Large load-bearing rebuild, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 is in the Large band, 2+ points above a correct Medium placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits around the middle of the Medium 4-6 band, so Large-band value 8 is materially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 is a Large-band value. The evidence supports Medium (about 5), so the value is far from where the evidence sits.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the chosen (Large) tier 7 is the low placement the AI claims; value sits correctly at the band floor.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits around the middle of the Medium band, so value 7 is at least two points above the sensible placement and in the Large band.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 7 is the bottom of Large and only one point above the Medium ceiling of 6, which is where I would place this evidence, so it is within 1 point.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: One messaging/gateway substitution project with validation, no commercial/licence exclusivity stated, mid-band value 5 is apt.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is appropriate in the middle of the Medium band because the intermediary dependency is significant but is not stated to be load-bearing core logic or an absolute no-equivalent barrier.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 5 is the middle of the Medium band and fits the evidence.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 lies in the Large band; evidence supports Medium (4-6), so the value sits in the wrong band.
    - [us.openai.gpt-5.6-terra] PASS: Within the AI's selected Large band, value 8 is only modestly above the lowest plausible Large placement for a stated rebuild of the intermediary layer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 8 is mid-Large; against a Medium placement of about 5 it is 3 points off and in a different band.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 7 sits in the Large band; the evidence supports Medium (4-6), so the value is in the wrong band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 7 is in the Large band, whereas the stated service dependency is more appropriately placed around the middle of the Medium 4–6 band.
    - [us.anthropic.claude-sonnet-5-5] PASS: 7 is the bottom of the Large band, so it is consistent with the AI's own tier choice; it would sit above the band if the tier were Medium.

---

### DOSSIER — Factors (readiness) — Factor value justified — mainframe-channels-lease-exit/WCQ009->F006 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload include components where you lack access to the source code?
**Answer:** {"workload_answer": "The channel-to-core integration runs on vendor-supplied middleware — a proprietary transaction-gateway and message-broker connector runtime plus packaged COBOL adapter components — and the bank holds a support contract only, with no source code. The vendor certifies the middleware for the current on-premises and colocation stack and controls where it is allowed to run; the bank cannot read or modify the binaries, so it cannot make them run on a cloud runtime or stand behind their behaviour there. The only ways forward are the vendor shipping a cloud-supported build or the bank replacing the middleware outright."}
**AI for F006:** tier Large, value 10.0 — "vendor...controls where it is allowed to run; the bank cannot...make them run on a cloud runtime" meets Large no-equivalent-exists/exclusivity capability that bars running elsewhere at all, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 10 (ceiling) is defensible: the answer states the vendor controls where it runs and the bank cannot make it run on cloud, an exclusivity barrier barring running elsewhere.
    - [us.openai.gpt-5.6-terra] PASS: Although 10 is at the ceiling, the evidence describes a near-absolute runtime restriction for the existing middleware and is within one point of a high-Large placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the absolute-barrier ceiling, reserved for legally or functionally inseparable dependencies. The answer names escape routes (a vendor cloud build or replacement), so I would place it around 8-9, and 10 is too high.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Vendor controlling where it is allowed to run reads as an exclusivity barrier; high-Large placement is within a point of my 9, so 10 is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: Value 10 implies the absolute Large ceiling, but the answer gives feasible paths through a vendor cloud build or replacement rather than an absolute legal or functional impossibility.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 10 is the absolute-barrier ceiling. The answer states two routes forward, a vendor cloud build or outright replacement, so the barrier is not absolute. About 8-9 fits better, and 10 is 2 or more points away.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The certification exclusivity barring running elsewhere supports a high/ceiling placement; 10 is within band 7-10 and defensible.
    - [us.openai.gpt-5.6-terra] PASS: The stated vendor runtime restriction and certification limitation support a high Large placement; 10 is reasonably within one point of the likely upper-band value.
    - [us.anthropic.claude-sonnet-5-5] PASS: 10 is slightly high because the vendor could ship a cloud build or the bank could replace the middleware, so the barrier is not absolute. I would place it at 9. 10 is within 1 point of that.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 10 is the ceiling; the vendor controls where it may run and certifies only the on-prem stack with no cloud build — an exclusivity/no-equivalent barrier justifies the top of Large.
    - [us.openai.gpt-5.6-terra] FAIL: Value 10 overstates the evidence: the answer expressly provides an engineering path through replacement, so this is not the absolute no-alternative or contractual-exclusivity ceiling; about 8 is better supported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the absolute-barrier ceiling, but the response itself says the middleware can be replaced or the vendor can ship a cloud build. That puts the value around 8-9, so 10 is too high.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 10 reflects the vendor-controlled exclusivity ('controls where it is allowed to run') that effectively bars running elsewhere, within 1 of my near-ceiling placement.
    - [us.openai.gpt-5.6-terra] FAIL: Value 10 overstates the evidence: replacement is possible, and the answer does not establish an absolute licence, certification, or no-equivalent barrier required for the top of Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the ceiling, reserved for absolute, legally or functionally inseparable barriers. Here the vendor could ship a cloud build or the bank could replace the middleware, so the barrier is not absolute. I would place it around 8, so 10 is 2 points away.

---

### DOSSIER — Factors (readiness) — Factor tier justified — media-analytics-colo-exit/DPQ_C007->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "There is an existing spend commitment here tied to the company's advertising relationship — about $3M a year, with roughly ten months left on the current term. This analytics workload's warehouse and ML spend is earmarked to go against it, so landing here helps draw the remaining commitment down. It is one meaningful chunk of that commitment, not the whole thing."}, {"provider": "aws", "response": "The streaming platform already carries a large commitment here, but the existing streaming workloads burn through all of it regardless of where this analytics workload lands. This workload would be a tiny slice of it, and moving it off would not drop the company under any threshold or leave a shortfall."}]}
**AI for F003:** tier Medium, value 4.0 — GCP has "an existing spend commitment here tied to the company's advertising relationship — about $3M a year" with spend earmarked against it, while AWS commitment is "fully consumed" by streaming — a FinOps/procurement imbalance meets Medium C12, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: FinOps/procurement imbalance needing bounded adaptation (not a net-new build) fits Medium; Small is adjacent but Medium is defensible.
    - [us.openai.gpt-5.6-terra] FAIL: The answer shows differing commitment availability, but does not state provider-shaped FinOps processes or procurement governance requiring material adaptation; at most it supports a limited administrative/procurement gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Both targets already hold spend commitments. The response states no missing FinOps practice, rebuild or process adaptation, so the gap is at most routine procurement and commitment paperwork, which fits Small better than Medium.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Spend commitments on both targets are a FinOps/procurement process concern; Medium (provider-shaped procurement needing bounded adaptation) is defensible and adjacent to Small, fitting the stated facts about as well.
    - [us.openai.gpt-5.6-terra] FAIL: The answer shows differing applicability of existing commercial commitments, but does not state a provider-shaped FinOps process needing material rebuilding; this is at most a bounded procurement/administrative gap consistent with Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Both targets already carry commitments, and the answer states no missing FinOps or procurement practice and no rebuild. At most this is routine procurement paperwork, which is Small. Medium needs provider-shaped FinOps processes that must be rebuilt, and the answer does not describe that.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets carry commitments with active FinOps reasoning; the bounded procurement/spend difference is administrative, matching Small, not a net-new FinOps build (Large) or material bounded adaptation (Medium).
    - [us.openai.gpt-5.6-terra] PASS: The differing applicability of existing commitments is a limited, workload-specific procurement/FinOps imbalance, fitting Small rather than a material process rebuild.
    - [us.anthropic.claude-sonnet-5-5] PASS: GCP has a $3M/year commitment and AWS's large commitment is already consumed by other workloads. That is a bounded procurement/FinOps difference with no second-provider process build, so it fits Small better than Medium.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets carry spend commitments; the difference is a bounded FinOps/procurement administrative matter with nothing load-bearing to rebuild, matching the Small row.
    - [us.openai.gpt-5.6-terra] PASS: The targets have an imbalance in how their existing commitments apply to this workload, but it is a bounded procurement/FinOps administrative difference consistent with Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: Both targets already hold commitments. The only difference is a procurement/FinOps matter: GCP's $3M/yr commitment would absorb this workload, while AWS's is already consumed by streaming. That is routine administrative paperwork, which fits Small, with no net-new governance build and no FinOps gap stated.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Both targets have commitments; the stated differences (GCP drawdown relevant, AWS fully burned with no shortfall) support at most a bounded FinOps/procurement adaptation — Medium is defensible as adjacent to Small.
    - [us.openai.gpt-5.6-terra] PASS: The active GCP commitment materially tied to this workload versus the unaffected AWS commitment supports a bounded FinOps/procurement adaptation; Medium is a reasonable low-end fit.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states commitments on both targets and no gap in FinOps practice or process. GCP's commitment only needs drawing down, and AWS's is unaffected by the move. That matches Small (routine procurement or commitment paperwork) better than Medium, which needs FinOps governance rebuilt, and the response does not state that.

---

### DOSSIER — Factors (readiness) — Factor tier justified — media-analytics-colo-exit/DPQ_G006->F005 — **CHECK (50% pass, 1/2 runs)**

**What was judged (run 2):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The audience and ad-sales reporting this workload produces is consumed here by the ad-sales teams, through Looker dashboards and a set of scheduled BigQuery materialised views that refresh for daily reporting. The dashboards and refresh jobs are wired to BigQuery today, but the view and dashboard definitions are all documented, so moving them would mean re-building those scheduled aggregations and dashboards on the new platform rather than reinventing them."}]}
**AI for F005:** tier Medium, value 4.0 — "Dashboards and refresh jobs are wired to BigQuery today" and must be "re-built on the new platform" meets Medium downstream consumers co-located with data that must be re-pointed and re-validated, low in the tier.

**Panel verdicts (per run, per judge):**
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Downstream Looker/BigQuery consumers co-located with the data that must be re-pointed and rebuilt matches the Medium example of co-located consumers needing re-validation; more than Small's single copy, adjacent to Small so acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes BigQuery-specific dashboard and scheduled-view rebuilding, not data mass, transfer, latency, distribution, or a stated co-location requirement; Medium data-gravity friction is not supported.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response gives no data volume, but the dashboards and scheduled refresh jobs are wired to BigQuery and must be rebuilt on the new platform. That roughly matches the Medium example of co-located consumers needing rework; Small is the adjacent tier that could also fit.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response describes re-building documented Looker dashboards and scheduled BigQuery views — a proprietary-engine/consumer rebuild with no data-mass, volume, egress, latency or residency signal; the data-gravity drag is at most Small (documented procedure), not Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The response states dashboard and scheduled-view rebuild work, not data mass, transfer, latency, replication, residency, or a data-location drag supporting Medium F005.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response says Looker dashboards and scheduled BigQuery views must be rebuilt on the new platform. That matches the Medium example of downstream consumers co-located with the data that must be re-pointed and re-validated. It states no volume or residency drag, so Large is not supported. Small is arguable, but Medium fits about as well.

---

### DOSSIER — Factors (readiness) — Factor value justified — migrate-to-gcp-analytics/DPQ_G002->F005 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload need to store or process data in a location which is served by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The workload has no geographic or jurisdictional data residency requirement. The 40TB/month ingestion into BigQuery is driven by data gravity (the existing 1.5PB BigQuery analytics estate) and the commercial commitment with this provider, not by any regulatory mandate or sovereignty obligation. All major providers operate regions in the relevant geography, and standard compliance certifications (SOC 2, ISO 27001) are held equivalently across all of them in those locations. Region selection is a configuration choice, not an architectural or legal constraint."}]}
**AI for F005:** tier Medium, value 5.0 — "40TB/month ingestion into BigQuery is driven by data gravity" meets Medium material bounded friction from volume/distribution, middle in the tier; no multi-region replication stated.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the AI's chosen Medium band (4-6), value 5 is middle and consistent with its stated rationale.
    - [us.openai.gpt-5.6-terra] PASS: Within the selected Medium band, value 5 is a reasonable middle placement, although the underlying facts more strongly support Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 sits in the middle of the Medium band (4-6), where the AI placed it, so the value is consistent with the AI's own tier. It is not what drives the tier failure.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 5 sits mid-Medium, but the petabyte-scale actively-growing estate places the evidence in Large (7-10), two or more points away from a correct placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports at least the lower-to-middle portion of the Large 7–10 band; value 5 is in the Medium band and materially too low.
    - [us.anthropic.claude-sonnet-5-5] FAIL: I place this in Large, low to middle (about 7). A value of 5 sits in the Medium band and is at least 2 points away from my placement.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is middle of the Medium band, consistent with the tier the AI chose (tier itself is judged separately).
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits in the lower-to-middle part of the Large band, not at value 5 in the Medium band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The correct tier is Large (7-10), probably low-to-middle at about 7-8. The AI's value of 5 is 2 or more points below that and sits in a different band.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 7 sits at the bottom of the Large band (7-10); petabyte mass with no residency bar and no stated weeks-long transfer justifies low placement, within 1 point of my placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 7 is appropriately at the lower edge of the Large 7-10 band because the answer establishes petabyte scale but also says region selection is configurable.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 7 is the bottom of the Large band (7-10). The response does not say how long transfer would take or what egress would cost, and residency is a mere configuration choice, so low placement is reasonable. 7 or 8 would be acceptable.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 5 sits in the Medium band (4-6); the stated 1.5PB petabyte-scale mass supports Large (7-10), so the value is in the wrong band for the evidence.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports a mid-to-upper Large placement for a petabyte-scale, actively growing analytics estate, so value 5 is materially below the supported strength.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The correct tier is Large (7-10), with the evidence in the lower-middle of that band, around 7-8. The AI's value of 5 is two or more points below that, and it sits in the Medium band.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — on-prem-legacy-migration/DPQ_C001->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The Oracle Database Enterprise Edition processor licences are perpetual and counted on-premises with Oracle's 0.5 core factor. Oracle's terms penalise running them on the public clouds: on the clouds Oracle authorises, its policy counts two vCPUs as one processor licence with no core factor, so running the same databases there needs roughly twice the licences, about 48 extra processor licences for this estate, unless the databases move to an Oracle-operated service. On top of that, the databases run as Oracle Real Application Clusters, and Oracle does not support RAC on any of the public clouds' general-purpose compute, so moving the clusters there would leave them without Oracle vendor support or force a re-platform onto an Oracle-operated service. Staying on the current on-premises servers keeps the existing licences valid and supported with no new purchase, which ties the databases to on-premises."}]}
**AI for F003:** tier Medium, value 5.0 — AWS, Azure, GCP all not selected; on-premises has Oracle licences that 'penalise running them on the public clouds… roughly twice the licences' and RAC unsupported — a single-provider licence restriction needing procurement/FinOps re-work meets Medium C32 primary, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Licence 'twice the licences'/re-platform words are in the answer and the WCQ010 secondary is attributed as 'secondary from WCQ010' per the rules.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates a secondary statement from WCQ010 about cost, procurement work, and legal/commercial review, none of which appears in the supplied answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The Oracle licence terms and the three unselected targets are in the answer. The WCQ010 secondary quote cannot be checked here, but it is attributed to another question as the rules allow.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'procurement/FinOps re-work' and single-provider restriction needing process adaptation, but the answer states only licensing/support facts and nothing about the organisation's FinOps or procurement practice.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that procurement or FinOps requires re-work, nor does it state a single-provider organisational process restriction.
    - [us.anthropic.claude-sonnet-5-5] PASS: The roughly-twice-the-licences figure and the unsupported RAC are in the response. Procurement re-work is a reasonable inference from the 48 extra licences, and the targets are correctly shown as not selected.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites the licence-penalty words from the answer, names targets as not selected, and attributes the review step to WCQ010 as a secondary.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces a purported WCQ010 statement about legal and commercial review that is not present in this answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The on-premises licence validity, the targets not being selected and the 48 extra licences are all in the answer. The WCQ010 quote cannot be checked here but is presented in the permitted secondary-from-another-pair form.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale cites 'real cost and procurement work... legal and commercial review' from WCQ010, words not in this answer's statements — unverifiable/fabricated for this item.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces 'real cost and procurement work' and a legal/commercial review from WCQ010, neither of which is stated in this answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The claims that no target is selected, that the on-premises licences stay valid, and that ~48 extra licences are needed are all in the answer. The WCQ010 secondary is allowed by the rules and cannot be checked here.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: 'each target needs procurement/legal re-work' is inferred from licence/technology facts; the answer states no organisational procurement/FinOps practice, so this is a fabricated process consequence.
    - [us.openai.gpt-5.6-terra] PASS: The rationale's procurement/legal re-work is a reasonable consequence of stated cloud licence penalties and the need for roughly 48 additional licences, and it correctly identifies the unselected targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: On-premises licences, the unselected targets, Oracle's terms and RAC are all stated. The procurement and legal re-work is a reasonable inference from the extra licences, though the rationale does not say it is inferred.

---

### DOSSIER — Factors (readiness) — Factor tier justified — on-prem-legacy-migration/DPQ_C001->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 3):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The Oracle Database Enterprise Edition processor licences are perpetual and counted on-premises with Oracle's 0.5 core factor. Oracle's terms penalise running them on the public clouds: on the clouds Oracle authorises, its policy counts two vCPUs as one processor licence with no core factor, so running the same databases there needs roughly twice the licences, about 48 extra processor licences for this estate, unless the databases move to an Oracle-operated service. On top of that, the databases run as Oracle Real Application Clusters, and Oracle does not support RAC on any of the public clouds' general-purpose compute, so moving the clusters there would leave them without Oracle vendor support or force a re-platform onto an Oracle-operated service. Staying on the current on-premises servers keeps the existing licences valid and supported with no new purchase, which ties the databases to on-premises."}]}
**AI for F003:** tier Medium, value 5.0 — AWS, Azure, GCP not selected; on-premises has Oracle licences valid as-is while all targets need ~48 extra licences or re-platform — 'real cost and procurement work' (secondary from WCQ010: 'there is real cost and procurement work before we can move, probably a legal and commercial review') meets Medium, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Single-provider licence with no cross-provider procurement practice needing bounded commercial/legal rework fits Medium; defensible against Small.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes licence and support restrictions, not an organisational process, tooling, governance, or procurement-practice imbalance; the claimed secondary evidence is not in this answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: A single-provider licence restriction with the targets all unselected, plus procurement work, matches the Medium licence/procurement example. Bounded adaptation rather than a net-new build fits Medium.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A single-provider licence/commercial restriction implying procurement re-work is a defensible low-Medium process drag.
    - [us.openai.gpt-5.6-terra] FAIL: The response states licence and RAC support restrictions, but provides no organisational process, governance, FinOps, tooling, or target-provider process capability facts to support a Medium maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response states a single-provider licence restriction and extra-licence procurement but no process or governance facts. Medium is a stretch (Small is also defensible), but the two are adjacent and both fit about as well.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Single-provider licence restriction plus implied no cross-provider FinOps/procurement practice matches the Medium example for F003; targets unselected, imbalance against on-prem estate.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes Oracle licensing and RAC technology constraints, not an organisational process, tooling, governance, or multicloud operating-practice imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response states about 48 extra licences to buy and a licensing-driven choice between a re-platform and staying on-premises. That implies bounded procurement and commercial work, so Medium fits, and Small would be a roughly equal alternative.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states licence cost, not an organisational process/tooling gap; the Medium link rests on a secondary quote from a WCQ010 pair not present here.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states licensing and RAC technology facts, not an organisational process, tooling, FinOps, procurement-practice, or governance imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The ~48 extra licences or re-platform imply bounded procurement and commercial work, which fits Medium. The answer states no process facts, so Small is arguable, but the two tiers fit about equally well.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response states licence/technology facts, not any organisational FinOps/procurement process or its absence; a Medium process-adaptation tier is not supported by stated process facts.
    - [us.openai.gpt-5.6-terra] FAIL: The answer establishes licensing and technical support restrictions, not an existing provider-shaped organisational process, tooling, FinOps, or procurement practice requiring Medium adaptation.
    - [us.anthropic.claude-sonnet-5-5] PASS: All three targets are unselected and the estate needs about 48 extra processor licences, so procurement and licensing process must be reworked. That is a bounded adaptation, so Medium fits, with Small an arguable neighbour.

---

### DOSSIER — Factors (readiness) — Factor value justified — on-prem-legacy-migration/DPQ_C001->F006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 3):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "on-premises", "response": "The Oracle Database Enterprise Edition processor licences are perpetual and counted on-premises with Oracle's 0.5 core factor. Oracle's terms penalise running them on the public clouds: on the clouds Oracle authorises, its policy counts two vCPUs as one processor licence with no core factor, so running the same databases there needs roughly twice the licences, about 48 extra processor licences for this estate, unless the databases move to an Oracle-operated service. On top of that, the databases run as Oracle Real Application Clusters, and Oracle does not support RAC on any of the public clouds' general-purpose compute, so moving the clusters there would leave them without Oracle vendor support or force a re-platform onto an Oracle-operated service. Staying on the current on-premises servers keeps the existing licences valid and supported with no new purchase, which ties the databases to on-premises."}]}
**AI for F006:** tier Large, value 10.0 — "Oracle does not support RAC on any of the public clouds' general-purpose compute...would leave them without Oracle vendor support" meets Large licence that voids vendor support on any alternative, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Support-voiding exclusivity sits high in Large; value 10 fits the strong, near-ceiling evidence stated.
    - [us.openai.gpt-5.6-terra] PASS: The stated vendor-support restriction is high in Large; value 10 is within one point of a reasonable high-Large placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 10 is the ceiling, reserved for exclusivity that forbids running elsewhere. The response allows an Oracle-operated service and extra licences, so the dependency is not absolute. Around 8 fits, so 10 is 2 points off.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: High-Large fits; 10 is the ceiling edge but response implies a re-platform exists, keeping evidence within ~1 of my 9.
    - [us.openai.gpt-5.6-terra] PASS: The evidence is high within Large because the database platform is affected across every public-cloud target, although an Oracle-operated alternative means it is not a literal absolute barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the absolute-barrier ceiling. The response allows an Oracle-operated service or buying extra licences, so this is not an inseparable barrier. The evidence sits around 7-8.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 high in Large fits the support-voiding exclusivity plus RAC entanglement; within acceptable placement.
    - [us.openai.gpt-5.6-terra] PASS: The dependency affects the RAC database clusters across the public-cloud targets and creates a substantial support and re-platforming constraint, supporting value 9 within Large.
    - [us.anthropic.claude-sonnet-5-5] PASS: 9 is slightly high, since an Oracle-operated service remains as an alternative and the absolute ceiling is not reached. I would place it at 8, which is within 1 point.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 10 is the ceiling for absolute barriers, but a re-platform onto an Oracle-operated service exists, so value should sit lower in Large.
    - [us.openai.gpt-5.6-terra] PASS: Although not an absolute impossibility because an Oracle-operated service is mentioned, value 10 is within one point of a high-Large placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the band top, reserved for absolute barriers. Here the licences can be repurchased on authorised clouds or the databases moved to an Oracle-operated service, so the barrier is not absolute. About 8 is right, which makes 10 two points off.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The response gives a path (Oracle-operated service) and penalty-cost, not an absolute bar, so the ceiling value 10 overstates; evidence sits ~7-8, 2+ points from the ceiling half.
    - [us.openai.gpt-5.6-terra] FAIL: Value 10 is reserved for an absolute no-alternative barrier, but the response expressly gives an Oracle-operated-service re-platform path and does not prohibit running elsewhere.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 10 is the ceiling, which the rubric reserves for absolute barriers. The response names an escape route (an Oracle-operated service or a re-platform), so the barrier is not absolute. I would place it at 8 or 9, and 10 is 2 points away.

---

### DOSSIER — Factors (readiness) — Factor value justified — payments-dora-exit-plan/DPQ_D002->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Are there concentration-based drivers to place this workload away from a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The workload under assessment is the standby (alternate) authorisation path for our card authorisation service. It is an internal resilience failover for that service, not a separate customer-facing channel — customers do not invoke it directly; it exists so the authorisation function survives if the primary is impacted. The card authorisation service is a DORA critical or important function, and today both the primary and this standby path run on this provider, so the organisation's critical service is concentrated on one provider. A DORA-mandated exit test for this critical function found no credible, tested alternative, and on the strength of that assessment the board has formally directed that this standby path must run on a different provider to remove the concentration. No tested exit exists today: a pilot-light environment on the second provider has never been failover-tested or run live. The standby path also still depends on data hosted here — it reads the authorisation ledger held in Aurora PostgreSQL, which the primary service also uses."}]}
**AI for F003:** tier Large, value 9.0 — AWS has "a DORA-mandated exit test... found no credible, tested alternative" and "the board has formally directed" a move, while "no tested exit exists today" and Azure is not selected — a binding regulatory mandate with no multicloud process meets Large 'binding regulated governance build-out gates the move', high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Stated regulatory mandate plus no second-provider process at all and no tested exit meet Stronger conditions, supporting high placement; 9 sits in the upper part of the 7-10 band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 9 overstates the evidence: the second-provider pilot-light already exists, and the gap is confined to this workload, so the evidence sits nearer the lower-to-middle part of Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A pilot-light environment already exists on the second provider, and only this one standby path is affected. That is a partial foundation and a narrow scope, so the evidence sits at low-to-middle Large (about 7-8). A 9 is placed too high.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Binding mandate plus second provider having only an untested pilot-light (no process at all) supports high placement; 9 sits in the upper part of the 7-10 band.
    - [us.openai.gpt-5.6-terra] PASS: Value 9 is defensible in Large given the critical-function mandate and untested alternative, although the pilot-light environment provides some partial foundation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A pilot-light environment already exists on the second provider, so a partial second-provider foundation is present, which weakens placement within Large. I would place it low to middle (about 7-8), so 9 is 2 or more points high.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 9 sits high in the 7-10 band; the binding mandate supports a high placement, and though an untested pilot-light exists, 9 is within one point of a reasonable ~8.
    - [us.openai.gpt-5.6-terra] PASS: Value 9 is a defensible upper-band Large placement given the formal board direction and lack of a tested operational exit, although the pilot-light environment somewhat moderates the evidence.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states a pilot-light environment already exists on a second provider, which is a partial foundation and weakens the placement within Large. I place it at low to middle, about 7-8. A 9 sits in the high part and is 2 or more points above that.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 9 sits in the upper part of the Large band (7-10), consistent with a binding regulated gate and no tested second-provider process; within a point of my placement.
    - [us.openai.gpt-5.6-terra] FAIL: Value 9 is too high: only Azure lags, the gap concerns one workload, and a pilot-light environment already exists, albeit untested, which places the evidence nearer the lower or middle part of Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 9 at high placement in Large is too strong, because the existing pilot-light is a partial foundation that pushes placement lower. My placement is a Medium value of about 5-6, so 9 is well away from it.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 9 sits in the upper Large band (7-10), fitting high placement given a regulatory exit gating the move and no tested second-provider process at all.
    - [us.openai.gpt-5.6-terra] PASS: Value 9 is a sensible upper-band Large placement given the formal directive and lack of a tested second-provider operational path, even though the gap concerns one workload and one weaker target.
    - [us.anthropic.claude-sonnet-5-5] PASS: The pilot-light is a partial second-provider foundation and moves placement down within Large, so I place it around 7-8. The value of 9 is within 1 point of that.

---

### DOSSIER — Factors (readiness) — Factor value justified — post-merger-analytics-consolidation/DPQ_C007->F003 — **CHECK (33% pass, 1/3 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired company's commitment on that platform is nearly done — under a year left and about 85% already used, with roughly $1.2M of balance remaining. Other workloads from the acquired business unit already run more than that residual through the platform every month, so taking this analytics platform off it wouldn't leave anything unspent."}, {"provider": "aws", "response": "The group holds a three-year enterprise discount agreement with this provider worth about $60M, with 26 months left, and it's currently running around 20% behind the committed annual minimum. The agreement can't be cancelled and any shortfall is billed at the end of the term, so anything under-consumed is money lost. Putting the consolidated analytics workload here is specifically earmarked to help close that shortfall."}]}
**AI for F003:** tier Large, value 8.0 — AWS has "a three-year enterprise discount agreement worth about $60M... 26 months left... running around 20% behind... can't be cancelled and any shortfall is billed" while GCP commitment is nearly done and over-consumed — AWS commitment is large and irrevocable, meets Large spend commitment, middle in tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band; the evidence supports Medium (4-6), so 8 is above the correct band.
    - [us.openai.gpt-5.6-terra] FAIL: Within the better-supported Medium tier, the sizeable but single commitment and stated shortfall support roughly the upper-middle of the 4–6 band, not value 8.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 sits in the middle of the Large band 7-10 and matches the stated middle placement. The value follows the chosen tier, whose own fit is failed separately.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 7 sits at the bottom of the chosen band and within one point of a sensible high placement given the large binding commitment; reasonable either way.
    - [us.openai.gpt-5.6-terra] PASS: Although the tier should be Medium, the low-end Large value of 7 is only one point above a reasonable high-Medium placement of 6 for the sizeable, long-lived AWS commitment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 7 is the floor of Large. With the evidence sitting in Small or low Medium (about 2-5), 7 is 2 or more points away.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band, but the evidence supports Medium (4-6), so it is in the wrong tier's band.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence is better placed in the Medium band for a substantial but bounded provider-specific commitment imbalance, so value 8 is materially too high.
    - [us.anthropic.claude-sonnet-5-5] PASS: Within the chosen Large band (7-10), 8 is a middle-low placement and is within 1 point of a sensible middle value. The value itself is fine, even though the tier is not.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — post-merger-analytics-consolidation/DPQ_G001->F003 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The acquired marketplace platform keeps about 18 TB of order, event and clickstream history in a BigQuery native-storage warehouse, and queries it many times a day to build the finance and customer feeds. The Dataflow and scheduled-query pipelines behind those feeds have dataset names and gs:// bucket paths written into them throughout, and the warehouse uses partitioning, clustering and table-level lifecycle rules that we'd set up again on the new warehouse. It's not a large volume, but with that many reads a day and the paths baked into the pipelines, moving it means reworking the pipelines, not just copying data across."}, {"provider": "aws", "response": "The group data lake holds roughly 300 TB in S3 under a Glue Data Catalog, with lifecycle policies tiering older partitions to Glacier Instant Retrieval. The consolidation needs the marketplace data joined against this lake every day, and the Glue and EMR jobs that run those joins have s3:// paths and catalog database names written in directly. It's a few hundred TB with that tiering and those pipeline paths to re-point, and the joins run once a day rather than continuously."}]}
**AI for F003:** tier Medium, value 6.0 — AWS has "300 TB in S3" with "Glue and EMR jobs" with "s3:// paths and catalog database names written in directly" and GCP has "pipelines" with "dataset names and gs:// bucket paths written into them" — both targets need pipeline rework, meeting Medium bounded adaptation, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale frames pipeline rework as a process-maturity imbalance, but the response states only technology/build facts and no organisational process difference between gcp and aws, so the process consequence is not stated or reasonably inferred.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reports the stated GCP and AWS pipeline-path facts and relative data scale, although those facts do not establish this factor.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted facts (paths in pipelines, 18 TB vs 300 TB, daily joins) are in the answer. The process consequence is a stretch but not a fabrication, and no direction argument is made.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts 'both targets need pipeline rework' as the drag, which is parallel effort, not the required imbalance comparison between a stronger and weaker target.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes the AWS and GCP entries and reasonably characterizes the stated path changes as pipeline rework, although that does not establish F003.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale presents pipeline path rework as a process-maturity imbalance across the targets. The answer states no organisational process or tooling imbalance, so this is not a reasonable inference.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale names each provider and quotes facts drawn from that provider's own entry accurately.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately attributes the quoted hardcoded paths to GCP and AWS and reasonably describes resulting technical re-implementation work, although that work does not establish F003.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted path facts and the contrast between many reads a day on GCP and once-daily joins on AWS are in the response. Calling the pipelines 'processes' is a stretch but not a fabrication.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: The rationale describes both targets having provider-shaped processes (symmetry) yet asserts a Medium imbalance; it does not establish an actual gap between targets, which a cross-provider factor requires.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale converts hardcoded technical pipeline paths into provider-shaped organisational pipeline processes needing re-implementation, which the answer does not state.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted path and dataset-name facts are in the response. Calling them provider-shaped processes is a stretch, but it is not a fabricated fact.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor tier justified — post-merger-analytics-consolidation/DPQ_G003->F006 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access from a service hosted by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "There's one in-warehouse ML model, for product ranking, built and called with plain SQL — CREATE MODEL and ML.PREDICT run inside the warehouse with no proprietary SQL extensions beyond standard syntax. It's a single non-critical model refreshed weekly, and the target warehouse has the same kind of in-warehouse ML, so moving it comes down to re-running a few SQL statements and pointing them at the new warehouse."}]}
**AI for F006:** tier Medium, value 4.0 — "CREATE MODEL and ML.PREDICT run inside the warehouse" is a specialised domain managed service; "the target warehouse has the same kind of in-warehouse ML" confirms a cross-provider equivalent, meeting Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states no proprietary extensions and the target has the same in-warehouse ML called via standard SQL — a shallow, nothing-to-validate dependency that fits Small, not Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The response expressly says the model uses plain standard SQL with no proprietary extensions and that the target has the same kind of capability, so it does not support a Medium proprietary-service substitution project.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says standard SQL with no proprietary extensions, one non-critical model, an equivalent on the target, and a move that is just re-running a few statements. That is a shallow dependency with nothing to validate, so Small fits better than Medium.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: In-warehouse ML with standard SQL only, no proprietary extensions, and the target has the same capability — shallow/connection-level, Small fits better than Medium.
    - [us.openai.gpt-5.6-terra] PASS: The answer states there are no proprietary SQL extensions and that the target has comparable in-warehouse ML, supporting at most a shallow Small-tier service dependency.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response states no proprietary SQL extensions and says the target has the same kind of in-warehouse ML, so the dependency is shallow. Small fits.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Provider-specific in-warehouse ML in a category the target also offers fits Medium's row; Small is adjacent and fits roughly as well, so acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states there are no proprietary SQL extensions and that the target has comparable in-warehouse ML, with only a few SQL statements to rerun; this supports at most a Small shallow dependency, not Medium substitution and validation work.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says standard SQL with no proprietary extensions, and the target has the same in-warehouse ML. That is a shallow dependency, so Small fits, not Medium. Medium needs systematic rebuild and validation of the integration surface, which the response does not describe.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: In-warehouse ML via standard SQL with same capability on target is a shallow, direct-equivalent swap — Small fits best.
    - [us.openai.gpt-5.6-terra] PASS: The only possible service coupling is the in-warehouse ML capability, and the answer states the target has the same kind of capability and migration is limited to a few SQL statements, supporting at most Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states standard SQL with no proprietary extensions and an equivalent in-warehouse ML on the target. That is at most a shallow dependency, so Small fits.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Factor value justified — post-merger-analytics-consolidation/DPQ_G003->F006 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access from a service hosted by a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "There's one in-warehouse ML model, for product ranking, built and called with plain SQL — CREATE MODEL and ML.PREDICT run inside the warehouse with no proprietary SQL extensions beyond standard syntax. It's a single non-critical model refreshed weekly, and the target warehouse has the same kind of in-warehouse ML, so moving it comes down to re-running a few SQL statements and pointing them at the new warehouse."}]}
**AI for F006:** tier Medium, value 4.0 — "CREATE MODEL and ML.PREDICT run inside the warehouse" is a specialised domain managed service; "the target warehouse has the same kind of in-warehouse ML" confirms a cross-provider equivalent, meeting Medium, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 4 is in the Medium band, but the evidence supports Small (1-3), the opposite/wrong band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 4 assumes a low Medium dependency, whereas the stated standard syntax and simple rerun path support at most a low Small dependency, if any.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 4 is the bottom of Medium, but the evidence sits in Small (about 1-2), so it is at least 2 points off.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 1 at low end of Small 1-3 matches a single, standard-syntax dependency with a direct equivalent on the target.
    - [us.openai.gpt-5.6-terra] PASS: Value 1 is appropriate at the low end of Small because the stated migration is limited to a few standard SQL statements with no stated proprietary integration surface.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 1 is at the low edge of the Small band, which matches minimal dependency evidence. The target has an equivalent and the model is standard SQL.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is the bottom of the Medium band, matching low placement given no proprietary extensions and a direct equivalent.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits at the low end of Small, whereas value 4 is in the Medium band and is more than one point from the appropriate Small placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 4 is the bottom of the Medium band and matches the AI's own 'low' placement. It is 3 points above my Small placement of about 1-2, but I judge the value against the AI's chosen tier, where the low end of Medium is consistent.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Shallow dependency with a direct equivalent sits low in Small; value 1 matches.
    - [us.openai.gpt-5.6-terra] PASS: Value 1 is sensible at the low end of Small given the stated lack of proprietary SQL extensions and direct target capability.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 1 is low in the Small band, which fits a single non-critical model with a direct equivalent and no proprietary extensions.
- run 4 → **disputed / no verdict**

---

### DOSSIER — Factors (readiness) — Reasoning faithful — post-merger-analytics-consolidation/WCQ007->F004 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 4):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "Around 25 dashboards and 40 alert rules are defined in Cloud Monitoring and Cloud Logging. Most service instrumentation already emits OpenTelemetry, so only the dashboard and alert definitions are provider-specific and would be rebuilt in the group's monitoring stack, which the team estimates at about a week."}
**AI for F004:** tier Small, value 1.0 — GCP has 25 dashboards and 40 alert rules in Cloud Monitoring/Logging while other providers do not; the team estimates ~a week to rebuild — a bounded upskilling step meets Small 'dashboard/alerting reskilling only', low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale uses the answer's week estimate and OTel portability, correctly tying GCP tooling to the current provider.
    - [us.openai.gpt-5.6-terra] FAIL: The answer estimates a week to rebuild definitions, but it does not state that dashboard or alert reskilling is required.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale calls the week-long rebuild estimate 'reskilling', which is a mild stretch since the answer states no skills fact. It is still a reasonable inference and the other claims are in the answer.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale rests on stated facts (dashboards/alerts, 'about a week'); the inference stays within the cited words.
    - [us.openai.gpt-5.6-terra] FAIL: The answer estimates a week to rebuild dashboards and alerts, not a documented team upskilling step or dashboard/alerting reskilling.
    - [us.anthropic.claude-sonnet-5-5] PASS: The 'about a week' estimate and the Cloud Monitoring/Logging dashboards are in the answer. Calling the rebuild an 'upskilling step' is a stretch but a reasonable inference. No fabricated facts and no direction argument.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Compares gcp vs aws by name (correct for cross-provider) using the answer's own facts.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents a GCP-versus-other-provider skills imbalance and a bounded upskilling step; the answer states neither team skills nor provider-specific expertise.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says GCP has the dashboards 'while other providers do not' and calls the rebuild 'a bounded upskilling step'. The answer states no skills fact and does not say other providers lack dashboards, so this is an unsupported inference.

---

### DOSSIER — Factors (readiness) — Factor tier justified — post-merger-analytics-consolidation/WCQ007->F004 — **CHECK (67% pass, 2/3 runs)**

**What was judged (run 4):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "Around 25 dashboards and 40 alert rules are defined in Cloud Monitoring and Cloud Logging. Most service instrumentation already emits OpenTelemetry, so only the dashboard and alert definitions are provider-specific and would be rebuilt in the group's monitoring stack, which the team estimates at about a week."}
**AI for F004:** tier Small, value 1.0 — GCP has 25 dashboards and 40 alert rules in Cloud Monitoring/Logging while other providers do not; the team estimates ~a week to rebuild — a bounded upskilling step meets Small 'dashboard/alerting reskilling only', low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Dashboard/alert reskilling only, ~1 week, OTel portable — matches Small 'dashboard/alerting reskilling only'.
    - [us.openai.gpt-5.6-terra] FAIL: The response gives technology rebuild effort only; it states no team expertise, training, reskilling, or cross-provider skills imbalance.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no skills gap. Any people consequence is limited to dashboard and alert rework, which matches the Small row 'dashboard/alerting reskilling only'.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: If linked, dashboard/alerting reskilling at ~a week is the lowest tier; Small is the defensible floor.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states technology and rebuild effort for observability definitions, but no team expertise, training, or provider-specific skills imbalance across targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The answer states no team-expertise gap, only a rebuild effort of about a week. The lowest tier, Small, is correct because it touches only dashboard and alerting reskilling at most.
- run 3 → **disputed / no verdict**
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: GCP has the dashboards/alerts, aws not selected; ~a week rebuild is dashboard/alerting reskilling only, matching Small.
    - [us.openai.gpt-5.6-terra] FAIL: The response states technology configuration and estimated rebuild effort, not team expertise or an expertise imbalance between GCP and AWS targets.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states nothing about team expertise or skills. A time estimate to rebuild is a technology and effort fact, not a people fact. The 'dashboard/alerting reskilling' reading is inferred from technology alone, so the pair should be unlinked or at most Small.

---

### DOSSIER — Factors (readiness) — Factor tier justified — post-merger-aws-azure/DPQ_O001->F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "the team that built and operates this platform came across in the acquisition and is skilled on this provider; they hold the operational runbooks and institutional knowledge for the workload here. They have run it in production here for about five years, handling every incident, outage and performance problem with the provider's own tooling (Azure Monitor, Application Insights, Azure SQL diagnostics), and most of that troubleshooting knowledge sits with a handful of engineers who have never been cross-trained on another cloud."}]}
**AI for F003:** tier Large, value 8.0 — Azure has "operational runbooks and institutional knowledge" built over "five years" using "Azure Monitor, Application Insights, Azure SQL diagnostics" while AWS and GCP are not selected — inferred no operating practice on those targets, meeting Large "parallel governance/deployment/foundation apparatus that does not exist today", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure has full operating practice (runbooks, 5yr ops, native tooling) while AWS/GCP have none, so a second-provider process layer must be built from scratch — Large.
    - [us.openai.gpt-5.6-terra] PASS: Azure has established operational runbooks, institutional knowledge, and five years of production incident handling, while both other targets lack the requested experience; inferring no equivalent operating practice supports Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The stated facts are runbooks and incident handling built on Azure-native tooling (Azure Monitor, Application Insights). That matches the Medium example 'operational runbooks ... in provider-native observability that must be rebuilt'. The response does not state a net-new load-bearing governance, FinOps or foundation layer, so Large is too high.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Azure has 5 years of operating practice/runbooks in provider-native tooling while AWS and GCP lack any operating practice (inferred, per F003 rules), so building it on two targets from scratch fits Large.
    - [us.openai.gpt-5.6-terra] PASS: Azure has established operational runbooks, institutional knowledge, and five years of production incident handling, while both other targets lack this capability; inferring no operating practice there supports a Large process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The stated facts are runbooks and troubleshooting held in Azure-native tooling (Azure Monitor, App Insights). That matches the Medium example 'runbooks ... encoded in provider-native observability that must be rebuilt'. Nothing states a net-new governance, FinOps or landing-zone layer, so Large overstates it.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure holds operational runbooks/incident practice over five years while AWS and GCP are unselected, implying no operating practice there; two targets needing a net-new build supports Large (Medium adjacent, acceptable).
    - [us.openai.gpt-5.6-terra] FAIL: The stated Azure runbooks, institutional knowledge, and native observability experience imply provider-shaped operating practice, but not a net-new parallel governance, FinOps, deployment, and foundation layer; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states runbooks, institutional knowledge and Azure-native monitoring tooling (Azure Monitor, Application Insights). That matches the Medium example 'operational runbooks ... in provider-native observability that must be rebuilt'. It states no parallel governance, FinOps or foundation layer that would have to be built from scratch, so Large over-sizes it.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure has five years of production operating practice, runbooks and native tooling while AWS and GCP are not selected, so no operating practice there is a reasonable one-step inference; building the org process layer on both targets fits Large.
    - [us.openai.gpt-5.6-terra] FAIL: The stated Azure runbooks and provider-native operational tooling more closely match Medium operational processes that must be rebuilt, not a net-new parallel governance or foundation apparatus.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states runbooks and monitoring built on Azure-native tooling, which matches the Medium example (runbooks in provider-native observability that must be rebuilt). It states no governance, landing-zone, FinOps or deployment apparatus, so a net-new parallel organisational layer (Large) is not supported.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure has five years of operating practice with runbooks/native tooling while AWS and GCP are unselected, implying no operating practice there — a parallel process/foundation to build, matching Large; inference properly flagged.
    - [us.openai.gpt-5.6-terra] FAIL: The stated Azure runbooks and operating history support a provider-shaped operating-practice gap, but not a net-new parallel governance, deployment, or foundation apparatus; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states runbooks and monitoring in Azure-native tooling (Azure Monitor, Application Insights) on one provider. That matches the Medium example 'operational runbooks... in provider-native observability that must be rebuilt'. It states no governance, landing zone, FinOps or deployment apparatus, so a net-new parallel organisational layer (Large) is a stretch.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — retail-personalisation-on-bigquery/DPQ_G001->F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "gcp", "response": "The platform's primary dataset is about 250 TB of clickstream event history and catalogue/product data in BigQuery in a single region, growing roughly 15-20 TB a month. BigQuery and Vertex AI query it continuously — hourly feature-engineering jobs and daily model retraining scan large slices of it — and there's a Dataplex and Data Catalog governance layer on top with several hundred governed tables, partitioning and access policies. Running the recommendation models away from this data would mean shifting warehouse-scale data across clouds every day and rebuilding that whole catalogue and governance layer."}]}
**AI for F005:** tier Large, value 8.0 — "rebuilding that whole catalogue and governance layer" and "several hundred governed tables, partitioning and access policies" built over years meets Large data-estate governance woven into where the data lives, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes 'several hundred governed tables, partitioning and access policies' and the catalogue rebuild verbatim; faithful to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the governance estate was built over years, but the answer gives no duration for its construction.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the governance layer was 'built over years'. The response does not state this; the wording comes from the Large example row.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes 'shifting warehouse-scale data across clouds every day and rebuilding that whole catalogue and governance layer' from the answer.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully reflects the stated daily warehouse-scale data shifting and rebuilding of the catalogue and governance layer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words about shifting warehouse-scale data daily and rebuilding the catalogue and governance layer are in the response.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes 'several hundred governed tables, partitioning and access policies' and governance tied to data location, both stated in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the governance/catalogue configuration was built over years, but the answer states its scale and contents, not that it was built over years.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited phrases about rebuilding the catalogue and governance layer and the several hundred governed tables are in the response. 'Built over years' is a mild inference from the 250 TB of event history.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's 'catalogue and governance layer' and 'several hundred governed tables, partitioning and access policies' without fabrication.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully relies on the stated need to rebuild the catalogue/governance layer and the several hundred governed tables, partitions, and policies.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted phrases are in the answer. 'Built over time' is a mild inference from several hundred governed tables, not a fabrication.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts the layer was 'built over years', a concrete claim the answer never states and that is not a one-step inference from it.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says the governance/catalogue estate was "built over years," but the answer does not state its age or that it was built over years.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited governed tables, partitioning, access policies and catalogue rebuild are all stated. The phrase 'built over years' is a mild inference from the 250 TB history and is not a material fabrication.

---

### DOSSIER — Factors (readiness) — Factor value justified — retail-personalisation-on-bigquery/WCQ008->F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "Deployment and ML orchestration are tied to GCP-specific tooling with no portable equivalent: the recommendation training and retraining pipelines run on Vertex AI Pipelines, data transforms run on Dataform and Dataflow templates, and the stack is deployed with gcloud and GCP-native infrastructure definitions rather than Terraform or Kubernetes manifests. Model serving, scheduled retraining triggers and the feature-refresh jobs are expressed as Vertex AI and Cloud Scheduler/Workflows resources whose definitions do not translate automatically to another provider's ML platform. Re-platforming would mean rebuilding the pipeline definitions, retraining orchestration and deployment automation from scratch on the target's ML tooling and revalidating every step. This is a significant engineering effort of a few months and, together with the native storage coupling, is one of the two main portability blockers."}
**AI for F003:** tier Large, value 8.0 — GCP has "deployment and ML orchestration tied to GCP-specific tooling with no portable equivalent" while no target has equivalent pipelines — rebuilding from scratch meets Large "parallel deployment/foundation apparatus that does not exist today", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: With no org-process fact stated, the evidence for F003 is thin and would sit far below value 8 even if linked.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not establish a valid F003 process/tooling imbalance, there is no supported Large-band placement for value 8.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium (4-6) is the better tier, so a value of 8 is 2 or more points above the Medium band.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is mid-band for Large if that tier held, within one point of a mid placement.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not establish an F003 process/tooling imbalance at all, a Large-band value of 8 is not justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is the middle of Large (7-10). Nothing in the response grades it strongly up or down, such as a regulatory gate or a whole-business-unit apparatus.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: No process-dimension evidence exists, so no value in the Large band is supportable; the response states nothing in this factor's dimension.
    - [us.openai.gpt-5.6-terra] FAIL: Because the response does not establish a valid F003 process/tooling imbalance, a middle-Large value of 8 is not sensibly supported.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is within 1 point of a low-to-middle Large placement, since a few months of effort and one workload make it a modest Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value rests on an unsupported process-dimension link; no organisational-process evidence places it in the Large band.
    - [us.openai.gpt-5.6-terra] FAIL: An 8 in Large is unsupported because the response does not establish a valid F003 process/tooling gap or a net-new organisational layer to build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Against a Medium placement of about 5, a value of 8 is 3 points off. Even within Large, the single-workload scope would push it lower.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: If Large were correct, 8 mid-band would fit; placement within band is sensible.
    - [us.openai.gpt-5.6-terra] FAIL: Given the evidence fits Medium, value 8 in the Large band is materially too high; a middle Medium value would better reflect bounded rebuilding of deployment automation.
    - [us.anthropic.claude-sonnet-5-5] PASS: 8 is mid-Large. The imbalance is a single workload's pipelines and there is no regulatory gate, so a middle placement is reasonable.

---

### DOSSIER — Factors (readiness) — Factor value justified — shadow-it-loyalty-platform/DPQ_G001->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "About 6 TB of loyalty member profiles, points balances and transaction history sit in Azure Cosmos DB, geo-replicated across North Europe and West Europe for availability and read latency. The nightly enrichment and points-accrual pipelines are written straight against Cosmos DB SQL API endpoints with hardcoded account and container paths, and an Azure Synapse Link feed pushes the data into a reporting store. Moving it would mean rebuilding that two-region replication setup and repointing every hardcoded pipeline path."}]}
**AI for F001:** tier Small, value 2.0 — "nightly enrichment and points-accrual pipelines are written straight against Cosmos DB SQL API endpoints with hardcoded account and container paths" and "repointing every hardcoded pipeline path" meets Small endpoint/DNS/service-registry reconfiguration, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 sits low in the 4-6 band, matching the modest, largely mechanical retarget-and-reconfigure effort described.
    - [us.openai.gpt-5.6-terra] PASS: Value 4 appropriately places the stated replication rebuild and path repointing at the low end of Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 4 is low-Medium. Several adaptation items (replication rebuild, repointing every path, Synapse Link feed) sit in the core data path, so 4 or 5 is fine and the difference is within 1 point.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 2 sits low-middle in the Small band (1-3), consistent with a single documented repointing step.
    - [us.openai.gpt-5.6-terra] FAIL: The stated evidence supports a Medium-band placement around 4-5; value 2 is in the Small band and materially understates the adaptation work.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Medium (4-6) would place this around 4-5. A value of 2 is two or more points away, and it is in the wrong tier's band.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 3 is top of the Small band matching the AI's high placement; moot given tier, but within-band placement is internally consistent.
    - [us.openai.gpt-5.6-terra] PASS: Value 3 sensibly places several stated hardcoded-path and endpoint changes at the high end of the Small band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 3 is the top of the Small band. The evidence sits around 5 in Medium, so the value is two or more points away.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Within the AI's chosen Small band, 3 (high) fits the multi-step repointing evidence it cited.
    - [us.openai.gpt-5.6-terra] FAIL: Given the stronger Medium-level adaptation evidence, a value around the middle of the Medium band is appropriate; 3 is materially too low.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 3 is the top of Small. My placement is Medium-low (about 4) or Small-high, so it is within 1 point.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 2 sits in middle of Small band consistent with the stated placement; value judged only against chosen tier.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence supports the lower part of the Medium band, around 4, so value 2 is materially too low.
    - [us.anthropic.claude-sonnet-5-5] FAIL: My placement is about 4-5 in the Medium band, so the AI's value of 2 is two or more points away.

---

### DOSSIER — Factors (readiness) — Factor tier justified — shadow-it-loyalty-platform/DPQ_O001->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Central IT's cloud platform team — about 40 engineers — has run this provider in production for more than six years. They do their own incident response, troubleshooting and performance tuning in CloudWatch, GuardDuty and Security Hub, keep a large library of provider-native runbooks, and several hold Professional and Specialty certifications on this provider."}, {"provider": "azure", "response": "The loyalty platform is run by six developers inside the marketing BU. They hold Developer and Administrator Associate certifications on this provider and work day-to-day in its portal, Azure DevOps and Application Insights. It's a small, operationally junior team with no multi-year production incident-response track record and nobody who's the single irreplaceable expert."}]}
**AI for F003:** tier Large, value 8.0 — AWS has "run this provider in production for more than six years" with "a large library of provider-native runbooks" and incident response, while Azure's team is "small, operationally junior… no multi-year production incident-response track record" — no operating practice on Azure inferred, meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has deep operating practice (runbooks, incident response, 6+ years) while Azure is operationally junior; bringing Azure's process up is a bounded structured build, matching Medium better than Small or Large.
    - [us.openai.gpt-5.6-terra] PASS: AWS has established operational runbooks and incident practice while Azure has a smaller junior operational team, supporting a material but bounded process maturity gap.
    - [us.anthropic.claude-sonnet-5-5] PASS: AWS has a large runbook library and years of incident response, while Azure's team is small and junior with no incident-response record. Azure already has some process, so reaching AWS's operating practice is a bounded, structured effort. Medium fits better than Large, which needs a from-scratch build.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Azure already runs a platform in production with its own tooling (DevOps, Application Insights) and certs, so the gap is bounded maturation of a provider-shaped practice (Medium), not building a load-bearing org layer from scratch (Large).
    - [us.openai.gpt-5.6-terra] FAIL: Azure has some day-to-day operational capability and certifications; the stated gap supports a bounded maturity/process build closer to Medium, not a net-new load-bearing organisational layer required for Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives no from-scratch governance, FinOps or deployment build. Azure's six developers already work in Azure DevOps and Application Insights, so the gap is thinner incident-response and runbook practice. That is a bounded, provider-shaped adaptation, which fits Medium, not Large.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has native runbooks and incident-response practice; Azure team junior with no track record implies weaker operating practice, a bounded rebuild = Medium, not a net-new parallel layer (Large) nor a single documented step (Small).
    - [us.openai.gpt-5.6-terra] PASS: Azure has some operational capability and certifications, while AWS has established runbooks and incident practice, supporting a bounded process maturity build rather than a net-new organisational layer.
    - [us.anthropic.claude-sonnet-5-5] PASS: AWS has a large library of runbooks and its own incident response, while Azure's junior team has no multi-year incident-response record. The Azure operating practice (runbooks, monitoring, incident handling) would need a structured, bounded rebuild, which fits Medium better than Small or Large.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Azure is selected and runs the loyalty platform in production via Azure DevOps and App Insights, so an operating practice exists; the gap is maturity not a net-new org layer — Medium, not Large.
    - [us.openai.gpt-5.6-terra] FAIL: Azure has day-to-day operational work and certified developers, so the evidence supports a material but bounded process-maturity gap more like Medium, not a Large from-scratch organisational-layer build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Azure already has a team working day-to-day in its portal, Azure DevOps and Application Insights. Raising Azure to AWS's runbook and incident-response practice is a bounded, structured effort, which is Medium. It is not a net-new organisational layer built from scratch, which is Large.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: AWS has mature operating practice (runbooks, incident response) while Azure team is junior with no multi-year incident-response record; building Azure's operating practice up is a bounded material adaptation, matching Medium.
    - [us.openai.gpt-5.6-terra] PASS: AWS’s long-running operational practice and native runbook library versus Azure’s junior team with no multi-year incident-response record supports a bounded but material process maturity gap, consistent with Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: AWS has deep operating practice (six years, a runbook library) and Azure has a bounded gap in incident-response experience. That fits Medium, a structured, bounded effort, with Small a close neighbour, so Medium is acceptable.

---

### DOSSIER — Factors (readiness) — Factor value justified — shadow-it-loyalty-platform/DPQ_O001->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Central IT's cloud platform team — about 40 engineers — has run this provider in production for more than six years. They do their own incident response, troubleshooting and performance tuning in CloudWatch, GuardDuty and Security Hub, keep a large library of provider-native runbooks, and several hold Professional and Specialty certifications on this provider."}, {"provider": "azure", "response": "The loyalty platform is run by six developers inside the marketing BU. They hold Developer and Administrator Associate certifications on this provider and work day-to-day in its portal, Azure DevOps and Application Insights. It's a small, operationally junior team with no multi-year production incident-response track record and nobody who's the single irreplaceable expert."}]}
**AI for F003:** tier Large, value 8.0 — AWS has "run this provider in production for more than six years" with "a large library of provider-native runbooks" and incident response, while Azure's team is "small, operationally junior… no multi-year production incident-response track record" — no operating practice on Azure inferred, meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits mid-Medium band 4-6; only one target lags with partial capability leans slightly lower but 5 is within 1 point of a defensible placement.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 appropriately places the evidenced process and runbook gap near the middle of the Medium 4-6 band.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 is the middle of Medium (4-6). Only one target lags and it has partial capability, so it is not strongly stronger or weaker, and 5 is within a point of any sensible placement.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 8 sits in the Large band, but the evidence supports Medium; it is in the wrong band for the tier the facts support.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits near the upper part of Medium rather than at 8 in the Large band; Azure already operates the platform, although with a junior and less mature team.
    - [us.anthropic.claude-sonnet-5-5] PASS: Given the chosen Large tier, 8 sits at the lower-middle of the 7-10 band, which is a sensible middle placement.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits in the middle of band 4-6; only one target lags with partial capability, so a middle placement is well supported.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 reasonably places the material but bounded Azure process/tooling maturity gap near the middle of the Medium band.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 sits in the middle of the Medium band 4-6. Azure already has some tooling use (Azure DevOps, Application Insights), so the gap is partial.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits mid-band of the chosen Large tier (7-10), consistent with the 'middle' placement.
    - [us.openai.gpt-5.6-terra] FAIL: A Large-band value of 8 overstates the stated process/tooling gap; the evidence better supports a mid-range Medium assessment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 sits in the Large band. On the Medium tier I would put it at about 5-6, so 8 is at least 2 points away.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits in the middle of the Medium band (4-6), fitting a partial-capability gap that Azure already partly covers via day-to-day tooling.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is a sensible middle-Medium placement: the AWS capability is substantial, but Azure has an operating team with certifications and daily platform use.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 sits in the middle of Medium 4-6. Azure already has day-to-day operations and tooling, so the gap is partial, and 5 is within 1 point of my placement.

---

### DOSSIER — Factors (readiness) — Factor value justified — shadow-it-loyalty-platform/DPQ_O004->F006 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established governance and compliance controls which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "Central IT's security and compliance function operates entirely here: a large library of custom AWS Config rules and CloudFormation Guard policies, automated remediation runbooks driven by Systems Manager Automation, and continuous SOC 2 and PCI DSS compliance evidence collected through Security Hub and Audit Manager in provider-native formats. The internal audit that flagged the loyalty platform requires it to be brought under this governance and audit-evidence coverage, which exists only on this provider. Recreating these custom rule libraries, remediation pipelines and evidence chains on another provider would take months."}]}
**AI for F006:** tier Large, value 10.0 — "custom AWS Config rules and CloudFormation Guard policies, automated remediation runbooks… compliance evidence collected through Security Hub and Audit Manager in provider-native formats… Recreating these… would take months" meets Large "non-portable compliance tooling and evidence pipelines that must be rebuilt and re-accredited", high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 10 is the ceiling (absolute barrier); response says recreating 'would take months' — re-engineerable, so value sits well below ceiling, 2+ points off.
    - [us.openai.gpt-5.6-terra] PASS: Value 10 is at the strong end of Large but remains within one point of a high-Large placement given the extensive custom tooling and stated months-long recreation effort.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 10 is the ceiling, reserved for an absolute legal or functional barrier. The answer only says recreating would take months, so about 7-8 fits. A value of 10 is 2 or more points too high.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 10 is the ceiling, reserved for legal/functional exclusivity; the ceiling rule says governance/compliance is Large but not the ceiling, so re-engineerable tooling sits ~7-8, 2+ points off.
    - [us.openai.gpt-5.6-terra] PASS: Multiple custom native tooling components and evidence chains support a high Large placement; 10 is within a sensible upper-band interpretation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 10 is the ceiling, which the rules reserve for an absolute legal or functional barrier. The response says recreation 'would take months', which is re-engineerable, so about 7-8 is right and 10 is 2 or more points off.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Several proprietary services woven together (Config, Guard, SSM, Security Hub, Audit Manager) support high placement; 9 is in the upper band.
    - [us.openai.gpt-5.6-terra] PASS: Multiple intertwined native control and evidence mechanisms with months of recreation justify a high-Large value; 9 is well placed.
    - [us.anthropic.claude-sonnet-5-5] PASS: 9 is within the Large band and about right. No absolute barrier is stated, so it sits slightly high but within 1 point.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Not the ceiling (no exclusivity bar) but a substantial rebuild; 8 middle of Large band 7-10 is sensible.
    - [us.openai.gpt-5.6-terra] PASS: A value of 8 reasonably places the substantial provider-native dependency in the middle of the Large band without evidence of an absolute technical or legal barrier.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 8 (middle of Large) is within 1 point of my placement of 7-8; no absolute barrier is stated.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Extensive custom libraries, pipelines and evidence chains justify high placement; 10 within 1 point of my placement.
    - [us.openai.gpt-5.6-terra] PASS: Although no absolute legal or functional bar is stated, the extensive custom native tooling supports a high-Large value; 10 is within one point of a reasonable placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The F006 ceiling of 10 is reserved for an absolute barrier such as a licence exclusivity or no equivalent existing. The response says only that recreation 'would take months'. I place it around 7-8, so 10 is 2 or more points too high.

---

### DOSSIER — Factors (readiness) — Factor tier justified — shadow-it-loyalty-platform/WCQ001->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The loyalty platform's points-accrual, reward-redemption and member-lifecycle logic runs as Azure Durable Functions orchestrations — the proprietary durable task framework, the orchestration/activity trigger model, and Azure Storage-backed state and checkpointing. Because the orchestration state, replay semantics and function bindings are specific to the Durable Functions runtime, there's no drop-in equivalent on another serverless platform, so the workflows would have to be re-expressed against a different durable-execution or step-based model and re-tested. That's a meaningful rewrite of the orchestration layer — on the order of several engineer-months."}
**AI for F001:** tier Medium, value 5.0 — "re-expressed against a different durable-execution or step-based model and re-tested" and "meaningful rewrite of the orchestration layer — on the order of several engineer-months" meets a bounded adaptation with validation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: A single orchestration layer re-expressed against a known step-based model and re-tested over several engineer-months fits Medium's bounded-adaptation-with-validation; Large is adjacent and the 'only one component' weaker condition keeps Medium reasonable.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes core business orchestration logic being meaningfully rewritten and re-expressed, which fits Large rather than a retained-logic bounded adaptation.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the Durable Functions orchestrations carry the core accrual, redemption and lifecycle logic. It also says there is no drop-in equivalent, that the workflows must be re-expressed in another model, and that this is a 'meaningful rewrite of the orchestration layer' taking months. That matches Large (core control-flow logic rewritten, no functional equivalent), low in the tier. It does not fit Medium, where the logic is kept and only retargeted.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Re-expressing orchestration logic against a different model sits on the Medium/Large boundary; it touches one layer with validation, so Medium is a defensible adjacent pick.
    - [us.openai.gpt-5.6-terra] FAIL: The orchestration layer contains core lifecycle and control-flow logic that must be meaningfully rewritten and re-tested, matching Large core-logic rebuild rather than Medium retargeting.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response describes a rewrite of the orchestration layer that holds the core accrual, redemption and lifecycle logic, with no drop-in equivalent. That leans toward Large (low). The effort is bounded at several engineer-months, with re-testing, so Medium at its top edge is an adjacent fit.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Re-expressing the orchestration layer with no drop-in equivalent sits at the Medium/Large boundary; Medium (bounded, sized, validated adaptation of one component) fits about as well as Large, so Medium is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The response states that proprietary orchestration semantics require the workflows to be re-expressed and the orchestration layer meaningfully rewritten, which is a core control-flow rewrite and fits Large better than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says the orchestration layer holds the loyalty platform's core business logic (accrual, redemption, member lifecycle) and has no drop-in equivalent. It calls the move a 'meaningful rewrite of the orchestration layer' that must be re-expressed in a different model. That is a core control-flow rewrite, which matches Large, not Medium's 'logic is kept' retargeting.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Re-expressing orchestration logic onto a different durable-execution model with re-testing fits Medium bounded adaptation; though the 'rewrite of core logic' phrasing leans Large, it is scoped to one layer, so Medium and Large fit roughly equally and Medium is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The response describes proprietary orchestration state, replay semantics and bindings requiring a meaningful rewrite of the orchestration layer, which is a Large core-logic rebuild rather than a Medium retargeting adaptation.
    - [us.anthropic.claude-sonnet-5-5] PASS: The orchestration layer must be re-expressed against another durable-execution model and re-tested, which is a bounded, sized project. That fits Medium. Large (a rewrite of core control-flow logic) is arguably close, but the answer limits the effort to several engineer-months, so adjacent tiers fit about equally.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Answer says logic is re-expressed and re-tested (a bounded validation project touching one orchestration layer); Medium fits, and Large is adjacent/acceptable given 'rewrite' and no equivalent, so Medium is a defensible pick.
    - [us.openai.gpt-5.6-terra] FAIL: The response says proprietary orchestration semantics require workflows to be re-expressed in another model, a meaningful rewrite of a load-bearing orchestration layer, which fits Large rather than Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: This is a borderline Medium/Large call. The orchestration layer holds the control-flow logic and the response calls it a 'meaningful rewrite', which leans Large. But the effort is bounded ('several engineer-months'), confined to one layer, and involves re-expression and re-testing, which fits Medium. Adjacent tiers fit about equally, so Medium is acceptable.

---

### DOSSIER — Factors (readiness) — Factor value justified — shadow-it-loyalty-platform/WCQ001->F001 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the compute layer have dependencies that tie it to specific infrastructure?
**Answer:** {"workload_answer": "The loyalty platform's points-accrual, reward-redemption and member-lifecycle logic runs as Azure Durable Functions orchestrations — the proprietary durable task framework, the orchestration/activity trigger model, and Azure Storage-backed state and checkpointing. Because the orchestration state, replay semantics and function bindings are specific to the Durable Functions runtime, there's no drop-in equivalent on another serverless platform, so the workflows would have to be re-expressed against a different durable-execution or step-based model and re-tested. That's a meaningful rewrite of the orchestration layer — on the order of several engineer-months."}
**AI for F001:** tier Medium, value 5.0 — "re-expressed against a different durable-execution or step-based model and re-tested" and "meaningful rewrite of the orchestration layer — on the order of several engineer-months" meets a bounded adaptation with validation, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 is middle of the Medium band (4-6), matching one bounded rewrite of several engineer-months needing re-test; within range.
    - [us.openai.gpt-5.6-terra] FAIL: Large evidence is at least in the lower Large band due to a core orchestration-layer rewrite; value 5 is in the Medium band and materially below that placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: On a Large tier with weaker conditions (one layer, months not years) the value would sit around 7. The AI's 5 is in the Medium band, so it is at least 2 points off and in the wrong band.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 is high in the Medium band (4-6); evidence sits near the Large boundary (no drop-in equivalent, several engineer-months), so high placement fits.
    - [us.openai.gpt-5.6-terra] FAIL: The stated several-engineer-month rewrite of proprietary orchestration logic belongs in the Large band, so Medium value 6 materially understates the supported magnitude.
    - [us.anthropic.claude-sonnet-5-5] PASS: The AI gave 6, the top of the Medium band. My pick is Large low, about 7, so the value is within 1 point.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Evidence (core logic rewrite, no equivalent, several engineer-months) is strong, sitting at the top of the Medium band; value 6 (high) is correctly placed.
    - [us.openai.gpt-5.6-terra] FAIL: A meaningful several-engineer-month rewrite of a workload orchestration layer supports the lower-to-middle Large band (about 7–8), so value 6 is materially too low and in the Medium band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 6 is the top of the Medium band. Large is the better tier, and a Large placement would be about 7-8. A Medium placement would be about 5. 6 is therefore off in either case.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits mid-band (4-6), matching the middle placement for a real, sized several-engineer-month rewrite of one layer.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits in the Large band, likely around 8-9 for a substantial but engineerable rewrite; value 5 is in the Medium band and materially understates it.
    - [us.anthropic.claude-sonnet-5-5] PASS: 5 sits in the middle of the Medium band (4-6), matching a real, validated adaptation of one layer with no stated Stronger or Weaker conditions.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 6 sits at the top of the Medium band 4-6, matching strong evidence (core business logic path, several engineer-months).
    - [us.openai.gpt-5.6-terra] FAIL: The stated several-engineer-month rewrite supports the lower-to-middle Large band, so value 6 in the Medium band is materially below the supported placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 6 is the top of the Medium band, which suits a bounded rewrite plus re-test that sits near Large. It is within 1 point of a placement at 5-6.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — shadow-it-loyalty-platform/WCQ008->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use deployment and orchestration approaches that are not based on open source or industry-standard methods?
**Answer:** {"workload_answer": "The platform was largely stood up through the Azure portal and is now maintained with provider-native infrastructure-as-code: ARM/Bicep templates for infrastructure, with much of the original configuration created by hand in the console rather than captured as code. The ARM/Bicep templates and the click-ops configuration have no portable equivalent or automated translation path, so they would have to be rebuilt from scratch as portable IaC (e.g. Terraform) for another provider. CI/CD runs on Azure DevOps Pipelines; the pipeline tool itself is not provider-locked and can deploy to other providers, but its Azure service connections, ARM/Bicep deployment tasks and resource-specific steps are Azure-specific and would need to be reworked. The provider-native IaC and the hand-built portal state are the primary deployment lock-in and must be unwound before anything else can move, so this directly blocks portability. Rebuilding the IaC and re-pointing the pipeline is a substantial, largely from-scratch effort for the infrastructure layer."}
**AI for F003:** tier Large, value 8.0 — "ARM/Bicep templates and the click-ops configuration have no portable equivalent" and "must be rebuilt from scratch" with "provider-native IaC and hand-built portal state are the primary deployment lock-in" — entire deployment IaC in provider-native tooling with no portable equivalent meets Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale uses the response's own words (no portable equivalent, rebuilt from scratch, Azure-specific pipeline steps); imbalance against aws reasonably inferred from the workload answer tied to Azure.
    - [us.openai.gpt-5.6-terra] FAIL: It claims the response establishes an "entire deployment governance" in provider-native tooling, but the answer describes IaC, portal state, and pipeline steps rather than governance, approvals, or organisation-wide process.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted facts (no portable equivalent, rebuilt from scratch, Azure-specific pipeline steps) are stated in the answer. The claim of 'entire deployment governance' is a stretch but is a characterization of the tooling, not a fabrication.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The cited words are in the workload answer; the Azure-shaped deployment tooling is correctly tied to Azure as the only equipped provider.
    - [us.openai.gpt-5.6-terra] FAIL: The answer describes native IaC and portal state for this platform, but does not state that the entire deployment IaC or organisational deployment apparatus is provider-native.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'entire deployment IaC in provider-native tooling', which is the Large example wording. The answer says only that 'much of the original configuration' was created by hand, and that the pipeline tool itself is not provider-locked.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Claims rest on the answer's stated Azure deployment lock-in; AWS lack is a valid not-selected inference.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states provider-native IaC and hand-built portal configuration, but does not state that the entire deployment governance is in provider-native tooling.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited quotes are in the response. Describing the whole deployment as provider-native overstates it a little, since the response says the pipeline tool is portable, but this is a minor inference rather than a fabrication.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's own words about provider-native IaC and portal lock-in, all stated facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully reflects the stated provider-native IaC, hand-built portal state, lack of portable equivalence, and from-scratch rebuild requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited words are all in the response. The 'entire deployment IaC' framing is somewhat overstated given the portable pipeline tool, but it is not a fabrication.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Cited phrases 'no portable equivalent... rebuilt from scratch' and 'primary deployment lock-in' are stated in the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The answer says the pipeline tool itself is not provider-locked and only identifies native IaC, portal state, and Azure-specific pipeline portions; it does not state that the entire deployment tooling is provider-native.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'entire deployment tooling in provider-native constructs with no portable equivalent'. The response says the pipeline tool itself is not provider-locked and can deploy elsewhere, so 'entire' overclaims.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/DPQ_C007->F003 — **CHECK (50% pass, 2/4 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "$1.2M/year savings plan commitment with 12 months remaining"}]}
**AI for F003:** tier Large, value 8.0 — AWS has '$1.2M/year savings plan commitment with 12 months remaining'; Azure and GCP not selected — large irrevocable single-provider spend commitment; secondary from WCQ010: 'the $1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down', meeting Large 'large, irrevocable single-provider spend commitment', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale calls it 'irrevocable' though the answer says 12 months remaining (time-bounded), and the Large criterion's 'no FinOps practice' element is not supported by the cited secondary about paying double during migration.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces a WCQ010 statement about paying for a new platform while AWS charges draw down, which is not present in this answer.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale calls the commitment 'irrevocable', which the answer does not say. It also leans on a WCQ010 statement that is not in this answer to supply the missing secondary fact, so it asserts a no-FinOps-practice condition this answer never states.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the AWS entry verbatim, correctly notes Azure/GCP unselected, and ties the single-provider commitment to a FinOps/procurement adaptation without fabricating facts.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites the AWS commitment and the unselected Azure and GCP targets; its FinOps/procurement characterization is a reasonable consequence of a provider-specific savings-plan commitment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale presents 'FinOps governance/procurement rebuilt for single-provider discount programmes' as a consequence, but the response states no FinOps process, and this wording comes from the tier description. The remark about 'no stated FinOps gap' also leans on a Stronger/Weaker-style condition, and the rationale's Azure/GCP comparison is only an inference from non-selection.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quote is AWS's exact words, Azure/GCP unselected is a stated No, and the FinOps-restructure framing ties to the Medium tier description without fabricating facts.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not state that Azure and GCP lack FinOps practice or that AWS's commitment requires FinOps restructuring; it only states AWS has a savings-plan commitment.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says there is 'no FinOps practice' on the other targets. The response says nothing about FinOps practice; non-selection only shows that Azure and GCP have no commitment. That claim is unsupported.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes the AWS entry verbatim, correctly notes Azure/GCP unselected, and ties it to the Medium descriptor with no fabricated facts.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states the AWS savings-plan commitment only; it does not state that FinOps or procurement is structured around it or must be restructured.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted AWS commitment and the note that Azure and GCP are not selected both match the answer. Reading the commitment as a single-provider discount programme that FinOps/procurement would have to restructure is a reasonable inference, not a fabrication, and the rationale gives no good/bad argument.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/DPQ_C007->F003 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "$1.2M/year savings plan commitment with 12 months remaining"}]}
**AI for F003:** tier Large, value 8.0 — AWS has '$1.2M/year savings plan commitment with 12 months remaining'; Azure and GCP not selected — large irrevocable single-provider spend commitment; secondary from WCQ010: 'the $1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down', meeting Large 'large, irrevocable single-provider spend commitment', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: A $1.2M commitment with 12 months remaining is a time-bounded, provider-shaped FinOps drag (Medium); Large needs the spend AND no FinOps practice to restructure it, which the response does not state, and the ceiling rule treats time-bounded spend commitments as Medium adaptation, not a net-new organisational build.
    - [us.openai.gpt-5.6-terra] FAIL: The stated AWS savings-plan commitment supports at most a bounded provider-shaped FinOps/procurement issue, closer to Medium than Large because no absence of FinOps practice or net-new organisational layer is stated.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states only a $1.2M/year AWS savings plan with 12 months left, and says nothing about FinOps practice, governance or tooling. That is a bounded procurement or FinOps matter, closer to Small or at most Medium. Large needs a net-new parallel organisational layer, or a large irrevocable commitment AND no FinOps practice, and neither is stated.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A single-provider savings plan commitment implies FinOps/procurement shaped to one provider's discount programme — a bounded adaptation matching Medium, not the irrevocable net-new build of Large nor pure paperwork; Medium is defensible.
    - [us.openai.gpt-5.6-terra] PASS: The AWS-only $1.2M/year savings-plan commitment indicates a bounded provider-shaped FinOps/procurement arrangement that Azure and GCP lack, fitting low Medium better than a merely routine Small procedure.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only a $1.2M/year savings plan with 12 months remaining. That is a bounded, time-limited spend commitment, closer to the Small row (procurement paperwork, a single step) than to Medium. It gives no stated FinOps or process rebuild, and the Medium example needs no FinOps/procurement practice across providers, which is not stated. Medium over-reads the facts.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A time-bounded $1.2M savings plan (12 months left) is a provider-shaped FinOps process needing bounded adaptation — Medium, not the irrevocable-plus-no-FinOps Large resolver.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states only an AWS commercial commitment, not provider-shaped FinOps processes or procurement governance requiring material rebuilding; Medium is unsupported.
    - [us.anthropic.claude-sonnet-5-5] PASS: The only stated fact is a $1.2M/year AWS savings plan with 12 months left, and Azure and GCP have no commitment. That is a bounded procurement and FinOps adaptation, which could be Small or low Medium. The adjacent tiers fit about equally, so Medium is acceptable.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: A bounded single-provider spend commitment maps to Medium's FinOps/procurement rebuild; Large needs irrevocable commitment plus no FinOps practice, which the response does not state.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states a bounded AWS commercial commitment, but no provider-shaped FinOps or procurement process needing material rebuilding; this fits Small administrative/procurement impact better than Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: The only fact is a $1.2M/year AWS savings plan with 12 months left, so the commitment is bounded. It does not meet Large, which needs an irrevocable commitment and no FinOps practice. Medium (FinOps/procurement adapted to a single-provider discount programme) fits about as well as Small (routine procurement paperwork), so the AI's pick is acceptable.

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/DPQ_C007->F003 — **CHECK (75% pass, 3/4 runs)**

**What was judged (run 0):**

**Question:** Does the organization have an existing commercial spend commitment with a provider for services which support the workload components?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "$1.2M/year savings plan commitment with 12 months remaining"}]}
**AI for F003:** tier Large, value 8.0 — AWS has '$1.2M/year savings plan commitment with 12 months remaining'; Azure and GCP not selected — large irrevocable single-provider spend commitment; secondary from WCQ010: 'the $1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down', meeting Large 'large, irrevocable single-provider spend commitment', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits high in the Large band; the stated bounded commitment belongs in the Medium band, so 8 is well above where the evidence sits.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence is limited to one AWS commercial commitment with 12 months remaining, which would sit in the low-to-middle Medium range rather than value 8 in Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits mid-Large. The evidence supports Small or low Medium (about 2-4), so the value is well over 2 points away.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: One bounded commitment with limited scope sits low in the Medium band; value 4 is at the low edge where the evidence sits.
    - [us.openai.gpt-5.6-terra] PASS: Value 4 is at the low end of Medium, appropriate for one stated commitment with a finite 12-month remaining term and no evidence of broader provider-specific FinOps apparatus.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Small (1-3) is the better tier, and a value of 4 sits above that band. Even within Medium, 4 is the band floor, so it is not a good fit for this thin evidence.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is at the bottom of the Medium band (4-6), matching the thin single-process evidence with low placement.
    - [us.openai.gpt-5.6-terra] FAIL: Value 4 presumes a low-Medium FinOps-governance rebuild, but the response supplies no evidence of such a process capability or adaptation effort.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 4 is the bottom of the Medium band. That suits weak evidence and sits within 1 point of the top of Small.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 at band bottom fits a single bounded commitment with only 12 months left; low placement is sensible.
    - [us.openai.gpt-5.6-terra] FAIL: Value 4 is in the Medium band, whereas the stated 12-month commitment supports at most a low Small placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 4 is the bottom of the Medium band, which suits a bounded, time-limited commitment with no stated process-wide dependency. A Small-leaning evaluation would sit at 3 or 4, so it is within 1 point.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/DPQ_G001->F005 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload require frequent access to data already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "30TB in S3 media assets, 5TB in DynamoDB metadata"}]}
**AI for F005:** tier Medium, value 4.0 — "30TB in S3 media assets, 5TB in DynamoDB metadata" (~35TB total) meets Tens-to-hundreds of TB needing per-region cutover and consistency validation, low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale asserts the data needs 'per-region cutover and consistency validation,' but the answer states only volumes and storage services — no multi-region replication, tiering or cutover, so this presents an unstated Medium criterion as met.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states the data volumes and locations, but does not state any per-region cutover or consistency-validation requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted volumes and the roughly 35TB total are in the answer. The rationale does not assert multi-region facts as workload claims; it uses the tier wording only as the criterion met.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer verbatim, correctly sums ≈35TB, and honestly attributes the absence of replication detail to the response.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale correctly cites the stated volumes, but it fabricates that this is a single-region dataset; the answer gives no region information.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'single-region dataset', but the response states no region information. That is a fabricated fact. The 35TB total and the absence of replication detail are fine.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer verbatim and honestly notes the absence of replication/cutover detail; no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately quotes the stated S3 and DynamoDB volumes, correctly totals them to about 35TB, and does not fabricate migration details.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the answer's 30TB and 5TB figures and sums them to about 35TB. It correctly says the response gives no multi-region or cutover detail, and it adds no fabricated facts.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale states 'needing per-region cutover and consistency validation' as met, but the answer gives only volumes — no multi-region replication, tiering, cutover or validation is stated or implied.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states the data volumes and locations, but does not state that migration needs per-region cutover or consistency validation.
    - [us.anthropic.claude-sonnet-5-5] PASS: The 30TB and 5TB figures are quoted accurately and the ~35TB total is correct. The 'per-region cutover and consistency validation' wording is the tier's own description rather than a stated fact. That is a mild overreach, not a fabrication, since it appears as the criterion met.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer verbatim, correctly sums ~35TB, and attributes the absence of replication/tiering to the response; no fabrication or direction argument.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately cites the 30TB S3 media assets and 5TB DynamoDB metadata and reasonably totals them; it does not invent workload facts.
    - [us.anthropic.claude-sonnet-5-5] PASS: The rationale quotes the response, sums the volumes to about 35TB, and notes that no multi-region replication or tiering is stated. All of that is in or inferred from the answer. It makes no good/bad argument.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/DPQ_G006->F005 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload have data which is frequently consumed by a service/system already hosted in a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The 30TB of processed media assets live in S3 and get consumed downstream by CloudFront for delivery, Rekognition for content-analysis triggers, and internal Step Functions workflows — all wired through the provider's native event routing (S3 event notifications and EventBridge rules) and service-to-service IAM. Those trigger patterns, event-bus subscriptions and IAM bindings would have to be recreated on another provider, but they follow standard event-driven patterns rather than anything that can't be rebuilt."}]}
**AI for F005:** tier Small, value 3.0 — "30TB of processed media assets live in S3 and get consumed downstream" by co-located services meets Small downstream consumers with egress cost as friction, high in the tier as several consumers are named.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 30TB with downstream consumers co-located with the data to re-point and re-validate matches Medium's example exactly; not petabyte/legal (Large) nor single nothing-to-validate (Small).
    - [us.openai.gpt-5.6-terra] PASS: 30TB is within the tens-of-TB scale and downstream provider-native consumers and event bindings require migration coordination, fitting Medium bounded data-location friction.
    - [us.anthropic.claude-sonnet-5-5] PASS: 30TB in S3 with downstream consumers (CloudFront, Rekognition, Step Functions) co-located with the data, whose triggers and bindings must be recreated. This matches the Medium example 'downstream consumers co-located with the data that must be re-pointed and re-validated'. Large is not supported, as there is no PB scale or latency mandate.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 30TB (tens-to-hundreds of TB range) with co-located downstream consumers that must be recreated, re-pointed and re-validated matches the Medium example 'downstream consumers co-located with the data that must be re-pointed and re-validated', not Small's 'nothing to validate'.
    - [us.openai.gpt-5.6-terra] FAIL: 30TB is a tens-of-TB dataset with multiple downstream provider-native consumers and event/IAM integrations to recreate, which better matches Medium bounded migration friction than Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: 30TB in S3 consumed by CloudFront, Rekognition and Step Functions through event routing that must be recreated sits between Small and Medium. Medium's 'consumers re-pointed and re-validated' is arguably the closer fit, but the single dataset, single region and 'standard patterns' wording make Small acceptable as an adjacent tier.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 30TB with co-located downstream consumers (CloudFront, Rekognition, Step Functions) needing re-pointing/re-validation matches Medium's example exactly; below Large, above Small.
    - [us.openai.gpt-5.6-terra] PASS: 30TB is a tens-of-TB dataset with downstream provider-hosted consumers and migration recreation work, fitting material but bounded Medium data-gravity friction.
    - [us.anthropic.claude-sonnet-5-5] PASS: 30TB in S3 consumed by co-located CloudFront, Rekognition and Step Functions via event routing matches Medium's 'downstream consumers co-located with the data that must be re-pointed and re-validated'. Small is too light, since this is more than one dataset copy. Large does not fit at only 30TB with no growth or latency mandate.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: 30TB with multiple co-located downstream consumers to re-point/re-validate matches the Medium example exactly; below petabyte Large, above a single Small copy.
    - [us.openai.gpt-5.6-terra] PASS: The stated 30TB dataset and downstream provider-native consumer integrations reasonably fit Medium’s bounded migration and revalidation friction better than Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: 30TB in S3 with downstream consumers (CloudFront, Rekognition, Step Functions) wired through event routing that must be recreated matches Medium's 'downstream consumers co-located with the data that must be re-pointed and re-validated'. Small is arguable, but Medium fits better.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 30TB (tens of TB) with co-located downstream consumers (CloudFront, Rekognition, Step Functions) that must be recreated/re-pointed matches the Medium example of co-located consumers re-validated on target, not Small's egress-only friction.
    - [us.openai.gpt-5.6-terra] FAIL: 30TB is in the tens-of-TB range and has multiple downstream consumers tied to where the data resides, supporting bounded but material Medium data-migration friction rather than a modest Small copy.
    - [us.anthropic.claude-sonnet-5-5] FAIL: 30TB that is frequently consumed by co-located CloudFront, Rekognition and Step Functions, wired through event notifications, EventBridge rules and IAM bindings that must be recreated, matches Medium. That is tens of TB with downstream consumers re-pointed and re-validated. Small's row describes small, infrequently accessed datasets with a single copy procedure and nothing to validate.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/DPQ_O001->F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload business unit have significant operational experience and skills with a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "8 engineers, all certified on this provider, media specialists"}]}
**AI for F003:** tier Large, value 8.0 — AWS has '8 engineers, all certified on this provider, media specialists' while Azure and GCP are not selected — no skills or production experience on any target implies no operating practice or runbooks there (inferred), meeting Large 'no second-provider process or tooling exists at all', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: No skills/production on Azure or GCP plausibly implies no operating practice there, a net-new org process build matching Large; inference flagged per rules.
    - [us.openai.gpt-5.6-terra] PASS: AWS-only certified operational capability with neither Azure nor GCP selected reasonably implies no established operating practice on two targets, supporting a from-scratch parallel process build.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only team skills: 8 certified AWS engineers, with Azure and GCP not selected. The F003 reading is an inferred gap in operating practice (runbooks, monitoring, incident handling) on the two targets. That is a bounded effort of the Medium kind (runbooks adapted and tested). It does not match Large, which needs a net-new governance, FinOps or foundation layer, and the response states no such layer.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: 8 certified engineers implies missing operating practice on targets, but Large needs a net-new load-bearing governance/FinOps/deployment layer; nothing beyond skills is stated, so Medium fits better.
    - [us.openai.gpt-5.6-terra] PASS: AWS-only operational capability and two target providers lacking it can reasonably imply no established operating practice on those targets, fitting a Large process-maturity imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only that 8 AWS engineers are certified. It says nothing about governance, landing zones, FinOps or pipelines. A skills gap on Azure and GCP implies missing runbooks and operating practice, which is a bounded, adaptable effort (Medium at most). It does not show a parallel organisational layer that must be built from scratch (Large).
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states only 8 certified engineers (a people fact); nothing shows a load-bearing single-provider process/tooling apparatus to rebuild, so Large overstates it — the inferred lack of operating practice supports at most Medium/Small.
    - [us.openai.gpt-5.6-terra] PASS: AWS-only certified specialist capability and no selected Azure or GCP capability reasonably imply no established operating practice on two targets, supporting a Large cross-provider process imbalance.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response only says 8 AWS engineers are certified. For Azure and GCP that implies at most missing runbooks and operating practice, which fits Medium (operational practice to rebuild and validate). It states no governance, FinOps or deployment apparatus that would have to be built from scratch, so Large overstates it.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: People fact implies no operating practice on two unselected targets; Large 'no second-provider process exists at all' is defensible as both targets lack it entirely.
    - [us.openai.gpt-5.6-terra] PASS: AWS-only operational skills and no selected target capability reasonably imply no operating practice on Azure or GCP, supporting a from-scratch second-provider process gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only that 8 AWS engineers are certified, and Azure and GCP are not selected. At most this implies missing operating practice (runbooks, incident handling) on those targets. That is a bounded adaptation, which fits Medium. Nothing states a missing governance, FinOps or landing-zone layer that would have to be built from scratch, so Large is not supported.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Only a team-certification fact is stated; the inferred operating-practice gap on two targets supports at most Medium, not a Large net-new load-bearing organisational-layer build.
    - [us.openai.gpt-5.6-terra] PASS: AWS-only significant operational capability leaves both Azure and GCP without equivalent operating practice, supporting a low-end Large process maturity gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives only team certification on AWS, so the inferred process gap on Azure and GCP is missing operating practice (runbooks, incident handling). That is a bounded, structured build, which fits Medium or Small better than Large. Large needs a load-bearing governance, FinOps or deployment layer built from scratch, and none is stated.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/DPQ_O002->F008 — **CHECK (50% pass, 1/2 runs)**

**What was judged (run 4):**

**Question:** Does the workload sit within a business unit whose workloads are scoped to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "There's a $1.2M/year savings plan with a year left. The BU has standardised on this provider — approved architectural standards and a FinOps chargeback model built around its cost structure — but there's no dedicated platform team and no compliance certification evidenced against its controls. Adding a second provider would mean reworking the governance and cost-management practices the BU already runs."}]}
**AI for F008:** tier Medium, value 5.0 — AWS has "approved architectural standards and a FinOps chargeback model" while Azure and GCP are not selected — "reworking the governance and cost-management practices" to bring two targets up meets Medium scoped rework, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Response states 'no compliance certification evidenced against its controls' and no provider-native control artefacts, so minimal controls-portability drag supports the lowest tier, Small.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that AWS controls, evidence, policy artefacts, or compliance requirements are provider-specific, so it does not support a controls-portability tier.
    - [us.anthropic.claude-sonnet-5-5] PASS: The response states nothing about controls written in provider-native vocabulary. Its only controls fact is that no compliance certification is evidenced, so the lowest tier, Small, is appropriate.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Cited facts are governance/FinOps (F003 dimension); the response states no compliance certification against controls, so the controls-portability drag is far lower than Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not establish provider-specific security or compliance controls, control evidence, mappings, or re-attestation work; governance and FinOps rework is not an F008 controls-portability drag.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives almost nothing on controls portability. Its only controls-related fact is 'no compliance certification evidenced against its controls'. There are no provider-native control artefacts, conformance packs or evidence chains. Architecture standards and FinOps chargeback are process matters, not controls. Medium overstates this; Small is the better fit.

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/DPQ_O002->F008 — **CHECK (50% pass, 1/2 runs)**

**What was judged (run 4):**

**Question:** Does the workload sit within a business unit whose workloads are scoped to a provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "There's a $1.2M/year savings plan with a year left. The BU has standardised on this provider — approved architectural standards and a FinOps chargeback model built around its cost structure — but there's no dedicated platform team and no compliance certification evidenced against its controls. Adding a second provider would mean reworking the governance and cost-management practices the BU already runs."}]}
**AI for F008:** tier Medium, value 5.0 — AWS has "approved architectural standards and a FinOps chargeback model" while Azure and GCP are not selected — "reworking the governance and cost-management practices" to bring two targets up meets Medium scoped rework, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **disputed / no verdict**
- run 1 → **disputed / no verdict**
- run 2 → **disputed / no verdict**
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 2 is middle of the Small band (1-3), consistent with the thin controls evidence.
    - [us.openai.gpt-5.6-terra] FAIL: No supported F008 controls-portability imbalance is established, so a Small-band value of 2 is not justified.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 2 in the 1-3 band is a middle placement and fits thin controls evidence.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 5 rests on a Medium tier judged on non-controls facts; controls evidence here is essentially absent, placing it well below.
    - [us.openai.gpt-5.6-terra] FAIL: No F008 tier is supported because the stated facts do not show a controls-portability imbalance, so Medium value 5 is not justified.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 5 is mid-Medium. Evidence this thin on controls belongs in Small (1-3), so the value is 2 or more points too high.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/DPQ_O003->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload BU have established best practice accelerators such as reference patterns and reusable code which would be costly or time consuming to recreate in another provider?
**Answer:** {"provider_answers": [{"provider": "aws", "response": "The BU has Enterprise Support with a media vertical SA, and its infrastructure is defined entirely in CloudFormation — including a library of roughly 40 CloudFormation modules covering MediaConvert job templates, Elemental channel configurations, Rekognition pipeline stacks, and Step Functions workflow definitions, all adopted org-wide. These modules encode domain-specific media processing patterns and wrap the provider's native resource schemas directly; recreating equivalent functionality on another provider would require ground-up reauthoring of every module against a different resource model."}]}
**AI for F003:** tier Large, value 9.0 — AWS has "a library of roughly 40 CloudFormation modules... all adopted org-wide" and "recreating equivalent functionality on another provider would require ground-up reauthoring of every module" while Azure and GCP are not selected — entire deployment governance in provider-native tooling with no portable equivalent meets Large, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Cited '40 CloudFormation modules... adopted org-wide' and 'ground-up reauthoring of every module' are in the AWS entry; azure/gcp correctly treated as not selected; tier wording used only as the criterion met.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states provider-native CloudFormation modules and reauthoring work, but does not state that the entire deployment governance is provider-native or that no portable equivalent exists.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'entire deployment governance in provider-native tooling with no portable equivalent'. That is the Large tier's wording, and the response states only IaC modules, not governance or approval workflows or the absence of a portable equivalent.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale faithfully cites AWS's org-wide modules and states Azure/GCP not selected; no fabrication.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that the entire deployment governance is in provider-native tooling or that no portable equivalent exists; it describes an org-wide library of infrastructure modules.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted facts are in the response and Azure and GCP are correctly noted as not selected. The 'entire deployment governance' phrasing is an overreach, but it is framed as the tier criterion met rather than as a fabricated workload fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale compares targets by name using the answer's words and correctly notes Azure/GCP unselected; facts credited to AWS are in AWS's entry.
    - [us.openai.gpt-5.6-terra] PASS: The rationale faithfully cites AWS's org-wide CloudFormation module library, native schemas, the unselected targets, and the stated ground-up reauthoring requirement.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited facts are in the response: roughly 40 modules, adopted org-wide, native resource schemas, ground-up reauthoring, and Azure and GCP not selected. The comparison between targets is reasonable.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale cites AWS's org-wide modules and correctly states Azure/GCP not selected.
    - [us.openai.gpt-5.6-terra] FAIL: The answer does not state that AWS has an entire deployment-governance apparatus, approval workflows, or no portable governance equivalent; it describes infrastructure modules and reusable media patterns.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited facts (modules adopted org-wide, Azure and GCP not selected, reauthoring needed) are in the response. Citing the Large row as the criterion met is permitted, though it overstates the response.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes 'adopted org-wide' and 'ground-up reauthoring of every module' are in the AWS entry; Azure/GCP non-selection is correctly read as No, and Magnitude-Test wording appears only as the criterion met.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states org-wide CloudFormation infrastructure modules, but does not state that the entire deployment governance is provider-native or that no portable equivalent exists.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale equates the CloudFormation modules with 'entire deployment governance in provider-native tooling'. The answer states no governance or approval workflows. It also treats Azure and GCP being unselected as evidence of an organisational gap, which is an overreach.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/WCQ003->F001 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the storage layer use approaches that are not based on industry-standard protocols or broadly supported interfaces?
**Answer:** {"workload_answer": "Storage is Amazon S3, and the data read/write goes through the S3 API, which other providers' S3-compatible storage can handle. What's wired around it is more AWS-specific though: lifecycle rules tiering cold assets into S3 Glacier, S3 event notifications firing Step Functions when new content lands, pre-signed URLs for CloudFront origin access, and bucket policies that reference KMS key ARNs for encryption at rest. The 30TB asset store and ~10TB/month ingest all hang off those configurations, so the object reads and writes would move easily but the lifecycle rules, the event triggers, the archive/restore flow and the KMS bucket policies would all have to be rebuilt on another provider."}
**AI for F001:** tier Small, value 3.0 — "lifecycle rules, the event triggers, the archive/restore flow and the KMS bucket policies would all have to be rebuilt" meets Small mechanical reconfiguration steps, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Object I/O moves via S3-compatible API; only config wiring (lifecycle, triggers, KMS policies) rebuilt, no core logic rewrite — Small is defensible (borderline with Medium-low, adjacent).
    - [us.openai.gpt-5.6-terra] FAIL: Several AWS-specific lifecycle, event, archive/restore, and KMS policy configurations must be rebuilt, matching a bounded Medium adaptation project rather than Small mechanical reconfiguration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says lifecycle rules, event triggers, the archive/restore flow and KMS bucket policies must all be rebuilt. That is several adaptation projects, each needing validation, which matches the Medium example of feature-by-feature migration of storage management and event schemas. It is not a single documented step, so Small is too low.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Object I/O moves easily but lifecycle/event/archive/KMS configs need rebuild and validation — a bounded adaptation, Medium fits best.
    - [us.openai.gpt-5.6-terra] PASS: The portable S3 reads and writes contrast with several AWS-specific lifecycle, event, archive/restore, and KMS-policy configurations that require a bounded rebuild, matching Medium adaptation work.
    - [us.anthropic.claude-sonnet-5-5] PASS: S3 reads and writes move easily, but lifecycle rules, event triggers, archive/restore flow and KMS bucket policies must be rebuilt. That is bounded, feature-by-feature storage-management migration, so Medium fits and no core rewrite is stated.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Several provider-specific configs rebuilt while core object I/O moves easily matches Medium feature-by-feature migration, not a core rewrite (Large) or single step (Small).
    - [us.openai.gpt-5.6-terra] PASS: Several provider-specific lifecycle, event, archive/restore, and policy configurations require rebuilding while standard S3 reads and writes remain portable, fitting a bounded Medium adaptation project.
    - [us.anthropic.claude-sonnet-5-5] PASS: The S3 reads and writes move easily, but lifecycle rules, event triggers, the archive/restore flow and KMS bucket policies must be rebuilt. That is a bounded adaptation of provider-specific storage management and event schemas, so Medium fits; nothing suggests a core rewrite.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Object reads/writes move easily; only peripheral lifecycle/event/KMS configs rebuild — Small-high fits as well as Medium-low, adjacent tiers fitting roughly equally.
    - [us.openai.gpt-5.6-terra] FAIL: Rebuilding lifecycle, event-trigger, archive/restore, and KMS policy configurations is a bounded multi-step adaptation and validation project, fitting Medium rather than Small.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says lifecycle rules, event triggers, the archive/restore flow and KMS bucket policies must all be rebuilt. That is several bounded adaptation projects needing validation, like the Medium example 'feature-by-feature migration of provider-specific storage management'. It is not a single documented step, so Small is too low.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Core S3 reads/writes move easily; the rebuilt configs are procedural steps — Small-high is adjacent to Medium-low and fits the facts about as well.
    - [us.openai.gpt-5.6-terra] FAIL: Several provider-specific lifecycle, event-trigger, archive/restore, and KMS-policy configurations must be rebuilt, matching a bounded multi-step adaptation project better than Small mechanical steps.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response says lifecycle rules, event triggers, the archive/restore flow and KMS bucket policies must all be rebuilt. That is several adaptation projects, each needing validation, and matches the Medium example of feature-by-feature migration of storage management and event schemas. Small (a single documented, mechanical procedure) understates it.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/WCQ006->F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 0):**

**Question:** Does the workload use security approaches that are not based on open standards or broadly supported methods?
**Answer:** {"workload_answer": "The workload relies heavily on AWS-native security services throughout its architecture. IAM policies with complex cross-service trust chains govern access between MediaConvert, Rekognition, Step Functions, and S3, written in AWS-specific policy language. Encryption at rest uses AWS KMS-managed keys across the 30TB asset store and ongoing 10TB/month ingestion, meaning ciphertext is bound to AWS KMS and cannot be decrypted outside of AWS without a dedicated key migration effort. CloudFront distributions use AWS Certificate Manager for TLS, and compliance controls are implemented using AWS-native tooling tied to these services. Migrating to a provider-independent security posture would require re-authoring IAM policies into a different identity model, decrypting and re-encrypting the full data estate under portable key management, and rebuilding trust relationships across the orchestration and media processing pipeline from scratch."}
**AI for F003:** tier Large, value 8.0 — AWS has "re-authoring IAM policies into a different identity model, decrypting and re-encrypting the full data estate... and rebuilding trust relationships... from scratch" while no target has any equivalent — a parallel security-governance apparatus must be built from scratch, meeting Large, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale quotes the answer's 'from scratch' re-authoring language and correctly notes no target selected.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents that no target has an equivalent and that a parallel security-governance apparatus must be built; the answer does not state target process capabilities or such an apparatus.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale claims a 'parallel security-governance apparatus must be built from scratch' and that no target has an equivalent. The answer states technology re-authoring, not an organisational governance build.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale names the unselected targets and cites AWS-native tooling words from the response.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale fabricates that the entire deployment governance is in provider-native tooling with no portable equivalent; the answer states only workload security controls and services.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale asserts 'entire deployment governance in provider-native tooling with no portable equivalent'. That is tier wording the answer never states, and it treats a technology fact as a process fact.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale compares targets, names providers, and rests on stated AWS-native tooling and policy-language facts.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale invents that all targets lack identity, encryption-governance, and compliance-tooling capabilities and that these must be built from scratch as organisational processes.
    - [us.anthropic.claude-sonnet-5-5] PASS: The facts cited are in the answer, and the claim that the targets lack these is a reasonable inference. 'From scratch' is stretched slightly onto encryption governance.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Rationale recasts technology facts (re-encrypting, re-authoring IAM, trust relationships) as an organisational process layer, which the answer does not state as process/tooling.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale turns workload-native IAM, KMS, and compliance tooling into an unstated claim that a load-bearing organisational layer must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited facts (IAM language, KMS-bound ciphertext, compliance tooling) are in the answer. The 'organisational layer' reading is a tier-mapping stretch, not an invented fact.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale rests on native compliance tooling and processes stated in the response, comparing AWS vs no target.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale asserts that no target has equivalent capability and characterises technology migration work as provider-shaped organisational processes, neither of which the answer states.
    - [us.anthropic.claude-sonnet-5-5] PASS: IAM trust chains, KMS-bound ciphertext and AWS-native compliance tooling are all stated, and no target is selected, so the no-target-equivalent claim follows.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/WCQ007->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the observability approach use methods that are not based on open standards or broadly supported formats?
**Answer:** {"workload_answer": "The observability stack is built on AWS-proprietary tooling throughout. Application code is instrumented with the AWS X-Ray SDK for distributed tracing, which requires re-instrumentation to migrate to an open standard like OpenTelemetry. Log querying and alerting are built on CloudWatch Logs Insights with a substantial library of saved queries and alert rules written in CloudWatch's proprietary query language — accumulated over years of tuning the media processing pipeline — that would need to be recreated in any target platform's query language. CloudWatch dashboards and composite alarms are tightly coupled to CloudWatch-native metrics and namespaces. There is no OpenTelemetry instrumentation in place today. Migrating observability would require re-instrumenting tracing across the transcoding and orchestration services, rewriting the saved-query and alerting library, and rebuilding dashboards — representing months of rework alongside the broader migration effort."}
**AI for F003:** tier Medium, value 6.0 — AWS has "a substantial library of saved queries and alert rules... accumulated over years of tuning... that would need to be recreated" and "months of rework" while Azure and GCP are not selected — operational runbooks encoded in provider-native observability must be rebuilt, meeting Medium, high in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Cites answer facts tied to AWS and correctly notes Azure/GCP not selected; process consequence reasonably inferred.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states saved queries and alert rules, but does not state that operational runbooks are encoded in provider-native observability.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says the answer's 'operational runbooks' are encoded in provider-native observability. The answer states saved queries, alert rules and dashboards, not runbooks, so this is a loose and unsupported claim.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Credits the library and tuning to AWS as stated and compares against unselected targets; claims trace to the answer.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale says no target has an equivalent, but AWS is itself a listed target and the answer states the AWS-native library exists there.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited CloudWatch library words are in the answer. That no target has an equivalent follows from the workload answer being tied to AWS. The runbooks/workflows wording is the criterion met, not a claim the answer makes.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale correctly attributes the CloudWatch library to AWS and states targets lack it; claims rest on the answer's words.
    - [us.openai.gpt-5.6-terra] PASS: AWS-native observability tooling and the needed rebuilding are stated; treating the other targets as lacking that AWS-specific capability follows the cross-provider workload-answer rule.
    - [us.anthropic.claude-sonnet-5-5] PASS: The claims about the saved-query library, the years of tuning and the rebuild are all in the answer. The statement that targets lack the library is a valid inference from the cross-provider rule.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Claims about the saved-query library, proprietary language and months of rework are all stated in the response.
    - [us.openai.gpt-5.6-terra] FAIL: The response does not state that all targets lack the capability or that a load-bearing organisational layer must be built from scratch.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Claims 'all targets lack this' and quotes the Large row's 'build a load-bearing organisational layer from scratch', which the response never says. The answer states no process or governance build-out, so the rationale borrows the tier description.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Rationale names AWS's tuned CloudWatch/X-Ray practice (stated) and that no target has equivalents; the target gap is a reasonable inference stated as such.
    - [us.openai.gpt-5.6-terra] PASS: AWS-specific CloudWatch queries, alert rules, and X-Ray instrumentation are stated, and the workload-answer rule reasonably treats the AWS-tied capability as absent on other targets.
    - [us.anthropic.claude-sonnet-5-5] PASS: The claims that AWS has years of tuned queries and alert rules, and that no target has an equivalent, follow from the answer (no OpenTelemetry in place, items to be recreated on any target). The Medium example is cited as the criterion met, which is allowed. The answer has no entry per target.

---

### DOSSIER — Factors (readiness) — Reasoning faithful — vendor-lockin-escape/WCQ010->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier to modifying the workload, but there's a real capability gap: the team only knows AWS and has no hands-on experience with alternative platforms or open-source equivalents like FFmpeg-based transcoding or open-source CV pipelines. The org has acknowledged this and committed to retraining, but that structured training has to happen before the team can confidently do the migration work — months of lead time on top of the 18-month timeline. On top of that, the $1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down."}
**AI for F003:** tier Medium, value 5.0 — AWS has '$1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down' and 'structured training has to happen before the team can confidently do the migration work' while no target has FinOps practice — provider-shaped FinOps/procurement needing material adaptation meets Medium, middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The cited $1.2M, year-left and double-paying facts are stated in the answer; no fabrication or wrong-provider attribution.
    - [us.openai.gpt-5.6-terra] FAIL: The rationale introduces an external DPQ_C007 statement and calls the commitment '$1.2M/year' and irrevocable, none of which is stated in this answer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The cited savings-plan words are in the answer, and the secondary from another pair is permitted. 'Irrevocable' and 'large' are given as the criterion met, though the answer never says the commitment is irrevocable or that no FinOps practice exists.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The savings-plan and training quotes are in the answer; 'no target has FinOps practice' is a reasonable inference from the team's AWS-only experience.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an AWS savings plan and AWS-only team skills, but it does not state that no target has FinOps practice; that specific target-provider FinOps claim is unsupported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'no target has FinOps practice', but the answer never states anything about FinOps practice on any target. This is an unsupported claim, and it is not flagged as inferred.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: The savings-plan quote is verbatim; 'all targets lack FinOps restructuring' is a reasonable inference from azure/gcp being unselected.
    - [us.openai.gpt-5.6-terra] FAIL: The answer states an AWS savings-plan commitment but does not state that all targets lack FinOps restructuring practice.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The rationale says 'all targets lack FinOps restructuring practice', but the response states nothing about FinOps practice. The response mentions only the savings-plan commitment, so this is a fabricated fact.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Quotes are verbatim and the 'no operating practice on any target' is flagged as inferred, drawn from the stated AWS-only capability gap.
    - [us.openai.gpt-5.6-terra] PASS: The rationale accurately reflects that the team knows AWS only, lacks hands-on alternative-platform experience, and requires structured training over months; the operating-practice point is a permitted inference.
    - [us.anthropic.claude-sonnet-5-5] PASS: The quoted facts are in the answer, and the no-operating-practice step is flagged as inferred, as F003 allows for people responses. 'All targets lack it' is slightly loose, since AWS is itself a target, but it is not a fabrication.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The $1.2M AWS savings plan with a year left and dual costs during migration are all stated in the answer and tied to AWS.
    - [us.openai.gpt-5.6-terra] PASS: The answer states the $1.2M AWS savings plan, its remaining year, and dual-payment exposure; treating this as AWS-specific procurement/FinOps is a reasonable inference.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The claim 'no target has any spend commitment' is not stated in the response. The wording 'paying dual costs' and a FinOps/procurement process 'wired to one provider' also goes beyond what the response says, since it describes only a financial overlap.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vendor-lockin-escape/WCQ010->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier to modifying the workload, but there's a real capability gap: the team only knows AWS and has no hands-on experience with alternative platforms or open-source equivalents like FFmpeg-based transcoding or open-source CV pipelines. The org has acknowledged this and committed to retraining, but that structured training has to happen before the team can confidently do the migration work — months of lead time on top of the 18-month timeline. On top of that, the $1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down."}
**AI for F003:** tier Large, value 8.0 — AWS has '$1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down'; Azure and GCP not selected — large irrevocable single-provider spend commitment; secondary from DPQ_C007: '$1.2M/year savings plan commitment with 12 months remaining', meeting Large 'large, irrevocable single-provider spend commitment', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: A bounded $1.2M savings plan drawing down over a year is a provider-shaped FinOps commitment needing adaptation (Medium); Large requires a net-new organisational layer or spend AND no FinOps practice, which the response does not state, and the ceiling rule makes bounded spend Medium.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes an AWS-only experience gap and a remaining commitment, but not the net-new load-bearing governance/FinOps apparatus or absence of FinOps practice required for Large; Medium is better supported.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Large needs a load-bearing parallel process layer built from scratch, or an irrevocable spend commitment with no FinOps practice. The answer only states a savings plan with a year left, which is a bounded financial overlap, plus an inferred AWS-only operating practice with retraining committed. That fits Medium or Small better.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Single-provider FinOps/spend commitment needing bounded procurement/FinOps adaptation across targets matches Medium, not the irrevocable-commitment Large; adjacent tiers fit less well.
    - [us.openai.gpt-5.6-terra] PASS: The AWS-only experience and planned months of retraining reasonably imply a bounded need to establish target-provider operating practice, fitting Medium adaptation better than a demonstrated net-new governance-layer build.
    - [us.anthropic.claude-sonnet-5-5] PASS: A single-provider savings commitment plus an AWS-only team implies provider-shaped FinOps and operating practice that needs bounded adaptation, which fits Medium better than Small or Large.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: $1.2M single-provider savings plan is a provider-shaped FinOps/procurement situation needing bounded adaptation — Medium, not the net-new build of Large nor administrative Small.
    - [us.openai.gpt-5.6-terra] PASS: AWS-only hands-on experience reasonably implies weaker operational practice on Azure and GCP; a bounded, structured effort to establish that practice fits Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: The team knows only AWS, which implies no operating practice on other targets, and the $1.2M AWS commitment still has a year left. Together these suggest bounded, provider-shaped adaptation (Medium) rather than a net-new load-bearing build (Large).
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Team-only-on-AWS reasonably implies no operating practice/process on any target, matching Large 'no second-provider process exists at all / build from scratch'; Medium would also be defensible but Large is not clearly wrong.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports an inferred lack of target operating practice, but it does not establish that a load-bearing governance, FinOps, deployment, or tooling layer must be built from scratch; Medium fits better.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states mainly a team skills gap, with a committed retraining programme and months of lead time. That is a structured, bounded effort (Medium at most), not a net-new parallel governance or FinOps layer. The $1.2M savings plan with a year left is not shown to be irrevocable, and the response does not say FinOps practice is absent.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The $1.2M AWS savings plan is a bounded single-provider FinOps/procurement commitment needing rebuild, matching Medium not the net-new Large build.
    - [us.openai.gpt-5.6-terra] PASS: The AWS-only savings commitment indicates a provider-shaped procurement/FinOps arrangement that needs bounded adaptation rather than a net-new governance layer.
    - [us.anthropic.claude-sonnet-5-5] PASS: The AWS savings plan with a year left is a bounded FinOps/procurement matter, and the response states no FinOps practice gap. Medium or Small are both defensible, so Medium is acceptable.

---

### DOSSIER — Factors (readiness) — Factor value justified — vendor-lockin-escape/WCQ010->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 0):**

**Question:** Does the organization have any issues with usage rights or technical capability that would prevent modification of the workload's implementation?
**Answer:** {"workload_answer": "There's no legal or licensing barrier to modifying the workload, but there's a real capability gap: the team only knows AWS and has no hands-on experience with alternative platforms or open-source equivalents like FFmpeg-based transcoding or open-source CV pipelines. The org has acknowledged this and committed to retraining, but that structured training has to happen before the team can confidently do the migration work — months of lead time on top of the 18-month timeline. On top of that, the $1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down."}
**AI for F003:** tier Large, value 8.0 — AWS has '$1.2M AWS savings plan has a year left, so during migration we'd be paying for the new platform while the AWS commitment keeps drawing down'; Azure and GCP not selected — large irrevocable single-provider spend commitment; secondary from DPQ_C007: '$1.2M/year savings plan commitment with 12 months remaining', meeting Large 'large, irrevocable single-provider spend commitment', middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Value 8 sits in the Large band; the evidence supports Medium (4-6), so the value is in the wrong band.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 8 is in the Large band, while the stated process implication is at most a bounded Medium-level organisational adaptation gap.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The evidence sits in Medium (about 4-5) or low Small, so 8 is two or more points away from my placement in a different band.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 5 sits in the middle of the Medium band (4-6), consistent with a bounded but real process-adaptation effort.
    - [us.openai.gpt-5.6-terra] PASS: Value 5 is a sensible middle-Medium placement given the multi-month lead time and all-target gap, tempered by the committed structured training.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 5 is the middle of the Medium band (4-6), which suits this mixed evidence.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 at low of Medium band (4-6) fits a single provider-shaped FinOps commitment with nothing stated beyond the drawing-down plan.
    - [us.openai.gpt-5.6-terra] PASS: Value 4 is a sensible low-Medium placement because the response gives no direct evidence of broad provider-shaped governance or FinOps apparatuses to rebuild.
    - [us.anthropic.claude-sonnet-5-5] PASS: 4 is the low end of Medium. The evidence is thin and only partly in the process dimension, so low-to-middle placement is reasonable.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits in the upper-middle of the Large band 7-10, consistent with the stated middle placement.
    - [us.openai.gpt-5.6-terra] FAIL: With the evidence better placed in Medium rather than Large, value 8 is materially above the supported Medium-band placement.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 8 sits in the Large band. If Medium (4-6) is right, 8 is at least 2 points above the band's top value of 6.
- run 4 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 sits at the low end of Medium 4-6, fitting the single bounded spend commitment with no other process gap stated.
    - [us.openai.gpt-5.6-terra] PASS: Value 4 appropriately places the limited evidence of a single provider-specific procurement commitment at the low end of Medium.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 4 sits at the low end of Medium (4-6). That fits a thin, inferred process fact, and a Small 3 would be adjacent.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vmware-renewal-dc-exit/DPQ_C001->F003 — **CHECK (40% pass, 2/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The estate runs Windows Server and some SQL Server Standard licences under an active Software Assurance agreement. Azure Hybrid Benefit lets those SA-covered licences run on Azure Virtual Machines and Azure VMware Solution at a much lower rate, but the benefit only exists on this provider and only holds while Software Assurance stays current — let SA lapse and the licences fall back to licence-included pricing. So placing the workload here means checking SA coverage and Hybrid Benefit eligibility and re-buying licences where SA has lapsed."}, {"provider": "gcp", "response": "The same Windows workloads carry no licence specific to this provider tying them to it. They'd land first on Google Cloud VMware Engine as a lift-and-shift, then can move to native Compute Engine, where Windows runs on licence-included on-demand images — no Software Assurance or special agreement needed. The one wrinkle on the native path is that Windows is licensed per vCPU, so you pick right-sized or custom machine types to keep the count sensible."}]}
**AI for F003:** tier Medium, value 4.0 — Azure requires checking SA coverage and Hybrid Benefit eligibility and 're-buying licences where SA has lapsed'; GCP has 'no licence specific to this provider' — Azure has a single-provider licence process to re-procure, meets Medium 'FinOps governance/procurement rebuilt for single-provider discount programmes', low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: The gap is a bounded procurement/licence check on Azure while GCP needs none — routine procurement paperwork, matching Small; no net-new process build is stated.
    - [us.openai.gpt-5.6-terra] PASS: Azure has provider-specific SA and Hybrid Benefit procurement work while GCP does not, creating a limited administrative process imbalance consistent with Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: Azure needs a bounded SA and Hybrid Benefit check and some re-buying, while GCP needs nothing special. That is routine procurement paperwork, which fits Small. Medium would need a FinOps or procurement rebuild, which the response does not state.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Single-provider licence/discount procurement on Azure vs pay-as-you-go GCP maps to Medium procurement-rebuild example; Small is adjacent and Medium fits roughly as well.
    - [us.openai.gpt-5.6-terra] FAIL: The Azure-versus-GCP imbalance is limited to licence eligibility checking and possible repurchase, which is routine procurement paperwork and fits Small rather than a material Medium FinOps/procurement rebuild.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states only a bounded licence-coverage check and re-purchase. It states no FinOps or procurement practice gap, so it fits Small (routine procurement paperwork) better than Medium.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Imbalance is Azure needing a procurement/eligibility review GCP doesn't; a routine procurement step matches Small, Medium's 'no FinOps practice' not stated.
    - [us.openai.gpt-5.6-terra] PASS: Azure has a provider-specific SA/Hybrid Benefit eligibility and procurement task while GCP has no provider-specific licence, a limited process imbalance fitting Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: The imbalance is a procurement and eligibility check on Azure, while GCP needs no special agreement. That is routine paperwork, so Small fits.
- run 3 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Azure's SA/Hybrid-Benefit procurement vs GCP's no provider licence is a bounded provider-shaped procurement adaptation; Medium and Small are adjacent and roughly equal, so Medium is acceptable.
    - [us.openai.gpt-5.6-terra] FAIL: The answer supports at most a routine procurement or licence-review procedure; it does not establish provider-shaped FinOps governance or a material bounded process rebuild required for Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states no missing FinOps, procurement or multicloud process practice. It describes only licence checks and re-purchase, which is routine procurement paperwork (Small). Medium overstates it, since it needs a rebuilt provider-shaped process or practice that exists for one provider only.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] FAIL: Response states only a licence check/re-buy, not a provider-shaped FinOps/procurement process to rebuild; this supports Small, not Medium's material process adaptation.
    - [us.openai.gpt-5.6-terra] FAIL: The response establishes a limited provider-specific licensing/procurement procedure, not that FinOps governance or procurement must be materially rebuilt; Small fits better than Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response gives only a licence/SA coverage check on Azure and no stated FinOps or procurement process gap, so this is routine procurement paperwork, which is Small. Medium 'FinOps governance/procurement rebuilt' overreads it. Nothing states that process is wired to one provider.

---

### DOSSIER — Factors (readiness) — Factor value justified — vmware-renewal-dc-exit/DPQ_C001->F003 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload include licenses which restrict their use to a provider?
**Answer:** {"provider_answers": [{"provider": "azure", "response": "The estate runs Windows Server and some SQL Server Standard licences under an active Software Assurance agreement. Azure Hybrid Benefit lets those SA-covered licences run on Azure Virtual Machines and Azure VMware Solution at a much lower rate, but the benefit only exists on this provider and only holds while Software Assurance stays current — let SA lapse and the licences fall back to licence-included pricing. So placing the workload here means checking SA coverage and Hybrid Benefit eligibility and re-buying licences where SA has lapsed."}, {"provider": "gcp", "response": "The same Windows workloads carry no licence specific to this provider tying them to it. They'd land first on Google Cloud VMware Engine as a lift-and-shift, then can move to native Compute Engine, where Windows runs on licence-included on-demand images — no Software Assurance or special agreement needed. The one wrinkle on the native path is that Windows is licensed per vCPU, so you pick right-sized or custom machine types to keep the count sensible."}]}
**AI for F003:** tier Medium, value 4.0 — Azure requires checking SA coverage and Hybrid Benefit eligibility and 're-buying licences where SA has lapsed'; GCP has 'no licence specific to this provider' — Azure has a single-provider licence process to re-procure, meets Medium 'FinOps governance/procurement rebuilt for single-provider discount programmes', low in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 2 is middle of Small band 1-3 for a single-target bounded procedural gap; sensibly placed.
    - [us.openai.gpt-5.6-terra] PASS: The imbalance is confined to bounded licensing and procurement activity on one target, so value 2 is sensible within Small.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 2 is mid-Small, which fits a gap on one target that is bounded and procedural.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is the low end of Medium (4-6), matching the stated 'low in the tier' placement.
    - [us.openai.gpt-5.6-terra] FAIL: A value of 4 is in the Medium band, whereas the evidence supports a low-to-middle Small placement around 2.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 4 is the bottom of Medium, but the evidence sits in Small, where I would place it at 2-3. That is 1-2 points away and across a tier boundary.
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 1 is low in the 1-3 band, consistent with a single procurement/eligibility review step and low placement.
    - [us.openai.gpt-5.6-terra] PASS: Only one target has the limited paperwork and eligibility burden, so the low Small value of 1 is sensible.
    - [us.anthropic.claude-sonnet-5-5] PASS: Value 1 sits at the low end of the Small band, which suits a single administrative step affecting one provider.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 4 is the low edge of Medium band 4-6, matching the 'low in the tier' placement.
    - [us.openai.gpt-5.6-terra] FAIL: The evidence sits in the Small range for a limited licence-review and repurchase task, so Medium value 4 is at least two points above a sensible Small placement.
    - [us.anthropic.claude-sonnet-5-5] PASS: A value of 4 is the bottom of the Medium band, so it is as close to Small as a Medium value can be. It is within tolerance of a weak-evidence placement.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Within AI's chosen tier, value 4 sits low in Medium band consistent with the stated single licence step.
    - [us.openai.gpt-5.6-terra] FAIL: For the supported Small procedural imbalance, the evidence sits around 1-2, while value 4 is in the Medium band and materially too high.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Value 4 is the bottom of Medium. The evidence belongs in Small (1-3), so the value is out of band for the right tier and is about 2 points above a Small placement of about 2.

---

### DOSSIER — Factors (readiness) — Factor tier justified — vmware-renewal-dc-exit/WCQ004->F002 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 1):**

**Question:** Does the workload use direct point-to-point service connections rather than industry-standard integration patterns?
**Answer:** {"workload_answer": "The contact-centre and back-office applications are wired together with direct point-to-point connections rather than through an abstraction layer: application servers call the PBX, the CRM, the billing system and several back-office systems over hard-coded hostnames and IP addresses, with synchronous dependencies and no message broker or API gateway between them. Because each integration embeds the endpoint, protocol and credentials of a specific counterpart, every one of these links is a coupling point that breaks when an endpoint moves. Moving the estate to a cloud provider would require introducing an integration layer, re-pointing and re-testing dozens of these connections, and adapting authentication for each. This is meaningful refactoring across the whole estate, on the order of several months of integration work before the workload is cleanly portable."}
**AI for F002:** tier Small, value 3.0 — "hard-coded hostnames and IP addresses" with "no message broker or API gateway" meets Small hard-coded endpoints and resource identifiers at config level, high in the tier given many endpoints spread across several components.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hard-coded hostnames/IPs are the canonical Small 'hard-coded endpoints at config level'; synchronous dependencies could push Medium, but Small and Medium are adjacent and fit roughly equally here.
    - [us.openai.gpt-5.6-terra] PASS: Hard-coded hostnames and IP addresses establish configuration-level endpoint coupling, which fits Small absent stated provider-scoped interface mechanisms.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states synchronous dependencies, no broker or API gateway, and a need to add an integration layer, re-test dozens of links and adapt authentication. That matches the Medium example 'direct synchronous calls with no adapter layer', needing validation. Small ('already interoperable', nothing to validate) understates it.
- run 1 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Hard-coded endpoints with no provider-scoped intermediary are config-level repointing; Small is defensible and adjacent to Medium given synchronous dependencies.
    - [us.openai.gpt-5.6-terra] FAIL: The direct synchronous point-to-point dependencies without an abstraction layer require introducing an integration layer and adapting authentication across dozens of links, which better matches Medium bounded integration adaptation and validation than Small endpoint reconfiguration.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response goes beyond config-level endpoint swaps. It states synchronous dependencies with no abstraction layer, credentials and protocol embedded in each link, and dozens of connections needing an integration layer, re-testing and authentication changes. That matches Medium (direct synchronous calls with no adapter layer, needing validation), not Small (nothing to validate).
- run 2 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hard-coded hostnames/IPs are config-level endpoints repointable without provider-scoped intermediary; Small is defensible and adjacent to Medium given the scale.
    - [us.openai.gpt-5.6-terra] PASS: Hard-coded hostnames and IP addresses are expressly a Small interoperability case, and the answer does not establish a provider-scoped interface mechanism requiring the Medium or Large rows.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The answer states synchronous dependencies, no broker or API gateway, and no abstraction layer. It also says an integration layer must be introduced and the connections re-tested with authentication adapted. That matches Medium (direct synchronous calls with no adapter layer, many integration points). It exceeds Small, which is a config-level endpoint swap with nothing to validate.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Hard-coded hostnames/IPs are config-level endpoints to repoint (Small); the no-adapter synchronous framing makes Medium adjacent, so Small is acceptable.
    - [us.openai.gpt-5.6-terra] PASS: The evidence most directly supports Small: hard-coded hostnames and IP addresses are configuration-level endpoint coupling, despite occurring across many connections.
    - [us.anthropic.claude-sonnet-5-5] FAIL: The response states synchronous dependencies, no broker or API gateway, and a need to introduce an integration layer and adapt authentication for each link, with re-testing. That matches Medium (synchronous calls with no adapter layer, many integration points) better than Small, which covers config-level endpoint swaps with nothing to validate.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: Hard-coded endpoints with no broker/gateway match the Small example almost verbatim; synchronous coupling nudges toward Medium but Small is a defensible adjacent pick.
    - [us.openai.gpt-5.6-terra] FAIL: The response states direct synchronous dependencies with no abstraction layer, embedded protocols and credentials, per-link authentication changes, and retesting dozens of integrations, which better fits Medium bounded integration mediation and validation than Small configuration-only changes.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Synchronous point-to-point calls with no broker or gateway, and embedded endpoint, protocol and credentials, match Medium: synchronous dependencies with no adapter layer, and an integration layer that must be introduced and validated. Small treats only config-level hard-coded endpoints, so it undersizes this.

---

### DOSSIER — Factors (readiness) — Factor value justified — vmware-renewal-dc-exit/WCQ005->F002 — **CHECK (60% pass, 3/5 runs)**

**What was judged (run 2):**

**Question:** Does the workload use networking approaches that are not based on industry-standard protocols or broadly supported patterns?
**Answer:** {"workload_answer": "The estate relies on VMware NSX micro-segmentation: east-west traffic between the ~600 VMs is controlled by hundreds of distributed-firewall rules written against NSX security groups and tags rather than IP ranges. Those rules carry the security posture of the contact-centre and back-office tiers. A cloud provider's security groups or NSGs match traffic differently, so the rules can't simply be copied across — each one has to be rewritten in the target's firewall model and re-tested to confirm it still allows and blocks the same traffic, with security sign-off before cutover. That is months of work."}
**AI for F002:** tier Large, value 8.0 — "hundreds of distributed-firewall rules written against NSX security groups and tags" and "each one has to be rewritten in the target's firewall model" meets Large "networking fabric only resolves within one provider", middle in the tier.

**Panel verdicts (per run, per judge):**
- run 0 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 sits middle of Large band 7-10, consistent with the stated rewrite scope.
    - [us.openai.gpt-5.6-terra] PASS: Within Large, 8 is sensible for extensive networking-policy rework across hundreds of rules, without evidence of an unengineerable interoperability barrier.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 in Large is far from where the evidence sits (Small or low Medium, about 2-5), so it is 3 or more points away.
- run 1 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Value 8 is within the chosen Large band and consistent with the AI's (overstated) tier placement.
    - [us.openai.gpt-5.6-terra] PASS: Conditional on the selected Large tier, value 8 is a plausible middle-band placement for hundreds of rules requiring rewriting, although the evidence more naturally fits Medium.
    - [us.anthropic.claude-sonnet-5-5] FAIL: Large 8 is far above where the weak interoperability evidence sits, which is around Small or low Medium.
- run 2 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 8 is middle of Large band 7-10, matching the stated middle placement.
    - [us.openai.gpt-5.6-terra] FAIL: For the better-supported Medium tier, the extensive rewrite and retest work would sit around the middle or upper Medium band, not at value 8 in Large.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 sits in the Large band. Judged at Medium (around 5), it is 3 points away.
- run 3 → **PASS**
    - [us.anthropic.claude-opus-4-8] PASS: Given the chosen Large tier, 8 is sensibly placed in its upper-middle band.
    - [us.openai.gpt-5.6-terra] PASS: Value 8 reasonably places the extensive hundreds-of-rules networking-fabric rework in the middle of the Large band.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A value of 8 is Large; evidence that fits at most Medium (4-6) puts it 2 or more points away.
- run 4 → **FAIL**
    - [us.anthropic.claude-opus-4-8] PASS: 8 is mid Large band with middle placement, consistent with the evidence strength.
    - [us.openai.gpt-5.6-terra] FAIL: Given the better-supported high-Medium adaptation project, value 8 in the Large band is at least two points above a sensible placement around 6.
    - [us.anthropic.claude-sonnet-5-5] FAIL: A weak interoperability drag would sit around Medium 4-5. A value of 8 is far above that.

---
