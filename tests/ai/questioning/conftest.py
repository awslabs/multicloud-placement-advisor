"""Pytest hooks for the questioning eval.

When a live_eval session finishes, the consolidated report is generated from the
run's transcripts folder (tools/gen_report.py). This covers a direct
``pytest -m live_eval`` run; the sweep driver (tools/run_full41.py) also generates it
once at the end, and the run folder is shared through QUESTIONING_EVAL_RUN_ID, so
either entry point produces the report. Generation is idempotent: it reads whatever
transcripts are present and writes (or overwrites) consolidated_report.md in the run
folder.

A session whose -m expression does not mention live_eval returns at once. An offline
run (``-m "not live_eval"``) writes no transcripts, so no report is generated and
Bedrock is never called.
"""

from __future__ import annotations

import os


def pytest_sessionfinish(session, exitstatus):  # noqa: ARG001
    """Generate the consolidated report at the end of a live_eval session that wrote transcripts.

    A reporting failure is printed and never fails the session.
    """
    # Only act for live_eval sessions. The marker expression is on the session config.
    expr = str(getattr(session.config.option, "markexpr", "") or "")
    if "live_eval" not in expr:
        return
    try:
        from .test_questioning_reliability import RUN_DIR, TRANSCRIPTS_DIR
        from .tools.gen_report import generate_report
    except Exception:  # noqa: BLE001 - reporting must never break the session teardown
        return
    # No transcripts means nothing ran worth reporting (for example every test was deselected).
    if not TRANSCRIPTS_DIR.exists() or not any(TRANSCRIPTS_DIR.glob("*.transcript.jsonl")):
        return
    title = os.environ.get("QUESTIONING_EVAL_TITLE", f"Questioning Gate Eval — {RUN_DIR.name}")
    out = str(RUN_DIR / "consolidated_report.md")
    try:
        generate_report(str(TRANSCRIPTS_DIR), out, title)
    except Exception as exc:  # noqa: BLE001
        print(f"[gen_report] consolidated report generation failed: {exc}")
