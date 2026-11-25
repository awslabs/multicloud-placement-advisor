"""Run-folder ids for the AI eval pipelines: ``<YYYYMMDD-HHMMSS>-<scope>-n<N>[-<tag>]``.

Every eval run writes into ``tests/ai/<pipeline>/reports/<run-id>/``. The id is built here and
nowhere else, so every folder name follows one convention:

- timestamp — when the run started (local time), so folders sort in run order;
- scope — derived by code, never typed: ``full`` (the driver ran every scenario), ``subset`` (the
  driver ran named scenarios) or ``adhoc`` (the fallback name when pytest is run directly with no
  driver: the tests still need a folder to write to);
- ``n<N>`` — runs per scenario;
- tag — optional, lower-case kebab-case words saying what the run was for (e.g. ``blind-judges``).

CLI: ``python3 -m tests.ai.shared.run_id <scope> <n> [tag]`` prints the
id, or exits 2 with the reason when an input breaks the convention.
"""

from __future__ import annotations

import datetime
import re
import sys

SCOPES = ("full", "subset", "adhoc")
TAG_MAX_CHARS = 30
_TAG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
_RUN_ID = re.compile(rf"\d{{8}}-\d{{6}}-(?:{'|'.join(SCOPES)})-n[1-9]\d*(?:-(?P<tag>{_TAG.pattern}))?")


def make_run_id(scope: str, n: int, tag: str | None = None, now: datetime.datetime | None = None) -> str:
    """Build a run id; raises ValueError when scope, n or tag breaks the convention."""
    if scope not in SCOPES:
        raise ValueError(f"scope {scope!r} must be one of {SCOPES}")
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError(f"n {n!r} must be a positive integer")
    tag = (tag or "").strip()
    if tag and (len(tag) > TAG_MAX_CHARS or not _TAG.fullmatch(tag)):
        raise ValueError(f"tag {tag!r} must be lower-case kebab-case words, at most {TAG_MAX_CHARS} characters")
    stamp = (now or datetime.datetime.now()).strftime("%Y%m%d-%H%M%S")
    return f"{stamp}-{scope}-n{n}" + (f"-{tag}" if tag else "")


def check_run_id(run_id: str) -> str:
    """Return ``run_id`` unchanged; raises ValueError when it does not follow the convention."""
    match = _RUN_ID.fullmatch(run_id or "")
    if not match or len(match.group("tag") or "") > TAG_MAX_CHARS:
        raise ValueError(
            f"run id {run_id!r} does not follow <YYYYMMDD-HHMMSS>-<{'|'.join(SCOPES)}>-n<N>[-<tag>]; "
            "build it with tests.ai.shared.run_id"
        )
    return run_id


def resolve_run_id(env_value: str | None, n: int) -> str:
    """The driver-supplied id (checked), or a fresh ``adhoc`` id for a direct pytest run."""
    value = (env_value or "").strip()
    return check_run_id(value) if value else make_run_id("adhoc", n)


def main(argv: list) -> int:
    """CLI: print a run id for ``<scope> <n> [tag]``; exit 2 with the reason on bad input."""
    if len(argv) not in (2, 3):
        print("usage: python3 -m tests.ai.shared.run_id <scope> <n> [tag]", file=sys.stderr)
        return 2
    try:
        print(make_run_id(argv[0], int(argv[1]) if argv[1].isdigit() else -1, argv[2] if len(argv) == 3 else None))
    except ValueError as exc:
        print(f"run id: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
