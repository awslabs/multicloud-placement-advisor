/* The record of what the AI said and what the user changed in Review & Adjust (the saved review_edits).

   Entry points: editsToWire builds the saved record from Review's edit state; applySavedEdits puts a saved
   record back on top of an analysis.

   Rules:
   - Only real overrides are saved: an entry the user changed (link, tier, score/value or rationale) or an
     unvalidated value the user decided on. Untouched values come from the analysis, so they are not saved.
   - Each saved entry keeps the user's version and the AI's original (tier, score/value, rationale; for a
     requirement link also the AI's quote and condition), so it can always be shown as "AI said ...".
   - Re-applying saved edits on a new analysis (upload, re-analysis): the user's version wins; the AI fields
     are what the new analysis said. */

import type { ReviewEditsWire, Tier } from '../types/contracts';
import type { UnvalidatedResolution } from './unvalidated';
import type { GravityEdit } from '../components/ProviderGravityReview';

type UnvalidatedFields = { unvalidated?: boolean; resolution?: UnvalidatedResolution };
/** A factor contribution in Review: the sign is the authored direction; aiRationale is what the user saw first. */
export type FactorEdit = {
  tier: Tier; value: number; aiTier: Tier; aiValue: number; sign: number; source: string;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any -- the ROC breakdown shape is read as-is by the UI
  rationale?: string; aiRationale: string; roc?: any;
  /** Why the analysis linked this pair (its link decision); shown as the link assessment. */
  linkRationale?: string;
} & UnvalidatedFields;
/** A (question, requirement) link in Review, with the AI's original and its evidence. */
export type ReqQEdit = {
  tier: Tier; score: number; aiTier: Tier; aiScore: number; linked: boolean; rationale: string; aiLinked: boolean;
  aiRationale?: string; aiQuote?: string; aiCondition?: string;
} & UnvalidatedFields;

/** Whether two texts are equal once trimmed (a missing text counts as empty). */
const same = (a: string | undefined, b: string | undefined): boolean => (a ?? '').trim() === (b ?? '').trim();
/** A rationale counts as changed only when there is an AI original to differ from (a link the user added has none). */
const rationaleChanged = (rationale: string | undefined, aiRationale: string | undefined): boolean =>
  aiRationale !== undefined && !same(rationale, aiRationale);

/** True when the user changed this factor contribution, or decided on an unvalidated value. */
export const isFactorOverride = (e: FactorEdit): boolean =>
  e.tier !== e.aiTier || e.value !== e.aiValue || rationaleChanged(e.rationale, e.aiRationale) || Boolean(e.resolution);

/** True when the user added, removed or changed this link, or decided on an unvalidated value. */
export const isRequirementOverride = (e: ReqQEdit): boolean =>
  e.linked !== e.aiLinked
  || (e.linked && (e.tier !== e.aiTier || e.score !== e.aiScore || rationaleChanged(e.rationale, e.aiRationale)))
  || Boolean(e.resolution);

/** True when the user changed this gravity score or its rationale, or decided on an unvalidated value. */
export const isGravityOverride = (e: Partial<GravityEdit>): boolean =>
  e.score !== e.aiScore || rationaleChanged(e.rationale, e.aiRationale) || Boolean(e.resolution);

/** The saved fields that mark an unvalidated value and how the user resolved it. */
const unvalidatedToWire = (v: UnvalidatedFields) => ({
  ...(v.unvalidated ? { unvalidated: true } : {}),
  ...(v.resolution ? { unvalidated_resolution: v.resolution } : {}),
});
/** `{ [name]: value }` when the value is present, else nothing. */
const optional = (name: string, value: string | undefined) => (value !== undefined ? { [name]: value } : {});

