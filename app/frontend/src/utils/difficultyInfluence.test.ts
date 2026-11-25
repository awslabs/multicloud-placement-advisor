/* Tests the difficulty divisor's slider labels and the reduction it states at difficulty 10. */
import { describe, expect, it } from 'vitest';
import { difficultyInfluenceLabel, reductionAtDifficulty10 } from './difficultyInfluence';

describe('difficulty influence', () => {
  it('labels the three slider positions, with the shipped 15 as Moderate', () => {
    expect(difficultyInfluenceLabel(10)).toBe('High');
    expect(difficultyInfluenceLabel(15)).toBe('Moderate');
    expect(difficultyInfluenceLabel(20)).toBe('Low');
  });

  it('states the reduction at difficulty 10 from the multiplier 1/(1 + 10/divisor)', () => {
    expect(reductionAtDifficulty10(10)).toBe(50);
    expect(reductionAtDifficulty10(15)).toBe(40);
    expect(reductionAtDifficulty10(20)).toBe(33);
  });
});
