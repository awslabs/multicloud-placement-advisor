/* Tests the return to Review & Adjust after Accept: the return state from the configuration fingerprint, and the
   session changes for keep, start again and re-run. */
import { beforeEach, describe, expect, it } from 'vitest';
import {
  ANALYSIS_RESULTS_KEY, RERUN_ANALYSIS_KEY, REVIEW_EDITS_KEY, REVIEW_RESULT_KEY,
  keepChanges, prepareRerun, returnState, startAgain,
} from './reviewReturn';

const review = { stage: 'review', config_provenance: { hash: 'abc' } } as const;
const accepted = { stage: 'accepted', config_provenance: { hash: 'abc' } } as const;

describe('returnState', () => {
  it('is not a return when the session holds a review-stage result', () => {
    expect(returnState(review, review, 'abc')).toBe('not-a-return');
  });
  it('compares the kept review-stage result with the live configuration', () => {
    expect(returnState(accepted, review, 'abc')).toBe('unchanged');
    expect(returnState(accepted, review, 'xyz')).toBe('changed');
  });
  it('has nothing to return to without a kept review-stage result (a loaded report)', () => {
    expect(returnState(accepted, null, 'abc')).toBe('no-review-result');
  });
});

describe('the return choices', () => {
  beforeEach(() => {
    sessionStorage.clear();
    sessionStorage.setItem(ANALYSIS_RESULTS_KEY, JSON.stringify(accepted));
    sessionStorage.setItem(REVIEW_RESULT_KEY, JSON.stringify(review));
    sessionStorage.setItem(REVIEW_EDITS_KEY, JSON.stringify({ factor_edits: [{ question_id: 'Q1' }] }));
  });

  it('keep my changes reopens the review-stage result with the saved edits', () => {
    keepChanges();
    expect(JSON.parse(sessionStorage.getItem(ANALYSIS_RESULTS_KEY)!).stage).toBe('review');
    expect(sessionStorage.getItem(REVIEW_EDITS_KEY)).not.toBeNull();
  });

  it('start again reopens the review-stage result with the edits cleared', () => {
    startAgain();
    expect(JSON.parse(sessionStorage.getItem(ANALYSIS_RESULTS_KEY)!).stage).toBe('review');
    expect(sessionStorage.getItem(REVIEW_EDITS_KEY)).toBeNull();
  });

  it('a configuration change clears the edits and both results and asks the Assessment page to re-run', () => {
    prepareRerun();
    expect(sessionStorage.getItem(REVIEW_EDITS_KEY)).toBeNull();
    expect(sessionStorage.getItem(REVIEW_RESULT_KEY)).toBeNull();
    expect(sessionStorage.getItem(ANALYSIS_RESULTS_KEY)).toBeNull();
    expect(sessionStorage.getItem(RERUN_ANALYSIS_KEY)).toBe('true');
  });
});
