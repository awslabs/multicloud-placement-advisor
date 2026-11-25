/* The gravity strength index shown for each provider on Results. */

/** Top of the gravity strength index. */
export const GRAVITY_STRENGTH_MAX = 100;

/**
 * Gravity strength index: a provider's gravity total rescaled onto 0-100 by
 * min-max normalisation against its theoretical range (0 up to the largest
 * total any provider could reach from the answered gravity questions).
 *
 * Display only: the engine, including the lead robustness and the gravity spread, uses the raw total. Every
 * provider shares the same denominator, so the ranking never changes.
 *
 * @param total - The provider's raw gravity total.
 * @param maxPossible - The largest total any provider could reach.
 * @returns The index from 0 to 100, or null when either input is missing or the maximum is not positive.
 */
export const gravityStrengthIndex = (total: number | null, maxPossible: number | null | undefined): number | null => {
  if (total === null || maxPossible === null || maxPossible === undefined) return null;
  if (!Number.isFinite(total) || !Number.isFinite(maxPossible) || maxPossible <= 0) return null;
  return Math.min(Math.max(total / maxPossible, 0), 1) * GRAVITY_STRENGTH_MAX;
};
