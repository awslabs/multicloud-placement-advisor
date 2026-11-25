/**
 * Driver-factor weights: `drivers[].factorWeights` maps a factor id to `{ weight, rationale }`; its keys are the
 * factors that feed the driver (mirrors src/engine/driver_weights.py).
 */
export interface FactorWeight { weight: number; rationale: string }
