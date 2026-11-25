/* Tests that question sections come from the configured lists (not ids), and the id-only lookup through the
   remembered index (jsdom sessionStorage). */
import { beforeEach, describe, expect, it } from 'vitest';
import {
  flattenQuestionsDoc, groupBySection, isDecisionId, rememberQuestionIndex, sectionKeyOf, sectionLabel, sectionsOf,
} from './questionSections';

const doc = {
  workloadContextQuestions: [{ id: 'WCQ001', category: 'workload_context' }],
  decisionPointQuestions: {
    gravity: [{ id: 'DPQ_G001', category: 'decision_point' }],
    // A question filed under commercial is in Commercial whatever its id says.
    commercial: [{ id: 'DPQ_G099', category: 'decision_point' }],
  },
};

describe('questionSections', () => {
  beforeEach(() => sessionStorage.clear());

  it('takes sections from the list a question sits in, in configured order', () => {
    const flat = flattenQuestionsDoc<{ id: string; category: string }>(doc);
    expect(sectionsOf(flat).map((s) => s.key)).toEqual(['workload', 'gravity', 'commercial']);
    expect(sectionKeyOf(flat[2])).toBe('commercial');
    expect(groupBySection(flat).map((s) => [s.label, s.items.map((q) => q.id)])).toEqual([
      ['Workload Context', ['WCQ001']], ['Gravity', ['DPQ_G001']], ['Commercial', ['DPQ_G099']],
    ]);
  });

  it("reads a result's decision_type as the section", () => {
    expect(sectionKeyOf({ id: 'X', category: 'decision_point', decision_type: 'organizational' })).toBe('organizational');
    expect(sectionLabel('organizational')).toBe('Organizational');
  });

  it('knows a question id’s type from the remembered index, else from the answer shape', () => {
    expect(isDecisionId('WCQ001', { providerAnswers: { aws: 't' } })).toBe(true);   // nothing remembered: shape
    rememberQuestionIndex(flattenQuestionsDoc<{ id: string; category: string }>(doc));
    expect(isDecisionId('WCQ001', { providerAnswers: { aws: 't' } })).toBe(false);  // config says workload
    expect(isDecisionId('DPQ_G099')).toBe(true);
  });
});
