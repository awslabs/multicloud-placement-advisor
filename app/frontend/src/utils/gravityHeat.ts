/**
 * Colour cut-offs for gravity points on Results (the question chips and the per-driver gravity tiles).
 *
 * Gravity points are score × priority share × gravity.scale (src/engine/gravity_extractor.py), and the scale
 * multiplies every link equally, so the cut-offs move with the configured scale: a colour never depends on the
 * scale chosen. At the shipped scale (22.7) the cut-offs are 15 points for a strong chip and 10 for a good tile.
 */

/** The scale the point cut-offs below are defined at (the shipped gravity.scale). */
const REFERENCE_SCALE = 22.7;
/** A question chip is strongly positive from this many points at the reference scale. */
const STRONG_CHIP_POINTS = 15;
/** A driver gravity tile is good from this many points at the reference scale. */
const GOOD_TILE_POINTS = 10;

type AnyRecord = Record<string, unknown>;

/** The gravity scale a result was produced with (its configuration snapshot); throws when it has none. */
export const resultGravityScale = (result: unknown): number => {
  const mc = (result as AnyRecord | undefined)?.model_configuration as AnyRecord | undefined;
  const scale = ((mc?.model_config as AnyRecord | undefined)?.gravity as AnyRecord | undefined)?.scale;
  if (typeof scale === 'number' && scale > 0) return scale;
  throw new Error('model_config.json has no gravity.scale.');
};

const cutOff = (points: number, scale: number): number => points * (scale / REFERENCE_SCALE);

/**
 * The chip class for a question's gravity points.
 *
 * @param gravity - The question's gravity points, or null when it has none.
 * @param scale - The configured gravity.scale.
 */
export const gravityChipClass = (gravity: number | null, scale: number): string => {
  if (gravity === null) return 'heatmap-chip--neutral';
  const strong = cutOff(STRONG_CHIP_POINTS, scale);
  if (gravity >= strong) return 'heatmap-chip--strong-positive';
  if (gravity > 0) return 'heatmap-chip--positive';
  if (gravity > -strong) return 'heatmap-chip--slight-negative';
  return 'heatmap-chip--negative';
};

/**
 * The tile class for a driver's gravity points on a provider.
 *
 * @param gravityScore - The driver's gravity points, or null when it has none.
 * @param scale - The configured gravity.scale.
 */
export const driverGravityTileClass = (gravityScore: number | null, scale: number): string => {
  if (gravityScore === null) return '';
  const good = cutOff(GOOD_TILE_POINTS, scale);
  if (gravityScore > good) return 'heatmap-tile--good';
  if (gravityScore > 0) return 'heatmap-tile--slight-positive';
  if (gravityScore === 0) return '';
  if (gravityScore > -good) return 'heatmap-tile--slight-negative';
  return 'heatmap-tile--negative';
};
