/* The assessment's sessionStorage state: the keys that belong to one assessment, clearing them, and a safe JSON
   read. */

/** sessionStorage key of the question whose answer changed since it was last validated or skipped (Assessment). It
 *  is kept only in the browser: no scenario or report file holds it. */
export const UNVALIDATED_ANSWER_KEY = 'unvalidatedAnswer';

/** Every sessionStorage key that belongs to the current assessment; other keys (such as sign-in state) are kept. */
const ASSESSMENT_SESSION_KEYS = [
  'uploadedScenario',
  'workloadInfo',
  'driverPriorities',
  'answers',
  'uploadMode',
  'validationIssues',
  'answerValidationMetadata',
  'analysisResults',
  'analysisModelConfig',
  'reportModelConfig',
  'importedReportInfo',
  'reviewEdits',
  'reviewResult',
  'rerunAnalysis',
  'questionCompletion',
  'resumeQuestionId',
  'reportIncompleteAck',
  UNVALIDATED_ANSWER_KEY,
] as const;

/** Remove every assessment key from sessionStorage, to start a new assessment. */
export const clearAssessmentSession = (): void => {
  ASSESSMENT_SESSION_KEYS.forEach(key => sessionStorage.removeItem(key));
};

/**
 * Read a JSON value from sessionStorage.
 *
 * @returns The parsed value, or null when the key is missing or holds malformed JSON (which is then removed).
 */
export const readSessionJson = <T>(key: string): T | null => {
  const stored = sessionStorage.getItem(key);
  if (!stored) return null;
  try {
    return JSON.parse(stored) as T;
  } catch {
    sessionStorage.removeItem(key);
    return null;
  }
};
