"""Property-based tests for mathematical invariants in the scoring engine.

What is being tested:
    Mathematical invariants that must hold for all valid inputs: the difficulty
    penalty always reduces (never increases) scores, normalisation always
    produces values in [0, 100], every provider's gravity total from the real gravity
    extractor lies between 0 and its maximum possible value, and priority-weighted
    averages are internally consistent. Also
    tests monotonicity: higher difficulty must produce equal or lower scores.

Why these tests exist:
    Parametrised and golden-file tests verify specific known inputs. Property
    tests verify the formulas are correct for any input within valid ranges,
    catching edge cases humans don't think to test: division by zero at extreme
    priorities, negative scores from floating-point drift, normalisation
    overflow at extreme factor adjustments, or gravity outside its range for
    out-of-scale user scores.

How the tests work:
    Hypothesis generates random valid inputs within declared strategy ranges
    (scores 0–100, difficulties 1–10, priorities 1–5, factor adjustments
    ±200). Most tests compute their formula locally (without importing private
    internals) and assert the invariant; the normalisation test uses the bounds
    from compute_driver_bounds, and the gravity test calls
    extract_comprehensive_gravity and max_possible_gravity with the real questions.  deadline=None
    allows slow runs without Hypothesis timing out.  Real model_config is
    loaded via the session fixture for bounds/divisor/exponent values.

What is NOT covered:
    - Composition of formulas (whether factor→driver→overall flows correctly;
      covered by e2e tests)
    - Specific regression values (covered by unit tests and the golden scenario scores)
    - Formulas that depend on config data structures (synergy activation)
    - Gravity scores from the AI or ROC (the gravity test gives every link a user score)
"""

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from src.engine.calculator import compute_driver_bounds
from src.engine.gravity_extractor import extract_comprehensive_gravity, max_possible_gravity

# ---------------------------------------------------------------------------
# Helpers: reproduce engine formulas without importing private internals
# ---------------------------------------------------------------------------


def difficulty_penalty(score: float, difficulty: int, divisor: float) -> float:
    """Reproduce: score * (1 / (1 + difficulty / divisor)).

    The penalty fraction is always in (0, 1] for positive divisor and
    difficulty >= 1, so the result is always <= score and >= 0.
    """
    return score * (1.0 / (1.0 + difficulty / divisor))


def normalise_score(factor_adjustment: float, driver_min: float, driver_max: float) -> float:
    """Reproduce the linear value function from calculate_driver_assessments.

    Maps a raw factor_adjustment to [0, 100] using the driver's theoretical
    bounds. Positive adjustments scale from 50→100, negative from 50→0.
    The clamp ensures the output never escapes [0, 100].
    """
    if factor_adjustment >= 0:
        base = 50.0 + (factor_adjustment / max(driver_max, 1.0)) * 50.0
    else:
        base = 50.0 + (factor_adjustment / max(abs(driver_min), 1.0)) * 50.0
    return max(0.0, min(100.0, base))


def overall_score(
    driver_scores: list[float],
    priorities: list[int],
    exponent: float,
) -> float:
    """Reproduce weighted average from calculate_overall_alignment.

    Each driver's weight is (priority/5)^exponent. The exponent controls how
    aggressively higher priorities dominate the average.
    """
    total_weighted = 0.0
    total_weight = 0.0
    for score, priority in zip(driver_scores, priorities, strict=False):
        weight = (priority / 5.0) ** exponent
        total_weighted += score * weight
        total_weight += weight
    return total_weighted / total_weight if total_weight > 0 else 0.0


# ---------------------------------------------------------------------------
# Strategies: define the valid input domains for each formula parameter
# ---------------------------------------------------------------------------

score_0_100 = st.floats(min_value=0.0, max_value=100.0, allow_nan=False)
difficulty_1_10 = st.integers(
    min_value=1, max_value=10
)  # requirement difficulty 1-10 (0, no requirement, has no penalty)
priority_1_5 = st.integers(min_value=1, max_value=5)  # the priorityRange in drivers.json
# Exceeds any real bounds
factor_adj = st.floats(min_value=-200.0, max_value=200.0, allow_nan=False)


# ---------------------------------------------------------------------------
# Property tests
# ---------------------------------------------------------------------------


@pytest.mark.property
@settings(deadline=None)
@given(score=score_0_100, difficulty=difficulty_1_10)
def test_difficulty_penalty_always_reduces_score(score, difficulty):
    """For any score in [0,100] and difficulty in [1,10], result <= score and result >= 0."""
    # Invariant: the penalty fraction 1/(1+d/divisor) is always in (0, 1],
    # so multiplying by score can only reduce it or leave it unchanged.
    result = difficulty_penalty(score, difficulty, divisor=15)
    # Allow tiny float tolerance for <= comparison.
    assert result <= score + 1e-9, f"penalty increased score: {result} > {score}"
    # Non-negativity: score >= 0 and fraction > 0 → result >= 0.
    assert result >= 0.0, f"penalty produced negative: {result}"


@pytest.mark.property
@settings(deadline=None)
@given(score=score_0_100, d1=difficulty_1_10, d2=difficulty_1_10)
def test_difficulty_penalty_monotonic_in_difficulty(score, d1, d2):
    """Higher difficulty must produce equal or lower result for the same score."""
    # Monotonicity invariant: if d1 < d2, then penalty(score, d1) >= penalty(score, d2).
    # This ensures that increasing difficulty always makes things harder, never easier.
    r1 = difficulty_penalty(score, d1, divisor=15)
    r2 = difficulty_penalty(score, d2, divisor=15)
    if d1 < d2:
        assert r1 >= r2 - 1e-9, f"d={d1} gave {r1}, d={d2} gave {r2}"
    elif d1 > d2:
        assert r2 >= r1 - 1e-9, f"d={d2} gave {r2}, d={d1} gave {r1}"
    else:
        assert abs(r1 - r2) < 1e-9


