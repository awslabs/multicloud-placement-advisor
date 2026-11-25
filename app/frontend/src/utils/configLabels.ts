/**
 * Driver and factor labels, read from the configuration the result was produced with
 * (`model_configuration.drivers` / `.factors`). Tiles, diagrams and tables show each one's `shortLabel`,
 * else its `name`; the order is the order of the configured list.
 */

type AnyRecord = Record<string, unknown>;

/** Configured ids and label lookups for drivers and factors. */
export interface ConfiguredLabels {
  /** Driver ids in configured order. */
  driverIds: string[];
  /** Factor ids in configured order. */
  factorIds: string[];
  /** A driver's short label, else its name, else the id. */
  driver: (id: string) => string;
  /** A factor's short label, else its name, else the id. */
  factor: (id: string) => string;
}

const items = (doc: unknown, key: string): AnyRecord[] => {
  const list = (doc as AnyRecord | undefined)?.[key];
  return Array.isArray(list) ? (list as AnyRecord[]).filter(item => typeof item?.id === 'string') : [];
};

const labelOf = (item: AnyRecord): string | undefined => {
  for (const key of ['shortLabel', 'name']) {
    const value = item[key];
    if (typeof value === 'string' && value.trim()) return value.trim();
  }
  return undefined;
};

/**
 * Labels from a result's configuration snapshot.
 *
 * @param snapshot - The result's `model_configuration`.
 * @returns Ordered ids and label lookups.
 */
export const configuredLabels = (snapshot: unknown): ConfiguredLabels => {
  const drivers = items((snapshot as AnyRecord | undefined)?.drivers, 'drivers');
  const factors = items((snapshot as AnyRecord | undefined)?.factors, 'factors');
  const driverLabels = new Map(drivers.map(d => [d.id as string, labelOf(d)]));
  const factorLabels = new Map(factors.map(f => [f.id as string, labelOf(f)]));
  return {
    driverIds: drivers.map(d => d.id as string),
    factorIds: factors.map(f => f.id as string),
    driver: (id) => driverLabels.get(id) ?? id,
    factor: (id) => factorLabels.get(id) ?? id,
  };
};
