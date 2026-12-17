"""licences.md lists the packages the Lambda installs and the Python test packages.

Part A1 must list exactly the packages in app/backend/requirements.txt (the lock), and Part B1 must list every package
pinned in app/backend/requirements-dev.txt. A package added to or removed from either file needs its licence checked
and the table updated, so a drift here fails the test. Versions are not compared: they change with the lock and are
refreshed when the licences are checked. No AWS calls; it reads the files.
"""

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
BACKEND = REPO / "app" / "backend"
# A pin may carry extras, as in `fonttools[woff]==4.69.1`; the package is still `fonttools`.
PIN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[A-Za-z0-9._,\s-]+\])?==", re.MULTILINE)
ROW = re.compile(r"^\|\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*\|\s*[0-9]", re.MULTILINE)


def _canonical(name: str) -> str:
    """Return a package name the way pip compares names: lower case, each run of - _ . as one hyphen."""
    return re.sub(r"[-_.]+", "-", name).lower()


def _names(pattern: re.Pattern[str], text: str) -> set[str]:
    return {_canonical(name) for name in pattern.findall(text)}


def _section(text: str, start: str, end: str) -> str:
    return text[text.index(start) : text.index(end)]


def test_the_lambda_packages_in_licences_are_the_packages_in_the_lock():
    licences = (REPO / "licences.md").read_text(encoding="utf-8")
    listed = _names(ROW, _section(licences, "### A1.", "### A2."))
    locked = _names(PIN, (BACKEND / "requirements.txt").read_text(encoding="utf-8"))
    assert (
        listed == locked
    ), f"not in licences.md A1: {sorted(locked - listed)}; not in the lock: {sorted(listed - locked)}"


def test_every_pinned_test_package_is_in_licences():
    licences = (REPO / "licences.md").read_text(encoding="utf-8")
    listed = _names(ROW, _section(licences, "### B1.", "### B2."))
    pinned = _names(PIN, (BACKEND / "requirements-dev.txt").read_text(encoding="utf-8"))
    assert pinned <= listed, f"not in licences.md B1: {sorted(pinned - listed)}"


def test_a_pin_with_extras_names_the_same_package():
    """`fonttools[woff]==4.69.1` is the package fonttools, so it needs the same licences.md row as `fonttools==4.69.1`."""
    text = "alpha==1\nfonttools[woff]==4.69.1\nBeta_Two[a,b]==2\n"
    assert _names(PIN, text) == {"alpha", "fonttools", "beta-two"}
