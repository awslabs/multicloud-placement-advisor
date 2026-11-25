/**
 * Findings Summary: the Highest Gravity Provider tile (firm lead, lead not firm, tie, no gravity), the
 * Multicloud Readiness tile, benefits and risks per provider, "How solid is the lead?" (rank acceptability
 * from SMAA, stochastic multicriteria acceptability analysis, then one-at-a-time sensitivity) and "How is gravity spread?" (percentage share), each
 * with its "How is this calculated?" working. Nothing recommends a provider or a migration. The API module is
 * replaced by a proxy that throws on any call.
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
import accepted from '../utils/__fixtures__/accepted-response.json';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const RANKINGS = [
  { provider: 'aws', gravity_score: 181.6, total_score: 181.6, strengths: ['Data Gravity: lake on S3'], considerations: ['Lock-in Avoidance: proprietary APIs'] },
  { provider: 'gcp', gravity_score: 157.4, total_score: 157.4, strengths: ['Differentiation: BigQuery ML'], considerations: [] },
];

const LEAD = {
  draws: 5000, seed: 1357324772, threshold: 0.9, leaders: ['aws'],
  totals: { aws: 181.6, gcp: 157.4 },
  acceptability: [{ provider: 'aws', first_draws: 2850, share: 0.57 }, { provider: 'gcp', first_draws: 2150, share: 0.43 }],
  leader_share: 0.57, firm: false, runner_up: 'gcp',
  links: [
    { question_id: 'DPQ_G006', short_label: 'Analytics Lake', scored_provider: 'aws', credited_to: ['aws'], inverted: false,
      score: 8, tier: 'Large', score_source: 'ai_provider_score', varied: true, range_min: 7, range_max: 10 },
    { question_id: 'DPQ_G001', short_label: 'ML Platform', scored_provider: 'gcp', credited_to: ['gcp'], inverted: false,
      score: 5, tier: 'Medium', score_source: 'user', varied: false, range_min: 5, range_max: 5 },
  ],
  leave_one_out: [
    { question_id: 'DPQ_G001', short_label: 'ML Platform', totals: { aws: 181.6, gcp: 80.0 }, leaders: ['aws'], changes_lead: false },
    { question_id: 'DPQ_G006', short_label: 'Analytics Lake', totals: { aws: 90.0, gcp: 157.4 }, leaders: ['gcp'], changes_lead: true },
  ],
  deciding: ['DPQ_G006'],
};

const SPREAD = {
  total: 339.0, equal_share: 50.0,
  shares: [{ provider: 'aws', gravity: 181.6, share: 53.6, difference: 3.6 }, { provider: 'gcp', gravity: 157.4, share: 46.4, difference: -3.6 }],
};

const report = (gravity: Record<string, unknown>) => ({
  overall_score: 74.0, interpretation: 'x', category: 'multicloud',
  // One driver, with the details a real result carries for it.
  model_configuration: configurationWithDrivers(['DRV001']), driver_details: { DRV001: accepted.driver_details.DRV001 },
  driver_assessments: {}, factor_assessments: {},
  provider_gravity: { current_provider: 'none', provider_rankings: RANKINGS, ...gravity },
  requirement_assessments: [],
  readiness: { band: { min: 60, category: 'Good', status: 'success' }, bands: [] },
});

let host: HTMLDivElement;
let root: Root;

const render = (gravity: Record<string, unknown>) => {
  sessionStorage.setItem('analysisResults', JSON.stringify(report(gravity)));
  act(() => root.render(<MemoryRouter><ThemeProvider><Results /></ThemeProvider></MemoryRouter>));
  showFindings();
  return host.textContent ?? '';
};
/** Click "Get a Summary of Findings" to reveal the Findings Summary (it is hidden until asked for). */
const showFindings = () => {
  const button = [...host.querySelectorAll('button')].find(el => el.textContent?.trim() === 'Get a Summary of Findings');
  expect(button, 'Get a Summary of Findings button').toBeTruthy();
  act(() => (button as HTMLElement).click());
};


/** Click the Findings Summary tile whose text includes this label. */
const openTile = (label: string) => {
  const tile = [...host.querySelectorAll('.finding-tile')].find(el => el.textContent?.includes(label));
  expect(tile, `finding tile "${label}"`).toBeTruthy();
  act(() => (tile as HTMLElement).click());
  return host.textContent ?? '';
};

/** Click the n-th section header with this exact text (several sections share "How is this calculated?"). */
const expand = (header: string, nth = 0) => {
  const buttons = [...host.querySelectorAll('[role="button"], button')].filter(el => el.textContent?.trim() === header);
  expect(buttons[nth], `section "${header}" #${nth}`).toBeTruthy();
  act(() => (buttons[nth] as HTMLElement).click());
};

