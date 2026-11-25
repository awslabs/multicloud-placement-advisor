/* Tests the gravity strength index: rescaling onto 0-100, unchanged provider order, and null inputs. */
import { describe, expect, it } from 'vitest';
import { gravityStrengthIndex } from './gravityStrength';

describe('gravityStrengthIndex', () => {
  it('rescales the total onto 0-100 against the maximum possible', () => {
    expect(gravityStrengthIndex(139.0, 383.1)).toBeCloseTo(36.28, 2);
    expect(gravityStrengthIndex(0, 383.1)).toBe(0);
    expect(gravityStrengthIndex(383.1, 383.1)).toBe(100);
  });

  it('keeps the provider order', () => {
    const max = 383.1;
    const [azure, gcp, aws] = [139.0, 134.8, 34.6].map((t) => gravityStrengthIndex(t, max) as number);
    expect(azure).toBeGreaterThan(gcp);
    expect(gcp).toBeGreaterThan(aws);
  });

  it('returns null when the maximum is missing or not positive', () => {
    expect(gravityStrengthIndex(10, undefined)).toBeNull();
    expect(gravityStrengthIndex(10, 0)).toBeNull();
    expect(gravityStrengthIndex(null, 100)).toBeNull();
  });
});
