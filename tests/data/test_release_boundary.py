"""The released tree does not depend on GitLab/.

GitLab/ holds what stays in the GitLab repository and is not released (maintainer docs, scenario and question
authoring tools, historic eval runs). Everything outside it is released, so no released file may link to it,
import from it, or name it. The released tree is public, so it also names no Amazon-internal system. This test
scans every tracked file outside GitLab/ (text files only) and fails on any mention of the folder, of a tool that
lives only in it, or of an internal system. No AWS calls; it reads the git index and the files.
"""

import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
TEXT_SUFFIXES = {
    ".py",
    ".ts",
    ".tsx",
    ".js",
    ".cjs",
    ".json",
    ".md",
    ".yaml",
    ".yml",
    ".toml",
    ".txt",
    ".css",
    ".html",
    ".j2",
    ".cfg",
    ".ini",
}
# Text that names the internal folder, a tool that lives only in it, or an Amazon-internal system.
FORBIDDEN = (
    "GitLab/",
    "GitLab.",
    "docs/internal",
    "refine_scenario",
    "refine_provider_box",
    "tools/refine",
    "rebaseline_oracles",
    "calibrate_gravity_scale",
    "gen_council_review",
    "gen_reauthor_prompts",
    "reauthor_prompt_template",
    "topic_fit",
    "refine_one",
    "refine_all",
    "make_accepted_fixture",
    "make_review_fixture",
    "make_findings_report_fixture",
    "attribute_providers",
    # Amazon-internal systems a public reader cannot reach.
    "gitlab.aws.dev",
    "Isengard",
    "isengard",
    "Midway",
    "midway",
    "ada credentials",
)


def _released_files() -> list[Path]:
    """Return the tracked files outside GitLab/ that are text this test can read."""
    listing = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True, check=True).stdout
    names = [n for n in listing.splitlines() if n and not n.startswith("GitLab/")]
    return [
        REPO / n
        for n in names
        if (Path(n).suffix in TEXT_SUFFIXES or Path(n).name in {".gitignore", "LICENSE"}) and (REPO / n).is_file()
    ]


def test_no_released_file_refers_to_the_internal_folder():
    """Fail with every file:line that names GitLab/, docs/internal, a tool that lives only under GitLab/ or an internal system."""
    offenders = []
    this_file = Path(__file__).resolve()
    for path in _released_files():
        if path.resolve() == this_file:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            if any(word in line for word in FORBIDDEN):
                offenders.append(f"{path.relative_to(REPO)}:{number}: {line.strip()[:120]}")
    assert not offenders, "released files refer to GitLab/:\n" + "\n".join(offenders)
