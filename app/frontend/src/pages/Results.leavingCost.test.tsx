/**
 * Migration Complexity explains its two numbers in the standard calculation-panel style:
 * "How is migration complexity calculated?" (Weighted Additive Method) and
 * "How are leaving costs calculated?" (Min-Max Normalisation), with every tie's working.
 * The API module is replaced by a proxy that throws on any call.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

vi.mock('../api/client', () => new Proxy({}, {
  get: (_target, name) => {
    if (name === '__esModule') return true;
    if (name === 'then') return undefined;
    return () => { throw new Error(`Results called the API: ${String(name)}`); };
  },
}));

import Results from './Results';
import { ThemeProvider } from '../ThemeContext';
import { configurationWithDrivers } from '../utils/__fixtures__/modelConfiguration';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const DETAILS = {
  score: 47.6, alignment_score: 41.9, alignment_contribution: 40.7, portability_weight: 0.7,
  current_gravity: 87.0, normalized_gravity: 11.1, max_leaving_cost: 781.9, gravity_contribution: 3.3, gravity_weight: 0.3,
  total_priority: 18, gravity_scale: 22.7,
  leaving_cost_sources: [
    { question_id: 'DPQ_O001', question_text: 'Team skills', short_label: 'Team Skills', driver: 'DRV003', driver_name: 'Resilience',
      gravity: 31.5, score: 5, tier: 'Medium', priority: 5 },
    { question_id: 'DPQ_C007', question_text: 'Spend', short_label: 'Spend Commitment', driver: 'DRV002', driver_name: 'Cost',
      gravity: 5.0, score: 2, tier: 'Small', priority: 2 },
  ],
  leaving_cost_maximum: [
    { question_id: 'DPQ_O001', short_label: 'Team Skills', drivers: ['DRV001', 'DRV002', 'DRV003', 'DRV005'], priority_sum: 13,
      top_score: 10, maximum: 163.9 },
  ],
  formula: 'x', bands: { low: '0–18', medium: 'over 18 to 52', high: 'over 52' },
};

const REPORT = {
  overall_score: 41.9, interpretation: 'x', category: 'multicloud', model_configuration: configurationWithDrivers(['DRV002']),
  stage: 'accepted',
  driver_assessments: { DRV002: { score: 55, priority: 2, difficulty: 6,
    difficulty_provenance: { source: 'ai_requirement_analysis', requirement_ids: ['REQ011'] }, factor_adjustment: 2, synergy_bonus: 0,
    base_score: 60, difficulty_impact: 0.714, difficulty_divisor: 15, driver_min: -10, driver_max: 10 } },
  driver_details: { DRV002: { name: 'Cost', priority: 2, difficulty: 6,
    difficulty_provenance: { source: 'ai_requirement_analysis', requirement_ids: ['REQ011'] },
    factor_adjustment: 2, synergy_bonus: 0, base_score: 60, difficulty_divisor: 15, difficulty_impact: 0.714,
    driver_min: -10, driver_max: 10, factor_adjustment_bounds: { min: -10, max: 10 },
    base_score_bound: { method: 'x', terms: [], synergy_ceiling: 0, max: 10, min: -10 },
    final_score: 55, overall_weight: 1, overall_weighted_contribution: 55, contributing_factors: {}, formula: 'x' } },
  factor_assessments: { F001: { score: 4, contributing_questions: [] } },
  provider_gravity: {
    highest_gravity_provider: 'aws', current_provider: 'aws',
    provider_rankings: [], migration_complexity: 'medium', migration_complexity_details: DETAILS,
  },
  requirement_assessments: [],
  readiness: { band: { min: 40, category: 'Moderate', status: 'warning' }, bands: [] },
};

let host: HTMLDivElement;
let root: Root;

beforeEach(() => {
  sessionStorage.clear();
  sessionStorage.setItem('analysisResults', JSON.stringify(REPORT));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
  sessionStorage.clear();
});

/** Click "Get a Summary of Findings" to reveal the Findings Summary (it is hidden until asked for). */
const showFindings = () => {
  const button = [...host.querySelectorAll('button')].find(el => el.textContent?.trim() === 'Get a Summary of Findings');
  expect(button, 'Get a Summary of Findings button').toBeTruthy();
  act(() => (button as HTMLElement).click());
};

/** Render Results, show the findings and open the Migration Complexity finding tile. */
const renderFindings = () => {
  act(() => root.render(<MemoryRouter><ThemeProvider><Results /></ThemeProvider></MemoryRouter>));
  showFindings();
  const tile = [...host.querySelectorAll('.finding-tile')].find(el => el.textContent?.includes('Migration Complexity'));
  expect(tile, 'Migration Complexity finding tile').toBeTruthy();
  act(() => (tile as HTMLElement).click());
};

const expand = (header: string) => {
  const button = [...host.querySelectorAll('[role="button"], button')].find(el => el.textContent?.trim() === header);
  expect(button, `section "${header}"`).toBeTruthy();
  act(() => (button as HTMLElement).click());
};

describe('Migration Complexity calculation panels', () => {
  it('shows the two calculation sections, migration complexity first, and no sources link', () => {
    renderFindings();
    const text = host.textContent ?? '';
    expect(text).not.toContain('leaving cost sources');
    const complexity = text.indexOf('How is migration complexity calculated?');
    const leaving = text.indexOf('How are leaving costs calculated?');
    expect(complexity).toBeGreaterThan(-1);
    expect(leaving).toBeGreaterThan(complexity);
  });

  it('shows each tie, the total, the maximum, the rescale and the weight', () => {
    renderFindings();
    expand('How are leaving costs calculated?');
    const text = host.textContent ?? '';
    expect(text).toContain('Min-Max Normalisation');
    expect(text).toContain('5 × 5/18 × 22.7 = 31.5');
    expect(text).toContain('2 × 2/18 × 22.7 = 5.0');
    expect(text).toContain('5.0 + 31.5 = 87.0');  // rows sorted by question
    expect(text).toContain('10 × 13/18 × 22.7 = 163.9');
    expect(text).toContain('(87.0 − 0) ÷ (781.9 − 0) × 100 = 11.1');
    expect(text).toContain('11.1 × 0.3 = 3.3');
  });

  it('explains the total with the Weighted Additive Method and the band', () => {
    renderFindings();
    expand('How is migration complexity calculated?');
    const text = host.textContent ?? '';
    expect(text).toContain('Weighted Additive Method');
    expect(text).toContain('We use the Weighted Additive Method to calculate migration complexity');
    expect(text).toContain('40.7 + 3.3 = 47.6');
    expect(text).toContain('medium band');
  });
});
