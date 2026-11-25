/* Tests the factor heat-map classes (factorHeatClass, factorTileClass) and FlowDiagram's driverTileClass, which
   colours a driver score by the configured readiness bands. */
import { describe, expect, it } from 'vitest';
import { factorHeatClass as heatClass, factorTileClass } from './factorHeat';

describe('factorHeatClass (factor total in strong answers: L normal, 2L strong; Results and Review & Adjust)', () => {
  it('keeps the shipped cut-offs at Large max 10', () => {
    expect(heatClass('tile', 9, 10)).toBe('heatmap-tile--slight-positive');
    expect(heatClass('tile', 10, 10)).toBe('heatmap-tile--positive');
    expect(heatClass('tile', 20, 10)).toBe('heatmap-tile--strong-positive');
    expect(heatClass('chip', -20, 10)).toBe('heatmap-chip--strong-negative');
    expect(heatClass('chip', 0, 10)).toBe('heatmap-chip--neutral');
  });
  it('moves with a configured Large max of 6', () => {
    expect(heatClass('tile', 6, 6)).toBe('heatmap-tile--positive');
    expect(heatClass('tile', 12, 6)).toBe('heatmap-tile--strong-positive');
    expect(heatClass('tile', -7, 6)).toBe('heatmap-tile--negative');
  });
});

describe('factorTileClass (green favourable, red unfavourable, shade by size; no amber)', () => {
  it('colours by sign and deepens at L and 2L', () => {
    expect([25, 10, 6, 0, -6, -10, -25].map(s => factorTileClass(s, 10))).toEqual([
      'heatmap-tile--strong-positive', 'heatmap-tile--positive', 'heatmap-tile--slight-positive', 'heatmap-tile--neutral',
      'heatmap-tile--light-negative', 'heatmap-tile--negative', 'heatmap-tile--strong-negative',
    ]);
  });
  it('a small unfavourable score is red, never amber', () => {
    expect(factorTileClass(-1, 10)).toBe('heatmap-tile--light-negative');
  });
  it('moves with a configured Large max of 6', () => {
    expect(factorTileClass(-5, 6)).toBe('heatmap-tile--light-negative');
    expect(factorTileClass(-6, 6)).toBe('heatmap-tile--negative');
    expect(factorTileClass(-12, 6)).toBe('heatmap-tile--strong-negative');
  });
});

import { driverTileClass } from '../components/FlowDiagram';

describe('driverTileClass (configured readiness bands)', () => {
  const bands = [
    { min: 80, category: 'Excellent', status: 'success' as const },
    { min: 60, category: 'Good', status: 'success' as const },
    { min: 40, category: 'Moderate', status: 'warning' as const },
    { min: 20, category: 'Poor', status: 'error' as const },
    { min: 0, category: 'Critical', status: 'error' as const },
  ];
  it('colours a driver score by the band it falls in', () => {
    expect(driverTileClass(65, bands)).toBe('heatmap-tile--good');
    expect(driverTileClass(45, bands)).toBe('heatmap-tile--moderate');
    expect(driverTileClass(10, bands)).toBe('heatmap-tile--poor');
  });
  it('follows a changed band', () => {
    expect(driverTileClass(65, [{ min: 70, category: 'Good', status: 'success' }, { min: 0, category: 'Low', status: 'warning' }]))
      .toBe('heatmap-tile--moderate');
  });
  it('is neutral without bands', () => {
    expect(driverTileClass(65, [])).toBe('heatmap-tile--neutral');
  });
});
