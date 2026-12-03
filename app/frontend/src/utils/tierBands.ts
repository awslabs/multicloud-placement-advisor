/**
 * Tier bands from the configuration a result was produced with.
 *
 * Factor and requirement bands are set per item on the Configure Model page (factors.json and
 * requirements.json `tierBands`), and the gravity bands in model_config.json (gravity.tier_bands). Review &
 * Adjust assigns a tier to an edited value, and a default value to a chosen tier, from these bands, never from
 * fixed cut-offs. A look-up throws when the snapshot has no well-formed bands for the item: the configuration a
 * result carries always has them (app/backend/app/config_validation.py).
 */

import type { ModelConfigSnapshot, Tier } from '../types/contracts';

/** One tier's value range, inclusive. */
export type Band = { min: number; max: number };
/** The Small, Medium and Large bands of one item. */
export type TierBands = Record<Tier, Band>;

/** Whether the value is a band with a numeric min and max. */
const isBand = (b: unknown): b is Band =>
  !!b && typeof (b as Band).min === 'number' && typeof (b as Band).max === 'number';

/**
 * The bands when all three tiers are well formed.
 *
 * @param raw - The tierBands (or gravity.tier_bands) value from the configuration.
 * @param owner - What the bands belong to, for the error message (for example "Factor F001").
 * @throws Error when a tier is missing or not a {min, max} pair.
 */
export const asTierBands = (raw: unknown, owner: string): TierBands => {
  const r = raw as Partial<Record<Tier, unknown>> | undefined;
  if (r && isBand(r.Small) && isBand(r.Medium) && isBand(r.Large)) {
    return { Small: r.Small, Medium: r.Medium, Large: r.Large };
  }
  throw new Error(`${owner} has no Small, Medium and Large tier bands in the configuration.`);
};

/** The tier a value falls in: Large from its band's min, then Medium from its min, else Small. */
export const tierForValue = (value: number, bands: TierBands): Tier =>
  value >= bands.Large.min ? 'Large' : value >= bands.Medium.min ? 'Medium' : 'Small';

/** The value a tier starts at when the user picks the tier: the middle of its band, rounded down. */
export const midpointForTier = (tier: Tier, bands: TierBands): number =>
  Math.floor((bands[tier].min + bands[tier].max) / 2);

/** A gravity score's tier, or null for 0 (no gravity) and anything below the Small band. */
export const tierForGravityScore = (score: number, bands: TierBands): Tier | null =>
  score >= bands.Small.min ? tierForValue(score, bands) : null;

/** The list under `key` in a configuration document, or an empty list. */
const listOf = (doc: unknown, key: string): Array<Record<string, unknown>> => {
  const list = (doc as Record<string, unknown> | undefined)?.[key];
  return Array.isArray(list) ? (list as Array<Record<string, unknown>>) : [];
};

/** Band look-ups by factor id and requirement id, and the gravity bands. */
export interface ConfiguredBands {
  factor: (factorId: string) => TierBands;
  requirement: (requirementId: string) => TierBands;
  gravity: TierBands;
}

/** Look-ups for every configurable band in a result's configuration snapshot; each throws as asTierBands does. */
export const configuredBands = (snapshot: ModelConfigSnapshot | undefined): ConfiguredBands => {
  /** The tier bands of each item in the document's list, keyed by item id. */
  const byId = (doc: unknown, key: string): Record<string, unknown> =>
    Object.fromEntries(listOf(doc, key)
      .filter((item) => typeof item.id === 'string')
      .map((item) => [item.id as string, item.tierBands]));
  const factors = byId(snapshot?.factors, 'factors');
  const requirements = byId(snapshot?.requirements, 'requirements');
  const gravity = (snapshot?.model_config as { gravity?: { tier_bands?: unknown } } | undefined)?.gravity?.tier_bands;
  return {
    factor: (id) => asTierBands(factors[id], `Factor ${id}`),
    requirement: (id) => asTierBands(requirements[id], `Requirement ${id}`),
    get gravity() { return asTierBands(gravity, 'Gravity'); },
  };
};
