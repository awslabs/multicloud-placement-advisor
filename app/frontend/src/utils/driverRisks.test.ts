/**
 * Tests driverRisks, which makes every driver risk on the Results provider view name its question: malformed
 * records are dropped, risks filter by driver, and the explanation says why it is a risk for the viewed provider
 * and keeps the source's rationale.
 */
import { describe, expect, it } from 'vitest';
import { parseRiskSources, riskExplanation, risksForDriver } from './driverRisks';
import type { DriverRiskSource } from '../types';

const aws: DriverRiskSource = {
  driver_id: 'DRV001', driver_name: 'Performance', kind: 'missing_gravity', question_id: 'DPQ_G001',
  short_label: 'Data Hosted in One Provider', provider: 'aws', gravity: 21.3, rationale: 'Data locality.',
};
const gcp: DriverRiskSource = { ...aws, question_id: 'DPQ_G006', short_label: 'Data Consumed by One Provider', provider: 'gcp', gravity: 4.3 };
const conc: DriverRiskSource = {
  ...aws, driver_id: 'DRV003', driver_name: 'Resilience', kind: 'concentration', question_id: 'DPQ_D002',
  short_label: 'Concentration', provider: 'aws', gravity: 63.8, rationale: '', credited_to: ['azure', 'gcp'],
};
const label = (id: string): string => ({ aws: 'AWS', azure: 'Azure', gcp: 'GCP' }[id] ?? id);

describe('parseRiskSources', () => {
  it('keeps well-formed records and drops the rest', () => {
    expect(parseRiskSources([aws, { driver_id: 'DRV001' }, null, { ...gcp, kind: 'bogus' }, gcp])).toEqual([aws, gcp]);
  });
  it('returns nothing for a missing field', () => {
    expect(parseRiskSources(undefined)).toEqual([]);
  });
});

describe('risksForDriver', () => {
  it("returns only that driver's risks, one per source question", () => {
    expect(risksForDriver([aws, gcp, conc], 'DRV001').map((r) => r.question_id)).toEqual(['DPQ_G001', 'DPQ_G006']);
  });
});

describe('riskExplanation', () => {
  it('explains a missing-gravity risk and keeps the rationale', () => {
    expect(riskExplanation(aws, 'Azure', label)).toBe('AWS has this gravity; Azure has none on this driver. Data locality.');
  });
  it('explains a concentration risk: from the named provider, its gravity to every other target', () => {
    expect(conc.provider).toBe('aws');
    expect(riskExplanation(conc, 'AWS', label)).toBe('This answer names AWS as a concentration risk, so its gravity goes to Azure and GCP.');
  });
});
