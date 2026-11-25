/* Tests factorEffect (helps/hurts from score x weight), its labels, weightStrength and the Config slider-end
   labels from weightAxisLabels. */
import { describe, expect, it } from 'vitest';
import { factorEffect, factorEffectLabel, weightAxisLabels, weightStrength } from './factorEffect';

describe('factorEffect', () => {
  it('same signs help, different signs hurt, zero has no effect', () => {
    expect(factorEffect(-8, -0.8)).toBe('helps');   // Data Gravity present, Performance: co-location helps
    expect(factorEffect(-8, 0.8)).toBe('hurts');    // Data Gravity present, Cost
    expect(factorEffect(5, 0.5)).toBe('helps');
    expect(factorEffect(5, -0.5)).toBe('hurts');
    expect(factorEffect(0, 0.8)).toBe('none');
    expect(factorEffect(-8, 0)).toBe('none');
  });

  it('labels the effect', () => {
    expect(factorEffectLabel('helps')).toBe('Helps');
    expect(factorEffectLabel('hurts')).toBe('Hurts');
    expect(factorEffectLabel('none')).toBe('No effect');
  });
});

describe('weightStrength', () => {
  it('reads the Small/Medium/Large weight levels back as words, ignoring the sign', () => {
    expect(weightStrength(0.8)).toBe('strong');
    expect(weightStrength(-0.8)).toBe('strong');
    expect(weightStrength(0.5)).toBe('moderate');
    expect(weightStrength(-0.2)).toBe('slight');
    expect(weightStrength(0)).toBe('none');
  });
});

describe('weightAxisLabels (Config factor-weight slider ends)', () => {
  it('a + stored weight: a bigger + factor score helps, so +1.0 is "helps"', () => {
    // Hardware/Platform Specifics → Vendor Lock-in Avoidance (+0.50): no specific hardware helps.
    expect(weightAxisLabels(0.5)).toEqual({ minus: 'hurts', plus: 'helps' });
  });

  it('a − stored weight: a bigger − factor score helps, so −1.0 is "helps"', () => {
    // Hardware/Platform Specifics → Performance (−0.50) and Data Gravity → Performance (−0.80).
    expect(weightAxisLabels(-0.5)).toEqual({ minus: 'helps', plus: 'hurts' });
    expect(weightAxisLabels(-0.8)).toEqual({ minus: 'helps', plus: 'hurts' });
  });

  it('a new pair (0) gets the + layout', () => {
    expect(weightAxisLabels(0)).toEqual({ minus: 'hurts', plus: 'helps' });
  });

  it('the end the stored weight sits on agrees with the analysis effect for the score that driver favours', () => {
    // Performance −0.50 with a hardware-specific workload (−2): analysis says helps, slider handle is on "helps".
    expect(factorEffect(-2, -0.5)).toBe('helps');
    expect(weightAxisLabels(-0.5).minus).toBe('helps');
    // Vendor Lock-in Avoidance +0.50 with the same workload (−2): analysis says hurts, the − end reads "hurts".
    expect(factorEffect(-2, 0.5)).toBe('hurts');
    expect(weightAxisLabels(0.5).minus).toBe('hurts');
  });
});
