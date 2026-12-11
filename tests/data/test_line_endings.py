"""Line endings: text files are stored with LF and checked out with LF on every system.

`.gitattributes` sets `* text=auto eol=lf`, so a Windows clone has the same bytes as a macOS or Linux one. This test
checks that the rule is in place and that no tracked text file is stored with CRLF or mixed endings. No AWS calls; it
reads `.gitattributes` and the git index.
"""

import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]


def test_gitattributes_stores_and_checks_out_text_with_lf():
    lines = (REPO / ".gitattributes").read_text(encoding="utf-8").splitlines()
    rules = [line.split("#")[0].split() for line in lines]
    assert ["*", "text=auto", "eol=lf"] in rules


def test_no_tracked_text_file_is_stored_with_crlf():
    try:
        listing = subprocess.run(
            ["git", "ls-files", "--eol"], cwd=REPO, capture_output=True, text=True, check=True
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        pytest.skip("not a git work tree")
    stored_badly = [line.split("\t", 1)[1] for line in listing.splitlines() if line.split()[0] in ("i/crlf", "i/mixed")]
    assert not stored_badly, f"stored with CRLF or mixed line endings: {stored_badly[:10]}"
