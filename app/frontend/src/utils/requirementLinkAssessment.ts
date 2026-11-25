/* The "Link assessment" shown for a (question, requirement) in Review & Adjust and, read-only, on Results: was
   this answer linked to this requirement, and why. The same idea as the factor link assessment
   (utils/linkAssessment.ts): the analysis judges every Yes answer for every requirement
   (src/engine/requirement_critique.merge_link_assessments); the user can link or unlink. */

import type { RequirementLinkAssessmentWire } from '../types/contracts';

/** The link status of one (question, requirement) pair. */
export type RequirementLinkStatus = 'linked' | 'not_linked' | 'not_a_candidate' | 'linked_by_user' | 'unlinked_by_user'
  | 'not_assessed';

/** The status, its label and the sentence shown with it. */
export interface RequirementLinkView {
  status: RequirementLinkStatus;
  /** The short label shown as the status. */
  label: string;
  /** The reason, or what to do next. */
  detail: string;
}

/** What requirementLinkAssessment needs to know about one (question, requirement) pair. */
export interface RequirementLinkInput {
  requirementId: string;
  /** The analysis's judgement for this (question, requirement), when it made one. */
  assessment?: RequirementLinkAssessmentWire;
  /** Whether the question is linked after the user's changes. */
  linked: boolean;
  /** Whether the analysis linked it. */
  aiLinked: boolean;
  /** The answer given to the question (true = Yes), when known. */
  answeredYes?: boolean | null;
  /** The answer was not validated, so a linked answer's tier and score are ROC. */
  unvalidated?: boolean;
}

/** The Review & Adjust hint appended to an unlinked status; Results (read-only) drops it. */
export const LINK_HINT = ' Link it to set how strongly it informs the requirement.';

const STEP: Record<RequirementLinkAssessmentWire['decided_by'], string> = {
  link: 'The link step found this answer does not meet the requirement.',
  critique: 'The critique step refused the proposed link.',
  check: 'A code check refused the link.',
};

/** The reason, ending as a sentence. */
const reasonOf = (a?: RequirementLinkAssessmentWire): string => {
  const text = (a?.reason ?? '').trim();
  return !text || /[.!?"'\u201d]$/.test(text) ? text : `${text}.`;
};

/** The link status of one (question, requirement) and its reason. `decided_by` on a refused link names the step
    that refused it (src/engine/requirement_critique.merge_link_assessments). */
export const requirementLinkAssessment = (input: RequirementLinkInput): RequirementLinkView => {
  const { requirementId, assessment: a, linked, aiLinked, answeredYes, unvalidated } = input;
  const reason = reasonOf(a);
  if (linked && !aiLinked) {
    return { status: 'linked_by_user', label: 'Linked by you',
      detail: `You linked this question to ${requirementId} in Review & Adjust.${a && !a.linked && reason
        ? ` The analysis had not linked it: ${reason}` : ''}` };
  }
  if (!linked && aiLinked) {
    return { status: 'unlinked_by_user', label: 'Unlinked by you',
      detail: `The analysis linked this answer${reason ? `: ${reason}` : '.'} You unlinked it, so it no longer counts.` };
  }
  if (linked) {
    return { status: 'linked', label: 'Linked',
      detail: `${reason || `The analysis linked this answer to ${requirementId}.`}${unvalidated
        ? ' The answer was not validated, so its tier and score are calculated by ROC.' : ''}` };
  }
  if (a && !a.linked) {
    return { status: 'not_linked', label: 'Not linked',
      detail: `${STEP[a.decided_by]} ${reason}`.trim() + LINK_HINT };
  }
  if (answeredYes !== true) {
    return { status: 'not_a_candidate', label: 'Not a candidate',
      detail: `Requirements are linked only from Yes answers, so the analysis did not consider this question for ${requirementId}.`
        + LINK_HINT };
  }
  return { status: 'not_assessed', label: 'Not assessed',
    detail: `No link assessment is recorded for this answer.${LINK_HINT}` };
};
