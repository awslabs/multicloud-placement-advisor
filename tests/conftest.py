"""Root conftest: shared session-scoped fixtures for every test suite, and the Markdown test report.

Config data is loaded once per session from data/*.json and question knowledge files from
data/knowledge/questions/*.md. The pytest hooks at the end collect every outcome and write
tests/reports/test-report.md when the session ends. Imports resolve through ``pythonpath`` in
pyproject.toml.
"""

import datetime
import json
import logging
import platform as _platform_mod
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import pytest

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Configuration data fixtures
# ---------------------------------------------------------------------------


@pytest.fixture(scope="session")
def questions_data():
    """Raw questions.json content."""
    return json.loads((DATA_DIR / "questions.json").read_text())


@pytest.fixture(scope="session")
def drivers_data():
    """Raw drivers.json content."""
    return json.loads((DATA_DIR / "drivers.json").read_text())


@pytest.fixture(scope="session")
def factors_data():
    """Raw factors.json content."""
    return json.loads((DATA_DIR / "factors.json").read_text())


@pytest.fixture(scope="session")
def requirements_data():
    """Raw requirements.json content."""
    return json.loads((DATA_DIR / "requirements.json").read_text())


@pytest.fixture(scope="session")
def synergies_data():
    """Raw synergies.json content."""
    return json.loads((DATA_DIR / "synergies.json").read_text())


@pytest.fixture(scope="session")
def model_config_data():
    """Raw model_config.json content."""
    return json.loads((DATA_DIR / "model_config.json").read_text())


@pytest.fixture(scope="session")
def explanations_data():
    """Raw explanations.json content."""
    return json.loads((DATA_DIR / "explanations.json").read_text())


@pytest.fixture(scope="session")
def config_data(
    questions_data,
    drivers_data,
    factors_data,
    requirements_data,
    synergies_data,
    model_config_data,
):
    """All config files in a single dict, loaded once per session."""
    return {
        "questions": questions_data,
        "drivers": drivers_data,
        "factors": factors_data,
        "requirements": requirements_data,
        "synergies": synergies_data,
        "model_config": model_config_data,
    }


# ---------------------------------------------------------------------------
# Question helpers
# ---------------------------------------------------------------------------


@pytest.fixture(scope="session")
def all_questions(questions_data):
    """Flattened list of every question (workload context first, then each decision-point group)."""
    qs = list(questions_data.get("workloadContextQuestions", []))
    for category_questions in questions_data.get("decisionPointQuestions", {}).values():
        qs.extend(category_questions)
    return qs


# ---------------------------------------------------------------------------
# Knowledge file fixtures
# ---------------------------------------------------------------------------

_KNOWLEDGE_EXCLUDE = {"SCHEMA"}


@pytest.fixture(scope="session")
def knowledge_files():
    """Dict mapping question_id to the Markdown content of its knowledge file in data/knowledge/questions/.

    SCHEMA.md is skipped: it describes the files, it is not question knowledge.
    """
    knowledge_dir = DATA_DIR / "knowledge" / "questions"
    return {f.stem: f.read_text() for f in sorted(knowledge_dir.glob("*.md")) if f.stem not in _KNOWLEDGE_EXCLUDE}


# ---------------------------------------------------------------------------
# Test report generation
# ---------------------------------------------------------------------------

_REPORT_DIR = Path(__file__).resolve().parent / "reports"
_REPORT_PATH = _REPORT_DIR / "test-report.md"
_report_results = []


def pytest_configure(config):
    """Initialise report collection state."""
    _report_results.clear()


def pytest_runtest_logreport(report):
    """Collect every test outcome at the call phase."""
    if report.when == "call":
        entry = {
            "nodeid": report.nodeid,
            "outcome": report.outcome,
            "duration": report.duration,
            "longrepr": str(report.longrepr) if report.failed and report.longrepr else None,
        }
        _report_results.append(entry)
    elif report.when == "setup" and report.failed:
        entry = {
            "nodeid": report.nodeid,
            "outcome": "error",
            "duration": report.duration,
            "longrepr": str(report.longrepr) if report.longrepr else None,
        }
        _report_results.append(entry)


