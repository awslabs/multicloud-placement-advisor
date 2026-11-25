/* Tests that driver and factor labels come from a result's configuration snapshot. */
import { describe, expect, it } from 'vitest';
import { configuredLabels } from './configLabels';

const snapshot = {
  drivers: { drivers: [{ id: 'DRV001', name: 'Performance', shortLabel: 'Perf' }, { id: 'DRV005', name: 'Vendor Lock-in Avoidance' }] },
  factors: { factors: [{ id: 'F006', name: 'Provider-Specific Service Dependencies', shortLabel: 'Provider Dependencies' }] },
};

describe('configuredLabels', () => {
  it('reads shortLabel, else name, in configured order', () => {
    const labels = configuredLabels(snapshot);
    expect(labels.driverIds).toEqual(['DRV001', 'DRV005']);
    expect(labels.driver('DRV001')).toBe('Perf');
    expect(labels.driver('DRV005')).toBe('Vendor Lock-in Avoidance');
    expect(labels.factor('F006')).toBe('Provider Dependencies');
  });

  it('a renamed short label in config is what the app shows', () => {
    const renamed = { ...snapshot, factors: { factors: [{ id: 'F006', name: 'x', shortLabel: 'Service Lock' }] } };
    expect(configuredLabels(renamed).factor('F006')).toBe('Service Lock');
  });
});