beforeEach(() => {
  sessionStorage.clear();
  // The workload as Workload Context saves it: every selected provider named.
  sessionStorage.setItem('workloadInfo', JSON.stringify({
    name: 'w', description: 'd', currentProvider: 'none', targetPlatforms: ['aws', 'gcp'],
    providerLabels: { aws: 'AWS', gcp: 'GCP', none: 'Not Deployed' }, operatingModel: 'distributed',
  }));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
  sessionStorage.clear();
});

describe('Get a Summary of Findings', () => {
  it('hides the findings until asked for, then shows the notice and tiles, and can hide them again', () => {
    sessionStorage.setItem('analysisResults', JSON.stringify(report({ highest_gravity_provider: 'aws', equivalent_candidates: [], lead_robustness: LEAD, gravity_spread: SPREAD })));
    act(() => root.render(<MemoryRouter><ThemeProvider><Results /></ThemeProvider></MemoryRouter>));
    let text = host.textContent ?? '';
    expect(text).toContain('Get a Summary of Findings');
    expect(text).not.toContain('Important Notice');
    expect(host.querySelectorAll('.finding-tile').length).toBe(0);
    showFindings();
    text = host.textContent ?? '';
    expect(text).toContain('Important Notice');
    expect(host.querySelectorAll('.finding-tile').length).toBe(4);
    expect(text).not.toContain('Get a Summary of Findings');
    const hide = host.querySelector('button[aria-label="Hide the findings"]');
    expect(hide).toBeTruthy();
    act(() => (hide as HTMLElement).click());
    expect(host.textContent).toContain('Get a Summary of Findings');
    expect(host.querySelectorAll('.finding-tile').length).toBe(0);
  });
});

describe('Findings Summary tiles', () => {
  it('names the highest gravity provider and says when its lead is not firm', () => {
    let text = render({ highest_gravity_provider: 'aws', equivalent_candidates: [], lead_robustness: LEAD, gravity_spread: SPREAD });
    expect(text).toContain('Findings Summary');
    expect(text).toContain('Highest Gravity Provider');
    expect(text).toContain('Most gravity from your answers: 181.6 points');
    expect(text).toContain('Gravity Lead');
    expect(text).toContain('57.0%');
    expect(text).toContain('Lead not firm (threshold 90%): GCP close behind');
    expect(text).toContain('Good');
    expect(text).toContain('74.0 / 100');
    // Collapsed to the tiles: no detail until a tile is opened.
    expect(text).not.toContain('Data Gravity: lake on S3');
    expect(text).not.toContain('How solid is the lead?');
    expect(text).not.toContain('How is gravity spread?');
    text = openTile('Highest Gravity Provider');
    expect(text).toContain('Benefits & Risks — AWS');
    expect(text).toContain('Data Gravity: lake on S3');
    expect(text).toContain('Lock-in Avoidance: proprietary APIs');
    expect(text).toContain('How is gravity spread?');
    expect(text).not.toContain('How solid is the lead?');
    expect(text).not.toMatch(/recommend/i);
  });

  it('says a lead is firm when it reaches the threshold', () => {
    const firm = { ...LEAD, leader_share: 0.95, firm: true, acceptability: [{ provider: 'aws', first_draws: 4750, share: 0.95 }, { provider: 'gcp', first_draws: 250, share: 0.05 }] };
    const text = render({ highest_gravity_provider: 'aws', equivalent_candidates: [], lead_robustness: firm, gravity_spread: SPREAD });
    expect(text).toContain('95.0%');
    expect(text).toContain('Firm lead (threshold 90%)');
  });

  it('shows a tie with the benefits and risks of each tied provider', () => {
    const tie = { ...LEAD, leaders: ['aws', 'gcp'], leader_share: null, firm: false, runner_up: null,
      acceptability: [{ provider: 'gcp', first_draws: 2505, share: 0.501 }, { provider: 'aws', first_draws: 2495, share: 0.499 }],
      tie: { reason: 'within_margin', lean: null, margin: 0.0141, equal_share: 0.5, expected_shift: { aws: 0, gcp: 0 } } };
    let text = render({ highest_gravity_provider: null, equivalent_candidates: ['aws', 'gcp'], lead_robustness: tie, gravity_spread: SPREAD });
    expect(text).toContain('Tied on gravity');
    expect(text).toContain('Neither is ahead');
    text = openTile('Highest Gravity Provider');
    expect(text).toContain('Benefits & Risks — AWS');
    expect(text).toContain('Benefits & Risks — GCP');
    expect(text).toContain('Data Gravity: lake on S3');
    expect(text).toContain('Differentiation: BigQuery ML');
    text = openTile('Gravity Lead');
    expect(text).toContain('AWS and GCP have exactly the same gravity as scored, so neither leads.');
    // Shares in name order, against the sampling margin; the 50.1% is not presented as a lead.
    expect(text).toContain('each comes out on top about equally often (49.9% and 50.1%), within the ±1.4% sampling margin');
    // Bars in name order on a tie: AWS before GCP although GCP's share is higher.
    expect(text.indexOf('AWS49.9%')).toBeLessThan(text.indexOf('GCP50.1%'));
  });

  it('says when the answers give no provider gravity', () => {
    const none = { ...LEAD, leaders: [], leader_share: null, firm: false, runner_up: null, links: [], leave_one_out: [], deciding: [] };
    const text = render({ highest_gravity_provider: null, equivalent_candidates: [], lead_robustness: none, gravity_spread: { total: 0, equal_share: 50, shares: [] } });
    expect(text).toContain('No provider gravity from your answers');
    expect(text).toContain('No provider gravity, so no lead');
    // Nothing to open on the gravity tiles: only Multicloud Readiness (the driver details) is clickable.
    const clickable = Array.from(host.querySelectorAll('.finding-tile[role="button"]'), (tile) => tile.textContent ?? '');
    expect(clickable).toHaveLength(1);
    expect(clickable[0]).toContain('Multicloud Readiness');
  });
});

