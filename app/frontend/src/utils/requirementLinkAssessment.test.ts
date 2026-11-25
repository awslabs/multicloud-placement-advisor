/**
 * Tests requirementLinkAssessment, which says why a question is or is not linked to a requirement: a link shows
 * the critique; a refused link names the step that refused it and its reason; a No answer is not a candidate; the
 * user's link or unlink is named; an unvalidated linked answer says its value is ROC; an answer with no record is
 * not assessed.
 */
import { describe, expect, it } from 'vitest';
import { requirementLinkAssessment } from './requirementLinkAssessment';

const base = { requirementId: 'REQ003', answeredYes: true };

describe('requirementLinkAssessment', () => {
  it('a link the analysis made shows the critique as its reason', () => {
    const v = requirementLinkAssessment({ ...base, linked: true, aiLinked: true,
      assessment: { linked: true, reason: 'The answer says "DORA exit plan": meets the condition.', decided_by: 'critique' } });
    expect(v).toEqual({ status: 'linked', label: 'Linked', detail: 'The answer says "DORA exit plan": meets the condition.' });
  });

  it('an unvalidated linked answer adds that its tier and score are ROC', () => {
    const v = requirementLinkAssessment({ ...base, linked: true, aiLinked: true, unvalidated: true,
      assessment: { linked: true, reason: 'r', decided_by: 'critique' } });
    expect(v.detail).toBe('r. The answer was not validated, so its tier and score are calculated by ROC.');
  });

  it.each([
    ['link', 'The link step found this answer does not meet the requirement.'],
    ['critique', 'The critique step refused the proposed link.'],
    ['check', 'A code check refused the link.'],
  ] as const)('a not-linked answer names the step that decided (%s) and its reason', (step, text) => {
    const v = requirementLinkAssessment({ ...base, linked: false, aiLinked: false,
      assessment: { linked: false, reason: 'No regulation is stated.', decided_by: step } });
    expect(v.status).toBe('not_linked');
    expect(v.detail).toBe(`${text} No regulation is stated. Link it to set how strongly it informs the requirement.`);
  });

  it('a No answer is not a candidate', () => {
    const v = requirementLinkAssessment({ ...base, answeredYes: false, linked: false, aiLinked: false });
    expect(v.status).toBe('not_a_candidate');
    expect(v.detail).toContain('only from Yes answers');
  });

  it('a link the user added says so, with the analysis reason it had not linked', () => {
    const v = requirementLinkAssessment({ ...base, linked: true, aiLinked: false,
      assessment: { linked: false, reason: 'No regulation is stated.', decided_by: 'link' } });
    expect(v.label).toBe('Linked by you');
    expect(v.detail).toContain('The analysis had not linked it: No regulation is stated.');
  });

  it('an AI link the user removed says so, with the analysis reason', () => {
    const v = requirementLinkAssessment({ ...base, linked: false, aiLinked: true,
      assessment: { linked: true, reason: 'meets it', decided_by: 'critique' } });
    expect(v).toEqual({ status: 'unlinked_by_user', label: 'Unlinked by you',
      detail: 'The analysis linked this answer: meets it. You unlinked it, so it no longer counts.' });
  });

  it('a Yes answer with no recorded assessment is not assessed', () => {
    expect(requirementLinkAssessment({ ...base, linked: false, aiLinked: false }).status).toBe('not_assessed');
  });
});
