/**
 * Tests for topDriverSentence (pure function, no rendering). The readiness summary sentence puts the top
 * driver's table row into words: its points lost, each source that shows (factors, requirement difficulty)
 * with its points, and the factor or requirement the table's "Biggest cause" column names for it.
 */
import { describe, expect, it } from 'vitest';
import { topDriverSentence, type DriverPointsLost } from './ReadinessPoints';

const driver = (over: Partial<DriverPointsLost>): DriverPointsLost => ({
  id: 'DRV001', name: 'Performance', priority: 3, weight: 0.6, weightShare: 0.187, score: 32.6, factorScore: 54.0,
  lost: 12.6, fromFactors: 8.6, fromDifficulty: 4.0,
  worstFactor: { name: 'Hardware/Platform Specifics', contribution: -5 },
  hardestRequirement: { id: 'REQ016', text: 'Provider concentration risk mitigation', difficulty: 9 },
  ...over,
});

describe('topDriverSentence', () => {
  it('gives both sources with their points and what pulls each down most', () => {
    expect(topDriverSentence(driver({}))).toBe('Performance loses the most (12.6 points): 8.6 from its factors, '
      + 'the one pulling it down most being Hardware/Platform Specifics (-5.0), and 4.0 from requirement '
      + 'difficulty, the hardest being Provider concentration risk mitigation (difficulty 9).');
  });

  it('leaves out a source that shows as 0.0', () => {
    expect(topDriverSentence(driver({ lost: 1.0, fromFactors: 1.0, fromDifficulty: 0.01 }))).toBe(
      'Performance loses the most (1.0 points): 1.0 from its factors, the one pulling it down most being '
      + 'Hardware/Platform Specifics (-5.0).');
  });

  it('gives a source without a name when the table has none for it', () => {
    expect(topDriverSentence(driver({ worstFactor: null, hardestRequirement: null }))).toBe(
      'Performance loses the most (12.6 points): 8.6 from its factors, and 4.0 from requirement difficulty.');
  });
});
