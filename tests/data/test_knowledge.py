"""Knowledge file schema compliance and knowledge_loader integration tests.

What is being tested:
    Structural schema of every hand-authored question knowledge file in
    data/knowledge/questions/: required sections, severity tiers, finding ID naming
    conventions, finding uniqueness, the finding labels, and absence of probing
    language in synopsis text. Also tests app.knowledge_loader.load_knowledge(),
    which serves these files to the AI prompts.

Why these tests exist:
    Knowledge files are read by the Bedrock prompts of the answer check and the
    analysis. Schema drift (a missing "## Severity Test" section, a malformed finding
    ID, or probing language in synopsis text) degrades AI reasoning quality
    without raising a visible error. These tests enforce
    the structural contract defined in data/knowledge/questions/SCHEMA.md at test time so
    breakage is caught before it reaches production prompts.

How the tests work:
    - Parametrised across every .md file in data/knowledge/questions/ (excluding SCHEMA.md,
      which describes the files rather than a question).
    - New knowledge files are automatically picked up via glob at module load.
    - Each parametrised test reads the raw markdown and checks a single schema
      invariant (sections, tiers, finding structure, ID format, uniqueness).
    - Loading tests exercise knowledge_loader.load_knowledge
      with the cache explicitly cleared before each test to avoid cross-test
      contamination.

What is NOT covered:
    - Content quality (whether findings are factually accurate or useful)
    - Knowledge-to-prompt integration (whether the prompt template renders
      findings correctly)
    - Pass 1 vs Pass 2 filtering logic in the AI requirement analyser
"""

import re
from pathlib import Path

import pytest

from app.knowledge_loader import (
    clear_knowledge_cache,
    load_knowledge,
    without_org_template,
)

REQUIRED_SECTIONS = [
    "## Question",
    "## Question Goal",
    "## Scope",
    "## Severity Test",
    "## Organisational Knowledge",
    "## External Knowledge",
]

# Labels every finding carries (the pattern-matching shape, SCHEMA.md "Finding shape").
FINDING_LABELS = [
    "**Synopsis**:",
    "**Matches when the answer shows**:",
    "**Not a match**:",
    "**Why this tier**:",
    "**The agent should ask:**",
]
# A probe question line: a bullet or a numbered item.
_LIST_ITEM_RE = re.compile(r"^\s*(-|\*|\d+[.)])\s")

SEVERITY_TIERS = ["Large", "Medium", "Small"]
SEVERITY_HEADER = (
    "| Severity | For this question, this means | The answer resolves this tier when it tells you "
    "| Stronger within this tier when the answer states | Weaker within this tier when the answer states |"
)

# Regex for finding heading: #### {question_id}-{L|M|S}{number}. {title}
FINDING_HEADING_RE = re.compile(r"^####\s+(\S+)\.\s+", re.MULTILINE)

# Probing phrases that must not appear in Synopsis text
PROBING_PHRASES = [
    "the agent should ask",
    "probe",
    "follow up",
]

# Build the parametrised list of question IDs at module level
_KNOWLEDGE_EXCLUDE = {"SCHEMA"}
_KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "knowledge" / "questions"
_KNOWLEDGE_IDS = sorted(f.stem for f in _KNOWLEDGE_DIR.glob("*.md") if f.stem not in _KNOWLEDGE_EXCLUDE)


def _load(question_id: str) -> str:
    """Load a knowledge file's content by question ID, without the Organisational Knowledge example comment
    (an editing aid no model receives, so its placeholder headings are not findings)."""
    return without_org_template((_KNOWLEDGE_DIR / f"{question_id}.md").read_text())


# ---------------------------------------------------------------------------
# Parametrised knowledge file tests
# ---------------------------------------------------------------------------


