/* A question's link to a factor (questions.json affectedFactors): what each answer does to the factor's score
   (increase, decrease or neutral), with an optional authored rationale. The configuration holds only the
   direction; the size comes from the analysis or the user. The Config editor reads and edits links with these
   helpers. */

/** The direction an answer moves a factor's score. */
export type ImpactWord = 'increase' | 'decrease' | 'neutral';

/** One answer's direction on a factor, with its optional authored rationale. */
export interface AnswerImpact {
  impact: ImpactWord;
  rationale?: string;
}

/** A question's link to one factor: the direction for a Yes and for a No answer. */
export interface FactorImpact {
  yes: AnswerImpact;
  no: AnswerImpact;
}

/** The three choices, in the order the Config editor shows them. */
export const IMPACT_OPTIONS: { id: ImpactWord; text: string }[] = [
  { id: 'increase', text: 'Increase' },
  { id: 'decrease', text: 'Decrease' },
  { id: 'neutral', text: 'Neutral' },
];

/** The directions a No answer may take. A No is never sized by the AI: one that increases a factor takes
 *  the factor's tier maximum, and one that decreases it has no size, so config validation refuses it
 *  (app/backend/app/config_validation.py). */
export const NO_IMPACT_OPTIONS: { id: ImpactWord; text: string; disabled?: boolean }[] =
  IMPACT_OPTIONS.map((o) => (o.id === 'decrease' ? { ...o, disabled: true } : o));

/** A new link starts as the common case: Yes decreases the factor, No leaves it alone. */
export const NEW_LINK: FactorImpact = { yes: { impact: 'decrease' }, no: { impact: 'neutral' } };

/** The factor links of a question, keyed by factor id ({} when it has none). */
export const factorLinks = (question: Record<string, unknown>): Record<string, FactorImpact> =>
  (question.affectedFactors as Record<string, FactorImpact> | undefined) ?? {};

/** Short label for a direction: ↑ increase, ↓ decrease, – neutral. */
export const impactSymbol = (word: ImpactWord): string =>
  (word === 'increase' ? '↑' : word === 'decrease' ? '↓' : '–');

/** Set the Yes / No direction of one factor link, keeping any authored rationale. Mutates. */
export const setFactorImpact = (
  question: Record<string, unknown>, factorId: string, change: { yes: ImpactWord; no: ImpactWord },
): void => {
  const links = { ...factorLinks(question) };
  const current = links[factorId];
  links[factorId] = {
    yes: { ...(current?.yes ?? {}), impact: change.yes },
    no: { ...(current?.no ?? {}), impact: change.no },
  };
  question.affectedFactors = links;
};

/** Remove one factor link from a question. Mutates. */
export const removeFactorImpact = (question: Record<string, unknown>, factorId: string): void => {
  const links = { ...factorLinks(question) };
  delete links[factorId];
  question.affectedFactors = links;
};
