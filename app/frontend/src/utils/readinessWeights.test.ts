/* Tests that the readiness rows use the driver weights and contributions the engine reports. */
import { describe, expect, it } from 'vitest';
import { readinessRows } from './readinessWeights';

const drivers = [
  { id: 'DRV001', name: 'Performance', priority: 5, score: 80 },
  { id: 'DRV002', name: 'Cost', priority: 1, score: 40 },
];
const overall = (rows: { weight: number; contribution: number }[]) =>
  rows.reduce((s, r) => s + r.contribution, 0) / rows.reduce((s, r) => s + r.weight, 0);

describe('readinessRows', () => {
  it('uses the weights the engine reports (exponent 2: 1.00 and 0.04, overall 78.5)', () => {
    const result = { driver_details: {
      DRV001: { overall_weight: 1, overall_weighted_contribution: 80 },
      DRV002: { overall_weight: 0.04, overall_weighted_contribution: 1.6 },
    } };
    const rows = readinessRows(result, drivers);
    expect(rows.map(r => r.weight)).toEqual([1, 0.04]);
    expect(overall(rows)).toBeCloseTo(78.46, 2);
  });
});
