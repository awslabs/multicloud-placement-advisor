"""Gravity extraction from question responses.

Identifies provider-specific dependencies from assessment answers and converts
them into weighted gravity per provider per driver (weighted additive value method).
Entry points: ``extract_comprehensive_gravity`` and ``max_possible_gravity``, both
called by provider_analyzer:

    link           = score x (driver priority / sum of all priorities)
    provider total = sum of links x gravity.scale

``score`` (1-10; a user score of 0 removes the link) says how strongly an answer ties the workload to a provider,
judged against the question's Severity Test. It comes, in order of precedence,
from a user override (Review & Adjust), or the analysis AI's per-provider score inside the
provider's Pass 1 tier (provider_scoring.py); a link Pass 1 did not validate is scored by ROC from
the question's authored tier examples (src/engine/unvalidated.py). There is no static number: a
validated link without an AI score fails the analysis. Links come from the providers the user named
(``provider_answers``). Requirement difficulty does not affect gravity; it stays
in readiness. Inverted (concentration-risk) questions send the link to the other
candidate providers.
"""

import logging
import re
from dataclasses import dataclass
from typing import Any

from src.engine import answers
from src.engine.ai_failure import CONFIG, CONTENT, AnalysisFailed, Cause
from src.engine.unvalidated import RocResult, provider_tier, question_roc

logger = logging.getLogger(__name__)


# ── Constants ──

TARGET_PROVIDER_ID_PATTERN = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
MAX_TARGET_PROVIDERS = 10

MIN_SCORE = 0
# The gravity scale is 1 to 10 at most: the AI prompts, the scoring tool schema and the API are written for it.
# The configured gravity.tier_bands set where it actually tops out (their Large max, at most SCALE_MAX).
SCALE_MAX = 10

_PROVIDER_REFERENCE_ALIASES = {
    "amazon": "aws",
    "amazon web services": "aws",
    "aws": "aws",
    "azure": "azure",
    "microsoft": "azure",
    "microsoft azure": "azure",
    "gcp": "gcp",
    "google": "gcp",
    "google cloud": "gcp",
    "google cloud platform": "gcp",
    "on-prem": "on-premises",
    "on premises": "on-premises",
    "on-premises": "on-premises",
}


# ── Provider reference helpers ──


def _normalize_provider_reference(value: str) -> str:
    raw = " ".join(value.strip().lower().split())
    alias_key = re.sub(r"[^a-z0-9]+", " ", raw).strip()
    alias = _PROVIDER_REFERENCE_ALIASES.get(raw) or _PROVIDER_REFERENCE_ALIASES.get(alias_key)
    if alias:
        return alias
    normalized = re.sub(r"[^a-z0-9]+", "-", raw).strip("-")
    return re.sub(r"-+", "-", normalized)


# ── Target platform validation ──


def _require_target_platforms(
    target_platforms: list[str] | None,
) -> list[str]:
    """Return the target providers, raising ValueError unless there are 2 to MAX_TARGET_PROVIDERS valid, distinct ids."""
    if not target_platforms:
        raise ValueError("target_platforms must contain at least two distinct providers")
    candidates = list(target_platforms)
    if len(candidates) > MAX_TARGET_PROVIDERS:
        raise ValueError(f"target_platforms supports at most {MAX_TARGET_PROVIDERS} providers")
    if len(candidates) != len(set(candidates)):
        raise ValueError("target_platforms must not contain duplicates")
    invalid = [
        provider
        for provider in candidates
        if not isinstance(provider, str)
        or not TARGET_PROVIDER_ID_PATTERN.fullmatch(provider)
        or _normalize_provider_reference(provider) != provider
    ]
    if invalid:
        raise ValueError(f"invalid target platform identifiers: {', '.join(sorted(map(str, invalid)))}")
    if len(candidates) < 2:
        raise ValueError("target_platforms must contain at least two distinct providers")
    return candidates


def recognised_providers(target_platforms: list[str], current_provider: str | None = None) -> set:
    """Return the providers an answer can create gravity for: the targets and the current provider.

    Both come from Workload Context. The current provider is included even when it is not a
    target (built-in or custom): its answers are not ranked, but its leaving-cost gravity feeds
    migration complexity. "none" (no current provider) adds nothing.
    """
    recognised = set(target_platforms)
    current = _normalize_provider_reference(current_provider) if current_provider else ""
    if current and current != "none":
        recognised.add(current)
    return recognised


# ── Gravity point accumulator ──


