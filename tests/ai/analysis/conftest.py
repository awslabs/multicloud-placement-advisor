"""Analysis-eval pytest hooks: build the consolidated report when a live_eval session finishes.

``pytest_sessionfinish`` runs report.generate_consolidated over the run folder's per-scenario results, so the
pipeline's report is created at its end. A direct ``pytest -m live_eval tests/ai/analysis`` and the run_all
driver (which shares ANALYSIS_EVAL_RUN_ID with its workers) both write into the same run folder, so either entry
point produces the report. It is idempotent: it reads whatever results are present.

The default (``-m "not live_eval"``) suite writes no results, so the hook does nothing. Reporting errors are
caught and printed, so they never break teardown.
"""

from __future__ import annotations


def pytest_sessionfinish(session, exitstatus):  # noqa: ARG001
    """Write the run's consolidated report when the mark expression mentions live_eval and results exist."""
    expr = str(getattr(session.config.option, "markexpr", "") or "")
    if "live_eval" not in expr:
        return
    try:
        from .judge import resolve_judge_models
        from .report import generate_consolidated
        from .test_analysis_characterise import RESULTS_DIR, RUN_DIR, _git_commit, _model_id, _n
    except Exception:  # noqa: BLE001 — never let reporting break teardown
        return
    if not RESULTS_DIR.exists() or not any(RESULTS_DIR.glob("*.json")):
        return
    try:
        judge_models = list(resolve_judge_models(_model_id()))
    except Exception:  # noqa: BLE001
        judge_models = []
    meta = {
        "model_id": _model_id(),
        "judge_models": judge_models,
        "n": _n(),
        "git_commit": _git_commit(),
    }
    out = RUN_DIR / "consolidated_report.md"
    try:
        generate_consolidated(RUN_DIR, out, meta)
        print(f"[analysis-eval] consolidated report: {out}")
    except Exception as exc:  # noqa: BLE001
        print(f"[analysis-eval] consolidated report generation failed: {exc}")
