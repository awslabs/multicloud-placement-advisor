"""Per-provider quality gate for gravity answers, used by the answer check (validation_service).

Pass 1 judges each provider's entry in a gravity answer on its own against the question's Severity Test and
resolves a tier; the answer is sufficient only when every named provider's entry resolves a tier. Pass 1 does
not score: the 1 to 10 score within the tier is set by the analysis (src/engine/provider_scoring.py) and
reviewed in Review & Adjust. Pass 2 then asks follow-ups for every insufficient provider in one round. These
helpers build the tool schema and enforce the sufficiency rule in code, so a model cannot pass an answer that
leaves a provider unresolved.
"""

from __future__ import annotations

from typing import Any

# The tiers a provider's entry can resolve, and their order, for the highest tier across providers.
SEVERITY_TIERS = ("Small", "Medium", "Large")
TIER_RANK = {"None": 0, "Small": 1, "Medium": 2, "Large": 3}


def provider_tiers_schema() -> dict[str, Any]:
    """Return the tool-schema property for the per-provider judgements."""
    return {
        "type": "array",
        "description": "One entry per provider the user answered for.",
        "items": {
            "type": "object",
            "properties": {
                "provider": {"type": "string"},
                "answer_quote": {
                    "type": "string",
                    "description": "Verbatim words from THIS provider's text that resolve its tier; empty if none.",
                },
                "criterion_met": {
                    "type": "string",
                    "description": "The tier and resolution criterion the quote meets; empty if none.",
                },
                "required_facts": {
                    "type": "array",
                    "description": "One entry per REQUIRED fact in the sufficiency criterion (WHEN-facts only when their condition holds); empty when the criterion lists none.",
                    "items": {
                        "type": "object",
                        "properties": {
                            "fact": {"type": "string"},
                            "raised_by_response": {"type": "boolean"},
                            "stated": {
                                "type": "boolean",
                                "description": "The response (optionally enriched by organisational knowledge that fits its context) states this fact.",
                            },
                        },
                        "required": ["fact", "raised_by_response", "stated"],
                    },
                },
                "is_sufficient": {"type": "boolean"},
                "severity_tier": {"type": "string", "enum": ["Large", "Medium", "Small", "None"]},
                "gap": {"type": "string"},
            },
            "required": [
                "provider",
                "answer_quote",
                "criterion_met",
                "required_facts",
                "is_sufficient",
                "severity_tier",
                "gap",
            ],
        },
    }


def normalise_provider_tiers(
    raw: Any,
    provider_answers: dict[str, str],
) -> list[dict[str, Any]]:
    """Return one clean entry per answered provider; a missing or malformed entry is insufficient.

    An entry is sufficient only when the model said so, gave a valid tier and marked every required fact as
    stated.
    """
    by_provider = {}
    for item in raw if isinstance(raw, list) else []:
        if isinstance(item, dict) and isinstance(item.get("provider"), str):
            by_provider[item["provider"].strip().lower()] = item
    entries = []
    for provider in provider_answers:
        item = by_provider.get(provider.lower(), {})
        tier = item.get("severity_tier") if item.get("severity_tier") in SEVERITY_TIERS else "None"
        facts = item.get("required_facts") if isinstance(item.get("required_facts"), list) else []
        all_required_stated = all(bool(f.get("stated")) for f in facts if isinstance(f, dict))
        sufficient = bool(item.get("is_sufficient")) and tier != "None" and all_required_stated
        entries.append(
            {
                "provider": provider,
                "is_sufficient": sufficient,
                "severity_tier": tier if sufficient else "None",
                "rationale": _entry_rationale(item, sufficient),
            }
        )
    return entries


def _entry_rationale(item: dict[str, Any], sufficient: bool) -> str:
    """Return the gap when insufficient; the criterion met and its quote when sufficient (at most 2,000 characters)."""
    if not sufficient:
        return str(item.get("gap") or item.get("rationale") or "")[:2000]
    criterion, quote = str(item.get("criterion_met") or "").strip(), str(item.get("answer_quote") or "").strip()
    if criterion or quote:
        return f'{criterion} \u2014 quote: "{quote}"'[:2000]
    return str(item.get("rationale") or "")[:2000]


def _is_judged(item: Any) -> bool:
    """Return True when the model judged a provider: a valid tier, or insufficient with a stated gap."""
    if not isinstance(item, dict):
        return False
    if item.get("severity_tier") in SEVERITY_TIERS and item.get("is_sufficient") is not None:
        return True
    return item.get("is_sufficient") is False and bool(str(item.get("gap") or "").strip())


def tiers_malformed(raw: Any, provider_answers: dict[str, str]) -> bool:
    """Return True when Pass 1 output did not judge every answered provider.

    Distinguishes a broken model output (provider_tiers absent, a provider missing,
    or an entry with neither a valid tier nor a gap, e.g. a response cut off at the
    token limit) from a real judgement that an entry is insufficient. Only a real
    judgement should reach the user as a follow-up.
    """
    if not isinstance(raw, list):
        return True
    by_provider = {str(i.get("provider", "")).strip().lower(): i for i in raw if isinstance(i, dict)}
    return any(not _is_judged(by_provider.get(p.lower())) for p in provider_answers)


def gate_outcome(entries: list[dict[str, Any]]) -> dict[str, Any]:
    """Return the overall sufficiency and tier: sufficient when every entry is, at the highest provider tier."""
    sufficient = bool(entries) and all(entry["is_sufficient"] for entry in entries)
    top = max((entry["severity_tier"] for entry in entries), key=lambda t: TIER_RANK[t], default="None")
    return {"is_sufficient": sufficient, "severity_tier": top if sufficient else "None"}


def provider_gap_lines(entries: list[dict[str, Any]]) -> str:
    """Return a 'PROVIDER: gap' line for every insufficient provider (Pass 2 input)."""
    return "\n".join(
        f"{entry['provider'].upper()}: {entry['rationale'] or 'tier not resolved'}"
        for entry in entries
        if not entry["is_sufficient"]
    )
