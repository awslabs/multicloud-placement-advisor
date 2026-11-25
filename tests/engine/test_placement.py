"""Tests for placement.place — the model's stated low/middle/high bounds its in-band score."""

from src.engine.placement import place, placement_range

LARGE = {"min": 7, "max": 10}
SMALL2 = {"min": 1, "max": 2}


def test_placements_are_overlapping_thirds_not_the_band_ends():
    assert placement_range(LARGE, "low") == (7, 8) and placement_range(LARGE, "high") == (9, 10)
    assert placement_range(LARGE, "middle") == (8, 9)
    assert place(10, LARGE, "low") == (8, True) and place(9, LARGE, "high") == (9, False)
    assert placement_range({"min": 4, "max": 6}, "high") == (6, 6)
    assert placement_range({"min": 4, "max": 6}, "middle") == (5, 5)


def test_narrow_bands_pin_low_and_high_and_allow_either_for_middle():
    assert placement_range(SMALL2, "low") == (1, 1) and placement_range(SMALL2, "high") == (2, 2)
    assert placement_range(SMALL2, "middle") == (1, 2)


def test_missing_or_unknown_placement_only_keeps_the_band():
    assert place(9, LARGE, None) == (9, False)
    assert place(9, LARGE, "top") == (9, False)
