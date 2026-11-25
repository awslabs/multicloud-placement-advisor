/* Tests reading the driver priority range from configuration and a result, and the slider starting point. */
import { describe, expect, it } from 'vitest';
import { midPriority, priorityRangeOf, resultPriorityRange } from './priorityScale';

describe('priorityScale', () => {
  it('reads the configured range, and throws when no driver sets one', () => {
    expect(priorityRangeOf([{ id: 'DRV001', priorityRange: { min: 1, max: 10 } }])).toEqual({ min: 1, max: 10 });
    expect(() => priorityRangeOf([])).toThrow('priorityRange');
  });
  it('reads a result snapshot', () => {
    const result = { model_configuration: { drivers: { drivers: [{ id: 'DRV001', priorityRange: { min: 1, max: 7 } }] } } };
    expect(resultPriorityRange(result).max).toBe(7);
    expect(() => resultPriorityRange({})).toThrow('priorityRange');
  });
  it('starts sliders in the middle', () => {
    expect(midPriority({ min: 1, max: 5 })).toBe(3);
    expect(midPriority({ min: 1, max: 10 })).toBe(6);
  });
});
