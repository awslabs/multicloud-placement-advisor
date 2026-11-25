/* Tests the requirement link rows on Results: AI links, overrides, added and removed links, and the read-only link
   assessment text. */
import { describe, expect, it } from 'vitest';
import { requirementLinkRows } from './requirementLinks';
import { editsToWire } from './reviewEdits';

const accepted = [{
  requirement_id: 'REQ016', informing_questions: ['DPQ_D002', 'DPQ_O003', 'WCQ004'],
  informing_question_tiers: { DPQ_D002: 'Large' as const, DPQ_O003: 'Small' as const, WCQ004: 'Medium' as const },
  informing_question_scores: { DPQ_D002: 9, DPQ_O003: 2, WCQ004: 5 },
  informing_question_rationales: { DPQ_D002: 'AI: regulator mandates exit', DPQ_O003: 'my reason', WCQ004: 'added by me' },
  informing_question_quotes: { DPQ_D002: 'the regulator requires an exit plan', DPQ_O003: 'Terraform across providers' },
  informing_question_conditions: { DPQ_D002: 'a regulatory mandate', DPQ_O003: 'a stated portability choice' },
}];

const edits = editsToWire({}, {
  'DPQ_O003|REQ016': { tier: 'Small', score: 2, aiTier: 'Medium', aiScore: 5, linked: true, aiLinked: true, rationale: 'my reason',
    aiRationale: 'AI: some lock-in', aiQuote: 'Terraform across providers', aiCondition: 'a stated portability choice' },
  'WCQ004|REQ016': { tier: 'Medium', score: 5, aiTier: 'Small', aiScore: 0, linked: true, aiLinked: false, rationale: 'added by me' },
  'DPQ_G001|REQ016': { tier: 'Large', score: 8, aiTier: 'Large', aiScore: 8, linked: false, aiLinked: true, rationale: 'AI: data in one provider',
    aiRationale: 'AI: data in one provider', aiQuote: '900TB in BigQuery', aiCondition: 'data concentrated' },
});

describe('requirementLinkRows', () => {
  const rows = requirementLinkRows(accepted, edits);
  const row = (qid: string) => rows.find((r) => r.questionId === qid);

  it('an untouched AI link shows the AI\'s rationale, quote and condition', () => {
    expect(row('DPQ_D002')).toEqual({ requirementId: 'REQ016', questionId: 'DPQ_D002', value: 'Large/9', source: 'AI', lines: [
      'AI: regulator mandates exit', 'Quote: "the regulator requires an exit plan"', 'Condition met: a regulatory mandate'],
      link: 'Linked. The analysis linked this answer to REQ016.' });
  });

  it('an overridden link shows the user\'s values labelled with what the AI said, keeping the AI\'s evidence', () => {
    expect(row('DPQ_O003')).toMatchObject({ value: 'Small/2', source: 'You', lines: [
      'my reason', 'Quote: "Terraform across providers"', 'Condition met: a stated portability choice',
      'AI picked Medium/5, you set Small/2', 'AI said: "AI: some lock-in"'] });
  });

  it('a link the user added says so', () => {
    expect(row('WCQ004')).toMatchObject({ source: 'You (added)', lines: ['added by me', 'AI did not link this; you linked it and set Medium/5.'] });
  });

  it('an AI link the user removed is still shown, with the AI\'s evidence', () => {
    expect(row('DPQ_G001')).toMatchObject({ value: 'Large/8', source: 'Removed by you', lines: [
      'AI: data in one provider', 'Quote: "900TB in BigQuery"', 'Condition met: data concentrated',
      'AI linked this; you removed it — no longer affects this requirement.'] });
  });

  it('with no saved edits every link is the AI\'s', () => {
    expect(requirementLinkRows(accepted, null).map((r) => r.source)).toEqual(['AI', 'AI', 'AI']);
  });
});

describe('requirementLinkRows link assessments (read-only, Results)', () => {
  const withLinks = [{
    ...accepted[0],
    link_assessments: {
      DPQ_D002: { linked: true, reason: 'The answer says "exit plan": meets it.', decided_by: 'critique' as const },
      DPQ_G001: { linked: true, reason: 'data in one provider meets it.', decided_by: 'critique' as const },
      WCQ009: { linked: false, reason: '', decided_by: 'link' as const },
      WCQ010: { linked: false, reason: 'The answer says "skills gap": that is not a regulation.', decided_by: 'critique' as const },
    },
  }];
  const rows = requirementLinkRows(withLinks, edits);
  const row = (qid: string) => rows.find((r) => r.questionId === qid);

  it('a linked row shows the critique', () => {
    expect(row('DPQ_D002')?.link).toBe('Linked. The answer says "exit plan": meets it.');
  });

  it('an AI link the user removed shows that, with the critique', () => {
    expect(row('DPQ_G001')?.link).toBe('Unlinked by you. The analysis linked this answer: data in one provider meets it. You unlinked it, so it no longer counts.');
  });

  it('a proposed link the critique refused is listed with its reason and no Link hint', () => {
    expect(row('WCQ010')).toEqual({ requirementId: 'REQ016', questionId: 'WCQ010', value: '—', source: 'Not linked', lines: [],
      link: 'Not linked. The critique step refused the proposed link. The answer says "skills gap": that is not a regulation.' });
  });

  it('a Yes answer the link step did not propose is not listed (no reason beyond "does not meet it")', () => {
    expect(row('WCQ009')).toBeUndefined();
  });

  it('a link the user added says so', () => {
    expect(row('WCQ004')?.link).toBe('Linked by you. You linked this question to REQ016 in Review & Adjust.');
  });
});
