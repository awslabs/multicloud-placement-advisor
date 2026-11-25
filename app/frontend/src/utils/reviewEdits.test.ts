/* Tests the saved review edits: editsToWire keeps only real overrides with the AI's original, and applySavedEdits
   re-applies them on a new analysis. */
import { describe, expect, it } from 'vitest';
import { applySavedEdits, editsToWire, type FactorEdit, type ReqQEdit } from './reviewEdits';
import type { GravityEdit } from '../components/ProviderGravityReview';
import type { ReviewEditsWire } from '../types/contracts';

const factor = (over: Partial<FactorEdit> = {}): FactorEdit => ({
  tier: 'Medium', value: 5, aiTier: 'Medium', aiValue: 5, sign: -1, source: 'ai', rationale: 'AI factor reason', aiRationale: 'AI factor reason', ...over,
});
const link = (over: Partial<ReqQEdit> = {}): ReqQEdit => ({
  tier: 'Large', score: 8, aiTier: 'Large', aiScore: 8, linked: true, aiLinked: true, rationale: 'AI link reason',
  aiRationale: 'AI link reason', aiQuote: 'the user words', aiCondition: 'the criterion', ...over,
});
const gravity = (over: Partial<GravityEdit> = {}): GravityEdit => ({
  tier: 'Medium', score: 5, aiTier: 'Medium', aiScore: 5, rationale: 'AI gravity reason', aiRationale: 'AI gravity reason', inverted: false, ...over,
});

describe('editsToWire: only real overrides, each with the AI original', () => {
  it('saves nothing when the user changed nothing', () => {
    const wire = editsToWire({ 'Q1|F005': factor() }, { 'Q1|REQ010': link() }, { 'Q1|aws': gravity() });
    expect(wire).toEqual({ factor_edits: [], requirement_edits: [], gravity_edits: [] });
  });

  it('saves a changed value with the AI\'s original value and rationale', () => {
    const wire = editsToWire({ 'Q1|F005': factor({ value: 8, tier: 'Large', rationale: 'mine' }) }, {}, {});
    expect(wire.factor_edits).toEqual([expect.objectContaining({
      value: 8, tier: 'Large', ai_value: 5, ai_tier: 'Medium', rationale: 'mine', ai_rationale: 'AI factor reason' })]);
  });

  it('a rationale-only change is an override', () => {
    const wire = editsToWire({}, { 'Q1|REQ010': link({ rationale: 'my reason' }) }, { 'Q1|aws': gravity({ rationale: 'my pull' }) });
    expect(wire.requirement_edits[0]).toMatchObject({ rationale: 'my reason', ai_rationale: 'AI link reason',
      ai_quote: 'the user words', ai_condition: 'the criterion', score: 8, ai_score: 8 });
    expect(wire.gravity_edits?.[0]).toMatchObject({ rationale: 'my pull', ai_rationale: 'AI gravity reason' });
  });

  it('a removed AI link keeps the AI\'s evidence; an added link records it was not the AI\'s', () => {
    const wire = editsToWire({}, {
      'Q1|REQ010': link({ linked: false }),
      'Q2|REQ010': { tier: 'Medium', score: 5, aiTier: 'Small', aiScore: 0, linked: true, aiLinked: false, rationale: 'added' },
    });
    expect(wire.requirement_edits).toEqual([
      expect.objectContaining({ question_id: 'Q1', linked: false, ai_linked: true, ai_quote: 'the user words', ai_rationale: 'AI link reason' }),
      expect.objectContaining({ question_id: 'Q2', linked: true, ai_linked: false, rationale: 'added' }),
    ]);
  });

  it('an unvalidated decision is saved even when the value was kept', () => {
    const wire = editsToWire({ 'Q1|F005': factor({ unvalidated: true, resolution: 'unvalidated' }) }, {});
    expect(wire.factor_edits[0]).toMatchObject({ unvalidated: true, unvalidated_resolution: 'unvalidated' });
  });
});

describe('applySavedEdits: the user wins, the AI fields come from the new analysis', () => {
  // The new analysis says something different from the run the user reviewed.
  const seeded = () => ({
    factorEdits: { 'Q1|F005': factor({ value: 6, aiValue: 6, tier: 'Medium', aiTier: 'Medium', rationale: 'new AI', aiRationale: 'new AI' }) },
    reqEdits: { 'Q1|REQ010': link({ score: 7, aiScore: 7, rationale: 'new AI link', aiRationale: 'new AI link', aiQuote: 'new quote' }) },
    gravityEdits: { 'Q1|aws': gravity({ score: 4, aiScore: 4, rationale: 'new AI pull', aiRationale: 'new AI pull' }) },
  });

  it('shows the user\'s override with the NEW run\'s AI values', () => {
    const saved: ReviewEditsWire = editsToWire(
      { 'Q1|F005': factor({ value: 9, tier: 'Large', rationale: 'mine' }) },
      { 'Q1|REQ010': link({ score: 3, tier: 'Small', rationale: 'my link' }) },
      { 'Q1|aws': gravity({ score: 9, tier: 'Large', rationale: 'my pull' }) },
    );
    const out = applySavedEdits(seeded(), saved);
    expect(out.factorEdits['Q1|F005']).toMatchObject({ value: 9, tier: 'Large', rationale: 'mine', aiValue: 6, aiRationale: 'new AI' });
    expect(out.reqEdits['Q1|REQ010']).toMatchObject({ score: 3, tier: 'Small', rationale: 'my link', aiScore: 7, aiQuote: 'new quote' });
    expect(out.gravityEdits['Q1|aws']).toMatchObject({ score: 9, rationale: 'my pull', aiScore: 4, aiRationale: 'new AI pull' });
  });

  it('a removed link stays removed; an added link is restored as the user\'s', () => {
    const saved = editsToWire({}, {
      'Q1|REQ010': link({ linked: false }),
      'Q5|REQ001': { tier: 'Medium', score: 5, aiTier: 'Small', aiScore: 0, linked: true, aiLinked: false, rationale: 'added by me' },
    });
    const out = applySavedEdits(seeded(), saved);
    expect(out.reqEdits['Q1|REQ010']).toMatchObject({ linked: false, aiLinked: true, aiScore: 7 });
    expect(out.reqEdits['Q5|REQ001']).toMatchObject({ linked: true, aiLinked: false, score: 5, rationale: 'added by me' });
  });

  it('no saved edits: the analysis as it is', () => {
    expect(applySavedEdits(seeded(), null)).toEqual(seeded());
  });
});
