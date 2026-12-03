/* Tests clearing the assessment session (other keys kept) and that malformed JSON is removed on read. */
import { beforeEach, describe, expect, it } from 'vitest';
import { clearAssessmentSession, PENDING_CLARIFICATIONS_KEY, readSessionJson, UNVALIDATED_ANSWER_KEY } from './session';

beforeEach(() => sessionStorage.clear());

describe('assessment session cleanup', () => {
  it('clears validation and assessment state while preserving unrelated auth state', () => {
    sessionStorage.setItem('answerValidationMetadata', '{}');
    sessionStorage.setItem('analysisResults', '{}');
    sessionStorage.setItem('uploadedScenario', '{}');
    sessionStorage.setItem(UNVALIDATED_ANSWER_KEY, 'WCQ001');
    sessionStorage.setItem(PENDING_CLARIFICATIONS_KEY, '["WCQ002"]');
    sessionStorage.setItem('oidc.user:test', 'token');

    clearAssessmentSession();

    expect(sessionStorage.getItem('answerValidationMetadata')).toBeNull();
    expect(sessionStorage.getItem('analysisResults')).toBeNull();
    expect(sessionStorage.getItem('uploadedScenario')).toBeNull();
    expect(sessionStorage.getItem(UNVALIDATED_ANSWER_KEY)).toBeNull();
    expect(sessionStorage.getItem(PENDING_CLARIFICATIONS_KEY)).toBeNull();
    expect(sessionStorage.getItem('oidc.user:test')).toBe('token');
  });

  it('removes malformed JSON instead of returning stale session data', () => {
    sessionStorage.setItem('answers', '{broken');
    expect(readSessionJson('answers')).toBeNull();
    expect(sessionStorage.getItem('answers')).toBeNull();
  });
});
