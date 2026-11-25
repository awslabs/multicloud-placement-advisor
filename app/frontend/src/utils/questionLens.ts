/* The number a question chip shows on a factor question map (Results "How the score is built", Review & Adjust).
   With a factor selected (the lens), the chip is that factor's applied impact: "—" (faded) when the question cannot
   move the factor, "not linked" (neutral colour) when the analysis judged it not linked. With no factor selected,
   it is the question's total across all factors, or "not linked" (in the neutral colour) when every factor it is a
   candidate for was judged not linked. A question mapped to no factor shows "—" (faded) either way. Used by
   FlowDiagram (Results) and ReviewAdjust. */

import { NOT_LINKED_SOURCE } from './unvalidated';

/** What questionChipView needs for one question chip. */
export interface QuestionChipInput {
  /** The selected factor id, or null for no lens. */
  lensFactor: string | null;
  /** Factor ids this question is mapped to: those it moves, those configured as neutral, and any user-added link. */
  factorIds: string[];
  /** Applied contribution source for (question, lensFactor), if any. */
  lensSource?: string;
  /** Applied impact for (question, lensFactor); 0 when missing. */
  lensImpact: number;
  /** The question's total applied impact across all factors. */
  total: number;
  /** Every factor this question is a candidate for was judged not linked (and none is linked by the user). */
  allNotLinked?: boolean;
}

/** What a question chip shows. */
export interface QuestionChipView {
  /** The score to colour by, or null for an inactive (grey) chip. */
  score: number | null;
  /** The text after the question label: a signed number, "—" or "not linked". */
  text: string;
}

const signed = (n: number): string => (n > 0 ? `+${n}` : `${n}`);

/** What a question chip shows, given the selected factor (if any). */
export const questionChipView = ({ lensFactor, factorIds, lensSource, lensImpact, total, allNotLinked }: QuestionChipInput): QuestionChipView => {
  // No factor selected: a question whose candidates were all judged not linked keeps the neutral (0) colour so it
  // stands out from the faded "—" chips; only its text says "not linked" instead of a misleading "0".
  // A question mapped to no factor at all (none it moves, none configured as neutral) cannot be linked: faded "—".
  if (factorIds.length === 0) return { score: null, text: '—' };
  if (!lensFactor) return allNotLinked ? { score: 0, text: 'not linked' } : { score: total, text: signed(total) };
  if (!factorIds.includes(lensFactor)) return { score: null, text: '—' };
  // A candidate judged not linked keeps the neutral colour (stands out from the faded "—" chips).
  if (lensSource === NOT_LINKED_SOURCE) return { score: 0, text: 'not linked' };
  return { score: lensImpact, text: signed(lensImpact) };
};

/** The factor rows an expanded question shows: only the selected factor's, or all when none is selected. */
export const lensFactorRows = (factorIds: string[], lensFactor: string | null): string[] =>
  (lensFactor ? factorIds.filter((fid) => fid === lensFactor) : factorIds);
