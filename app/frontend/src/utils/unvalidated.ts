/**
 * Review of values scored by ROC (Rank-Order-Centroid) because their answer was not validated, and the not-linked factor source.
 *
 * A linked gravity score, factor contribution or requirement whose answer did not complete
 * validation is ROC-calculated and marked ⚠ in Review & Adjust. Changing its tier/score or its
 * rationale makes it the user's own value (the ⚠ goes). A section with any ⚠ left shows its accept
 * button in amber as "Accept unvalidated <section>": clicking it accepts every remaining one as it
 * is, keeping its ROC score and rationale. With none left the section has the normal Accept.
 */

/** The source of a factor candidate the analysis found no plausible link for: impact 0; a user can link it. */
export const NOT_LINKED_SOURCE = 'not_linked';

/** True for a factor candidate the analysis judged not linked that the user has not linked (value 0). */
export const isUnlinkedContribution = (e?: { source?: string; value: number }): boolean =>
  !!e && e.source === NOT_LINKED_SOURCE && e.value === 0;

/** The value source the backend sets on an item scored by ROC for an unvalidated answer. */
export const ROC_UNVALIDATED_SOURCE = 'roc_unvalidated';

/** Rationale pre-filled for an unvalidated item; the user may keep or change it. */
export const UNVALIDATED_REVIEW_RATIONALE =
  'User selected Continue without validation, resulting in a ROC-calculated tier and score';

/** How the user resolved an unvalidated item: accepted the ROC value, or set their own. */
export type UnvalidatedResolution = 'unvalidated' | 'override';

/** The fields of an edit that decide whether its unvalidated value is resolved. */
export interface UnvalidatedReviewState {
  unvalidated?: boolean;
  resolution?: UnvalidatedResolution;
  rationale?: string;
}

/**
 * Whether the user has reworked an unvalidated value: changed its tier/score, or changed its rationale.
 * @param changed whether the tier or score differs from the ROC value
 * @param rationale the rationale in the box
 * @returns true when either differs from what the analysis filled in
 */
export const isReworked = (changed: boolean, rationale: string | undefined): boolean => {
  const text = (rationale ?? '').trim();
  return changed || (text.length > 0 && text !== UNVALIDATED_REVIEW_RATIONALE);
};

/**
 * The resolution an edit leaves on an item: its own value once an unvalidated item is reworked, otherwise none
 * (so an edit back to the ROC value re-opens it).
 * @param unvalidated whether the item's answer was not validated
 * @param changed whether the tier or score differs from the ROC value
 * @param rationale the rationale in the box
 * @returns 'override' for a reworked unvalidated item, else undefined
 */
export const resolutionAfterEdit = (
  unvalidated: boolean | undefined, changed: boolean, rationale: string | undefined,
): UnvalidatedResolution | undefined => (unvalidated && isReworked(changed, rationale) ? 'override' : undefined);

/**
 * Accept every still-open unvalidated item of a section as it is (keeps its ROC score and rationale).
 * @param edits the section's edits
 * @param include which edits belong to the section (e.g. only linked requirement links)
 * @returns the edits with each open one resolved 'unvalidated'
 */
export const acceptOpenUnvalidated = <T extends UnvalidatedReviewState>(
  edits: Record<string, T>, include: (edit: T) => boolean = () => true,
): Record<string, T> => Object.fromEntries(Object.entries(edits).map(([key, edit]) => [
  key, include(edit) && isOpenUnvalidated(edit) ? { ...edit, resolution: 'unvalidated' as const } : edit,
]));

/**
 * Whether an item still needs the user's decision (it blocks its section's Accept).
 * @param edit the item's edit state
 * @returns true for an unvalidated item with no resolution
 */
export const isOpenUnvalidated = (edit: UnvalidatedReviewState | undefined): boolean =>
  Boolean(edit?.unvalidated && !edit.resolution);

/**
 * Number of unresolved unvalidated items in an edit map.
 * @param edits the section's edits
 * @returns how many still need a decision
 */
export const countOpenUnvalidated = (edits: Record<string, UnvalidatedReviewState>): number =>
  Object.values(edits).filter(isOpenUnvalidated).length;

/** The marker shown on heatmap chips and tiles that hold an unresolved unvalidated value. */
export const UNVALIDATED_MARK = '⚠';
