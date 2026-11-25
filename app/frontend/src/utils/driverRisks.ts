/* Driver risks on the Results provider view: each risk names the question it comes from, so the warning on a
   driver gravity tile always has rows behind it (backend: src/engine/provider_scorer._risk_record). */

import type { DriverRiskSource } from '../types';

const KINDS = new Set(['own', 'concentration', 'missing_gravity']);

/** The well-formed risk records in a provider ranking's `risk_sources` (anything else is dropped). */
export const parseRiskSources = (value: unknown): DriverRiskSource[] => {
  if (!Array.isArray(value)) return [];
  return value.filter((r): r is DriverRiskSource =>
    !!r && typeof r === 'object'
    && typeof (r as DriverRiskSource).driver_id === 'string'
    && typeof (r as DriverRiskSource).question_id === 'string'
    && KINDS.has((r as DriverRiskSource).kind)
    && typeof (r as DriverRiskSource).gravity === 'number');
};

/** The risks for one driver. */
export const risksForDriver = (risks: DriverRiskSource[], driverId: string): DriverRiskSource[] =>
  risks.filter((r) => r.driver_id === driverId);

/** "A", "A and B", "A, B and C". */
const andList = (items: string[]): string =>
  (items.length <= 1 ? (items[0] ?? '') : `${items.slice(0, -1).join(', ')} and ${items[items.length - 1]}`);

/** Why this record is a risk for the provider being viewed, in one sentence plus the source's own rationale.
    `label` turns a provider id into its display name. */
export const riskExplanation = (risk: DriverRiskSource, viewedProviderName: string, label: (providerId: string) => string): string => {
  const why = risk.kind === 'missing_gravity'
    ? `${label(risk.provider)} has this gravity; ${viewedProviderName} has none on this driver.`
    : risk.kind === 'concentration'
      ? `This answer names ${viewedProviderName} as a concentration risk, so its gravity goes to ${andList((risk.credited_to ?? []).map(label))}.`
      : `This answer's gravity on ${viewedProviderName} is a risk on this driver.`;
  return risk.rationale ? `${why} ${risk.rationale}` : why;
};
