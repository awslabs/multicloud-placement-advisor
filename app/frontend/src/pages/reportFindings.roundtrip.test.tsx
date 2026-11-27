/**
 * Download Full Report -> Upload Report, end to end through the real screens, for the Findings Summary.
 *
 * The analysis result (utils/__fixtures__/findings-report-response.json) is real backend output from
 * POST /api/v1/recompute (no AI). It covers the hard cases of the Findings Summary: a tie that leans
 * (lead_robustness.tie), gravity_spread, a custom current provider ("oracle-cloud", typed "Oracle Cloud") with
 * a leaving cost, and a custom target ("my-cloud", typed "My Cloud"). The report is a read-only copy of the
 * outcome: after upload, Results must show the same findings from the saved data without calling the API
 * (the API is mocked to throw), and saving the uploaded report again must lose nothing.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import createWrapper from '@cloudscape-design/components/test-utils/dom';

// vi.mock factories are hoisted above this file's variables: share state through vi.hoisted.
const { apiCalls, downloads } = vi.hoisted(() => ({
  apiCalls: [] as string[],
  downloads: [] as Array<{ data: Record<string, unknown>; filename: string }>,
}));
vi.mock('../api/client', async (importOriginal) => {
  // Every real export becomes a recorder that throws, so any API call is both recorded and fails.
  const actual = await importOriginal<Record<string, unknown>>();
  return Object.fromEntries(Object.entries(actual).map(([name, value]) => [name, typeof value === 'function'
    ? (..._args: unknown[]) => { apiCalls.push(name); throw new Error(`API called: ${name}`); }
    : value]));
});

vi.mock('../utils/scenarioFile', async (importOriginal) => {
  const actual = await importOriginal<typeof import('../utils/scenarioFile')>();
  return { ...actual, downloadJson: (data: Record<string, unknown>, filename: string) => { downloads.push({ data: JSON.parse(JSON.stringify(data)), filename }); } };
});

import Results from './Results';
import Home from './Home';
import { ThemeProvider } from '../ThemeContext';
import fixture from '../utils/__fixtures__/findings-report-response.json';
import { MODEL_CONFIGURATION } from '../utils/__fixtures__/modelConfiguration';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

let host: HTMLDivElement;
let root: Root;

const workloadInfo = {
  name: fixture.request.workload_context.name, description: 'fixture', currentProvider: 'oracle-cloud',
  targetPlatforms: fixture.request.workload_context.target_platforms,
  providerLabels: fixture.request.workload_context.provider_labels, operatingModel: 'distributed',
};

const renderAt = (path: string) => act(() => root.render(
  <MemoryRouter initialEntries={[path]}>
    <ThemeProvider>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/results" element={<Results />} />
      </Routes>
    </ThemeProvider>
  </MemoryRouter>,
));

const clickButton = (label: string) => {
  const button = [...host.querySelectorAll('button')].find(el => el.textContent?.trim() === label);
  expect(button, `button "${label}"`).toBeTruthy();
  act(() => (button as HTMLElement).click());
};

const toggleSection = (label: string) => {
  const section = [...host.querySelectorAll('[role="button"], button')]
    .find(element => element.textContent?.trim() === label);
  expect(section, label).toBeTruthy();
  act(() => (section as HTMLElement).click());
};

const editCost = (label: string, value: string) => {
  const input = [...host.querySelectorAll('label')].find(element => element.textContent === label)?.control;
  expect(input, label).toBeInstanceOf(HTMLInputElement);
  act(() => {
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')!.set!.call(input, value);
    input?.dispatchEvent(new Event('input', { bubbles: true }));
  });
};

const chooseDestination = (id: string) => {
  const select = createWrapper(host).findSelect()!;
  act(() => select.openDropdown());
  act(() => select.selectOptionByValue(id));
};

const openTile = (label: string) => {
  const tile = [...host.querySelectorAll('.finding-tile')].find(el => el.textContent?.includes(label));
  expect(tile, `finding tile "${label}"`).toBeTruthy();
  act(() => (tile as HTMLElement).click());
  return host.textContent ?? '';
};

/** Every Findings Summary fact a reader sees, tile by tile. */
const findingsText = (): string => {
  clickButton('Get a Summary of Findings');
  const tiles = host.textContent ?? '';
  const lead = openTile('Gravity Lead');
  const readiness = openTile('Multicloud Readiness');
  const complexity = openTile('Migration Complexity');
  return [tiles, lead, readiness, complexity].join('\n');
};

