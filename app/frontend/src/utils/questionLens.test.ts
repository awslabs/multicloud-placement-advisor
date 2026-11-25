/**
 * Tests that question chips and expanded rows follow the selected factor (the lens): no lens shows the total across
 * factors; a lens shows that factor's impact only, "—" when the question cannot move the factor, "not linked"
 * when the analysis judged it not linked, and 0 when the factor is configured as neutral for the answer; expanded
 * rows are filtered to the lens factor.
 */
import { describe, expect, it } from 'vitest';
import { lensFactorRows, questionChipView } from './questionLens';
import { NOT_LINKED_SOURCE } from './unvalidated';

describe('questionChipView', () => {
  it('shows the total across factors when no factor is selected', () => {
    expect(questionChipView({ lensFactor: null, factorIds: ['F001', 'F005'], lensImpact: 0, total: -4 }))
      .toEqual({ score: -4, text: '-4' });
  });

  it("shows only the selected factor's impact, not the total", () => {
    // A lens on one scored factor shows that factor's own value (-2), not the question's total (-6).
    expect(questionChipView({ lensFactor: 'F003', factorIds: ['F001', 'F003', 'F005'], lensSource: 'ai', lensImpact: -2, total: -6 }))
      .toEqual({ score: -2, text: '-2' });
  });

  it('marks a pair the analysis judged not linked, in the neutral colour (score 0), instead of the total', () => {
    expect(questionChipView({ lensFactor: 'F001', factorIds: ['F001', 'F005'], lensSource: NOT_LINKED_SOURCE, lensImpact: 0, total: -4 }))
      .toEqual({ score: 0, text: 'not linked' });
  });

  it('shows a dash when the question cannot move the selected factor', () => {
    expect(questionChipView({ lensFactor: 'F007', factorIds: ['F001', 'F005'], lensImpact: 0, total: -4 }))
      .toEqual({ score: null, text: '—' });
  });

  it('shows 0 in the neutral colour for a factor configured as neutral for the answer (mapped, no contribution)', () => {
    // A neutral factor is in factorIds (it is mapped) but has no applied contribution, so its impact is 0.
    expect(questionChipView({ lensFactor: 'F001', factorIds: ['F001', 'F006'], lensImpact: 0, total: 0 }))
      .toEqual({ score: 0, text: '0' });
    expect(questionChipView({ lensFactor: null, factorIds: ['F001', 'F006'], lensImpact: 0, total: 0, allNotLinked: false }))
      .toEqual({ score: 0, text: '0' });
  });

  it('shows a positive impact with a plus sign', () => {
    expect(questionChipView({ lensFactor: 'F001', factorIds: ['F001'], lensSource: 'tier_max_no', lensImpact: 10, total: 10 }))
      .toEqual({ score: 10, text: '+10' });
  });
});

describe('questionChipView with no factor selected', () => {
  it('reads "not linked" in the neutral colour (score 0) when every candidate factor was judged not linked', () => {
    expect(questionChipView({ lensFactor: null, factorIds: ['F003'], lensImpact: 0, total: 0, allNotLinked: true }))
      .toEqual({ score: 0, text: 'not linked' });
  });

  it('shows the total when at least one candidate is linked, even if others are not', () => {
    expect(questionChipView({ lensFactor: null, factorIds: ['F001', 'F005'], lensImpact: 0, total: -4, allNotLinked: false }))
      .toEqual({ score: -4, text: '-4' });
  });
});

describe('questionChipView for a question mapped to no factor', () => {
  it('shows a faded dash, not 0, with or without a factor selected', () => {
    expect(questionChipView({ lensFactor: null, factorIds: [], lensImpact: 0, total: 0 })).toEqual({ score: null, text: '—' });
    expect(questionChipView({ lensFactor: 'F001', factorIds: [], lensImpact: 0, total: 0 })).toEqual({ score: null, text: '—' });
  });
});

describe('lensFactorRows', () => {
  it('returns every factor when none is selected', () => {
    expect(lensFactorRows(['F001', 'F003', 'F005'], null)).toEqual(['F001', 'F003', 'F005']);
  });

  it('returns only the selected factor', () => {
    expect(lensFactorRows(['F001', 'F003', 'F005'], 'F001')).toEqual(['F001']);
  });

  it('returns nothing when the question cannot move the selected factor', () => {
    expect(lensFactorRows(['F001', 'F005'], 'F007')).toEqual([]);
  });
});
