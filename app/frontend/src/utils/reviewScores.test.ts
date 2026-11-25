/* Tests Review & Adjust's browser-side numbers: factor sums, requirement score and tier from links, and the
   requirement assessments sent with Accept. */
import { describe, expect, it } from 'vitest';
import { reviewedFactorScore, reviewedRequirement, reviewedRequirementsWire, type ReviewedLink } from './reviewScores';

const link = (over: Partial<ReviewedLink> = {}): ReviewedLink => ({
  tier: 'Medium', score: 5, linked: true, aiTier: 'Medium', aiScore: 5, aiLinked: true, rationale: 'AI said so', ...over,
});

describe('reviewedFactorScore', () => {
  it('sums sign x value over the factor\'s contributions only', () => {
    const edits = {
      'Q1|F001': { sign: 1, value: 6 }, 'Q2|F001': { sign: -1, value: 2 }, 'Q1|F002': { sign: 1, value: 9 },
    };
    expect(reviewedFactorScore('F001', edits)).toBe(4);
    expect(reviewedFactorScore('F003', edits)).toBe(0);
  });
});

describe('reviewedRequirement', () => {
  it('takes the highest set score and that link\'s tier', () => {
    const edits = { 'Q1|REQ001': link({ score: 3, tier: 'Small' }), 'Q2|REQ001': link({ score: 8, tier: 'Large' }) };
    expect(reviewedRequirement('REQ001', edits)).toEqual({ applicable: true, score: 8, tier: 'Large', linkedQuestions: ['Q1', 'Q2'] });
  });

  it('is not activated (grey, 0) when every link is removed', () => {
    const edits = { 'Q1|REQ001': link({ linked: false }), 'Q2|REQ001': link({ linked: false, score: 9 }) };
    expect(reviewedRequirement('REQ001', edits)).toEqual({ applicable: false, score: 0, tier: null, linkedQuestions: [] });
  });

  it('ignores Not Set links (score 0)', () => {
    const edits = { 'Q1|REQ002': link({ score: 0, aiLinked: false }) };
    expect(reviewedRequirement('REQ002', edits).applicable).toBe(false);
  });
});

describe('reviewedRequirementsWire', () => {
  const base = [
    { requirement_id: 'REQ001', applicable: true, difficulty_level: 8, activated_drivers: { DRV002: 'r' }, notes: 'n',
      informing_question_quotes: { Q1: 'the user words' }, informing_question_conditions: { Q1: 'the criterion' } },
    { requirement_id: 'REQ002', applicable: false, difficulty_level: 0, activated_drivers: {}, notes: '' },
  ];

  it('sends every requirement, with an untouched one exactly as the AI scored it', () => {
    const wire = reviewedRequirementsWire(base, { 'Q1|REQ001': link({ score: 8, tier: 'Large', aiScore: 8, aiTier: 'Large' }) });
    expect(wire.map((r) => r.requirement_id)).toEqual(['REQ001', 'REQ002']);
    expect(wire[0]).toMatchObject({
      applicable: true, difficulty_level: 8, difficulty_tier: 'Large', informing_questions: ['Q1'],
      informing_question_scores: { Q1: 8 }, activated_drivers: { DRV002: 'r' },
    });
    expect(wire[0].source).toBeUndefined();
    expect(wire[1]).toMatchObject({ applicable: false, difficulty_level: 0, difficulty_tier: null, informing_questions: [] });
  });

  it('passes the AI\'s quote and condition through for its links, also when the user changed the score', () => {
    const unchanged = reviewedRequirementsWire(base, { 'Q1|REQ001': link({ score: 8, aiScore: 8 }) })[0];
    expect(unchanged.informing_question_quotes).toEqual({ Q1: 'the user words' });
    expect(unchanged.informing_question_conditions).toEqual({ Q1: 'the criterion' });
    const changed = reviewedRequirementsWire(base, { 'Q1|REQ001': link({ score: 3, aiScore: 8, rationale: 'mine' }) })[0];
    expect(changed).toMatchObject({ difficulty_level: 3, informing_question_rationales: { Q1: 'mine' },
      informing_question_quotes: { Q1: 'the user words' }, source: 'user' });
  });

  it('a link the user added carries no AI evidence', () => {
    const added = { tier: 'Medium' as const, score: 5, aiTier: 'Small' as const, aiScore: 0, linked: true, aiLinked: false, rationale: 'why' };
    const wire = reviewedRequirementsWire(base, { 'Q9|REQ001': added })[0];
    expect(wire.informing_question_quotes).toEqual({});
    expect(wire.informing_question_conditions).toEqual({});
  });

  it('unlinking everything deactivates the requirement at 0, tagged as the user\'s change', () => {
    const wire = reviewedRequirementsWire(base, { 'Q1|REQ001': link({ score: 8, aiScore: 8, linked: false }) });
    expect(wire[0]).toMatchObject({ applicable: false, difficulty_level: 0, informing_questions: [], source: 'user' });
  });

  it('linking a question on a grey requirement activates it once a level is set', () => {
    const fresh = { tier: 'Small' as const, score: 0, aiTier: 'Small' as const, aiScore: 0, linked: true, aiLinked: false, rationale: '' };
    expect(reviewedRequirementsWire(base, { 'Q5|REQ002': fresh })[1]).toMatchObject({ applicable: false, source: 'user' });
    const set = { ...fresh, score: 6, tier: 'Medium' as const, rationale: 'My reason' };
    expect(reviewedRequirementsWire(base, { 'Q5|REQ002': set })[1]).toMatchObject({
      applicable: true, difficulty_level: 6, difficulty_tier: 'Medium', informing_questions: ['Q5'],
      informing_question_rationales: { Q5: 'My reason' }, source: 'user',
    });
  });
});

describe('reviewedRequirementsWire link assessments', () => {
  it("passes the analysis's link judgements through unchanged, linked or not", () => {
    const la = {
      Q1: { linked: true, reason: 'critique text', decided_by: 'critique' as const },
      Q2: { linked: false, reason: 'no condition stated', decided_by: 'link' as const },
    };
    const wire = reviewedRequirementsWire([{ requirement_id: 'REQ001', link_assessments: la }], {
      'Q1|REQ001': link({ score: 8, tier: 'Large', aiScore: 8, aiTier: 'Large' }),
    });
    expect(wire[0].link_assessments).toEqual(la);
    expect(reviewedRequirementsWire([{ requirement_id: 'REQ002' }], {})[0].link_assessments).toEqual({});
  });
});
