/* The words that show an override against what the AI said. Review & Adjust and Results both use these, so a
   value reads the same wherever it is opened: the AI's original, and where the user overrode it, the user's
   version labelled with what the AI said. The *OverrideLines functions read the saved review edits
   (types/contracts *EditWire). */

import type { FactorEditWire, GravityEditWire, RequirementEditWire, Tier } from '../types/contracts';
import { NOT_LINKED_SOURCE, ROC_UNVALIDATED_SOURCE } from './unvalidated';

const signedValue = (sign: number, value: number): string => `${sign < 0 ? '−' : '+'}${value}`;
const formatScore = (score: number): string => (Number.isInteger(score) ? `${score}` : score.toFixed(1));

/** What the original value was, by where it came from. */
const factorOrigin = (source: string): string =>
  (source === 'ai' ? 'AI picked' : source === 'tier_max_no' ? 'Tier maximum was'
    : source === ROC_UNVALIDATED_SOURCE ? 'ROC (not validated) was' : 'Default was');

/** "AI picked −5 (Medium); you set −8 (Large)." for a changed factor contribution. */
export const factorChangeText = (e: { source: string; sign: number; aiValue: number; aiTier: Tier; value: number; tier: Tier }): string =>
  e.source === NOT_LINKED_SOURCE
    ? `AI did not link this; you linked it and set ${signedValue(e.sign, e.value)} (${e.tier}).`
    : `${factorOrigin(e.source)} ${signedValue(e.sign, e.aiValue)} (${e.aiTier}); you set ${signedValue(e.sign, e.value)} (${e.tier}).`;

/** "AI picked Large/8, you set Small/2" for a changed requirement link or gravity score. */
export const scoreChangeText = (e: { aiTier: Tier | null; aiScore: number; tier: Tier | null; score: number; unvalidated?: boolean }): string =>
  `${e.unvalidated ? 'ROC (not validated) set' : 'AI picked'} ${e.aiTier ?? 'no tier'}/${formatScore(e.aiScore)}, you set ${e.tier ?? 'no tier'}/${formatScore(e.score)}`;

/** Shown for a requirement link the AI made and the user removed. */
export const LINK_REMOVED_TEXT = 'AI linked this; you removed it — no longer affects this requirement.';

/** "AI did not link this; you linked it and set Medium/5." */
export const linkAddedText = (tier: Tier, score: number): string => `AI did not link this; you linked it and set ${tier}/${score}.`;

/** True when the user replaced the AI's rationale (false when there is none: a link the user added). */
export const rationaleOverridden = (rationale: string | undefined, aiRationale: string | undefined): boolean =>
  aiRationale !== undefined && (rationale ?? '').trim() !== aiRationale.trim();

/** 'AI said: "..."', shown beside the user's rationale where it replaced the AI's. */
export const aiSaidText = (aiRationale: string): string => `AI said: "${aiRationale}"`;

/** The reason shown for a factor contribution: the AI's own sentence when the AI sized it (source 'ai'), else
    the template rationale for the answer's direction (question_impacts.impact_rationales, built by
    analysis_service generate_rationale from the question and the factor's impact description). The template
    is never shown in place of the AI's sentence when the AI sized the contribution and gave one. */
export const factorContributionRationale = (source: string | undefined, aiRationale: string | undefined,
                                            authored: string | undefined): string | undefined => {
  if (source === 'ai' && aiRationale && aiRationale.trim()) return aiRationale.trim();
  return authored && authored.trim() ? authored : undefined;
};

/** The override lines for a saved factor edit (empty when nothing changed). */
export const factorOverrideLines = (e: FactorEditWire | undefined): string[] => {
  if (!e) return [];
  const lines: string[] = [];
  if (e.value !== e.ai_value || e.tier !== e.ai_tier) {
    lines.push(factorChangeText({ source: e.source, sign: e.sign, aiValue: e.ai_value, aiTier: e.ai_tier, value: e.value, tier: e.tier }));
  }
  if (rationaleOverridden(e.rationale, e.ai_rationale) && e.ai_rationale) lines.push(aiSaidText(e.ai_rationale));
  return lines;
};

/** The override lines for a saved gravity edit (empty when nothing changed). */
export const gravityOverrideLines = (e: GravityEditWire | undefined): string[] => {
  if (!e) return [];
  const lines: string[] = [];
  if (e.score !== e.ai_score) {
    lines.push(scoreChangeText({ aiTier: e.ai_tier, aiScore: e.ai_score, tier: e.tier, score: e.score, unvalidated: e.unvalidated }));
  }
  if (rationaleOverridden(e.rationale, e.ai_rationale) && e.ai_rationale) lines.push(aiSaidText(e.ai_rationale));
  return lines;
};

/** The override lines for a saved requirement link (empty when nothing changed). */
export const requirementOverrideLines = (e: RequirementEditWire | undefined): string[] => {
  if (!e) return [];
  if (e.ai_linked && !e.linked) return [LINK_REMOVED_TEXT];
  if (!e.ai_linked && e.linked) return [linkAddedText(e.tier, e.score)];
  const lines: string[] = [];
  if (e.tier !== e.ai_tier || e.score !== e.ai_score) {
    lines.push(scoreChangeText({ aiTier: e.ai_tier, aiScore: e.ai_score, tier: e.tier, score: e.score, unvalidated: e.unvalidated }));
  }
  if (rationaleOverridden(e.rationale, e.ai_rationale) && e.ai_rationale) lines.push(aiSaidText(e.ai_rationale));
  return lines;
};
