/**
 * Returning to Review & Adjust after Accept. Accept stores the full (accepted) result as `analysisResults`
 * and keeps the review-stage result it came from as `reviewResult`. Review & Adjust works only from a
 * review-stage result, so on a return it decides what to show:
 *
 * - the configuration is unchanged: the user keeps their edits, or starts again from the AI's values, on the
 *   same review-stage result;
 * - the configuration has changed: the AI values were judged under a different configuration, so the analysis
 *   runs again (from the Assessment page) and Review & Adjust starts afresh.
 *
 * The configuration is compared by fingerprint: the result's `config_provenance.hash` against the live one.
 */
import type { AnalysisResponse } from '../types';
import { readSessionJson } from './session';

/** sessionStorage key of the result in the session (review-stage or accepted). */
export const ANALYSIS_RESULTS_KEY = 'analysisResults';
/** sessionStorage key of the review-stage result Accept kept. */
export const REVIEW_RESULT_KEY = 'reviewResult';
/** sessionStorage key of the saved review edits (utils/reviewEdits.ts). */
export const REVIEW_EDITS_KEY = 'reviewEdits';
/** Set to "true" to make the Assessment page run the analysis as soon as it has loaded. */
export const RERUN_ANALYSIS_KEY = 'rerunAnalysis';

/** What a return to Review & Adjust finds. */
export type ReturnState = 'not-a-return' | 'no-review-result' | 'unchanged' | 'changed';

type WithProvenance = Pick<AnalysisResponse, 'stage' | 'config_provenance'> | null | undefined;

/** The configuration fingerprint a result was produced with, or null when it carries none. */
const resultHash = (result: WithProvenance): string | null => {
  const hash = (result?.config_provenance as Record<string, unknown> | undefined)?.hash;
  return typeof hash === 'string' && hash ? hash : null;
};

/** True when the result in the session is an accepted one: the user has come back from Results. */
export const isReturnFromResults = (current: WithProvenance): boolean => current?.stage === 'accepted';

/**
 * What to show on a return, from the review-stage result Accept kept and the live configuration's fingerprint.
 *
 * @param current - The result in the session (`analysisResults`).
 * @param review - The review-stage result Accept kept (`reviewResult`), or null.
 * @param liveHash - The live configuration's fingerprint (GET /api/v1/config/provenance).
 */
export const returnState = (current: WithProvenance, review: WithProvenance, liveHash: string): ReturnState => {
  if (!isReturnFromResults(current)) return 'not-a-return';
  if (!review || review.stage !== 'review') return 'no-review-result';
  return resultHash(review) === liveHash ? 'unchanged' : 'changed';
};

/** Keep my changes: back on the review-stage result, with the saved edits. */
export const keepChanges = (): void => {
  const review = readSessionJson<AnalysisResponse>(REVIEW_RESULT_KEY);
  if (review) sessionStorage.setItem(ANALYSIS_RESULTS_KEY, JSON.stringify(review));
};

/** Start again: back on the review-stage result, with the saved edits cleared. */
export const startAgain = (): void => {
  keepChanges();
  sessionStorage.removeItem(REVIEW_EDITS_KEY);
};

/** The configuration changed: clear the edits and both results, and ask the Assessment page to re-run. */
export const prepareRerun = (): void => {
  sessionStorage.removeItem(REVIEW_EDITS_KEY);
  sessionStorage.removeItem(REVIEW_RESULT_KEY);
  sessionStorage.removeItem(ANALYSIS_RESULTS_KEY);
  sessionStorage.setItem(RERUN_ANALYSIS_KEY, 'true');
};