def _add_gravity_point(
    provider_gravity: dict,
    provider: str,
    driver_id: str,
    drivers: list[dict],
    weighted_gravity: float,
    q_id: str,
    question: dict,
    rationale: str,
    priority: int,
    *,
    weighting_source: str,
    rationale_source: str,
    formula: str = "",
    requirement_ids: list[str] | None = None,
    score_info: dict[str, Any] | None = None,
):
    """Add a single gravity point to a provider's driver bucket.

    ``score_info`` (score, tier, score_source, score_rationale) is copied onto the source record for the UI
    and report.
    """
    if provider not in provider_gravity:
        provider_gravity[provider] = {
            "total_gravity": 0.0,
            "gravity_by_driver": {},
            "gravity_sources": [],
            "unmet_constraints": [],
        }
    if driver_id not in provider_gravity[provider]["gravity_by_driver"]:
        driver_obj = next((d for d in drivers if d["id"] == driver_id), None)
        provider_gravity[provider]["gravity_by_driver"][driver_id] = {
            "score": 0.0,
            "sources": [],
            "driver_name": driver_obj["name"] if driver_obj else driver_id,
        }

    provider_gravity[provider]["gravity_by_driver"][driver_id]["score"] += weighted_gravity
    provider_gravity[provider]["gravity_by_driver"][driver_id]["sources"].append(
        {
            "question_id": q_id,
            "question_text": question["text"][:80],
            "short_label": question.get("shortLabel", q_id),
            "rationale": rationale,
            "weighted_gravity": weighted_gravity,
            "priority": priority,
            "formula": formula,
            "weighting_source": weighting_source,
            "rationale_source": rationale_source,
            "requirement_ids": list(requirement_ids or []),
            **(score_info or {}),
        }
    )
    provider_gravity[provider]["total_gravity"] += weighted_gravity

    logger.info(
        "provider_gravity_point provider=%s question_id=%s driver_id=%s priority=%d points=%.1f",
        provider,
        q_id,
        driver_id,
        priority,
        weighted_gravity,
    )


# ── Per-provider score ──


@dataclass(frozen=True)
class ScoreDecision:
    """The 1-10 score used for one (question, provider) link and where it came from."""

    score: float
    tier: str | None
    source: str  # user | ai_provider_score | roc_unvalidated
    rationale: str = ""


def _field(response: Any, name: str, default: Any = None) -> Any:
    """Read a field from a response object or dict."""
    if hasattr(response, name):
        return getattr(response, name)
    if isinstance(response, dict):
        return response.get(name, default)
    return default


def gravity_config(model_config: dict[str, Any] | None) -> dict[str, Any]:
    """Return the ``gravity`` section of the model configuration in use (``model_config.json``).

    A valid configuration always has the scale, the tier bands and the firm-lead threshold
    (``app/backend/app/config_validation.py`` requires them).

    Raises:
        ValueError: when the configuration has no gravity scale or tier bands.
    """
    section = (model_config or {}).get("gravity")
    if not isinstance(section, dict) or "scale" not in section or not section.get("tier_bands"):
        raise ValueError("model_config.json has no gravity scale and tier bands (gravity.scale, gravity.tier_bands)")
    return section


def tier_bands(model_config: dict[str, Any] | None) -> dict[str, dict[str, int]]:
    """Return the configured gravity tier bands (gravity.tier_bands).

    The AI scoring stage (provider_scoring) states and clamps to the same bands. Raises ValueError as
    ``gravity_config`` does.
    """
    return gravity_config(model_config)["tier_bands"]


def _tier_for_score(score: float, bands: dict[str, dict[str, int]]) -> str | None:
    """Return the tier whose band contains the score, if any."""
    for tier, band in bands.items():
        if band["min"] <= score <= band["max"]:
            return tier
    return None


def top_score(bands: dict[str, dict[str, int]]) -> int:
    """Return the top of the gravity scale: the highest band maximum (the configured Large band's max)."""
    return max(band["max"] for band in bands.values())


def _clamp_to_tier(score: float, tier: str | None, bands: dict[str, dict[str, int]]) -> float:
    """Clamp a score into its tier's band.

    A score without a known tier (a user score) is kept between 0 and the top of the configured bands.
    """
    band = bands.get(tier) if tier else None
    if band:
        return float(min(max(score, band["min"]), band["max"]))
    return float(min(max(score, MIN_SCORE), top_score(bands)))