/** The saved record: only real overrides, each with the user's version and the AI's original. */
export const editsToWire = (
  factorEdits: Record<string, FactorEdit>,
  reqEdits: Record<string, ReqQEdit>,
  gravityEdits: Record<string, GravityEdit> = {},
): ReviewEditsWire => ({
  gravity_edits: Object.entries(gravityEdits).filter(([, v]) => isGravityOverride(v)).map(([key, v]) => {
    const [question_id, provider] = key.split('|');
    return { question_id, provider, tier: v.tier, score: v.score, ai_tier: v.aiTier, ai_score: v.aiScore,
      rationale: v.rationale, ai_rationale: v.aiRationale, ...unvalidatedToWire(v) };
  }),
  factor_edits: Object.entries(factorEdits).filter(([, v]) => isFactorOverride(v)).map(([key, v]) => {
    const [question_id, factor_id] = key.split('|');
    return { question_id, factor_id, tier: v.tier, value: v.value, ai_tier: v.aiTier, ai_value: v.aiValue, sign: v.sign,
      source: v.source, ...(v.rationale ? { rationale: v.rationale } : {}), ai_rationale: v.aiRationale,
      ...unvalidatedToWire(v) };
  }),
  requirement_edits: Object.entries(reqEdits).filter(([, v]) => isRequirementOverride(v)).map(([key, v]) => {
    const [question_id, requirement_id] = key.split('|');
    return { question_id, requirement_id, tier: v.tier, score: v.score, ai_tier: v.aiTier, ai_score: v.aiScore,
      linked: v.linked, ai_linked: v.aiLinked, rationale: v.rationale, ...optional('ai_rationale', v.aiRationale),
      ...optional('ai_quote', v.aiQuote), ...optional('ai_condition', v.aiCondition), ...unvalidatedToWire(v) };
  }),
});

/* ── Re-applying saved edits on top of a (new) analysis ─────────────────────────────────────────────── */

/** The `resolution` field of an edit from a saved record's `unvalidated_resolution`, when it has one. */
const resolution = (w: { unvalidated_resolution?: UnvalidatedResolution }): UnvalidatedFields =>
  (w.unvalidated_resolution ? { resolution: w.unvalidated_resolution } : {});

/** The analysis's seeded edits with the saved overrides applied: the user's version wins, the AI fields stay
 *  as the analysis said. A factor or gravity override whose item is not in this analysis is dropped; a saved
 *  linked requirement link that this analysis does not seed becomes a link the user added. */
export const applySavedEdits = (
  seeded: { factorEdits: Record<string, FactorEdit>; reqEdits: Record<string, ReqQEdit>; gravityEdits: Record<string, GravityEdit> },
  saved: ReviewEditsWire | null | undefined,
): { factorEdits: Record<string, FactorEdit>; reqEdits: Record<string, ReqQEdit>; gravityEdits: Record<string, GravityEdit> } => {
  const factorEdits = { ...seeded.factorEdits };
  const reqEdits = { ...seeded.reqEdits };
  const gravityEdits = { ...seeded.gravityEdits };
  for (const f of saved?.factor_edits ?? []) {
    const key = `${f.question_id}|${f.factor_id}`;
    if (!factorEdits[key]) continue;
    factorEdits[key] = { ...factorEdits[key], tier: f.tier, value: f.value,
      ...(f.rationale && f.rationale.trim() ? { rationale: f.rationale } : {}), ...resolution(f) };
  }
  for (const r of saved?.requirement_edits ?? []) {
    const key = `${r.question_id}|${r.requirement_id}`;
    const seed = reqEdits[key];
    if (!seed && !r.linked) continue;                                  // nothing to remove in this analysis
    const base: ReqQEdit = seed ?? { tier: 'Small', score: 0, aiTier: 'Small', aiScore: 0, linked: false, rationale: '', aiLinked: false };
    reqEdits[key] = { ...base, tier: r.tier, score: r.score, linked: r.linked,
      rationale: r.rationale && r.rationale.trim() ? r.rationale : base.rationale, ...resolution(r) };
  }
  for (const g of saved?.gravity_edits ?? []) {
    const key = `${g.question_id}|${g.provider}`;
    if (!gravityEdits[key]) continue;
    gravityEdits[key] = { ...gravityEdits[key], tier: g.tier, score: g.score,
      rationale: g.rationale && g.rationale.trim() ? g.rationale : gravityEdits[key].rationale, ...resolution(g) };
  }
  return { factorEdits, reqEdits, gravityEdits };
};
