/**
 * Workload Readiness display helpers. The bands (thresholds, names, status) come from the analysis result
 * (`results.readiness`, read from data/model_config.json `readiness.bands`): nothing here knows a threshold.
 */

import type { ReadinessBand, ReadinessInfo } from '../types';

/** The readiness score's top: the engine caps every driver score at 100 (src/engine/calculator.py MAX_SCORE)
 *  and readiness is their weighted average, so readiness is 0-100. */
export const READINESS_MAX = 100;

/** Text colour per band status (styling only; which status a score gets comes from config). */
export const READINESS_STATUS_COLOUR: Record<ReadinessBand['status'], string> = {
  success: '#037f0c',
  warning: '#d97706',
  error: '#d91515',
};

/** Highest score on the scale (readiness is 0–100). */
const SCALE_MAX = 100;

/**
 * The score range a band covers, for the Score Bands table: from its min to just below the next
 * band up (the top band runs to 100). Whole-number mins read as whole-number ranges; a band below a
 * decimal min (config allows one) runs "to under" it, so no score falls between two bands.
 * @param bands every band, highest first
 * @param index the band's position in `bands`
 * @returns e.g. "60–79", or "40 to under 62.5"
 */
export const bandRange = (bands: ReadinessBand[], index: number): string => {
  const { min } = bands[index];
  if (index === 0) return `${min}–${SCALE_MAX}`;
  const next = bands[index - 1].min;
  return Number.isInteger(next) ? `${min}–${next - 1}` : `${min} to under ${next}`;
};

/**
 * The band the result's score falls in, if the result carries readiness.
 * @param readiness the result's readiness block
 * @returns the band, or null for a result without one
 */
export const readinessBand = (readiness: ReadinessInfo | undefined): ReadinessBand | null =>
  readiness?.band ?? null;