def resolve_link_score(
    provider: str,
    response: Any,
    override: dict[str, Any] | None,
    context: "ScoreContext",
    ai_score: dict[str, Any] | None = None,
) -> ScoreDecision:
    """Decide the score for one (question, provider) link.

    Precedence: user override > analysis AI score (inside the Pass 1 tier) > ROC for a link Pass 1
    did not validate. There is no static number: a validated link without an AI score raises
    AnalysisFailed (``no_ai_score``), as does an unvalidated link whose question has no tiered
    constraints (``roc_unavailable``).
    """
    bands = context.bands
    if override is not None:
        score = _clamp_to_tier(float(override.get("score", 0)), None, bands)
        return ScoreDecision(score, _tier_for_score(score, bands), "user", str(override.get("rationale") or ""))
    if ai_score is not None:
        tier = ai_score.get("tier") if ai_score.get("tier") in bands else None
        score = _clamp_to_tier(float(ai_score.get("score", 0)), tier, bands)
        return ScoreDecision(
            score, tier or _tier_for_score(score, bands), "ai_provider_score", str(ai_score.get("rationale") or "")
        )
    question_id = str(_field(response, "question_id"))
    if provider_tier(response, provider, context.single_provider) is not None:
        logger.info(
            "resolve_link_score q=%s provider=%s decision=RAISE reason=validated_link_no_ai_score",
            question_id,
            provider,
        )
        raise AnalysisFailed(
            [
                Cause(
                    "provider_scoring",
                    "no_ai_score",
                    CONTENT,
                    "validated link without an AI score",
                    (f"{question_id}/{provider}",),
                )
            ]
        )
    if context.roc is None:
        logger.info("resolve_link_score q=%s provider=%s decision=RAISE reason=roc_unavailable", question_id, provider)
        raise AnalysisFailed(
            [
                Cause(
                    "provider_scoring",
                    "roc_unavailable",
                    CONFIG,
                    "question knowledge has no tiered constraints",
                    (question_id,),
                )
            ]
        )
    logger.info("resolve_link_score q=%s provider=%s decision=ROC (link not validated)", question_id, provider)
    return ScoreDecision(float(context.roc.score), context.roc.tier, "roc_unvalidated", context.roc.rationale)


@dataclass(frozen=True)
class ScoreContext:
    """Shared inputs for scoring the links of one answer."""

    bands: dict[str, dict[str, int]]
    roc: RocResult | None  # the question's ROC on the gravity bands (for unvalidated links)
    single_provider: bool


# ── Links ──


def _answer_providers(response: Any, recognized: set[str]) -> list[str]:
    """Return the recognised providers a Yes answer names: its ``provider_answers`` keys only (src/engine/answers.py)."""
    if not answers.is_yes(response):
        return []
    names = [_normalize_provider_reference(key) for key in answers.provider_answers(response)]
    return list(dict.fromkeys(name for name in names if name in recognized))


def _link_targets(
    providers: list[str],
    is_inverted: bool,
    candidates: list[str],
) -> list[tuple[str, str]]:
    """Return the (scored provider, target provider) pairs.

    Normal links go to each named provider. Inverted (concentration-risk) links
    take the named provider's score and send it to every other candidate.
    """
    if not is_inverted:
        return [(provider, provider) for provider in providers]
    others = [candidate for candidate in candidates if candidate not in providers]
    return [(provider, target) for provider in providers for target in others]


def _record_unmet_constraint(
    provider_gravity: dict,
    providers: list[str],
    candidates: list[str],
    q_id: str,
    question: dict,
) -> None:
    """Record an inverted question whose named provider has no alternative candidate."""
    for provider in providers:
        if provider in candidates:
            provider_gravity[provider]["unmet_constraints"].append(
                {
                    "question_id": q_id,
                    "question_text": question["text"][:80],
                    "short_label": question.get("shortLabel", q_id),
                    "rationale": (
                        f"Concentration risk names {provider.upper()}, but no "
                        "alternative eligible target is available"
                    ),
                }
            )


@dataclass(frozen=True)
class LinkContext:
    """Shared inputs for adding the gravity points of one link."""

    driver_priorities: dict[str, int]
    total_priority: int
    gravity_scale: float
    drivers: list[dict[str, Any]]


