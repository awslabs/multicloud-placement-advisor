"""Regenerate the analysis consolidated report from a run folder.

Follows tests/ai/questioning/tools/gen_report.py: idempotent, it reads whatever transcripts and
mechanical sidecars are present in a run folder and (over)writes consolidated_report.md and the
per-stage reports. The conftest sessionfinish hook and tools/run_all.py use the same
generate_consolidated; this is also the manual entry point. The report header's model, judges and N
come from BEDROCK_MODEL_ID, ANALYSIS_JUDGE_MODELS and ANALYSIS_EVAL_N.

Usage:
    python3 -m tests.ai.analysis.tools.gen_report <run-dir> [out.md]
"""

from __future__ import annotations

import sys
from pathlib import Path

from tests.ai.analysis.report import generate_consolidated


def main(argv: list[str]) -> int:
    """Write the report for ``argv[0]`` (to ``argv[1]`` if given); return the exit code."""
    if not argv:
        print(__doc__)
        return 2
    run_dir = Path(argv[0])
    out = Path(argv[1]) if len(argv) > 1 else run_dir / "consolidated_report.md"
    if not run_dir.exists():
        print(f"run dir not found: {run_dir}")
        return 1
    import os
    import subprocess

    def _git():
        try:
            return subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],  # nosec B603 - fixed argv, no shell
                capture_output=True,
                text=True,
                timeout=5,
                check=False,
            ).stdout.strip()
        except Exception:
            return ""

    judges = os.environ.get("ANALYSIS_JUDGE_MODELS", "")
    judge_models = (
        [m.strip() for m in judges.split(",") if m.strip()]
        if judges
        else ["us.anthropic.claude-opus-4-8", "us.openai.gpt-5.6-terra", "us.anthropic.claude-sonnet-5-5"]
    )
    meta = {
        "model_id": os.environ.get("BEDROCK_MODEL_ID", "(regenerated)"),
        "judge_models": judge_models,
        "n": os.environ.get("ANALYSIS_EVAL_N", "?"),
        "git_commit": _git(),
    }
    stop = run_dir / "STOP"  # the stop marker a worker writes when the sweep must halt (shared/sweep.py)
    if stop.exists():
        meta["run_failed"] = stop.read_text(encoding="utf-8").strip()
    generate_consolidated(run_dir, out, meta)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
