/* Tests clearing the assessment session (other keys kept) and that malformed JSON is removed on read. */
import { beforeEach, describe, expect, it } from 'vitest';
import { clearAssessmentSession, readSessionJson } from './session';

beforeEach(() => sessionStorage.clear());

describe('assessment session cleanup', () => {
  it('clears validation and assessment state while preserving unrelated auth state', () => {
    sessionStorage.setItem('answerValidationMetadata', '{}');
    sessionStorage.setItem('analysisResults', '{}');
    sessionStorage.setItem('uploadedScenario', '{}');
    sessionStorage.setItem('oidc.user:test', 'token');

    clearAssessmentSession();

    expect(sessionStorage.getItem('answerValidationMetadata')).toBeNull();
    expect(sessionStorage.getItem('analysisResults')).toBeNull();
    expect(sessionStorage.getItem('uploadedScenario')).toBeNull();
    expect(sessionStorage.getItem('oidc.user:test')).toBe('token');
  });

  it('removes malformed JSON instead of returning stale session data', () => {
    sessionStorage.setItem('answers', '{broken');
    expect(readSessionJson('answers')).toBeNull();
    expect(sessionStorage.getItem('answers')).toBeNull();
  });
});