describe('Ties the draws can separate', () => {
  it('shows a lean, never a lead, when one tied provider has more room to rise', () => {
    const lean = { ...LEAD, leaders: ['aws', 'gcp'], leader_share: null, firm: false, runner_up: null,
      acceptability: [{ provider: 'aws', first_draws: 3500, share: 0.7 }, { provider: 'gcp', first_draws: 1500, share: 0.3 }],
      tie: { reason: 'lean', lean: 'aws', margin: 0.0141, equal_share: 0.5, expected_shift: { aws: 15, gcp: -11.7 } } };
    let text = render({ highest_gravity_provider: null, equivalent_candidates: ['aws', 'gcp'], lead_robustness: lean, gravity_spread: SPREAD });
    expect(text).toContain('Tied');
    expect(text).toContain('Leans AWS (70.0% of draws)');
    expect(text).not.toContain('Firm lead');
    text = openTile('Gravity Lead');
    expect(text).toContain('It leans AWS: AWS comes out on top in 70.0% of draws, beyond the ±1.4% sampling margin');
    expect(text).toContain('This is a lean, not a lead.');
  });

  it('does not call shares outside the margin "within the margin" when nothing explains them', () => {
    const noCause = { ...LEAD, leaders: ['azure', 'gcp'], leader_share: null, firm: false, runner_up: null,
      acceptability: [{ provider: 'azure', first_draws: 2585, share: 0.517 }, { provider: 'gcp', first_draws: 2415, share: 0.483 }],
      tie: { reason: 'no_cause', lean: null, margin: 0.0141, equal_share: 0.5, expected_shift: { azure: 0, gcp: 0 } } };
    let text = render({ highest_gravity_provider: null, equivalent_candidates: ['azure', 'gcp'], lead_robustness: noCause, gravity_spread: SPREAD });
    expect(text).toContain('Neither is ahead');
    expect(text).not.toContain('Leans');
    text = openTile('Gravity Lead');
    expect(text).toContain('the shares are 51.7% and 48.3%, a little outside the ±1.4% sampling margin');
    expect(text).toContain('nothing in your answers explains the difference and neither is ahead');
    expect(text).not.toContain('within the ±1.4% sampling margin');
  });

  it('says the draws cannot separate providers whose gravity moves together', () => {
    const together = { ...LEAD, leaders: ['aws', 'gcp'], leader_share: null, firm: false, runner_up: null,
      acceptability: [{ provider: 'aws', first_draws: 2500, share: 0.5 }, { provider: 'gcp', first_draws: 2500, share: 0.5 }],
      tie: { reason: 'move_together', lean: null, margin: 0.0141, equal_share: 0.5, expected_shift: { aws: 0, gcp: 0 } } };
    render({ highest_gravity_provider: null, equivalent_candidates: ['aws', 'gcp'], lead_robustness: together, gravity_spread: SPREAD });
    const text = openTile('Gravity Lead');
    expect(text).toContain('Their gravity moves together in every draw');
  });
});

