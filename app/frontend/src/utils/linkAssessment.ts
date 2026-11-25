/* The "Link assessment" shown in Review & Adjust between a question's response and its tier grid: was this
   answer linked to this factor, and why. The mapping (which questions can affect which factor, for which answer) is
   configuration; whether this particular answer bears on the factor is the analysis' judgement. A question can be
   mapped to a factor yet configured as neutral for the answer given: that answer never changes the factor, and only
   the configuration can change it. Entry point: linkAssessment, which reads the contribution's `source` to choose the
   status. */

import { NOT_LINKED_SOURCE, ROC_UNVALIDATED_SOURCE } from './unvalidated';

/** The link status of one (question, factor) pair, as shown above its tier grid. */
export type LinkStatus = 'linked' | 'not_linked' | 'neutral' | 'not_a_candidate' | 'by_rule' | 'by_user' | 'unvalidated';

/** The status, its label and the sentence shown with it. */
export interface LinkAssessmentView {
  status: LinkStatus;
  /** The short label shown as the status. */
  label: string;
  /** The reason, or what to do next. */
  detail: string;
}

/** What linkAssessment needs to know about one (question, factor) pair. */
export interface LinkAssessmentInput {
  /** The factor contribution of this (question, factor), or undefined when the answer does not move the factor. */
  contribution?: { source: string; value: number; linkRationale?: string; aiRationale?: string };
  factorName: string;
  /** The question id, used to point at it in Model Configuration. */
  questionId: string;
  /** The answer given to the question (true = Yes), when known. */
  answeredYes?: boolean | null;
  /** The question is mapped to the factor, with a neutral impact for the answer given (question_impacts.neutral_factors). */
  configuredNeutral?: boolean;
}

const answerWord = (yes: boolean | null | undefined): string => (yes === true ? 'Yes' : yes === false ? 'No' : 'this answer');

/** The link status of one (question, factor) and its reason. */
export const linkAssessment = ({ contribution: c, factorName, questionId, answeredYes, configuredNeutral }: LinkAssessmentInput): LinkAssessmentView => {
  const where = `Model Configuration → Questions → ${questionId}`;
  if (!c && configuredNeutral) {
    const answer = answerWord(answeredYes);
    return {
      status: 'neutral', label: 'Neutral',
      detail: `This question is configured as neutral for ${factorName} when answered ${answer}, so it does not change the score. `
        + `To link and score it, go to ${where}, select ${factorName} and set an impact for ${answer}.`,
    };
  }
  if (!c) {
    return {
      status: 'not_a_candidate', label: 'Not a candidate',
      detail: `This question is not mapped to ${factorName} in the configuration, so the analysis did not consider it. `
        + `To include it, go to ${where} and add ${factorName}.`,
    };
  }
  if (c.source === NOT_LINKED_SOURCE) {
    return {
      status: 'not_linked', label: 'Not linked',
      detail: `${c.aiRationale?.trim() || `The analysis judged this answer not linked to ${factorName}.`} `
        + 'It contributes nothing. Link it to choose a tier and write your own rationale.',
    };
  }
  if (c.source === 'user') {
    return { status: 'by_user', label: 'Linked by you', detail: `You set this contribution to ${factorName} in Review & Adjust.` };
  }
  if (c.source === ROC_UNVALIDATED_SOURCE) {
    return {
      status: 'unvalidated', label: 'Not assessed',
      detail: 'This answer was not validated, so the analysis did not judge it. Its value comes from the factor\'s example distribution.',
    };
  }
  if (c.source === 'tier_max_no') {
    return {
      status: 'by_rule', label: 'Linked by configuration',
      detail: `You answered No, which is not judged by the analysis: it is credited with ${factorName}'s tier maximum.`,
    };
  }
  return {
    status: 'linked', label: 'Linked',
    detail: c.linkRationale?.trim() || `The analysis linked this answer to ${factorName}.`,
  };
};
