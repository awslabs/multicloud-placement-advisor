/* Whether a factor helps or hurts a goal (driver) for this workload, the slider-end labels for a factor weight
   on Config, and how strongly a weight moves a driver.

   The engine adds factor score x weight into the driver's factor adjustment (src/engine/calculator.py
   calculate_driver_assessments), and a higher adjustment gives a better driver score (_calculate_base_score).
   So the effect is the sign of the product: same signs help, different signs hurt, either zero has no effect.
   The weight's sign alone does not decide it: a negative weight (for example Data Gravity on Performance)
   helps when the factor score is negative. */

export type FactorEffect = 'helps' | 'hurts' | 'none';

/** Whether a factor helps, hurts or has no effect on a driver, from the sign of factor score x weight. */
export const factorEffect = (factorScore: number, weight: number): FactorEffect => {
  const product = factorScore * weight;
  if (product > 0) return 'helps';
  if (product < 0) return 'hurts';
  return 'none';
};

/** The end labels for a factor-weight slider (Config), set per factor/driver pair.

    Every factor score runs the same way: a "No" (no blocker) scores +, a "Yes" (blocker) scores −.
    The pair's stored weight sign records which of those helps the driver: + means a bigger + score
    helps, − means a bigger − score helps (e.g. specific hardware helps Performance). So the end the
    stored weight sits on is "helps" and the other is "hurts", matching factorEffect in the analysis.
    The labels are read from the stored weight (not the one being dragged) so they hold still while
    editing; a new pair (weight 0) gets the + layout. */
export const weightAxisLabels = (storedWeight: number): { minus: 'helps' | 'hurts'; plus: 'helps' | 'hurts' } =>
  (storedWeight < 0 ? { minus: 'helps', plus: 'hurts' } : { minus: 'hurts', plus: 'helps' });

/** The effect as a label: "Helps", "Hurts", "No effect". */
export const factorEffectLabel = (effect: FactorEffect): string =>
  ({ helps: 'Helps', hurts: 'Hurts', none: 'No effect' })[effect];

/** How strongly a factor moves a goal, from the weight's size. Weights are set as Small 0.2 / Medium 0.5 /
 *  Large 0.8 in drivers.json; this reads them back, with cut-offs at the midpoints between those levels. */
export const weightStrength = (weight: number): 'strong' | 'moderate' | 'slight' | 'none' => {
  const size = Math.abs(weight);
  if (size === 0) return 'none';
  if (size >= 0.65) return 'strong';
  if (size >= 0.35) return 'moderate';
  return 'slight';
};
