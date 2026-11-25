/**
 * Assessment completion for save-and-return: how many questions are answered, per section and in total, and the
 * first unanswered one. Home and Upload Review use it on an uploaded file's `question_completion`.
 *
 * A question is "answered" for completeness when its state is `validated` (passed answer validation) or
 * `skipped` (the user continued without validation). `not_answered` is the only state that counts as
 * incomplete. When Upload Review fills unanswered questions with a "No" for the analysis, it leaves their
 * state `not_answered`, so they still count as unanswered.
 */

import { sectionKeyOf, sectionsOf, type SectionedQuestion } from './questionSections';
import type { QuestionCompletion } from '../types/contracts';

/** Answered and total question counts for one section. */
export interface SectionCompletion {
  label: string;
  /** The section key: "workload", or the decisionPointQuestions list (utils/questionSections). */
  key: string;
  answered: number;
  total: number;
}

/** Answered and total question counts for the assessment, with the first unanswered question. */
export interface CompletionSummary {
  answered: number;
  total: number;
  complete: boolean;
  /** First question id (in assessment order) not answered, or null. */
  firstUnanswered: string | null;
  bySection: SectionCompletion[];
}

/** A question is answered (for completeness) when validated or skipped. */
export const isAnswered = (state: QuestionCompletion | undefined): boolean =>
  state === 'validated' || state === 'skipped';

/** A question's completion state; a question with no entry is `not_answered` (shown grey). */
export const completionOf = (
  completion: Record<string, QuestionCompletion> | undefined,
  questionId: string,
): QuestionCompletion => completion?.[questionId] ?? 'not_answered';

/**
 * Compute the completion summary for an ordered question list against a completion map. It is pure and
 * synchronous, so the upload completeness check runs it with no network call.
 *
 * @param questions Questions in assessment order (each with its configured category / group).
 * @param completion Per-question completion map (absent entries = not_answered).
 */
export const computeCompletionSummary = (
  questions: SectionedQuestion[],
  completion: Record<string, QuestionCompletion> | undefined,
): CompletionSummary => {
  const bySection: SectionCompletion[] = sectionsOf(questions).map((s) => ({ ...s, answered: 0, total: 0 }));
  let answered = 0;
  let firstUnanswered: string | null = null;

  for (const q of questions) {
    const section = bySection.find((s) => s.key === sectionKeyOf(q));
    if (section) section.total += 1;
    if (isAnswered(completion?.[q.id])) {
      answered += 1;
      if (section) section.answered += 1;
    } else if (firstUnanswered === null) {
      firstUnanswered = q.id;
    }
  }

  const total = questions.length;
  return {
    answered,
    total,
    complete: total > 0 && firstUnanswered === null,
    firstUnanswered,
    bySection,
  };
};
