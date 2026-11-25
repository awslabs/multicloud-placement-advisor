"""Characterisation report builder for AI behavioural evals.

Presentation of reliability data, independent of which AI surface produced it.
Takes computed per-rung summaries and optional judge verdicts and renders a
Markdown report. It makes no model calls and applies no pass thresholds: the
characterisation report shows raw rates only.
"""

from .report import (
    JudgeVerdict,
    QuestionReport,
    RunMetadata,
    build_question_report,
    render_report,
    write_report,
)

__all__ = [
    "JudgeVerdict",
    "QuestionReport",
    "RunMetadata",
    "build_question_report",
    "render_report",
    "write_report",
]