@pytest.mark.property
@settings(deadline=None)
@given(adj=factor_adj, driver_idx=st.integers(min_value=0, max_value=4))
def test_normalisation_always_bounded_0_100(adj, driver_idx, drivers_data, all_questions, synergies_data, factors_data):
    """For any factor_adjustment with the real driver bounds, normalised score is in [0, 100]."""
    # Uses the bounds the engine computes from the configuration in data/ (compute_driver_bounds), the
    # production values. The factor_adj strategy can exceed them to stress the clamp: the formula must
    # never produce values outside [0, 100].
    driver_ids = ["DRV001", "DRV002", "DRV003", "DRV004", "DRV005"]
    did = driver_ids[driver_idx]
    bounds = compute_driver_bounds(
        drivers_data["drivers"], all_questions, synergies_data["synergies"], factors_data["factors"]
    )[did]
    result = normalise_score(adj, bounds["min"], bounds["max"])
    assert 0.0 <= result <= 100.0, f"normalised {result} out of bounds for adj={adj}"


@pytest.mark.property
@settings(deadline=None)
@given(
    scores=st.lists(score_0_100, min_size=5, max_size=5),
    priorities=st.lists(priority_1_5, min_size=5, max_size=5),
)
def test_overall_score_bounded_0_100(scores, priorities, model_config_data):
    """For any driver scores in [0,100] and priorities in [1,5], overall is in [0, 100]."""
    # The weighted average of values in [0,100] must itself be in [0,100].
    # Uses the real priority_exponent from model_config to test actual weighting.
    exponent = model_config_data["driver_assessment"]["priority_exponent"]
    result = overall_score(scores, priorities, exponent)
    assert 0.0 <= result <= 100.0 + 1e-9, f"overall {result} out of bounds"


PLATFORMS = ["aws", "azure", "gcp"]


@st.composite
def gravity_answers(draw, questions):
    """Draw Yes/No answers to the given gravity questions, each Yes naming a subset of PLATFORMS, plus a
    user score for every named (question, provider) link. User scores cover values outside the 0-10 scale."""
    responses, overrides = [], {}
    for question in questions:
        named = draw(st.lists(st.sampled_from(PLATFORMS), unique=True, max_size=len(PLATFORMS)))
        responses.append(
            {
                "question_id": question["id"],
                "answer": bool(named),
                "provider_answers": {provider: "Uses this provider." for provider in named},
            }
        )
        for provider in named:
            overrides[(question["id"], provider)] = {
                "score": draw(st.floats(min_value=-5, max_value=15)),
                "rationale": "user score",
            }
    return responses, overrides


@pytest.mark.property
@settings(deadline=None, max_examples=50)
@given(data=st.data(), priorities=st.lists(priority_1_5, min_size=5, max_size=5))
def test_gravity_totals_lie_between_zero_and_the_maximum_possible(
    data, priorities, all_questions, drivers_data, model_config_data
):
    """For any answers to the real gravity questions (normal and inverted), any priorities and any user scores,
    every provider's total gravity is the sum of its driver scores and lies in [0, max_possible_gravity]."""
    # A user score is clamped to [0, top of the tier bands] and a link scored 0 is dropped, so every point
    # is score x positive weight x scale >= 0; the maximum assumes every link scored the top of the scale.
    gravity_questions = [q for q in all_questions if q.get("providerGravity", {}).get("extracts_provider")]
    responses, overrides = data.draw(gravity_answers(gravity_questions))
    driver_priorities = dict(zip(["DRV001", "DRV002", "DRV003", "DRV004", "DRV005"], priorities, strict=False))
    gravity = extract_comprehensive_gravity(
        responses,
        all_questions,
        driver_priorities,
        drivers_data["drivers"],
        model_config_data,
        target_platforms=PLATFORMS,
        gravity_overrides=overrides,
    )
    ceiling = max_possible_gravity(responses, all_questions, driver_priorities, model_config_data, PLATFORMS)
    for provider, bucket in gravity.items():
        total = bucket["total_gravity"]
        assert total == pytest.approx(sum(d["score"] for d in bucket["gravity_by_driver"].values()))
        assert -1e-9 <= total <= ceiling + 1e-9, f"{provider} total {total} outside [0, {ceiling}]"


@pytest.mark.property
@settings(deadline=None)
@given(
    priorities=st.lists(priority_1_5, min_size=5, max_size=5),
    scores=st.lists(score_0_100, min_size=5, max_size=5),
)
def test_priority_weight_sums_to_consistent_total(priorities, scores, model_config_data):
    """Verify the overall_score helper is consistent with manual weighted average.

    This is a self-consistency check: the reproduced formula must produce
    the same result as an inline manual calculation.  Inconsistency here
    would mean our property tests are testing the wrong formula.
    """
    exponent = model_config_data["driver_assessment"]["priority_exponent"]
    # Manual calculation: the same maths, a different code path.
    total_weighted = 0.0
    total_weight = 0.0
    for score, priority in zip(scores, priorities, strict=False):
        w = (priority / 5.0) ** exponent
        total_weighted += score * w
        total_weight += w

    expected = total_weighted / total_weight if total_weight > 0 else 0.0
    result = overall_score(scores, priorities, exponent)
    assert abs(result - expected) < 1e-9, f"inconsistent: {result} != {expected}"
