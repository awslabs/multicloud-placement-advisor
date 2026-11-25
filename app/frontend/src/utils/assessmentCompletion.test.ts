/* Tests the completion summary: answered states, per-section counts and the first unanswered question. */
import { describe, expect, it } from 'vitest';
import {
  computeCompletionSummary,
  isAnswered,
  completionOf,
} from './assessmentCompletion';
import type { QuestionCompletion } from '../types/contracts';

// Type and section come from config (category + the decisionPointQuestions list), not the id.
const ids = [
  { id: 'WCQ001', category: 'workload_context' },
  { id: 'WCQ002', category: 'workload_context' },
  { id: 'DPQ_G001', category: 'decision_point', group: 'gravity' },
  { id: 'DPQ_D001', category: 'decision_point', group: 'differentiation' },
  { id: 'DPQ_O001', category: 'decision_point', group: 'organizational' },
];

describe('assessment completion', () => {
  it('counts validated and skipped as answered, not_answered as incomplete', () => {
    expect(isAnswered('validated')).toBe(true);
    expect(isAnswered('skipped')).toBe(true);
    expect(isAnswered('not_answered')).toBe(false);
    expect(isAnswered(undefined)).toBe(false);
  });

  it('defaults absent entries to not_answered', () => {
    expect(completionOf({}, 'WCQ001')).toBe('not_answered');
    expect(completionOf({ WCQ001: 'validated' }, 'WCQ001')).toBe('validated');
    expect(completionOf(undefined, 'WCQ001')).toBe('not_answered');
  });

  it('reports complete only when every question is answered', () => {
    const completion: Record<string, QuestionCompletion> = {
      WCQ001: 'validated', WCQ002: 'skipped', DPQ_G001: 'validated',
      DPQ_D001: 'validated', DPQ_O001: 'skipped',
    };
    const s = computeCompletionSummary(ids, completion);
    expect(s.complete).toBe(true);
    expect(s.answered).toBe(5);
    expect(s.total).toBe(5);
    expect(s.firstUnanswered).toBeNull();
  });

  it('finds the earliest unanswered question in canonical order', () => {
    const completion: Record<string, QuestionCompletion> = {
      WCQ001: 'validated',
      // WCQ002 not answered
      DPQ_G001: 'validated',
    };
    const s = computeCompletionSummary(ids, completion);
    expect(s.complete).toBe(false);
    expect(s.firstUnanswered).toBe('WCQ002');
    expect(s.answered).toBe(2);
  });

  it('amber (skipped) does not block completeness; only grey does', () => {
    const completion: Record<string, QuestionCompletion> = {
      WCQ001: 'skipped', WCQ002: 'skipped', DPQ_G001: 'skipped',
      DPQ_D001: 'skipped', DPQ_O001: 'skipped',
    };
    const s = computeCompletionSummary(ids, completion);
    expect(s.complete).toBe(true);
    expect(s.firstUnanswered).toBeNull();
  });

  it('breaks down completion by section', () => {
    const completion: Record<string, QuestionCompletion> = {
      WCQ001: 'validated', // WCQ002 grey
      DPQ_G001: 'validated',
    };
    const s = computeCompletionSummary(ids, completion);
    const wcq = s.bySection.find((x) => x.key === 'workload')!;
    expect(wcq.answered).toBe(1);
    expect(wcq.total).toBe(2);
    const gravity = s.bySection.find((x) => x.key === 'gravity')!;
    expect(gravity.answered).toBe(1);
    expect(gravity.total).toBe(1);
  });

  it('puts a question in the section of the list it sits in, whatever its id', () => {
    const s = computeCompletionSummary([{ id: 'WCQ001', category: 'decision_point', group: 'commercial' }], {});
    expect(s.bySection).toEqual([{ key: 'commercial', label: 'Commercial', answered: 0, total: 1 }]);
  });

  it('treats an empty question set as not complete', () => {
    const s = computeCompletionSummary([], {});
    expect(s.complete).toBe(false);
    expect(s.total).toBe(0);
  });
});