describe('Readiness considerations (Multicloud Readiness tile)', () => {
  it('splits 100 minus readiness across the drivers and names the biggest cause', () => {
    // Two drivers, each on top of the details a real result carries for it.
    const details = {
      DRV001: { ...accepted.driver_details.DRV001, name: 'Performance', priority: 5, base_score: 80, final_score: 80,
        overall_weight: 1.0, contributing_factors: { F002: { name: 'Data Gravity', contribution: -4.2, effect: 'negative' } } },
      DRV002: { ...accepted.driver_details.DRV002, name: 'Cost', priority: 5, base_score: 70, final_score: 56,
        overall_weight: 1.0, contributing_factors: {} },
    };
    sessionStorage.setItem('analysisResults', JSON.stringify({
      ...report({ highest_gravity_provider: 'aws', equivalent_candidates: [], lead_robustness: LEAD, gravity_spread: SPREAD }),
      overall_score: 68.0, driver_details: details, model_configuration: configurationWithDrivers(['DRV001', 'DRV002']),
      requirement_assessments: [{ requirement_id: 'REQ011', applicable: true, difficulty_level: 6,
        requirement_text: 'Zero-downtime deployment', activated_drivers: { DRV002: 'r' } }],
    }));
    act(() => root.render(<MemoryRouter><ThemeProvider><Results /></ThemeProvider></MemoryRouter>));
    showFindings();
    let text = openTile('Multicloud Readiness');
    expect(text).toContain('Readiness considerations');
    // Cost: 0.5 x (100 - 56) = 22.0 = 15.0 from factors + 7.0 from difficulty; Performance 0.5 x 20 = 10.0.
    expect(text).toContain('the drivers lose 32.0 points between them');
    expect(text).toContain('Cost loses the most (22.0 points): 15.0 from its factors, and 7.0 from requirement difficulty, the hardest being Zero-downtime deployment (difficulty 6).');
    expect(text).toContain('Zero-downtime deployment (difficulty 6)');
    expect(text).toContain('Data Gravity (-4.2)');
    expand('How is this calculated?', 0);
    text = host.textContent ?? '';
    expect(text).toContain('We use the Multi-Attribute Utility Theory (MAUT) method to show where readiness points are lost.');
    expect(text).toContain('Cost: 0.500 × (100 − 56.0) = 22.0');
    expect(text).toContain('SUM(Points Lost) = 32.0 = 100 − 68.0');
    expect(text).toContain('Cost: 0.500 × (100 − 70.0) + 0.500 × (70.0 − 56.0) = 15.0 + 7.0 = 22.0');
  });
});

describe('How solid is the lead?', () => {
  it('names the deciding answer and shows the SMAA and one-at-a-time working', () => {
    render({ highest_gravity_provider: 'aws', equivalent_candidates: [], lead_robustness: LEAD, gravity_spread: SPREAD });
    let text = openTile('Gravity Lead');
    expect(text).toContain('How solid is the lead?');
    expect(text).not.toContain('How is gravity spread?');
    expect(text).toContain('AWS has the most gravity in 57.0% of 5,000 draws');
    expect(text).toContain('Without your answer to Analytics Lake, GCP leads.');
    expand('How is this calculated?', 0);
    text = host.textContent ?? '';
    expect(text).toContain('Stochastic Multicriteria Acceptability Analysis');
    expect(text).toContain('We use Stochastic Multicriteria Acceptability Analysis (SMAA) to');
    expect(text).toContain('1. Score Ranges');
    expect(text).toContain('7 to 10');
    expect(text).toContain('fixed at 5');
    expect(text).toContain('AWS: 2,850 ÷ 5,000 = 57.0%');
    expect(text).toContain('4. Deciding Answers: One-at-a-Time Sensitivity Analysis');
    expect(text).toContain('We use One-at-a-Time Sensitivity Analysis to find the answers the lead depends on.');
  });
});

describe('How is gravity spread?', () => {
  it('shows each share against an equal share with the percentage-share working', () => {
    render({ highest_gravity_provider: 'aws', equivalent_candidates: [], lead_robustness: LEAD, gravity_spread: SPREAD });
    openTile('Highest Gravity Provider');
    expand('How is this calculated?', 0);
    const text = host.textContent ?? '';
    expect(text).toContain('Percentage Share');
    expect(text).toContain('We use the Percentage Share to show how the total gravity is divided');
    expect(text).toContain('181.6 + 157.4 = 339.0');
    expect(text).toContain('AWS: 53.6 − 50.0 = +3.6 points');
    expect(text).toContain('AWS holds the largest share: 53.6%');
  });
});
