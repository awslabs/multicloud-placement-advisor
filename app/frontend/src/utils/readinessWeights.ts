/**
 * The overall-readiness working shown on Results ("How is this calculated?"), from the engine's own numbers.
 *
 * The engine weights each driver by (priority ÷ priority max) ^ exponent, where the exponent is the configured
 * Priority Influence (driver_assessment.priority_exponent), and returns each driver's weight and contribution in
 * driver_details (overall_weight, overall_weighted_contribution, set in analysis_service). Those are used as they
 * are, so the total always equals the headline score.
 */

type AnyRecord = Record<string, unknown>;

/** A driver as Results shows it in the readiness working. */
export interface ReadinessDriverInput { id: string; name: string; priority: number; score: number }
/** A driver row with the weight and contribution the engine reported for it. */
export interface ReadinessRow extends ReadinessDriverInput { weight: number; contribution: number }

const num = (value: unknown): number | undefined =>
  typeof value === 'number' && Number.isFinite(value) ? value : undefined;

/** The configured Priority Influence exponent from a result's configuration; throws when it has none. */
export const priorityExponent = (result: unknown): number => {
  const mc = (result as AnyRecord | undefined)?.model_configuration as AnyRecord | undefined;
  const da = (mc?.model_config as AnyRecord | undefined)?.driver_assessment as AnyRecord | undefined;
  const exponent = num(da?.priority_exponent);
  if (exponent === undefined) throw new Error('model_config.json has no driver_assessment.priority_exponent.');
  return exponent;
};

/**
 * One row per driver: its weight and contribution in the overall readiness, as the engine reported them.
 *
 * @param result - The analysis result (driver_details).
 * @param drivers - The drivers shown, with their priority and score.
 * @returns Rows; their contributions sum to the overall readiness × total weight.
 */
export const readinessRows = (
  result: { driver_details: Record<string, { overall_weight: number; overall_weighted_contribution: number }> },
  drivers: ReadinessDriverInput[],
): ReadinessRow[] => drivers.map((d) => ({
  ...d,
  weight: result.driver_details[d.id].overall_weight,
  contribution: result.driver_details[d.id].overall_weighted_contribution,
}));
