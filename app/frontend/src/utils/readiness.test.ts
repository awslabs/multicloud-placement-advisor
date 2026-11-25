/**
 * Tests the readiness display helpers: ranges are derived from the bands the API sends, and the colour follows
 * the band's configured status. No threshold lives in the UI.
 */
import { describe, expect, it } from 'vitest';
import type { ReadinessBand } from '../types';
import { bandRange, READINESS_STATUS_COLOUR, readinessBand } from './readiness';

const BANDS: ReadinessBand[] = [
  { min: 80, category: 'Excellent', status: 'success' },
  { min: 60, category: 'Good', status: 'success' },
  { min: 40, category: 'Moderate', status: 'warning' },
  { min: 20, category: 'Poor', status: 'error' },
  { min: 0, category: 'Critical', status: 'error' },
];

describe('readiness helpers', () => {
  it('derives each band range from its own min and the next band up', () => {
    expect(BANDS.map((_, i) => bandRange(BANDS, i))).toEqual(['80–100', '60–79', '40–59', '20–39', '0–19']);
  });

  it('follows the configuration when the bands change', () => {
    const custom: ReadinessBand[] = [
      { min: 70, category: 'Ready', status: 'success' },
      { min: 0, category: 'Not ready', status: 'error' },
    ];
    expect(custom.map((_, i) => bandRange(custom, i))).toEqual(['70–100', '0–69']);
    const decimal = [{ ...custom[0], min: 62.5 }, custom[1]];
    expect(decimal.map((_, i) => bandRange(decimal, i))).toEqual(['62.5–100', '0 to under 62.5']);
  });

  it('takes the band and its colour from the result, not from the score', () => {
    const band = readinessBand({ band: BANDS[2], bands: BANDS });
    expect(band?.category).toBe('Moderate');
    expect(READINESS_STATUS_COLOUR[band!.status]).toBe('#d97706');
    expect(readinessBand(undefined)).toBeNull();
  });
});
