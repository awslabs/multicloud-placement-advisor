"""Tests for Organisational Knowledge as files hold it and as models receive it.

A knowledge file holds only what people edit: the section heading, the example structure (an HTML comment)
and any findings. Code decides what a model is told (app/knowledge_loader.py): the example is never sent, and an
empty section is stated as NO_ORG_KNOWLEDGE. Real findings are kept even when the example is left in place.
"""

import glob

from app.knowledge_loader import (
    NO_ORG_KNOWLEDGE,
    clear_knowledge_cache,
    for_models,
    load_knowledge,
    org_is_empty,
    without_org_template,
)

EXAMPLE = (
    "<!--\nORGANISATIONAL KNOWLEDGE: add findings in the structure below.\n"
    "### Large Constraints\n#### <Pattern title>\n**Synopsis**: <ONE sentence>\n-->\n"
)
FINDING = "### Large Constraints\n#### Our licence audit\n**Synopsis**: The vendor audits every cloud move.\n"


def _file(body: str) -> str:
    return f"## Severity Test\nrows\n\n## Organisational Knowledge\n{body}\n## External Knowledge\nfindings\n"


def test_section_with_only_the_example_is_empty():
    assert org_is_empty(_file(EXAMPLE))


def test_section_with_a_finding_is_not_empty_even_with_the_example_left_in():
    assert not org_is_empty(_file(FINDING + EXAMPLE))


def test_the_none_line_alone_is_empty_but_does_not_hide_a_finding():
    assert org_is_empty(_file(NO_ORG_KNOWLEDGE + "\n"))
    assert not org_is_empty(_file(NO_ORG_KNOWLEDGE + "\n" + FINDING))


def test_models_are_told_there_is_none_when_the_section_is_empty():
    assert for_models(_file(EXAMPLE)) == _file(NO_ORG_KNOWLEDGE + "\n")


def test_models_receive_the_findings_without_the_example():
    assert for_models(_file(FINDING + EXAMPLE)) == _file(FINDING)


def test_other_comments_are_left_alone():
    note = "<!-- an editor's note -->\n"
    assert without_org_template(_file(FINDING + note)) == _file(FINDING + note)


def test_no_shipped_question_file_holds_the_placeholder():
    files = [
        f
        for f in glob.glob("data/knowledge/questions/*.md")
        if not f.endswith(("SCHEMA.md", "assessment_structure.md"))
    ]
    assert len(files) == 41
    for path in files:
        text = open(path, encoding="utf-8").read()
        assert "No organisational knowledge" not in text, path
        assert "ORGANISATIONAL KNOWLEDGE:" in text, path


def test_load_knowledge_states_none_and_never_returns_the_example():
    clear_knowledge_cache()
    knowledge = load_knowledge("DPQ_C001")
    assert knowledge and NO_ORG_KNOWLEDGE in knowledge
    assert "ORGANISATIONAL KNOWLEDGE:" not in knowledge
    assert "<Pattern title>" not in knowledge


def _shipped_example(question_id: str) -> str:
    text = open(f"data/knowledge/questions/{question_id}.md", encoding="utf-8").read()
    start = text.find("<!--\nORGANISATIONAL KNOWLEDGE:")
    return text[start : text.find("-->", start) + 3] + "\n"


def test_pattern_matching_example_with_its_id_slot_is_still_only_an_example():
    # The pattern-matching example carries an ID slot ({question id}-ORG-L1) and the "Matches when the answer
    # shows" label; it is still recognised and stripped as the example, never read as an organisational finding.
    example = _shipped_example("WCQ003")
    assert "WCQ003-ORG-L1" in example and "**Matches when the answer shows**" in example
    assert org_is_empty(_file(example))
    assert "ORG-L1" not in for_models(_file(example))


def test_an_organisational_entry_with_an_optional_id_is_content():
    entry = (
        "### Large Constraints\n#### WCQ003-ORG-L1. Document Archive\n**Synopsis**: The archive uses WORM.\n\n"
        "**Matches when the answer shows**:\n- the answer is about the Document Archive.\n"
    )
    without_id = entry.replace("WCQ003-ORG-L1. ", "")
    assert not org_is_empty(_file(entry))
    assert not org_is_empty(_file(without_id))
    assert for_models(_file(entry + _shipped_example("WCQ003"))) == _file(entry)


def test_knowledge_is_read_from_data_with_a_config_bucket(monkeypatch):
    """Knowledge is customised in the repository and deployed with the app: with a config bucket set, the files
    under data/knowledge/ are read and the bucket is not."""
    import app.config_loader as config_loader

    def no_s3():
        raise AssertionError("knowledge must not be read from S3")

    monkeypatch.setattr(config_loader, "CONFIG_BUCKET", "test-bucket")
    monkeypatch.setattr(config_loader, "_s3_client", no_s3)
    clear_knowledge_cache()
    try:
        assert "## Severity Test" in load_knowledge("WCQ001")
        assert "## Magnitude Test" in load_knowledge("factors/F001")
    finally:
        clear_knowledge_cache()
