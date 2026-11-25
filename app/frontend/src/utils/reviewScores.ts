/* Review & Adjust's own numbers, computed in the browser.

   The analysis returns only what Review shows; nothing is recalculated on the server until Accept and
   continue. While the user edits, the tiles follow the edits using the calculation's own rules:

   - a factor's score is the sum of its question contributions, each sign x value
     (src/engine/calculator.py calculate_factor_assessments);
   - a requirement's score is the highest linked question score, and its tier is that question's tier;
     a requirement with no linked question scoring above 0 is not activated (grey, score 0)
     (src/engine/calculator.py resolve_requirement_assessment).

   reviewedRequirementsWire builds the requirement assessments sent with Accept.

   These are for display. The Accept calculation is the only authority and replaces them. */

import type { RequirementAssessmentWire, Tier } from '../types/contracts';

/** A factor contribution as Review edits it: the sign is the authored direction, the value the magnitude. */
export interface ReviewedContribution { sign: number; value: number }

/** A (question, requirement) link as Review edits it. */
export interface ReviewedLink {
  tier: Tier; score: number; linked: boolean;
  aiTier: Tier; aiScore: number; aiLinked: boolean;
  rationale: string; unvalidated?: boolean;
}

/** One requirement's reviewed state: activated, its score and tier, and the questions that set it. */
export interface ReviewedRequirement { applicable: boolean; score: number; tier: Tier | null; linkedQuestions: string[] }

/** Edits are keyed `${question_id}|${id}`. */
const entriesFor = <T,>(edits: Record<string, T>, id: string): Array<[string, T]> =>
  Object.entries(edits).filter(([key]) => key.endsWith(`|${id}`));

/** A factor tile's score: the sum of its contributions (sign x value). */
export const reviewedFactorScore = (factorId: string, edits: Record<string, ReviewedContribution>): number =>
  entriesFor(edits, factorId).reduce((sum, [, edit]) => sum + edit.sign * edit.value, 0);

/** A requirement's score from its links: the highest set score wins; Not Set (0) and unlinked links are
 *  ignored; no set link means not activated (score 0, no tier). */
export const reviewedRequirement = (requirementId: string, edits: Record<string, ReviewedLink>): ReviewedRequirement => {
  const set = entriesFor(edits, requirementId).filter(([, link]) => link.linked && link.score > 0);
  if (set.length === 0) return { applicable: false, score: 0, tier: null, linkedQuestions: [] };
  const [, top] = set.reduce((best, entry) => (entry[1].score > best[1].score ? entry : best));
  return { applicable: true, score: top.score, tier: top.tier, linkedQuestions: set.map(([key]) => key.split('|')[0]) };
};

/** The AI's per-link evidence (quotes or conditions) for the set links the AI made. */
const aiEvidence = (map: unknown, set: Array<[string, ReviewedLink]>): Record<string, string> => {
  const source = (map && typeof map === 'object' ? map : {}) as Record<string, unknown>;
  return Object.fromEntries(set
    .map(([key, v]) => [key.split('|')[0], v] as const)
    .filter(([qid, v]) => v.aiLinked && typeof source[qid] === 'string')
    .map(([qid]) => [qid, source[qid] as string]));
};

/** True when the user changed any link of the requirement from the AI's original (linked, tier or score). */
const userChanged = (links: Array<[string, ReviewedLink]>): boolean =>
  links.some(([, v]) => v.linked !== v.aiLinked || v.tier !== v.aiTier || v.score !== v.aiScore);

/** The Accept payload's requirement assessments: one per requirement in the analysis result (all of them,
 *  activated or not), from the reviewed links. A requirement the user changed is tagged source "user". */
export const reviewedRequirementsWire = (
  base: Array<Record<string, any>>, edits: Record<string, ReviewedLink>,
): RequirementAssessmentWire[] =>
  base.map((r) => {
    const id = String(r.requirement_id);
    const reviewed = reviewedRequirement(id, edits);
    const set = entriesFor(edits, id).filter(([, v]) => v.linked && v.score > 0);
    const byQuestion = <V,>(pick: (v: ReviewedLink) => V): Record<string, V> =>
      Object.fromEntries(set.map(([key, v]) => [key.split('|')[0], pick(v)]));
    return {
      requirement_id: id,
      applicable: reviewed.applicable,
      difficulty_level: reviewed.score,
      difficulty_tier: reviewed.tier,
      informing_questions: reviewed.linkedQuestions,
      activated_drivers: r.activated_drivers ?? {},
      notes: r.notes ?? '',
      informing_question_tiers: byQuestion((v) => v.tier),
      informing_question_scores: byQuestion((v) => v.score),
      informing_question_rationales: byQuestion((v) => v.rationale),
      // The AI's evidence for the links it made passes through unchanged, also when the user changed the
      // tier, score or rationale; a link the user added has none.
      informing_question_quotes: aiEvidence(r.informing_question_quotes, set),
      informing_question_conditions: aiEvidence(r.informing_question_conditions, set),
      informing_question_unvalidated: set.filter(([, v]) => v.unvalidated).map(([key]) => key.split('|')[0]),
      // The analysis's link judgements (linked or not, with reasons) pass through unchanged.
      link_assessments: r.link_assessments ?? {},
      ...(userChanged(entriesFor(edits, id)) ? { source: 'user' as const } : {}),
    };
  });
