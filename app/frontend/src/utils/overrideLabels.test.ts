/* Tests the shared override wording, the override lines built from saved edits, and which rationale a factor
   contribution shows. */
import { describe, expect, it } from 'vitest';
import { aiSaidText, factorChangeText, factorContributionRationale, factorOverrideLines, gravityOverrideLines, LINK_REMOVED_TEXT, linkAddedText, requirementOverrideLines, scoreChangeText } from './overrideLabels';

describe('override wording (shared by Review & Adjust and Results)', () => {
  it('uses Review\'s exact wording', () => {
    expect(factorChangeText({ source: 'ai', sign: -1, aiValue: 5, aiTier: 'Medium', value: 8, tier: 'Large' })).toBe('AI picked −5 (Medium); you set −8 (Large).');
    expect(factorChangeText({ source: 'tier_max_no', sign: 1, aiValue: 3, aiTier: 'Small', value: 6, tier: 'Medium' })).toBe('Tier maximum was +3 (Small); you set +6 (Medium).');
    expect(scoreChangeText({ aiTier: 'Large', aiScore: 8, tier: 'Small', score: 2 })).toBe('AI picked Large/8, you set Small/2');
    expect(scoreChangeText({ aiTier: 'Medium', aiScore: 5, tier: 'Large', score: 9, unvalidated: true })).toBe('ROC (not validated) set Medium/5, you set Large/9');
    expect(LINK_REMOVED_TEXT).toBe('AI linked this; you removed it — no longer affects this requirement.');
    expect(linkAddedText('Medium', 5)).toBe('AI did not link this; you linked it and set Medium/5.');
    expect(aiSaidText('data in one provider')).toBe('AI said: "data in one provider"');
  });

  it('saved edits: value change, rationale change ("AI said"), or nothing', () => {
    const base = { question_id: 'Q1', factor_id: 'F005', tier: 'Medium' as const, value: 5, ai_tier: 'Medium' as const, ai_value: 5, sign: -1, source: 'ai', ai_rationale: '' };
    expect(factorOverrideLines(base)).toEqual([]);
    expect(factorOverrideLines({ ...base, rationale: 'mine', ai_rationale: 'theirs' })).toEqual(['AI said: "theirs"']);
    expect(factorOverrideLines({ ...base, value: 8, tier: 'Large' })).toEqual(['AI picked −5 (Medium); you set −8 (Large).']);
    expect(factorOverrideLines(undefined)).toEqual([]);
    const pull = { question_id: 'Q1', provider: 'aws', tier: 'Large' as const, score: 9, ai_tier: 'Medium' as const, ai_score: 5, rationale: 'mine', ai_rationale: 'AI pull' };
    expect(gravityOverrideLines(pull)).toEqual(['AI picked Medium/5, you set Large/9', 'AI said: "AI pull"']);
    const link = { question_id: 'Q1', requirement_id: 'REQ010', tier: 'Large' as const, score: 8, ai_tier: 'Large' as const, ai_score: 8, linked: false, ai_linked: true, rationale: '' };
    expect(requirementOverrideLines(link)).toEqual([LINK_REMOVED_TEXT]);
  });
});

describe('factorChangeText for a not-linked candidate', () => {
  it('says the AI did not link it and what the user set', () => {
    expect(factorChangeText({ source: 'not_linked', sign: -1, aiValue: 0, aiTier: 'Small', value: 5, tier: 'Medium' }))
      .toBe('AI did not link this; you linked it and set −5 (Medium).');
  });
});

describe('factorContributionRationale (the reason shown for a factor contribution)', () => {
  const authored = 'Yes — concentration-based drivers. Low multicloud maturity increases operational complexity';
  it("shows the AI's own sentence when the AI sized it, never the authored template", () => {
    expect(factorContributionRationale('ai', ' AWS has a regulator direction… meets Large. ', authored))
      .toBe('AWS has a regulator direction… meets Large.');
  });
  it('falls back to the authored rationale for other sources or a blank AI text', () => {
    expect(factorContributionRationale('tier_max_no', 'ignored', authored)).toBe(authored);
    expect(factorContributionRationale('roc_unvalidated', undefined, authored)).toBe(authored);
    expect(factorContributionRationale('ai', '   ', authored)).toBe(authored);
  });
  it('returns undefined when there is nothing to show', () => {
    expect(factorContributionRationale('ai', '', '')).toBeUndefined();
    expect(factorContributionRationale(undefined, undefined, undefined)).toBeUndefined();
  });
});
