"""Load the knowledge markdown files and prepare them for the AI models.

Knowledge files live under ``DATA_DIR/knowledge/``: ``questions/<question id>.md`` and ``factors/<factor id>.md``
(``DATA_DIR`` comes from config_loader). ``load_knowledge`` is the entry point: it reads a file, prepares it with
``for_models`` and caches the result per process. ``for_models`` is where the Organisational Knowledge section is
decided: the example comment is removed, and an empty section is replaced by a "none" line written by code.
"""

from __future__ import annotations

import logging
import re
import threading

logger = logging.getLogger(__name__)

_knowledge_cache: dict[str, str] = {}
_knowledge_lock = threading.RLock()

# The Organisational Knowledge example structure, kept in each knowledge file as an HTML comment for the
# people who edit it. It is an example, not knowledge: no model receives it, whether the section is filled or not.
_ORG_TEMPLATE = re.compile(r"<!--\s*ORGANISATIONAL KNOWLEDGE:.*?-->[ \t]*\n?", re.DOTALL)

ORG_HEADING = "## Organisational Knowledge"
# What a model is told when a question (or factor) has no organisational knowledge. Written by code, never kept in a
# file.
NO_ORG_KNOWLEDGE = "_No organisational knowledge has been added for this question._"
NO_ORG_KNOWLEDGE_FACTOR = "_No organisational knowledge has been added for this factor._"
# A "none" line as code writes it (NO_ORG_KNOWLEDGE or NO_ORG_KNOWLEDGE_FACTOR).
_NO_ORG_LINE = re.compile(
    rf"^(?:{re.escape(NO_ORG_KNOWLEDGE)}|{re.escape(NO_ORG_KNOWLEDGE_FACTOR)})[ \t]*$", re.MULTILINE
)
_NEXT_SECTION = re.compile(r"^## ", re.MULTILINE)


def without_org_template(markdown: str) -> str:
    """Return ``markdown`` with the Organisational Knowledge example comment removed (everything else unchanged)."""
    return _ORG_TEMPLATE.sub("", markdown)


def _org_body_span(markdown: str) -> tuple | None:
    """Return (start, end) of the Organisational Knowledge body (after its heading line), or None when absent."""
    head = markdown.find(ORG_HEADING)
    if head < 0:
        return None
    line_end = markdown.find("\n", head)
    start = len(markdown) if line_end < 0 else line_end + 1
    nxt = _NEXT_SECTION.search(markdown, start)
    return start, (nxt.start() if nxt else len(markdown))


def org_is_empty(markdown: str) -> bool:
    """Return True when the Organisational Knowledge section holds nothing but the example and a "none" line.

    A missing section is empty too. Any other text counts as content, so real findings are never discarded.
    """
    span = _org_body_span(markdown)
    if span is None:
        return True
    body = _NO_ORG_LINE.sub("", without_org_template(markdown[span[0] : span[1]]))
    return not body.strip()


def for_models(markdown: str, none_line: str = NO_ORG_KNOWLEDGE) -> str:
    """Return the knowledge as models receive it.

    The example comment is removed, and an empty Organisational Knowledge section reads ``none_line``
    (NO_ORG_KNOWLEDGE for a question, NO_ORG_KNOWLEDGE_FACTOR for a factor).
    """
    text = without_org_template(markdown)
    span = _org_body_span(text)
    if span is None or not org_is_empty(text):
        return text
    return f"{text[:span[0]]}{none_line}\n\n{text[span[1]:]}"


def _none_line(question_id: str) -> str:
    """Return the "none" line for a knowledge id: factor ids (``factors/F001``) get the factor wording."""
    return NO_ORG_KNOWLEDGE_FACTOR if question_id.startswith("factors/") else NO_ORG_KNOWLEDGE


def _get_data_dir():
    """Return ``config_loader.DATA_DIR``, read at call time so a test can repoint it."""
    from app.config_loader import DATA_DIR

    return DATA_DIR


def _knowledge_relpath(question_id: str) -> str:
    """Return the path under ``knowledge/`` for a knowledge id.

    A bare question id (for example ``WCQ001`` or ``DPQ_D002``) lives under ``knowledge/questions/``. An id
    that carries a sub-path (for example ``factors/F001``) is used as it is under ``knowledge/``.
    """
    if "/" in question_id:
        return f"{question_id}.md"
    return f"questions/{question_id}.md"


def _read_knowledge_from_disk(question_id: str) -> str | None:
    """Read a knowledge markdown file from ``DATA_DIR``; return None when it does not exist."""
    path = _get_data_dir() / "knowledge" / _knowledge_relpath(question_id)
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as f:
        return f.read()


def load_knowledge(question_id: str, force_refresh: bool = False) -> str | None:
    """Load the knowledge for a question id or a ``factors/<id>`` id.

    Knowledge is read only from the files under ``DATA_DIR/knowledge/`` (never from S3): it is customised in
    the repository and deployed with the app, so it is version-controlled. The result is cached per process.

    Returns:
        The knowledge as models receive it (see ``for_models``), or None if no knowledge file exists.
    """
    with _knowledge_lock:
        if not force_refresh and question_id in _knowledge_cache:
            return _knowledge_cache[question_id]

        content = _read_knowledge_from_disk(question_id)

        if content is not None:
            content = for_models(content, _none_line(question_id))
            _knowledge_cache[question_id] = content

        return content


def clear_knowledge_cache() -> None:
    """Clear the knowledge cache, so the next ``load_knowledge`` reads the file again (used by tests)."""
    with _knowledge_lock:
        _knowledge_cache.clear()
