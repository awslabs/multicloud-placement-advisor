"""Tests for the factor ROC magnitude (src/engine/factor_no_magnitude.py).

The Rank Order Centroid (ROC) magnitude sizes a factor contribution the AI did not size (an
unvalidated "yes"). These tests verify the deterministic calculation over a factor knowledge
file's example tier distribution: counting, ranking, the ROC weights, tier midpoints from the
configured bands, rounding, and behaviour on the real shipped factor files.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.engine.factor_no_magnitude import (
    ROC_WEIGHTS,
    _round_half_even,
    count_example_tiers,
    roc_magnitude,
    roc_magnitude_from_counts,
    tier_midpoints_from_bands,
)

# Bands with midpoints 2, 5 and 8, so the arithmetic in these tests reads in whole numbers.
BANDS = {"Small": {"min": 1, "max": 3}, "Medium": {"min": 4, "max": 6}, "Large": {"min": 7, "max": 9}}

# The tier bands of each shipped factor (data/factors.json), the bands the calculator passes.
_FACTORS = json.loads((Path(__file__).resolve().parents[2] / "data" / "factors.json").read_text())["factors"]
SHIPPED_BANDS = {factor["id"]: factor["tierBands"] for factor in _FACTORS}

# --- constants --------------------------------------------------------------


def test_roc_weights_are_canonical_n3():
    """ROC weights for 3 ranked items: 0.6111 / 0.2778 / 0.1111, summing to 1."""
    assert ROC_WEIGHTS[0] == pytest.approx(0.6111, abs=1e-4)
    assert ROC_WEIGHTS[1] == pytest.approx(0.2778, abs=1e-4)
    assert ROC_WEIGHTS[2] == pytest.approx(0.1111, abs=1e-4)
    assert sum(ROC_WEIGHTS) == pytest.approx(1.0, abs=1e-9)


# --- rounding (round half to even, banker's rounding) ---------------------


@pytest.mark.parametrize(
    "raw,expected",
    [
        # Ties go to the nearest even integer: 2.5->2, 3.5->4, 5.5->6, 0.5->0.
        (5.5, 6),
        (2.5, 2),
        (3.5, 4),
        (0.5, 0),
        (6.5, 6),
        # Non-ties round normally; the float-precision snap recognises true halves.
        (2.4, 2),
        (7.999, 8),
        (0.4, 0),
        (5.499999999999999, 6),
    ],
)
def test_round_half_even(raw, expected):
    assert _round_half_even(raw) == expected


# --- counting ---------------------------------------------------------------


def test_count_example_tiers_basic():
    md = (
        "## Example Responses\n"
        "### Large\n- a *(Q1)*\n- b *(Q2)*\n"
        "### Medium\n- c *(Q3)*\n"
        "### Small\n- d\n- e\n- f\n"
    )
    assert count_example_tiers(md) == {"Large": 2, "Medium": 1, "Small": 3}


def test_count_includes_org_examples_under_same_headings():
    """Org examples placed under the same tier headings are counted too."""
    md = (
        "## Organisational Knowledge\n"
        "### Large\n- org-large-example\n"
        "## Example Responses\n"
        "### Large\n- shipped-large\n"
        "### Medium\n- shipped-medium\n"
        "### Small\n- shipped-small\n"
    )
    # Large has 1 org + 1 shipped = 2
    assert count_example_tiers(md) == {"Large": 2, "Medium": 1, "Small": 1}


def test_count_ignores_non_bullet_lines():
    md = "## Example Responses\n### Large\nsome prose not a bullet\n- real bullet\n### Medium\n- m\n### Small\n- s\n"
    assert count_example_tiers(md) == {"Large": 1, "Medium": 1, "Small": 1}


def test_count_ignores_tier_headings_outside_the_example_sections():
    """Only the Example Responses and Organisational Knowledge sections hold examples."""
    md = "## Magnitude Test\n### Large\n- not an example\n## Example Responses\n### Large\n- real\n"
    assert count_example_tiers(md) == {"Large": 1, "Medium": 0, "Small": 0}


def test_empty_markdown_counts_zero():
    assert count_example_tiers("") == {"Large": 0, "Medium": 0, "Small": 0}


# --- ROC magnitude ----------------------------------------------------------


def test_roc_none_when_no_examples():
    assert roc_magnitude_from_counts({"Large": 0, "Medium": 0, "Small": 0}, BANDS) is None
    assert roc_magnitude("", BANDS) is None


def test_roc_all_large_gives_large_midpoint():
    """Only Large examples → Large ranked first and given the top ROC weight (raw 6.5 on midpoints 8/5/2)."""
    # ranked: Large, then Medium/Small (0 count) broken by strength -> Medium, Small
    raw = roc_magnitude_from_counts({"Large": 5, "Medium": 0, "Small": 0}, BANDS)
    # 0.6111*8 + 0.2778*5 + 0.1111*2 = 4.889 + 1.389 + 0.222 = 6.5
    assert raw == pytest.approx(6.5, abs=0.01)


def test_roc_ranks_by_count_most_common_tier_dominates():
    """Medium most common → Medium gets the top ROC weight."""
    # counts Medium(7) > Large(6) > Small(5): 0.6111*5 + 0.2778*8 + 0.1111*2
    raw = roc_magnitude_from_counts({"Large": 6, "Medium": 7, "Small": 5}, BANDS)
    assert raw == pytest.approx(0.6111 * 5 + 0.2778 * 8 + 0.1111 * 2, abs=0.01)


def test_tie_broken_by_tier_strength():
    """Equal counts → stronger tier ranks first (deterministic)."""
    # all equal → Large, Medium, Small order
    raw = roc_magnitude_from_counts({"Large": 3, "Medium": 3, "Small": 3}, BANDS)
    assert raw == pytest.approx(0.6111 * 8 + 0.2778 * 5 + 0.1111 * 2, abs=0.01)


# --- real factor files ------------------------------------------------------


@pytest.mark.parametrize(
    "factor,expected_counts,expected_mag",
    [
        # Shipped bands put the Large midpoint at 8.5: F001 0.6111x8.5 + 0.2778x5 + 0.1111x2 = 6.81 -> 7.
        ("F001", {"Large": 6, "Medium": 5, "Small": 5}, 7),
        ("F004", {"Large": 4, "Medium": 2, "Small": 2}, 7),
        ("F008", {"Large": 5, "Medium": 4, "Small": 2}, 7),
    ],
)
def test_real_factor_files(factor, expected_counts, expected_mag):
    """The shipped factor files parse and produce the expected ROC magnitude."""
    md = open(f"data/knowledge/factors/{factor}.md", encoding="utf-8").read()
    assert count_example_tiers(md) == expected_counts
    assert roc_magnitude(md, SHIPPED_BANDS[factor]) == expected_mag


def test_all_factor_files_produce_in_range_magnitude():
    """Every shipped factor yields an integer magnitude in [0, 10]."""
    for i in range(1, 9):
        factor = f"F{i:03d}"
        md = open(f"data/knowledge/factors/{factor}.md", encoding="utf-8").read()
        mag = roc_magnitude(md, SHIPPED_BANDS[factor])
        assert mag is not None and 0 <= mag <= 10


def test_tier_midpoints_read_from_json_bands():
    """Tier midpoint = centre of the configured band, (min+max)/2."""
    bands = {"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}
    mids = tier_midpoints_from_bands(bands)
    assert mids == {"Small": 2.0, "Medium": 5.0, "Large": 8.5}


def test_retuned_band_changes_roc_magnitude():
    """Retuning a band in config moves the ROC magnitude (the configured band sets the midpoint)."""
    counts = {"Large": 9, "Medium": 1, "Small": 0}  # Large ranks first
    # Large band 7-10 (centre 8.5) vs a widened band 5-10 (centre 7.5) must differ.
    hi = roc_magnitude_from_counts(
        counts, {"Large": {"min": 7, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}
    )
    lo = roc_magnitude_from_counts(
        counts, {"Large": {"min": 5, "max": 10}, "Medium": {"min": 4, "max": 6}, "Small": {"min": 1, "max": 3}}
    )
    assert hi is not None and lo is not None and hi > lo