def _add_link(
    provider_gravity: dict,
    target: str,
    decision: ScoreDecision,
    question: dict[str, Any],
    context: LinkContext,
    scored_provider: str = "",
) -> None:
    """Add one gravity point per configured driver for a (question, provider) link.

    Each point is score x (driver priority / total priority) x gravity scale. Request validation gives every
    configured driver a priority (analysis_service._require_configured_driver_ids).

    ``scored_provider`` is the provider the answer names and the score belongs to;
    it differs from ``target`` only on inverted (concentration-risk) questions.
    """
    q_id = question["id"]
    affected = question["providerGravity"].get("affected_drivers", {})
    for driver_id, driver_config in affected.items():
        priority = context.driver_priorities[driver_id]
        weighted = decision.score * (priority / context.total_priority) * context.gravity_scale
        _add_gravity_point(
            provider_gravity,
            target,
            driver_id,
            context.drivers,
            weighted,
            q_id,
            question,
            driver_config,
            priority,
            formula=(
                f"score({decision.score:g}) × weight({priority}/{context.total_priority}) "
                f"× {context.gravity_scale:g} = {weighted:.1f}"
            ),
            weighting_source=decision.source,
            rationale_source="configuration",
            score_info={
                "score": decision.score,
                "tier": decision.tier,
                "score_source": decision.source,
                "score_rationale": decision.rationale,
                "scored_provider": scored_provider or target,
                "inverted": bool(question["providerGravity"].get("inverted", False)),
            },
        )
    provider_gravity[target]["gravity_sources"].append(
        {
            "question_id": q_id,
            "question_text": question["text"][:80],
            "short_label": question.get("shortLabel", q_id),
            "affected_drivers": list(affected.keys()),
        }
    )


# ── Main gravity extraction ──


def _empty_bucket() -> dict[str, Any]:
    return {"total_gravity": 0.0, "gravity_by_driver": {}, "gravity_sources": [], "unmet_constraints": []}


def extract_comprehensive_gravity(
    question_responses: list[Any],
    questions: list[dict[str, Any]],
    driver_priorities: dict[str, int],
    drivers: list[dict[str, Any]] = None,
    model_config: dict[str, Any] | None = None,
    target_platforms: list[str] | None = None,
    gravity_overrides: dict[tuple[str, str], dict[str, Any]] | None = None,
    ai_scores: dict[tuple[str, str], dict[str, Any]] | None = None,
    question_knowledge: dict[str, str] | None = None,
    current_provider: str | None = None,
) -> dict[str, dict[str, Any]]:
    """Extract provider gravity from every gravity question response.

    A question creates gravity only when its ``providerGravity.extracts_provider`` is set.

    Args:
        question_responses: User responses (objects or dicts): boolean ``answer``, ``provider_answers``
            for a Yes, optionally ``provider_tiers``, ``severity_tier``.
        questions: Question definitions with ``providerGravity`` metadata.
        driver_priorities: Customer driver priorities (on the configured priorityRange).
        drivers: Driver definitions, for driver names.
        model_config: Supplies ``gravity.scale`` and ``gravity.tier_bands``.
        target_platforms: Candidate providers (at least two).
        gravity_overrides: User scores from Review & Adjust, keyed by
            (question_id, named provider), each ``{score, rationale}``.
        ai_scores: Analysis AI scores (provider_scoring.py), same keys, each
            ``{score, tier, rationale}``.
        question_knowledge: question id -> knowledge markdown, for the ROC score of links Pass 1
            did not validate.
        current_provider: The workload's current provider from Workload Context. When it is not a
            target its answers still create gravity (for migration complexity's leaving cost).

    Raises:
        AnalysisFailed: a validated link has no AI score (no fallback number), or an unvalidated
            link's question has no tiered constraints to compute ROC from.

    Returns:
        {provider: {total_gravity, gravity_by_driver, gravity_sources, unmet_constraints}}
        for providers with any gravity or unmet constraint.
    """
    candidates = _require_target_platforms(target_platforms)
    recognized = recognised_providers(candidates, current_provider)
    # Buckets follow the target order, then the current provider, so every list built from them (rankings' risk
    # sources, considerations) comes out in the same order on every run; a set's order changes between processes.
    ordered = [*candidates, *sorted(recognized.difference(candidates))]
    provider_gravity: dict[str, dict] = {provider: _empty_bucket() for provider in ordered}
    link_context = LinkContext(
        driver_priorities=driver_priorities,
        total_priority=sum(driver_priorities.values()) or 1,
        gravity_scale=gravity_config(model_config)["scale"],
        drivers=drivers or [],
    )
    bands = tier_bands(model_config)
    questions_by_id = {question["id"]: question for question in questions}
    for response in question_responses:
        question = questions_by_id.get(_field(response, "question_id"))
        if not question or not question.get("providerGravity", {}).get("extracts_provider"):
            continue
        _apply_response(
            provider_gravity,
            response,
            question,
            _ResponseInputs(
                candidates,
                recognized,
                bands,
                gravity_overrides or {},
                link_context,
                ai_scores or {},
                question_roc((question_knowledge or {}).get(question["id"], ""), bands),
            ),
        )
    result = {p: d for p, d in provider_gravity.items() if d["gravity_by_driver"] or d["unmet_constraints"]}
    logger.info(
        "provider_gravity_complete providers=%d sources=%d",
        len(result),
        sum(len(d["gravity_sources"]) for d in result.values()),
    )
    return result


