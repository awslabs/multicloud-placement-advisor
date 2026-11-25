"""Tests for knowledge-file path routing in app/knowledge_loader.py.

Per-question knowledge lives under data/knowledge/questions/<id>.md; factor
knowledge lives under data/knowledge/factors/<id>.md. The loader routes a bare
question id to questions/ and leaves an id that already has a sub-path (e.g.
"factors/F001") unchanged under data/knowledge/. Factor knowledge must load,
because factor scoring (the ROC value of an unvalidated Yes) reads it.
"""

from app.knowledge_loader import _knowledge_relpath, clear_knowledge_cache, load_knowledge


def test_bare_question_id_routes_to_questions_subfolder():
    assert _knowledge_relpath("WCQ001") == "questions/WCQ001.md"
    assert _knowledge_relpath("DPQ_D002") == "questions/DPQ_D002.md"


def test_subpathed_id_is_used_as_is_under_knowledge():
    # Factor knowledge is addressed as "factors/F001" and is not placed under questions/.
    assert _knowledge_relpath("factors/F001") == "factors/F001.md"


def test_load_knowledge_reads_both_question_and_factor_files():
    clear_knowledge_cache()
    question = load_knowledge("WCQ001")
    factor = load_knowledge("factors/F001")
    assert question and "Severity Test" in question
    assert factor and len(factor) > 100
