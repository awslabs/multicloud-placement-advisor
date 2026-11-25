/* The difficulty divisor setting (model_config.json driver_assessment.difficulty_divisor): its slider label and
   the score reduction it causes. */

/** Slider label for a difficulty divisor: 10 High, 15 Moderate, 20 Low (smaller divisor = bigger reduction). */
export const difficultyInfluenceLabel = (divisor: number): 'High' | 'Moderate' | 'Low' =>
  divisor <= 10 ? 'High' : divisor <= 15 ? 'Moderate' : 'Low';

/**
 * Percentage a driver score is reduced by at a driver difficulty of 10.
 *
 * @param divisor - The difficulty divisor in the score multiplier 1 / (1 + difficulty / divisor).
 * @returns The reduction as a whole percentage (50 at 10, 40 at 15, 33 at 20).
 */
export const reductionAtDifficulty10 = (divisor: number): number =>
  Math.round(100 * (1 - 1 / (1 + 10 / divisor)));
