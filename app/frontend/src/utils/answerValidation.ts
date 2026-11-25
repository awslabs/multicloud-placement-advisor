/* The record of each answer validation (Assessment and Upload Review pages): one event per validated or skipped
   answer, kept in sessionStorage under `answerValidationMetadata`, then merged into the analysis result's
   analysis_metadata.answer_validation so the result shows whether any validation was skipped or degraded. */

import type {
  AiAnalysisMetadata,
  AnalysisResponse,
  AnswerValidationEvent,
  AnswerValidationMetadata,
} from '../types';
import type { AnswerValidationResponse } from '../types/contracts';
import { readSessionJson } from './session';

/** sessionStorage key of the answer validation record. */
export const ANSWER_VALIDATION_SESSION_KEY = 'answerValidationMetadata';

/** True for a status or outcome text that names a fallback or failure. */
const hasDegradedStatus = (value: unknown): boolean =>
  typeof value === 'string' && /fallback|degraded|unavailable|failed/i.test(value);

/** True when an AI stage's metadata says it is degraded: its `degraded` flag, or a status naming a fallback or
    failure. */
export const hasExplicitDegradation = (metadata?: AiAnalysisMetadata): boolean => metadata?.degraded === true
  || hasDegradedStatus(metadata?.outcome)
  || hasDegradedStatus(metadata?.status);

/** One validation event for a question, marked degraded when the response's AI metadata is. */
export const createAnswerValidationEvent = (
  questionId: string,
  source: AnswerValidationEvent['source'],
  outcome: AnswerValidationEvent['outcome'],
  response?: Pick<AnswerValidationResponse, 'ai_metadata' | 'config_provenance'>,
): AnswerValidationEvent => {
  const aiMetadata = response?.ai_metadata;
  const configProvenance = response?.config_provenance;
  return {
    question_id: questionId,
    source,
    outcome,
    degraded: hasExplicitDegradation(aiMetadata),
    ...(aiMetadata ? { ai_metadata: aiMetadata } : {}),
    ...(configProvenance ? { config_provenance: configProvenance } : {}),
  };
};

/** The record with one more event; `degraded` and `skipped` are true when any event is. */
export const appendAnswerValidationEvent = (
  metadata: AnswerValidationMetadata | null | undefined,
  event: AnswerValidationEvent,
): AnswerValidationMetadata => {
  const events = [...(metadata?.events ?? []), event];
  return {
    degraded: events.some(item => item.degraded),
    skipped: events.some(item => item.outcome === 'skipped'),
    events,
  };
};

/** Add an event to the record in sessionStorage and return the updated record. */
export const recordAnswerValidationEvent = (event: AnswerValidationEvent): AnswerValidationMetadata => {
  const metadata = appendAnswerValidationEvent(
    readSessionJson<AnswerValidationMetadata>(ANSWER_VALIDATION_SESSION_KEY),
    event,
  );
  sessionStorage.setItem(ANSWER_VALIDATION_SESSION_KEY, JSON.stringify(metadata));
  return metadata;
};

/**
 * The analysis result with the session's validation record in its analysis_metadata.answer_validation. Events the
 * result already carries are appended after the session's.
 *
 * @returns The result unchanged when the session has no events.
 */
export const mergeAnswerValidationMetadata = (
  result: AnalysisResponse,
  validation = readSessionJson<AnswerValidationMetadata>(ANSWER_VALIDATION_SESSION_KEY),
): AnalysisResponse => {
  if (!validation || validation.events.length === 0) return result;
  const existing = result.analysis_metadata?.answer_validation;
  const merged = existing
    ? existing.events.reduce(appendAnswerValidationEvent, validation)
    : validation;
  return {
    ...result,
    analysis_metadata: {
      ...(result.analysis_metadata ?? {}),
      answer_validation: merged,
    },
  };
};
