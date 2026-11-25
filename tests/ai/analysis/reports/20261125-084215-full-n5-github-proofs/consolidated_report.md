# Analysis Eval — Consolidated Report (overview)

**Generated**: 2026-11-25T10:34:55.822251+00:00  
**Gate model**: `us.anthropic.claude-sonnet-4-6`  
**Judge panel**: us.anthropic.claude-opus-4-8, us.openai.gpt-5.6-terra, us.anthropic.claude-sonnet-5-5  
**Runs per scenario (N)**: 5  
**Commit**: `0ac0feac`  

> Every analysis-AI decision is tested twice: guardrails (mechanical, every live run) and decision quality (blind judge panel, majority per run, then fail-fraction across runs → PASS ≤20% fail / FAIL ≥70% / CHECK between). A disputed run (tie or no verdict) is not counted. A non-live run is a failure.

Per-stage detail (grid, stage guardrails, verify drops, dossiers):

- [Difficulty (requirements)](requirements_consolidated_report.md)
- [Gravity (provider scores)](gravity_consolidated_report.md)
- [Factors (readiness)](factors_consolidated_report.md)
- [Factor links (readiness)](factor_links_consolidated_report.md)

### ⚠ Non-live runs (the analysis failed or could not complete) — these runs FAILED
- **azure-regulatory-mandate**: 1/5 runs — could_not_complete:content:requirement_analysis: The AI response failed its evidence checks (REQ007)

## Per-test predominance (column totals)

| Stage | Test | Band | Pass% | Judged runs |
|---|---|---|---|---|
| Difficulty (requirements) | Score justified | **PASS** | 100% | 737 |
| Difficulty (requirements) | Link valid | **PASS** | 85% | 737 |
| Difficulty (requirements) | Reasoning faithful | **PASS** | 95% | 737 |
| Gravity (provider scores) | Gravity score justified | **PASS** | 98% | 1366 |
| Gravity (provider scores) | Own-provider facts only | **PASS** | 98% | 1366 |
| Gravity (provider scores) | Reasoning faithful | **PASS** | 91% | 1366 |
| Factors (readiness) | Factor tier justified | **PASS** | 90% | 2491 |
| Factors (readiness) | Factor value justified | **PASS** | 91% | 2491 |
| Factors (readiness) | Reasoning faithful | **PASS** | 94% | 2491 |
| Factor links (readiness) | Link decision justified | **PASS** | 91% | 3779 |

## Guardrails (mechanical, every live run) — runs with a violation / live runs

| Scenario | Review result fits the poll response (5 MB) | Chat context fits the chat request (1 MB) |
|---|---|---|
| aws-gcp-azure-concentration-risk | ok | ok |
| aws-locked-legacy-migration | ok | ok |
| azure-regulatory-mandate | ok | ok |
| balanced-no-preference | ok | ok |
| best-of-breed-manufacturing | ok | ok |
| claims-sql-estate-ea-renewal | ok | ok |
| cloud-native-portable | ok | ok |
| cost-arbitrage-portable | ok | ok |
| cost-driven-multi-commit | ok | ok |
| cross-cloud-analytics-split | ok | ok |
| dc-exit-microsoft-estate | ok | ok |
| gcp-ml-data-gravity | ok | ok |
| hybrid-on-prem-aws | ok | ok |
| mainframe-channels-lease-exit | ok | ok |
| media-analytics-colo-exit | ok | ok |
| migrate-to-azure-compliance | ok | ok |
| migrate-to-gcp-analytics | ok | ok |
| minimal-simple-webapp | ok | ok |
| on-prem-legacy-migration | ok | ok |
| payments-dora-exit-plan | ok | ok |
| post-merger-analytics-consolidation | ok | ok |
| post-merger-aws-azure | ok | ok |
| public-sector-sovereign-case-management | ok | ok |
| regulated-bank-concentration-exit | ok | ok |
| resilience-active-active | ok | ok |
| retail-personalisation-on-bigquery | ok | ok |
| shadow-it-loyalty-platform | ok | ok |
| single-provider-skills-gap | ok | ok |
| vendor-lockin-escape | ok | ok |
| vmware-renewal-dc-exit | ok | ok |

## Decision & mechanical (per scenario)

