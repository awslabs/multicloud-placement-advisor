"""Human-readable progress logging for the AI eval runs.

Both evals (questioning and analysis) run one scenario per pytest process (tests/ai/shared/sweep.py), so a
person watching a sweep would otherwise have no live signal between a scenario's start and the final report.
This module writes short, timestamped progress lines so a run's position is visible as it happens.

It follows the transcript-sink pattern in judge.py, with module-level state per process:
- ``start(run_dir, scenario)`` opens a per-scenario progress file RUN_DIR/progress/<scenario>.progress.log
  (emptied on start) and records the scenario label.
- ``progress(msg, **fields)`` writes one timestamped line to that file and to stderr (pytest passes stderr
  through under -q; the sweep writes it to the scenario's log). Fields render as ``k=v``.
- ``done(summary)`` writes the final line and closes the file.
- Every write is guarded: a progress-logging failure never breaks an eval run.

The progress file is a convenience log in the run folder (gitignored); nothing reads it. The JSONL transcript,
consensus roll-up and consolidated report do not depend on it.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

_progress_path: Path | None = None
_scenario: str = ""


def start(run_dir: Path, scenario: str) -> None:
    """Begin progress logging for one scenario. Opens RUN_DIR/progress/<scenario>.progress.log."""
    global _progress_path, _scenario
    _scenario = scenario
    try:
        pdir = Path(run_dir) / "progress"
        pdir.mkdir(parents=True, exist_ok=True)
        _progress_path = pdir / f"{scenario}.progress.log"
        _progress_path.write_text("", encoding="utf-8")  # fresh per scenario
    except Exception:  # noqa: BLE001 — progress must never break the run
        _progress_path = None
    progress("START")


def progress(msg: str, **fields: object) -> None:
    """Write one timestamped progress line to the per-scenario log and stderr.

    Example line:  12:03:41 best-of-breed-manufacturing | gate_done live=5 failed=0
    """
    ts = time.strftime("%H:%M:%S")
    extra = "".join(f" {k}={v}" for k, v in fields.items())
    line = f"{ts} {_scenario} | {msg}{extra}"
    try:
        print(line, file=sys.stderr, flush=True)
    except Exception:  # noqa: BLE001
        pass
    if _progress_path is not None:
        try:
            with _progress_path.open("a", encoding="utf-8") as fh:
                fh.write(line + "\n")
        except Exception:  # noqa: BLE001
            pass


def done(summary: str = "") -> None:
    """Record scenario completion and close the file, so a later ``progress`` call writes to stderr only."""
    global _progress_path
    progress(f"DONE {summary}".rstrip())
    _progress_path = None
