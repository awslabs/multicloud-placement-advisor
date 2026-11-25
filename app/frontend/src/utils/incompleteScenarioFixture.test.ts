/* Tests that the committed incomplete scenario fixture drives the completion summary as its expectation.md says. */
import { flattenQuestionsDoc } from './questionSections';
import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { computeCompletionSummary } from './assessmentCompletion';
import { scenarioFromWire } from './adapters';
import type { QuestionCompletion } from '../types/contracts';

/**
 * The test reads the real files from the repo (tests/scenarios/incomplete/partial-mid-assessment and
 * data/questions.json), not a hand-built copy, so the fixture and the logic are tested together and a
 * mismatch in either is caught.
 */

// app/frontend/src/utils -> repo root is four levels up.
const REPO_ROOT = resolve(__dirname, '../../../..');
const SCENARIO_PATH = resolve(
  REPO_ROOT,
  'tests/scenarios/incomplete/partial-mid-assessment/scenario.json',
);
const QUESTIONS_PATH = resolve(REPO_ROOT, 'data/questions.json');

const readJson = (p: string): unknown => JSON.parse(readFileSync(p, 'utf-8'));

/** The ordered questions (id and category), read from the real questions configuration so the test follows
 *  the shipped question set rather than a hard-coded list. */
const orderedQuestionIds = (): { id: string; category?: string }[] => {
  const doc = readJson(QUESTIONS_PATH) as {
    workloadContextQuestions: { id: string }[];
    decisionPointQuestions: Record<string, { id: string }[]>;
  };
  // In authored order, each with its configured type and (decision) list: gravity, differentiation,
  // commercial, organizational.
  return flattenQuestionsDoc<{ id: string; category?: string }>(doc);
};

describe('incomplete scenario fixture: partial-mid-assessment', () => {
  const scenario = scenarioFromWire(readJson(SCENARIO_PATH));
  const completion = scenario.question_completion as Record<string, QuestionCompletion> | undefined;
  const ids = orderedQuestionIds();
  const summary = computeCompletionSummary(ids, completion);

  it('parses as a valid scenario with a completion map covering every question', () => {
    expect(completion).toBeDefined();
    expect(Object.keys(completion ?? {}).sort()).toEqual(ids.map((q) => q.id).sort());
  });

  it('every answered response has a non-not_answered status (no orphan statuses)', () => {
    for (const r of scenario.question_responses) {
      expect(completion?.[r.question_id]).not.toBe('not_answered');
      expect(completion?.[r.question_id]).toBeDefined();
    }
  });

  it('is incomplete with 17 of 41 answered', () => {
    expect(summary.total).toBe(41);
    expect(summary.answered).toBe(17);
    expect(summary.complete).toBe(false);
  });

  it('reports DPQ_G005 as the earliest unanswered question', () => {
    expect(summary.firstUnanswered).toBe('DPQ_G005');
  });

  it('matches the per-section breakdown documented in expectation.md', () => {
    const section = (key: string) => summary.bySection.find((s) => s.key === key)!;
    expect(section('workload')).toMatchObject({ answered: 10, total: 10 });        // complete
    expect(section('gravity')).toMatchObject({ answered: 4, total: 6 });           // partial
    expect(section('differentiation')).toMatchObject({ answered: 3, total: 12 });  // partial
    expect(section('commercial')).toMatchObject({ answered: 0, total: 8 });        // not started
    expect(section('organizational')).toMatchObject({ answered: 0, total: 5 });    // not started
  });
});
