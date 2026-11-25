/* Tests tier assignment from bands, the tier midpoint, gravity tiers, and reading bands from a configuration
   snapshot. */
import { describe, expect, it } from 'vitest';
import {
  configuredBands, midpointForTier, tierForGravityScore, tierForValue,
} from './tierBands';
import type { ModelConfigSnapshot } from '../types/contracts';

const narrow = { Small: { min: 1, max: 1 }, Medium: { min: 2, max: 3 }, Large: { min: 4, max: 5 } };
const wide = { Small: { min: 1, max: 4 }, Medium: { min: 5, max: 7 }, Large: { min: 8, max: 10 } };

const snapshot = {
  questions: {}, drivers: {},
  factors: { factors: [{ id: 'F001', tierBands: wide }, { id: 'F002' }] },
  requirements: { requirements: [{ id: 'REQ012', tierBands: narrow }] },
  model_config: { gravity: { tier_bands: narrow } },
} as unknown as ModelConfigSnapshot;

describe('tier bands from the configuration', () => {
  it('assigns the tier by the configured band, not fixed cut-offs', () => {
    expect(tierForValue(7, wide)).toBe('Medium');
    expect(tierForValue(8, wide)).toBe('Large');
    expect(tierForValue(4, narrow)).toBe('Large');
  });

  it('starts a chosen tier at the middle of its configured band', () => {
    expect(midpointForTier('Large', wide)).toBe(9);
    expect(midpointForTier('Small', narrow)).toBe(1);
  });

  it('gives a gravity score of 0 no tier', () => {
    expect(tierForGravityScore(0, narrow)).toBeNull();
    expect(tierForGravityScore(3, narrow)).toBe('Medium');
  });

  it('reads factor, requirement and gravity bands from a result snapshot', () => {
    const bands = configuredBands(snapshot);
    expect(bands.factor('F001')).toEqual(wide);
    expect(bands.requirement('REQ012')).toEqual(narrow);
    expect(bands.gravity).toEqual(narrow);
  });

  it('throws for an item the configuration gives no bands', () => {
    const bands = configuredBands(snapshot);
    expect(() => bands.factor('F002')).toThrow('Factor F002 has no Small, Medium and Large tier bands');
    expect(() => bands.requirement('REQ999')).toThrow('Requirement REQ999');
    expect(() => configuredBands(undefined).gravity).toThrow('Gravity');
  });
});
