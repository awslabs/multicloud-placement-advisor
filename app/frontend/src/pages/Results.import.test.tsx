/**
 * An imported report is read-only: Results shows the saved result exactly as stored and never recalculates
 * it. The API module is replaced by a proxy that throws on any call.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

// Any API call from Results fails the test: an imported report must never be recalculated.
vi.mock('../api/client', () => new Proxy({}, {
  get: (_target, name) => {
    if (name === '__esModule') return true;
    if (name === 'then') return undefined;           // not a thenable module
    return () => { throw new Error(`Results called the API: ${String(name)}`); };
  },
}));

import Results from './Results';
import { ThemeProvider } from '../ThemeContext';
import { configurationWithDrivers } from '../utils/__fixtures__/modelConfiguration';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

/** A minimal saved report with the full calculated sections. */
const SAVED_REPORT = {
  model_configuration: configurationWithDrivers(['DRV002']),
  overall_score: 63.4,
  interpretation: 'Good',
  category: 'multicloud',
  stage: 'accepted',
  driver_assessments: { DRV002: { score: 55, priority: 4, difficulty: 6,
    difficulty_provenance: { source: 'ai_requirement_analysis', requirement_ids: ['REQ011'] }, factor_adjustment: 2, synergy_bonus: 0,
    base_score: 60, difficulty_impact: 0.714, difficulty_divisor: 15, driver_min: -10, driver_max: 10 } },
  driver_details: { DRV002: { name: 'Cost', priority: 4, difficulty: 6,
    difficulty_provenance: { source: 'ai_requirement_analysis', requirement_ids: ['REQ011'] },
    factor_adjustment: 2, synergy_bonus: 0, base_score: 60, difficulty_divisor: 15, difficulty_impact: 0.714,
    driver_min: -10, driver_max: 10, factor_adjustment_bounds: { min: -10, max: 10 },
    base_score_bound: { method: 'x', terms: [], synergy_ceiling: 0, max: 10, min: -10 },
    final_score: 55, overall_weight: 1, overall_weighted_contribution: 55, contributing_factors: {}, formula: 'x' } },
  factor_assessments: { F001: { score: 4, contributing_questions: [] } },
  provider_gravity: {
    highest_gravity_provider: 'azure', current_provider: 'aws', provider_rankings: [],
  },
  requirement_assessments: [{ requirement_id: 'REQ011', applicable: true, difficulty_level: 6, requirement_text: 'Zero-downtime deployment',
    affected_drivers: ['DRV002'], informing_questions: [] }],
  readiness: { band: { min: 60, category: 'Good', status: 'success' }, bands: [] },
};

let host: HTMLDivElement;
let root: Root;

beforeEach(() => {
  sessionStorage.clear();
  sessionStorage.setItem('analysisResults', JSON.stringify(SAVED_REPORT));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
  sessionStorage.clear();
});

describe('Results with an imported report', () => {
  it('shows the saved values unchanged and makes no API call', () => {
    act(() => root.render(<MemoryRouter><ThemeProvider><Results /></ThemeProvider></MemoryRouter>));
    const text = host.textContent ?? '';
    expect(text).toContain('63.4');
    expect(JSON.parse(sessionStorage.getItem('analysisResults') ?? '{}')).toEqual(SAVED_REPORT);   // not rewritten
  });
});