def max_possible_gravity(
    question_responses: list[Any],
    questions: list[dict[str, Any]],
    driver_priorities: dict[str, int],
    model_config: dict[str, Any] | None = None,
    target_platforms: list[str] | None = None,
    current_provider: str | None = None,
) -> float:
    """Return the largest gravity total any one provider could reach from the answered gravity questions.

    Each answered gravity question contributes the points a provider would get if
    every link it can send to that provider scored the top of the scale. Inverted
    questions that name several providers can send several links to one target,
    so their ceiling is multiplied by the number of named providers. The value is
    the same for every provider, so dividing by it rescales totals onto 0-100
    without changing their order (min-max normalisation with a theoretical
    minimum of 0).

    Args:
        question_responses: User responses, as passed to extract_comprehensive_gravity.
        questions: Question definitions with ``providerGravity`` metadata.
        driver_priorities: Customer driver priorities (on the configured priorityRange).
        model_config: Supplies ``gravity.scale`` and ``gravity.tier_bands``.
        target_platforms: Candidate providers (at least two).
        current_provider: The workload's current provider (see extract_comprehensive_gravity).

    Returns:
        The maximum possible total, or 0.0 when no gravity question created a link.
    """
    candidates = _require_target_platforms(target_platforms)
    recognized = recognised_providers(candidates, current_provider)
    top = top_score(tier_bands(model_config))
    scale = gravity_config(model_config)["scale"]
    total_priority = sum(driver_priorities.values()) or 1
    questions_by_id = {question["id"]: question for question in questions}
    ceiling = 0.0
    for response in question_responses:
        question = questions_by_id.get(_field(response, "question_id"))
        if not question or not question.get("providerGravity", {}).get("extracts_provider"):
            continue
        links = _links_per_target(response, question, candidates, recognized)
        weight = (
            sum(driver_priorities[driver_id] for driver_id in question["providerGravity"].get("affected_drivers", {}))
            / total_priority
        )
        ceiling += top * weight * scale * links
    return ceiling


def _links_per_target(response: Any, question: dict[str, Any], candidates: list[str], recognized: set) -> int:
    """Return the most links one answer can send to a single provider (0 when it creates none)."""
    providers = _answer_providers(response, recognized)
    is_inverted = bool(question["providerGravity"].get("inverted", False))
    if not providers or not _link_targets(providers, is_inverted, candidates):
        return 0
    return len(providers) if is_inverted else 1


@dataclass(frozen=True)
class _ResponseInputs:
    candidates: list[str]
    recognized: set
    bands: dict[str, dict[str, int]]
    overrides: dict[tuple[str, str], dict[str, Any]]
    links: LinkContext
    ai_scores: dict[tuple[str, str], dict[str, Any]]
    roc: RocResult | None


def _apply_response(provider_gravity: dict, response: Any, question: dict, inputs: _ResponseInputs) -> None:
    """Score and add every link created by one answer."""
    providers = _answer_providers(response, inputs.recognized)
    if not providers:
        return
    is_inverted = bool(question["providerGravity"].get("inverted", False))
    targets = _link_targets(providers, is_inverted, inputs.candidates)
    if is_inverted and not targets:
        _record_unmet_constraint(provider_gravity, providers, inputs.candidates, question["id"], question)
        return
    score_context = ScoreContext(inputs.bands, inputs.roc, single_provider=len(providers) == 1)
    for named, target in targets:
        key = (question["id"], named)
        decision = resolve_link_score(
            named, response, inputs.overrides.get(key), score_context, ai_score=inputs.ai_scores.get(key)
        )
        if decision.score <= 0:
            continue  # a user score of 0 removes this link
        _add_link(provider_gravity, target, decision, question, inputs.links, scored_provider=named)
