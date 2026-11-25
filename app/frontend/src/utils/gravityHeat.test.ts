/* Tests the gravity colour cut-offs at the shipped scale, their scaling with gravity.scale, and reading the scale
   from a result. */
import { describe, expect, it } from 'vitest';
import { driverGravityTileClass, gravityChipClass, resultGravityScale } from './gravityHeat';

describe('gravity colour cut-offs', () => {
  it('keeps the 15-point chip and 10-point tile cut-offs at the shipped scale', () => {
    expect(gravityChipClass(15, 22.7)).toBe('heatmap-chip--strong-positive');
    expect(gravityChipClass(14.9, 22.7)).toBe('heatmap-chip--positive');
    expect(gravityChipClass(-15, 22.7)).toBe('heatmap-chip--negative');
    expect(driverGravityTileClass(10.1, 22.7)).toBe('heatmap-tile--good');
    expect(driverGravityTileClass(10, 22.7)).toBe('heatmap-tile--slight-positive');
    expect(driverGravityTileClass(0, 22.7)).toBe('');
  });

  it('moves the cut-offs with the configured scale, so doubling the scale changes no colour', () => {
    expect(gravityChipClass(30, 45.4)).toBe('heatmap-chip--strong-positive');
    expect(gravityChipClass(29.8, 45.4)).toBe('heatmap-chip--positive');
    expect(driverGravityTileClass(20, 45.4)).toBe('heatmap-tile--slight-positive');
    expect(driverGravityTileClass(20.2, 45.4)).toBe('heatmap-tile--good');
  });

  it('reads the scale from the result snapshot', () => {
    expect(resultGravityScale({ model_configuration: { model_config: { gravity: { scale: 30 } } } })).toBe(30);
    expect(() => resultGravityScale(null)).toThrow('gravity.scale');
  });
});