| Scenario | Live/N | Outcome stable | Outcome (highest gravity/lead/band/complexity) | Oracle match | Mechanical |
|---|---|---|---|---|---|
| aws-gcp-azure-concentration-risk | 5/5 | yes | azure/not firm/Good/medium | prov lead band cplx | PASS |
| aws-locked-legacy-migration | 5/5 | yes | aws/firm/Poor/high | prov lead band cplx | PASS |
| azure-regulatory-mandate | 4/5 ⚠ | yes | azure/firm/Poor/high | prov lead band cplx | PASS |
| balanced-no-preference | 5/5 | yes | None/—/Excellent/low | prov band cplx | PASS |
| best-of-breed-manufacturing | 5/5 | yes | azure/firm/Good/medium | prov lead band cplx | PASS |
| claims-sql-estate-ea-renewal | 5/5 | NO | aws/firm/Poor/medium | prov lead band cplx | PASS |
| cloud-native-portable | 5/5 | yes | None/—/Excellent/low | prov band cplx | PASS |
| cost-arbitrage-portable | 5/5 | NO | Tie(aws+gcp)/—/Excellent/low | prov LEAD✗ band cplx | PASS |
| cost-driven-multi-commit | 5/5 | yes | aws/not firm/Excellent/low | prov lead band cplx | PASS |
| cross-cloud-analytics-split | 5/5 | NO | aws/not firm/Good/medium | prov lead band cplx | PASS |
| dc-exit-microsoft-estate | 5/5 | NO | azure/firm/Good/medium | prov lead band cplx | PASS |
| gcp-ml-data-gravity | 5/5 | yes | gcp/firm/Poor/high | prov lead band cplx | PASS |
| hybrid-on-prem-aws | 5/5 | yes | aws/firm/Poor/high | prov lead band cplx | PASS |
| mainframe-channels-lease-exit | 5/5 | yes | aws/firm/Moderate/high | prov lead band cplx | PASS |
| media-analytics-colo-exit | 5/5 | yes | gcp/firm/Moderate/medium | prov lead band cplx | PASS |
| migrate-to-azure-compliance | 5/5 | NO | azure/firm/Excellent/low | prov lead band cplx | PASS |
| migrate-to-gcp-analytics | 5/5 | yes | gcp/firm/Excellent/low | prov lead band cplx | PASS |
| minimal-simple-webapp | 5/5 | yes | None/—/Excellent/low | prov band cplx | PASS |
| on-prem-legacy-migration | 5/5 | NO | None/—/Moderate/high | prov band cplx | PASS |
| payments-dora-exit-plan | 5/5 | yes | azure/firm/Moderate/medium | prov lead band cplx | PASS |
| post-merger-analytics-consolidation | 5/5 | yes | aws/firm/Moderate/medium | prov lead band cplx | PASS |
| post-merger-aws-azure | 5/5 | NO | azure/firm/Good/medium | prov lead band cplx | PASS |
| public-sector-sovereign-case-management | 5/5 | yes | gcp/firm/Moderate/medium | prov lead band cplx | PASS |
| regulated-bank-concentration-exit | 5/5 | yes | Tie(azure+gcp)/—/Excellent/low | prov band cplx | PASS |
| resilience-active-active | 5/5 | yes | aws/firm/Moderate/medium | prov lead band cplx | PASS |
| retail-personalisation-on-bigquery | 5/5 | NO | gcp/firm/Poor/medium | prov lead band cplx | PASS |
| shadow-it-loyalty-platform | 5/5 | yes | aws/firm/Poor/medium | prov lead band cplx | PASS |
| single-provider-skills-gap | 5/5 | yes | azure/firm/Good/medium | prov lead band cplx | PASS |
| vendor-lockin-escape | 5/5 | yes | aws/firm/Poor/high | prov lead band cplx | PASS |
| vmware-renewal-dc-exit | 5/5 | yes | azure/firm/Poor/high | prov lead band cplx | PASS |

### Retries and content attempts

Eval retries re-run a whole analysis (transport: after 1/2/4/8 min; content: at once). Content attempts are inside the analysis: attempt k means the output passed every check on the k-th call.

- Eval retries: **0** transport, **17** content
  - 4× content:requirement_analysis: The AI response failed its evidence checks (REQ010)
  - 3× content:requirement_analysis: The AI response failed its evidence checks (REQ007)
  - 2× content:requirement_analysis: The AI response failed its evidence checks (REQ015)
  - 2× content:requirement_analysis: The AI response failed its evidence checks (REQ007, REQ015)
  - 2× content:factor_tiering: The AI response failed its evidence checks (DPQ_G001/F003, DPQ_C007/F003)
  - 1× content:requirement_analysis: The AI response failed its evidence checks (REQ005, REQ007, REQ015)
  - 1× content:requirement_analysis: The AI response failed its evidence checks (REQ007, REQ010)
  - 1× content:requirement_analysis: The AI response failed its evidence checks (REQ005, REQ007, REQ010)
  - 1× content:requirement_analysis: The AI response failed its evidence checks (REQ005)

| Stage | passed on attempt 1 | passed on attempt 2 | passed on attempt 3 |
|---|---|---|---|
| factor_tiering | 737 | 85 | 10 |
| provider_scoring | 401 | 0 | 0 |
| requirement_analysis | 110 | 7 | 0 |
