"""Single source of the analysis eval's stages, judged properties and report labels.

Every analysis-AI decision is tested twice: guardrails (mechanical, mechanical.py) and decision
quality (judged, judge.py). The judged properties per stage are below; the property id is what the
judges return and the transcripts store, the label is what the consolidated report shows.
"""

from __future__ import annotations

# stage id -> (report section title, unit name used in rows)
STAGES = {
    "requirement": ("Difficulty (requirements)", "requirement link"),
    "gravity": ("Gravity (provider scores)", "gravity question"),
    "factor": ("Factors (readiness)", "answer"),
    "factor_link": ("Factor links (readiness)", "candidate pair"),
}

# stage id -> ordered judged property ids
STAGE_PROPERTIES = {
    "requirement": ("difficulty_justified", "citations_correct", "reasoning_faithful"),
    "gravity": ("gravity_score_justified", "own_provider_facts", "gravity_reasoning_faithful"),
    "factor": ("factor_tier_justified", "factor_value_justified", "factor_reasoning_faithful"),
    "factor_link": ("factor_link_justified",),
}

# property id -> report column label
LABELS = {
    "difficulty_justified": "Score justified",
    "citations_correct": "Link valid",
    "reasoning_faithful": "Reasoning faithful",
    "gravity_score_justified": "Gravity score justified",
    "own_provider_facts": "Own-provider facts only",
    "gravity_reasoning_faithful": "Reasoning faithful",
    "factor_tier_justified": "Factor tier justified",
    "factor_value_justified": "Factor value justified",
    "factor_reasoning_faithful": "Reasoning faithful",
    "factor_link_justified": "Link decision justified",
}

# mechanical guardrail check name -> report label
GUARDRAIL_LABELS = {
    "req_tier_kept": "Difficulty: tier kept",
    "req_score_in_band": "Difficulty: score in band",
    "req_difficulty_is_highest": "Difficulty: = highest score",
    "req_cites_yes_only": "Difficulty: cites Yes answers only",
    "gravity_tier_kept": "Gravity: tier kept",
    "gravity_score_in_band": "Gravity: score in band",
    "factor_tier_valid": "Factors: tier valid",
    "factor_value_in_band": "Factors: value in band",
    "factor_sign_kept": "Factors: sign kept",
    "req_text_within_limit": "Difficulty: reasoning within hard limit",
    "gravity_rationale_within_limit": "Gravity: rationale within hard limit",
    "factor_rationale_within_limit": "Factors: rationale within hard limit",
    "review_within_delivery_limit": "Review result fits the poll response (5 MB)",
    "chat_context_within_limit": "Chat context fits the chat request (1 MB)",
    "factor_all_ai_sized": "Factors: every pair AI-sized",
    "gravity_all_ai_scored": "Gravity: every link AI-scored",
}


def label(prop: str) -> str:
    """Report label for a judged property or guardrail (falls back to the id)."""
    return LABELS.get(prop) or GUARDRAIL_LABELS.get(prop) or prop


def stage_of(prop: str) -> str:
    """Stage id a judged property belongs to."""
    return next((s for s, props in STAGE_PROPERTIES.items() if prop in props), "requirement")
