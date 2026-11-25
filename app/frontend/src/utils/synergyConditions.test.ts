/* Tests every synergy operator, the default operator and an unknown operator. */
import { describe, expect, it } from 'vitest';
import { synergyConditionMet } from './synergyConditions';

describe('synergyConditionMet', () => {
  it('applies every operator synergies.json allows, == included', () => {
    expect(synergyConditionMet(5, 5, '==')).toBe(true);
    expect(synergyConditionMet(5, 4, '==')).toBe(false);
    expect(synergyConditionMet(5, 4, '>')).toBe(true);
    expect(synergyConditionMet(4, 4, '>=')).toBe(true);
    expect(synergyConditionMet(3, 4, '<')).toBe(true);
    expect(synergyConditionMet(4, 4, '<=')).toBe(true);
  });

  it('reads a missing operator as ">" and never meets an unknown one, as the engine does', () => {
    expect(synergyConditionMet(5, 4)).toBe(true);
    expect(synergyConditionMet(5, 4, '!=')).toBe(false);
  });
});
