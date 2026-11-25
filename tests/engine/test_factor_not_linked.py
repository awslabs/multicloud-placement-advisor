"""A factor candidate the factor stage did not link contributes nothing, carries its reason, and a user can link it."""

from src.engine.calculator import NOT_LINKED_SOURCE, _contribution_tier, _resolve_factor_impact

BANDS = {"Small": {"min": 1, "max": 3}, "Medium": {"min": 4, "max": 6}, "Large": {"min": 7, "max": 10}}


def test_not_linked_yes_contributes_nothing():
    impact, source = _resolve_factor_impact(
        sign=-1, is_yes=True, ai_contribution={"not_linked": True, "rationale": "r"}, roc_magnitude=10
    )
    assert (impact, source) == (0.0, NOT_LINKED_SOURCE)
    assert _contribution_tier(source, impact, {"not_linked": True}, BANDS) == "None"


def test_user_override_relinks_a_not_linked_pair():
    impact, source = _resolve_factor_impact(
        sign=-1, is_yes=True, ai_contribution={"not_linked": True, "override": True, "value": 5}, roc_magnitude=10
    )
    assert (impact, source) == (-5.0, "user")


def test_unvalidated_yes_still_roc_even_if_marked():
    impact, source = _resolve_factor_impact(
        sign=-1, is_yes=True, ai_contribution=None, roc_magnitude=10, unvalidated_magnitude=4, unvalidated=True
    )
    assert (impact, source) == (-4.0, "roc_unvalidated")


def _all_questions():
    import json

    d = json.load(open("data/questions.json"))
    out = list(d.get("workloadContextQuestions", []))
    for g in d.get("decisionPointQuestions", {}).values():
        out.extend(g)
    return out


def test_an_ai_sized_pair_surfaces_its_link_rationale_and_others_do_not():
    import json

    from src.engine.calculator import calculate_factor_assessments

    factors = json.load(open("data/factors.json"))["factors"]
    questions = [q for q in _all_questions() if q["id"] == "WCQ001"]
    responses = [
        {
            "question_id": "WCQ001",
            "answer": True,
            "workload_answer": "Details about the stack.",
            "severity_tier": "Large",
        }
    ]

    def entry(ai_values):
        out = calculate_factor_assessments(questions, responses, factors, factor_contributions=ai_values)
        f001 = next(a for a in out if a.factor_id == "F001") if not isinstance(out, dict) else out["F001"]
        cqs = f001.contributing_questions if hasattr(f001, "contributing_questions") else f001["contributing_questions"]
        return next(c for c in cqs if c["question_id"] == "WCQ001")

    mapped = list(questions[0]["affectedFactors"])

    def vals(extra):
        return {"WCQ001": {f: {"tier": "Large", "value": 8, **extra} for f in mapped}}

    ai = entry(vals({"rationale": "Sizing.", "link_rationale": "Why linked."}))
    assert ai["source"] == "ai" and ai["link_rationale"] == "Why linked."
    user = entry(vals({"override": True, "link_rationale": "Why linked."}))
    assert user["source"] == "user" and "link_rationale" not in user