@pytest.mark.knowledge
class TestKnowledgeStructure:
    """Validate the structural schema of every knowledge file."""

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_has_required_sections(self, question_id):
        """Each file contains all required ## sections."""
        content = _load(question_id)
        # Every section heading from SCHEMA.md appears verbatim in the file.
        missing = [s for s in REQUIRED_SECTIONS if s not in content]
        assert not missing, f"{question_id} missing sections: {missing}"

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_severity_test_has_three_tiers(self, question_id):
        """Severity Test section contains Large, Medium, Small tiers."""
        content = _load(question_id)

        # Locate the Severity Test section boundaries.
        severity_start = content.find("## Severity Test")
        assert severity_start != -1, f"{question_id}: no Severity Test section"
        next_section = content.find("\n## ", severity_start + 1)
        severity_text = content[severity_start:next_section] if next_section != -1 else content[severity_start:]

        # Each tier appears as **Large**, **Medium** and **Small**; they match the
        # L/M/S finding ID prefixes.
        for tier in SEVERITY_TIERS:
            assert f"**{tier}**" in severity_text, f"{question_id}: Severity Test missing tier: {tier}"

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_severity_test_has_stronger_and_weaker_columns(self, question_id):
        """Each tier row has 5 filled columns: tier | meaning | gate | stronger | weaker.

        Stronger/Weaker only place a score within the validated tier, so they have their own columns, apart from
        the meaning (where a model could read them as tier elements).
        """
        content = _load(question_id)
        start = content.find("## Severity Test")
        end = content.find("\n## ", start + 1)
        section = content[start : end if end != -1 else None]
        assert SEVERITY_HEADER in section, f"{question_id}: Severity Test header is not the 5-column header"
        for tier in SEVERITY_TIERS:
            row = next((line for line in section.split("\n") if line.startswith(f"| **{tier}** |")), "")
            cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
            assert len(cells) == 5 and all(cells), f"{question_id} {tier}: want 5 filled columns, got {cells}"

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_findings_have_synopsis(self, question_id):
        """Every #### finding heading is followed by a **Synopsis** line."""
        content = _load(question_id)
        lines = content.split("\n")
        for i, line in enumerate(lines):
            if not line.startswith("#### "):
                continue
            # Synopsis must appear within 3 lines of the heading, which allows for
            # a blank line and an optional severity tag before it.
            lookahead = lines[i + 1 : i + 4]
            has_synopsis = any("**Synopsis**" in la for la in lookahead)
            assert has_synopsis, (
                f"{question_id}: finding at line {i + 1} has no **Synopsis** " f"within 3 lines: {line.strip()[:80]}"
            )

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_findings_have_required_labels(self, question_id):
        """Every finding carries the pattern-matching labels, and its probe questions are a list."""
        content = _load(question_id)
        lines = content.split("\n")

        # Collect line indices of all #### finding headings.
        finding_starts = [i for i, line in enumerate(lines) if line.startswith("#### ")]
        for start in finding_starts:
            # Determine the end of this finding block — next #### or ## heading.
            end = len(lines)
            for j in range(start + 1, len(lines)):
                if lines[j].startswith("#### ") or lines[j].startswith("## "):
                    end = j
                    break
            finding_block = "\n".join(lines[start:end])
            # The matcher reads the characteristics (Matches when / Not a match); a missing label means a
            # finding it cannot match against.
            missing = [label for label in FINDING_LABELS if label not in finding_block]
            assert (
                not missing
            ), f"{question_id}: finding at line {start + 1} is missing {missing}: {lines[start].strip()[:80]}"
            # Probe questions are one per line, never an inline paragraph after the label.
            ask = finding_block.split("**The agent should ask:**", 1)[1]
            ask_lines = [ln for ln in ask.split("\n")[1:] if ln.strip() and not ln.startswith(("---", "#"))]
            assert (
                ask.startswith("\n") and ask_lines and all(_LIST_ITEM_RE.match(ln) for ln in ask_lines)
            ), f"{question_id}: finding at line {start + 1} has probe questions that are not a list"

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_finding_ids_follow_convention(self, question_id):
        """Finding IDs match pattern: {question_id}-{L|M|S}{number}."""
        content = _load(question_id)
        # Extract all finding IDs from #### headings.
        finding_ids = FINDING_HEADING_RE.findall(content)
        # Pattern: question ID prefix, then dash, then severity letter + number.
        # L = Large, M = Medium, S = Small, matching the severity tiers.
        # Organisational items may carry an optional {question_id}-ORG-{L|M|S}{number} ID.
        id_pattern = re.compile(rf"^{re.escape(question_id)}-(ORG-)?[LMS]\d+$")
        for fid in finding_ids:
            assert id_pattern.match(fid), (
                f"{question_id}: finding ID '{fid}' does not match "
                f"expected pattern {question_id}-{{L|M|S}}{{number}}"
            )

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_finding_ids_unique_per_file(self, question_id):
        """No duplicate finding IDs within a single file."""
        content = _load(question_id)
        finding_ids = FINDING_HEADING_RE.findall(content)
        # Duplicate finding IDs make a cited finding ambiguous in the AI prompt.
        seen = set()
        dupes = []
        for fid in finding_ids:
            if fid in seen:
                dupes.append(fid)
            seen.add(fid)
        assert not dupes, f"{question_id}: duplicate finding IDs: {dupes}"

    @pytest.mark.parametrize("question_id", _KNOWLEDGE_IDS)
    def test_no_probing_in_synopsis(self, question_id):
        """Synopsis text must not contain probing language."""
        content = _load(question_id)
        for i, line in enumerate(content.split("\n")):
            if "**Synopsis**" not in line:
                continue
            # Synopsis is consumed directly by the AI as a finding summary.
            # Probing phrases ("the agent should ask", "probe", "follow up")
            # are authoring instructions that should not leak into output.
            synopsis_lower = line.lower()
            for phrase in PROBING_PHRASES:
                assert phrase not in synopsis_lower, (
                    f"{question_id} line {i + 1}: Synopsis contains " f"probing phrase '{phrase}': {line.strip()[:100]}"
                )


# ---------------------------------------------------------------------------
# Knowledge loading tests (knowledge_loader integration)
# ---------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def _clean_knowledge_cache():
    """Clear knowledge_loader caches before and after each test."""
    clear_knowledge_cache()
    yield
    clear_knowledge_cache()


@pytest.mark.knowledge
class TestKnowledgeLoading:
    """Validate knowledge_loader.load_knowledge."""

    def test_load_knowledge_returns_content(self):
        """load_knowledge('WCQ001') returns non-empty string."""
        # WCQ001 is the first workload context question — always present.
        result = load_knowledge("WCQ001")
        assert result is not None
        assert len(result) > 0
        # Verify it loaded actual knowledge content, not an empty stub.
        assert "## Question" in result

    def test_load_knowledge_returns_none_for_unknown(self):
        """load_knowledge('FAKE001') returns None."""
        # Non-existent question IDs return None, not raise.
        result = load_knowledge("FAKE001")
        assert result is None
