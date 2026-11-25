/* Tests editing a question's factor links (set, keep rationale, remove), their labels, and that a No answer
   cannot decrease a factor. */
import { describe, expect, it } from 'vitest';
import { factorLinks, impactSymbol, NEW_LINK, NO_IMPACT_OPTIONS, removeFactorImpact, setFactorImpact } from './questionImpact';

describe('question factor impact', () => {
  it('sets a new link with the chosen directions', () => {
    const q: Record<string, unknown> = { id: 'Q1', affectedFactors: {} };
    setFactorImpact(q, 'F001', { yes: 'decrease', no: 'increase' });
    expect(factorLinks(q).F001).toEqual({ yes: { impact: 'decrease' }, no: { impact: 'increase' } });
  });

  it('keeps the authored rationale when only the direction changes', () => {
    const q: Record<string, unknown> = {
      affectedFactors: { F002: { yes: { impact: 'decrease', rationale: 'Y why' }, no: { impact: 'neutral', rationale: 'N why' } } },
    };
    setFactorImpact(q, 'F002', { yes: 'decrease', no: 'increase' });
    expect(factorLinks(q).F002).toEqual({
      yes: { impact: 'decrease', rationale: 'Y why' }, no: { impact: 'increase', rationale: 'N why' },
    });
  });

  it('removes a link and leaves the others', () => {
    const q: Record<string, unknown> = { affectedFactors: { F001: NEW_LINK, F002: NEW_LINK } };
    removeFactorImpact(q, 'F001');
    expect(Object.keys(factorLinks(q))).toEqual(['F002']);
  });

  it('treats a question with no links as an empty map', () => {
    expect(factorLinks({ id: 'DPQ_C003' })).toEqual({});
  });

  it('labels each direction', () => {
    expect([impactSymbol('increase'), impactSymbol('decrease'), impactSymbol('neutral')]).toEqual(['↑', '↓', '–']);
  });

  it('does not offer Decrease for a No answer', () => {
    expect(NO_IMPACT_OPTIONS.find((o) => o.id === 'decrease')?.disabled).toBe(true);
    expect(NO_IMPACT_OPTIONS.filter((o) => !o.disabled).map((o) => o.id)).toEqual(['increase', 'neutral']);
  });
});