/** Upload a report through the Home page's Upload Report input, as a user does. */
const uploadReport = async (report: Record<string, unknown>) => {
  renderAt('/');
  const inputs = [...host.querySelectorAll('input[type="file"]')] as HTMLInputElement[];
  const input = inputs[inputs.length - 1];   // the second file input is Upload Report
  const file = new File([JSON.stringify(report)], 'report.json', { type: 'application/json' });
  Object.defineProperty(input, 'files', { value: [file], configurable: true });
  await act(async () => {
    input.dispatchEvent(new Event('change', { bubbles: true }));
    // FileReader and the (caught) completeness lookup are async: let them finish and navigate.
    for (let i = 0; i < 20 && !host.textContent?.includes('Workload Placement Analysis'); i += 1) {
      await new Promise(resolve => setTimeout(resolve, 10));
    }
  });
};

beforeEach(() => {
  sessionStorage.clear();
  apiCalls.length = 0;
  downloads.length = 0;
  sessionStorage.setItem('analysisResults', JSON.stringify({ ...fixture.result, model_configuration: MODEL_CONFIGURATION }));
  sessionStorage.setItem('workloadInfo', JSON.stringify(workloadInfo));
  sessionStorage.setItem('driverPriorities', JSON.stringify(fixture.request.driver_priorities));
  sessionStorage.setItem('answers', JSON.stringify({}));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
  sessionStorage.clear();
});

