/**
 * The driver priority scale, from drivers.json `drivers[].priorityRange` (one range for every driver;
 * mirrors src/engine/priority_scale.py). The Workload Context sliders, the "n/max" labels, the stars and the
 * readiness weight (priority ÷ max) ^ exponent all use it.
 */

export interface PriorityRange { min: number; max: number }

type AnyRecord = Record<string, unknown>;
/** Whether the value is a whole number. */
const isInt = (value: unknown): value is number => typeof value === 'number' && Number.isInteger(value);

/** The priority range of a list of drivers: the first that sets one (config validation requires every driver to
    have the same range, app/backend/app/config_validation.py). Throws when no driver sets one. */
export const priorityRangeOf = (drivers: unknown): PriorityRange => {
  for (const d of Array.isArray(drivers) ? drivers : []) {
    const r = (d as AnyRecord | undefined)?.priorityRange as AnyRecord | undefined;
    if (isInt(r?.min) && isInt(r?.max)) return { min: r!.min as number, max: r!.max as number };
  }
  throw new Error('drivers.json has no priorityRange.');
};

/** The priority range a result was produced with (its configuration snapshot's drivers). */
export const resultPriorityRange = (result: unknown): PriorityRange => {
  const mc = (result as AnyRecord | undefined)?.model_configuration as AnyRecord | undefined;
  return priorityRangeOf((mc?.drivers as AnyRecord | undefined)?.drivers);
};

/** The starting priority on a range: its middle (3 on 1 to 5). */
export const midPriority = (range: PriorityRange): number => Math.round((range.min + range.max) / 2);
