/**
 * Synergy condition checks for the "Active Synergies" table: the same operators the engine applies
 * (src/engine/calculator.py OP_MAP) and the operators synergies.json allows (app/backend/app/config_validation.py).
 */

/** Each allowed operator, as the engine applies it. */
const OPERATORS: Record<string, (score: number, threshold: number) => boolean> = {
  '>': (s, t) => s > t,
  '>=': (s, t) => s >= t,
  '<': (s, t) => s < t,
  '<=': (s, t) => s <= t,
  '==': (s, t) => s === t,
};

/**
 * Whether a factor score meets one synergy condition. An unknown operator is never met (the engine logs it and
 * treats it the same way).
 *
 * @param score - The factor's score.
 * @param threshold - The condition's threshold.
 * @param operator - The condition's operator; ">" when absent, as in the engine.
 * @returns True when the condition holds.
 */
export const synergyConditionMet = (score: number, threshold: number, operator = '>'): boolean =>
  OPERATORS[operator]?.(score, threshold) ?? false;