describe('Findings Summary: Download Full Report -> Upload Report', () => {
  it('compares migration costs on an uploaded report and keeps the figures in the browser', async () => {
    renderAt('/results');
    clickButton('Download Full Report');
    const original = downloads[0].data;
    act(() => root.unmount());
    sessionStorage.clear();
    root = createRoot(host);
    await uploadReport(original);
    toggleSection('When does moving clouds pay off?');
    clickButton('Load example');
    expect(host.textContent).toContain('Oracle Cloud → GCP over 36 months');
    expect(host.textContent).toContain('Move at expiry costs least');
    expect(host.textContent).toContain('$36,000 less than staying');
    expect(host.textContent).toContain('Break-even at month 18');

    toggleSection('Cost assumptions');
    editCost('Monthly commitment other workloads can absorb', '3500');
    expect(host.textContent).toContain('Move now costs least');
    expect(host.textContent).toContain('$57,000 less than staying');
    expect(host.textContent).toContain('Break-even at month 6');
    expect(apiCalls).toEqual(['getQuestions']);

    clickButton('Download Full Report');
    expect(downloads[1].data.analysis_results).toMatchObject(original.analysis_results as object);
    expect(JSON.stringify(downloads[1].data)).not.toContain('reusableMonthly');
  });

  it('keeps destination estimates and removes inapplicable commitment choices', () => {
    renderAt('/results');
    toggleSection('When does moving clouds pay off?');
    expect(host.textContent).toContain('Choose a destination and enter its costs');
    chooseDestination('azure');
    editCost('Monthly cost to stay', '$8,000');
    editCost('Monthly cost after moving', '6000');
    expect(host.textContent).toContain('Enter 0 for a one-time cost');
    editCost('One-time migration cost', '0');
    expect(host.textContent).toContain('Oracle Cloud → Azure over 36 months');
    expect(host.textContent).toContain('$72,000 less than staying');
    expect(host.textContent).not.toContain('Move at expiry');

    chooseDestination('gcp');
    expect(host.textContent).toContain('Complete the cost assumptions');
    chooseDestination('azure');
    expect(host.textContent).toContain('$72,000 less than staying');

    clickButton('Load example');
    toggleSection('Cost assumptions');
    editCost('Monthly cost to stay after expiry', ' ');
    expect(host.textContent).not.toContain('Enter a nonnegative USD amount');
    editCost('Months to compare', '12');
    expect(host.textContent).toContain('Moving at expiry would start in month 15');
    expect(host.textContent).toContain('$7,000 due after that period');
    expect(host.textContent).not.toContain('Move at expiry costs least');
    editCost('Monthly cost to stay after expiry', '10000');
    editCost('Months until commitment expiry', '0');
    expect(host.textContent).toContain('$96,000');
    expect(host.textContent).not.toContain('$120,000');
    expect(host.textContent).not.toContain('Move at expiry');

    clickButton('Restore my inputs');
    expect(host.textContent).toContain('Oracle Cloud → Azure over 36 months');
    expect(host.textContent).toContain('$72,000 less than staying');
  });

  it('the fixture is the hard case: a lean tie, a custom current provider with a leaving cost, a custom target', () => {
    const gravity = fixture.result.provider_gravity;
    expect(gravity.highest_gravity_provider).toBeNull();
    expect(gravity.lead_robustness.leaders).toEqual(['azure', 'gcp']);
    expect(gravity.lead_robustness.tie).toMatchObject({ reason: 'lean', lean: 'azure' });
    expect(gravity.migration_complexity_details?.normalized_gravity).toBeGreaterThan(0);
  });

  it('shows the same findings after upload, from the saved data, without calling the API', async () => {
    renderAt('/results');
    const before = findingsText();
    clickButton('Download Full Report');
    expect(downloads).toHaveLength(1);
    const report = downloads[0].data;

    act(() => root.unmount());
    sessionStorage.clear();
    root = createRoot(host);
    await uploadReport(report);
    const after = findingsText();

    expect(after).toBe(before);
    // The specific findings, with the names the user typed.
    expect(after).toContain('Azure and GCP');
    expect(after).toContain('Leans Azure (98.8% of draws)');
    expect(after).toContain('It leans Azure');
    expect(after).toContain('Readiness considerations');
    expect(after).toContain('moving off Oracle Cloud');
    expect(after).toContain('My Cloud');
    expect(after).not.toMatch(/recommend/i);
    // Upload makes exactly one call: Home's completeness lookup (getQuestions), whose failure it catches.
    // Results makes none: the uploaded report is shown from the saved data.
    expect(apiCalls).toEqual(['getQuestions']);
  });

  it('saving the uploaded report again loses nothing: the result, the names and the frozen findings', async () => {
    renderAt('/results');
    clickButton('Download Full Report');
    const first = downloads[0].data;

    act(() => root.unmount());
    sessionStorage.clear();
    root = createRoot(host);
    await uploadReport(first);
    clickButton('Download Full Report');
    const second = downloads[1].data;

    // Upload folds the report's top-level analysis_metadata (a copy of ai_metadata and config_provenance,
    // which the result already holds) into the result; apart from that copy the result is identical.
    const { analysis_metadata: folded, ...secondRest } = second.analysis_results as Record<string, unknown>;
    expect(secondRest).toEqual(first.analysis_results);
    expect(folded).toEqual({ ai_metadata: (first.analysis_results as Record<string, unknown>).ai_metadata,
      config_provenance: (first.analysis_results as Record<string, unknown>).config_provenance });
    expect(second.workload_context).toEqual(first.workload_context);
    expect(second.model_configuration).toEqual(MODEL_CONFIGURATION);
    expect((second.workload_context as Record<string, unknown>).provider_labels)
      .toEqual({ 'oracle-cloud': 'Oracle Cloud', azure: 'Azure', gcp: 'GCP', 'my-cloud': 'My Cloud' });
    const lead = (second.analysis_results as typeof fixture.result).provider_gravity.lead_robustness;
    expect(lead).toEqual(fixture.result.provider_gravity.lead_robustness);

    // Stable from then on: a third save equals the second.
    act(() => root.unmount());
    sessionStorage.clear();
    root = createRoot(host);
    await uploadReport(second);
    clickButton('Download Full Report');
    expect(downloads[2].data.analysis_results).toEqual(second.analysis_results);
    expect(downloads[2].data.workload_context).toEqual(second.workload_context);
  });
});
