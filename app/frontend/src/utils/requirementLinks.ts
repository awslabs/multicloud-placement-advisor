/* Rows for showing a requirement's question links on Results, the way Review & Adjust shows them: each accepted
   link with its tier/score, source and explanation (the rationale, the AI's quote and the criterion it meets),
   the user's overrides labelled with what the AI said, the AI links the user removed (they do not count, but the
   record shows them) and the links the analysis proposed and then refused. Built from the accepted result plus
   the saved review_edits; nothing is recalculated. Entry point: requirementLinkRows. */

import type { RequirementEditWire, RequirementLinkAssessmentWire, ReviewEditsWire, Tier } from '../types/contracts';
import { requirementOverrideLines } from './overrideLabels';
import { LINK_HINT, requirementLinkAssessment } from './requirementLinkAssessment';

/** One row in a requirement's question-link table on Results. */
export interface RequirementLinkRow {
  requirementId: string;
  questionId: string;
  /** "Large/8"; for a removed link, the AI's value, which does not count. */
  value: string;
  source: 'AI' | 'You' | 'You (added)' | 'Removed by you' | 'Not linked';
  lines: string[];
  /** The Link assessment, read-only: "<status>. <reason>" (utils/requirementLinkAssessment). */
  link: string;
}

/** The fields of an accepted result's requirement assessment that the rows read. */
interface AcceptedRequirement {
  requirement_id: string;
  informing_questions?: string[];
  informing_question_tiers?: Record<string, Tier>;
  informing_question_scores?: Record<string, number>;
  informing_question_rationales?: Record<string, string>;
  informing_question_quotes?: Record<string, string>;
  informing_question_conditions?: Record<string, string>;
  informing_question_unvalidated?: string[];
  link_assessments?: Record<string, RequirementLinkAssessmentWire>;
}

/** The read-only Link assessment text for a row (the Review & Adjust hint to link is dropped). */
const linkText = (r: AcceptedRequirement, questionId: string, linked: boolean, aiLinked: boolean): string => {
  const view = requirementLinkAssessment({
    requirementId: r.requirement_id, assessment: r.link_assessments?.[questionId], linked, aiLinked,
    unvalidated: (r.informing_question_unvalidated ?? []).includes(questionId), answeredYes: true,
  });
  return `${view.label}. ${view.detail.replace(LINK_HINT, '')}`.trim();
};

const evidenceLines = (rationale?: string, quote?: string, condition?: string): string[] => [
  ...(rationale && rationale.trim() ? [rationale.trim()] : []),
  ...(quote && quote.trim() ? [`Quote: "${quote.trim()}"`] : []),
  ...(condition && condition.trim() ? [`Condition met: ${condition.trim()}`] : []),
];

const editKey = (questionId: string, requirementId: string) => `${questionId}|${requirementId}`;

/** One row per accepted link of each requirement, then one per AI link the user removed, then one per link the
    analysis proposed and refused. */
export const requirementLinkRows = (
  requirements: AcceptedRequirement[], reviewEdits: ReviewEditsWire | null | undefined,
): RequirementLinkRow[] => {
  const edits = new Map<string, RequirementEditWire>(
    (reviewEdits?.requirement_edits ?? []).map((e) => [editKey(e.question_id, e.requirement_id), e]));
  const rows: RequirementLinkRow[] = [];
  for (const r of requirements) {
    for (const qid of r.informing_questions ?? []) {
      const edit = edits.get(editKey(qid, r.requirement_id));
      const overrides = requirementOverrideLines(edit);
      const tier = r.informing_question_tiers?.[qid];
      const score = r.informing_question_scores?.[qid];
      rows.push({
        requirementId: r.requirement_id, questionId: qid,
        value: `${tier ?? '—'}/${score ?? '—'}`,
        source: edit && !edit.ai_linked ? 'You (added)' : overrides.length > 0 ? 'You' : 'AI',
        lines: [...evidenceLines(r.informing_question_rationales?.[qid], r.informing_question_quotes?.[qid],
          r.informing_question_conditions?.[qid]), ...overrides],
        link: linkText(r, qid, true, !(edit && !edit.ai_linked)),
      });
    }
    for (const edit of edits.values()) {
      if (edit.requirement_id !== r.requirement_id || edit.linked || !edit.ai_linked) continue;
      rows.push({
        requirementId: r.requirement_id, questionId: edit.question_id,
        value: `${edit.ai_tier}/${edit.ai_score}`, source: 'Removed by you',
        lines: [...evidenceLines(edit.ai_rationale, edit.ai_quote, edit.ai_condition), ...requirementOverrideLines(edit)],
        link: linkText(r, edit.question_id, false, true),
      });
    }
    // Links the analysis proposed and then refused (the critique or a code check), each with its reason. A Yes
    // answer the link step did not propose is not listed: it has no reason beyond "does not meet it".
    const shown = new Set(rows.filter((row) => row.requirementId === r.requirement_id).map((row) => row.questionId));
    for (const [qid, a] of Object.entries(r.link_assessments ?? {})) {
      if (a.linked || shown.has(qid) || a.decided_by === 'link') continue;
      rows.push({ requirementId: r.requirement_id, questionId: qid, value: '—', source: 'Not linked', lines: [],
        link: linkText(r, qid, false, false) });
    }
  }
  return rows;
};