def pytest_terminal_summary(terminalreporter, config):
    """Generate tests/reports/test-report.md after the session completes."""
    results = _report_results
    if not results:
        return

    _REPORT_DIR.mkdir(parents=True, exist_ok=True)

    passed = [r for r in results if r["outcome"] == "passed"]
    failed = [r for r in results if r["outcome"] == "failed"]
    errors = [r for r in results if r["outcome"] == "error"]
    total = len(results)
    total_duration = sum(r["duration"] for r in results)

    # Group passed by module
    passed_by_module = defaultdict(list)
    for r in passed:
        module = r["nodeid"].split("::")[0]
        test_name = "::".join(r["nodeid"].split("::")[1:])
        passed_by_module[module].append(test_name)

    # Coverage from pytest-cov terminal output
    cov_lines = _extract_coverage_lines(terminalreporter)

    # Git info
    branch = _run_git("branch", "--show-current")
    commit = _run_git("rev-parse", "--short", "HEAD")
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = []

    # Header
    lines.append("# Unit Test Report")
    lines.append("")
    lines.append(f"**Generated**: {now}  ")
    lines.append(f"**Branch**: `{branch}`  ")
    lines.append(f"**Commit**: `{commit}`  ")
    lines.append(f"**Python**: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}  ")
    lines.append(f"**Platform**: {_platform_mod.system()} {_platform_mod.machine()}")
    lines.append("")

    # 1. Scope
    lines.append("## 1. Scope")
    lines.append("")
    modules_tested = sorted({r["nodeid"].split("::")[0] for r in results})
    for module in modules_tested:
        count = sum(1 for r in results if r["nodeid"].startswith(module + "::"))
        lines.append(f"- `{module}` ({count} tests)")
    lines.append("")

    # 2. Execution Summary
    lines.append("## 2. Execution Summary")
    lines.append("")
    lines.append("| Metric | Value |")
    lines.append("|--------|-------|")
    lines.append(f"| Total tests | {total} |")
    lines.append(f"| Passed | {len(passed)} |")
    lines.append(f"| Failed | {len(failed)} |")
    lines.append(f"| Errors | {len(errors)} |")
    lines.append(f"| Duration | {total_duration:.2f}s |")
    lines.append(f"| Pass rate | {len(passed) / total * 100:.1f}% |")
    lines.append("")

    # 3. Coverage
    lines.append("## 3. Coverage")
    lines.append("")
    if cov_lines:
        lines.append("```")
        lines.extend(cov_lines)
        lines.append("```")
    else:
        lines.append("*Not collected. Run with `--cov` to include.*")
    lines.append("")

    # 4. Failures
    lines.append("## 4. Failures")
    lines.append("")
    if failed or errors:
        for r in failed + errors:
            lines.append(f"### X `{r['nodeid']}`")
            lines.append("")
            if r["longrepr"]:
                longrepr = r["longrepr"]
                if len(longrepr) > 2000:
                    longrepr = longrepr[:2000] + "\n... (truncated)"
                lines.append("```")
                lines.append(longrepr)
                lines.append("```")
            lines.append("")
    else:
        lines.append("No failures.")
        lines.append("")

    # 5. Passed Tests
    lines.append("## 5. Passed Tests")
    lines.append("")
    for module in sorted(passed_by_module.keys()):
        tests = passed_by_module[module]
        lines.append(f"### `{module}` ({len(tests)} passed)")
        lines.append("")
        for t in sorted(tests):
            lines.append(f"- {t}")
        lines.append("")

    # 6. Conclusion
    lines.append("## 6. Conclusion")
    lines.append("")
    if failed or errors:
        lines.append(f"**X NOT READY TO MERGE** — " f"{len(failed)} failure(s), {len(errors)} error(s).")
    else:
        lines.append(f"**+ READY TO MERGE** — {len(passed)} tests passed, 0 failures.")
    lines.append("")

    _REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    terminalreporter.write_sep("=", "test report")
    terminalreporter.write_line(f"Report: {_REPORT_PATH}")


def _extract_coverage_lines(terminalreporter):
    """Pull coverage table from pytest-cov terminal output if present."""
    try:
        # pytest-cov writes coverage to the terminal from its own summary hook, so the table is
        # rebuilt here from the plugin's coverage instance.
        cov_plugin = terminalreporter.config.pluginmanager.getplugin("_cov")
        if cov_plugin is None:
            return None
        cov_controller = getattr(cov_plugin, "cov_controller", None)
        if cov_controller is None:
            return None
        cov = getattr(cov_controller, "cov", None)
        if cov is None:
            return None
        # Generate a text report into a string
        import io

        buf = io.StringIO()
        cov.report(file=buf, show_missing=True, skip_covered=True)
        text = buf.getvalue()
        if text.strip():
            return text.strip().splitlines()
    except Exception as exc:  # noqa: BLE001 - the report is still written, without the coverage table
        logger.warning("test report: coverage table not built: %s: %s", type(exc).__name__, exc)
    return None


def _run_git(*args):
    """Run a git command, return stdout or 'unknown'."""
    try:
        result = subprocess.run(  # nosec B603 - fixed argv, no shell
            ["git", *args],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        return result.stdout.strip() or "unknown"
    except Exception as exc:  # noqa: BLE001 - the report is still written, with "unknown" for this value
        logger.warning("test report: git %s failed: %s: %s", " ".join(args), type(exc).__name__, exc)
        return "unknown"
