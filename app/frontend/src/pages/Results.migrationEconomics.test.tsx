/**
 * "When does moving clouds pay off?" on Results: a browser-side comparison of staying on the current
 * provider, moving now, and moving at expiry from user-entered USD costs.
 *
 * Renders the real Results page from the saved analysis fixture (current provider Oracle Cloud, targets
 * Azure, GCP and My Cloud). The API client throws on any call, so these tests also prove the comparison
 * never calls the server; the full report download is captured to show the typed costs stay out of it.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import createWrapper from '@cloudscape-design/components/test-utils/dom';

// vi.mock factories are hoisted above this file's variables: share state through vi.hoisted.
const { downloads } = vi.hoisted(() => ({
  downloads: [] as Array<{ data: Record<string, unknown>; filename: string }>,
}));

vi.mock('../api/client', () => new Proxy({}, {
  get: (_target, name) => {
    if (name === '__esModule') return true;
    if (name === 'then') return undefined;
    return () => { throw new Error(`Results called the API: ${String(name)}`); };
  },
}));

vi.mock('../utils/scenarioFile', async (importOriginal) => {
  const actual = await importOriginal<typeof import('../utils/scenarioFile')>();
  return {
    ...actual,
    downloadJson: (data: Record<string, unknown>, filename: string) => {
      downloads.push({ data: JSON.parse(JSON.stringify(data)), filename });
    },
  };
});

import Results from './Results';
import { ThemeProvider } from '../ThemeContext';
import fixture from '../utils/__fixtures__/findings-report-response.json';
import { MODEL_CONFIGURATION } from '../utils/__fixtures__/modelConfiguration';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const workloadInfo = {
  name: fixture.request.workload_context.name,
  description: 'fixture',
  currentProvider: fixture.request.workload_context.current_provider,
  targetPlatforms: fixture.request.workload_context.target_platforms,
  providerLabels: fixture.request.workload_context.provider_labels,
  operatingModel: 'distributed',
};
const analysisResults = { ...fixture.result, model_configuration: MODEL_CONFIGURATION };

let host: HTMLDivElement;
let root: Root;

beforeEach(() => {
  sessionStorage.clear();
  downloads.length = 0;
  sessionStorage.setItem('analysisResults', JSON.stringify(analysisResults));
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

const renderResults = () => act(() => {
  root.render(
    <MemoryRouter initialEntries={['/results']}>
      <ThemeProvider>
        <Results />
      </ThemeProvider>
    </MemoryRouter>,
  );
});

const text = (): string => host.textContent ?? '';

const clickButton = (label: string) => {
  const button = [...host.querySelectorAll('button')]
    .find(el => el.textContent?.replace(/\s+/g, ' ').trim() === label);
  expect(button, `button "${label}"`).toBeTruthy();
  act(() => (button as HTMLElement).click());
};

const toggleSection = (header: string) => {
  const control = [...host.querySelectorAll<HTMLElement>('[role="button"], button')]
    .find(el => el.textContent?.replace(/\s+/g, ' ').trim().startsWith(header));
  expect(control, `section "${header}"`).toBeTruthy();
  act(() => (control as HTMLElement).click());
};

const inputFor = (label: string): HTMLInputElement => {
  const labelElement = [...host.querySelectorAll('label')].find(el => el.textContent?.trim() === label);
  expect(labelElement, `label "${label}"`).toBeTruthy();
  const input = labelElement!.control;
  expect(input, `input for "${label}"`).toBeInstanceOf(HTMLInputElement);
  return input as HTMLInputElement;
};

const editField = (label: string, value: string) => {
  const input = inputFor(label);
  act(() => {
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')!.set!.call(input, value);
    input.dispatchEvent(new Event('input', { bubbles: true }));
  });
};

const chooseDestination = (id: string) => {
  const select = createWrapper(host).findSelect();
  expect(select, 'destination select').toBeTruthy();
  act(() => select!.openDropdown());
  act(() => select!.selectOptionByValue(id));
};

describe('When does moving clouds pay off?', () => {
  it('is shown for a deployed workload with an alternative target, and hidden otherwise', () => {
    renderResults();
    expect(text()).toContain('When does moving clouds pay off?');
  });

  it('is hidden when the current provider is also the only target', () => {
    sessionStorage.setItem('workloadInfo', JSON.stringify({ ...workloadInfo, targetPlatforms: ['oracle-cloud'] }));
    renderResults();
    expect(text()).toContain('Findings');  // The Results page still renders.
    expect(text()).not.toContain('When does moving clouds pay off?');
  });

  it('is hidden when the workload is not deployed on a provider', () => {
    sessionStorage.setItem('workloadInfo', JSON.stringify({ ...workloadInfo, currentProvider: 'none' }));
    renderResults();
    expect(text()).not.toContain('When does moving clouds pay off?');
  });

  it('loads the portable media example, recalculates when reusable commitment changes, and keeps inputs out of the report', () => {
    renderResults();
    toggleSection('When does moving clouds pay off?');
    expect(text()).toContain('Choose a destination and enter its costs to see the comparison.');

    clickButton('Load example');
    expect(text()).toContain('Oracle Cloud → GCP over 36 months');
    expect(text()).toContain('Move at expiry costs least');
    expect(text()).toContain('$36,000 less than staying');
    expect(text()).toContain('Break-even at month 18');
    expect(text()).toContain('$288,000');  // stay
    expect(text()).toContain('$273,000');  // move now
    expect(text()).toContain('$252,000');  // move at expiry
    expect(text()).toContain('Moving now leaves $3,500 per month in additional unused commitment through month 14.');
    expect(text()).toContain('Example mode. Edit the portable media assumptions to try different outcomes.');
    expect(text()).not.toContain('outside the comparison period');
    expect(text()).not.toContain('due after that period');
    expect(text()).toContain('Lowest cost');

    // The cost breakdown shows each line item, with cutover once and only the newly unused commitment.
    toggleSection('How costs are calculated');
    expect(text()).toContain('Operation before move');
    expect(text()).toContain('Extra unused commitment');
    expect(text()).toContain('$112,000');  // move at expiry: operation before move
    expect(text()).toContain('$132,000');  // move at expiry: operation after move
    expect(text()).toContain('$49,000');   // move now: extra unused commitment (14 × $3,500)
    expect(text()).toContain('$8,000');    // one-time migration

    // More spend absorbed elsewhere turns moving now into the cheapest option, breaking even earlier.
    toggleSection('Cost assumptions');
    editField('Monthly commitment other workloads can absorb', '3500');
    expect(text()).toContain('Move now costs least');
    expect(text()).toContain('$57,000 less than staying');
    expect(text()).toContain('Break-even at month 6');
    expect(text()).toContain('$231,000');
    expect(text()).toContain('Moving now leaves $500 per month in additional unused commitment through month 14.');

    // Downloading the report after typing costs leaves the assessment result untouched and the inputs out.
    clickButton('Download Full Report');
    expect(downloads).toHaveLength(1);
    expect(downloads[0].data.analysis_results).toEqual(JSON.parse(JSON.stringify(fixture.result)));
    const saved = JSON.stringify(downloads[0].data);
    for (const leaked of ['reusableMonthly', 'commitmentMonthly', 'moveMonthly', 'migrationCost', '$57,000', 'When does moving clouds pay off?']) {
      expect(saved).not.toContain(leaked);
    }
    expect(Object.keys(sessionStorage).filter(key => /migration|commitment|reusable/i.test(key))).toEqual([]);

    clickButton('Restore my inputs');
    expect(text()).toContain('Choose a destination and enter its costs to see the comparison.');
    expect(text()).not.toContain('Example mode');
  });

  it('keeps estimates per destination and withholds the comparison while an input is invalid', () => {
    renderResults();
    toggleSection('When does moving clouds pay off?');
    expect(inputFor('Monthly cost after moving').disabled).toBe(true);
    expect(inputFor('One-time migration cost').disabled).toBe(true);
    expect(inputFor('Monthly cost to stay').disabled).toBe(false);

    chooseDestination('azure');
    expect(inputFor('Monthly cost after moving').disabled).toBe(false);
    expect(text()).toContain('Complete the cost assumptions to see the comparison. Enter 0 for a one-time cost that does not apply.');

    editField('Monthly cost to stay', '$8,000');
    editField('Monthly cost after moving', '6000');
    editField('One-time migration cost', '0');
    expect(text()).toContain('Oracle Cloud → Azure over 36 months');
    expect(text()).toContain('Move now costs least');
    expect(text()).toContain('$72,000 less than staying');
    expect(text()).toContain('Break-even at month 1');
    expect(text()).not.toContain('Move at expiry');

    // A second destination starts with its own blank estimates; switching back restores Azure's.
    chooseDestination('gcp');
    expect(text()).toContain('Complete the cost assumptions to see the comparison.');
    chooseDestination('azure');
    expect(text()).toContain('$72,000 less than staying');

    // Negative, oversized-precision and non-numeric money is rejected, and no comparison is shown.
    editField('One-time migration cost', '-5');
    expect(text()).toContain('Enter a nonnegative USD amount with up to two decimal places.');
    expect(text()).not.toContain('$72,000 less than staying');
    editField('One-time migration cost', '8,000.999');
    expect(text()).toContain('Enter a nonnegative USD amount with up to two decimal places.');
    editField('One-time migration cost', 'abc');
    expect(text()).toContain('Enter a nonnegative USD amount with up to two decimal places.');
    editField('One-time migration cost', '0');
    expect(text()).toContain('$72,000 less than staying');

    // Months must be whole numbers in range; zero is not a valid comparison period.
    editField('Months to compare', '0');
    expect(text()).toContain('Enter a whole number from 1 to 120.');
    expect(text()).not.toContain('$72,000 less than staying');
    editField('Months to compare', '121');
    expect(text()).toContain('Enter a whole number from 1 to 120.');
    editField('Months to compare', '1.5');
    expect(text()).toContain('Enter a whole number from 1 to 120.');
    editField('Months to compare', '36');
    expect(text()).toContain('$72,000 less than staying');

    editField('Months until commitment expiry', '-1');
    expect(text()).toContain('Enter a whole number from 0 to 120.');
    expect(text()).not.toContain('$72,000 less than staying');
    editField('Months until commitment expiry', '0');
    expect(text()).toContain('$72,000 less than staying');

    // The workload's commitment share cannot exceed its monthly stay cost.
    editField('Months until commitment expiry', '14');
    editField('Monthly commitment used by this workload', '9000');
    expect(text()).toContain('The commitment used by this workload must fit within the monthly cost to stay.');
    expect(text()).not.toContain('$72,000 less than staying');
    editField('Monthly cost to stay', '10000');
    expect(text()).not.toContain('The commitment used by this workload must fit within the monthly cost to stay.');
    expect(text()).toContain('Move at expiry costs least');
    expect(text()).toContain('$88,000 less than staying');

    // A blank post-expiry stay cost falls back to the monthly stay cost.
    editField('Monthly cost to stay after expiry', ' ');
    expect(text()).not.toContain('Enter a nonnegative USD amount');
    expect(text()).toContain('$88,000 less than staying');

    // Invalid values in fields hidden without an active commitment do not block the comparison.
    editField('Monthly cost to stay after expiry', '-5');
    editField('Monthly commitment used by this workload', '-1');
    expect(text()).toContain('Enter a nonnegative USD amount with up to two decimal places.');
    editField('Months until commitment expiry', '0');
    expect(text()).not.toContain('Enter a nonnegative USD amount with up to two decimal places.');
    expect(text()).not.toContain('Monthly commitment used by this workload');
    expect(text()).toContain('$144,000 less than staying');
  });

  it('separates commitment due after the period and offers moving at expiry only when it falls inside', () => {
    renderResults();
    toggleSection('When does moving clouds pay off?');
    clickButton('Load example');
    toggleSection('Cost assumptions');

    editField('Months to compare', '12');
    expect(text()).toContain('Oracle Cloud → GCP over 12 months');
    expect(text()).toContain('Stay costs least');
    expect(text()).not.toContain('less than staying');
    expect(text()).toContain('$96,000');   // stay: 12 × $8,000
    expect(text()).toContain('$122,000');  // move now: 12 × $6,000 + 12 × $3,500 + $8,000
    expect(text()).not.toContain('Move at expiry');
    expect(text()).toContain('No break-even within period');
    expect(text()).toContain('Moving at expiry would start in month 15, outside the comparison period.');
    expect(text()).toContain('The move-now total excludes $7,000 due after that period.');

    editField('Months to compare', '14');
    expect(text()).not.toContain('due after that period');
    expect(text()).toContain('Moving at expiry would start in month 15, outside the comparison period.');
    expect(text()).not.toContain('Move at expiry');
    expect(text()).toContain('$112,000');  // stay: 14 × $8,000
    expect(text()).toContain('$141,000');  // move now: 14 × $6,000 + 14 × $3,500 + $8,000

    editField('Months to compare', '15');
    expect(text()).not.toContain('outside the comparison period');
    expect(text()).toContain('Move at expiry');
    expect(text()).toContain('Stay costs least');
    expect(text()).toContain('$120,000');  // stay: 15 × $8,000
    expect(text()).toContain('$147,000');  // move now: 15 × $6,000 + 14 × $3,500 + $8,000
    expect(text()).toContain('$126,000');  // move at expiry: 14 × $8,000 + 1 × $6,000 + $8,000
  });

  it('shows exact ties, zero totals and equal-cost moves without inventing savings', () => {
    renderResults();
    toggleSection('When does moving clouds pay off?');
    chooseDestination('azure');
    editField('Monthly cost to stay', '0');
    editField('Monthly cost after moving', '0');
    editField('One-time migration cost', '0');
    expect(text()).toContain('Oracle Cloud → Azure over 36 months');
    expect(text()).toContain('Stay / Move now tie for lowest cost');
    expect(text()).toContain('$0');
    expect(text()).not.toContain('less than staying');
    expect(text()).not.toContain('NaN');
    expect(text()).not.toContain('Infinity');
    expect(text()).toContain('Baseline');
    expect(text()).toContain('Matches staying throughout');
    expect((text().match(/Tied for lowest/g) ?? []).length).toBe(2);
    expect(text()).not.toContain('Move at expiry');

    editField('Monthly cost to stay', '100');
    editField('Monthly cost after moving', '100');
    expect(text()).toContain('$3,600');
    expect(text()).toContain('Stay / Move now tie for lowest cost');
    expect(text()).toContain('Matches staying throughout');
    expect(text()).not.toContain('less than staying');
    expect(text()).not.toContain('Break-even at month');
  });

  it('restores the inputs the example replaced', () => {
    renderResults();
    toggleSection('When does moving clouds pay off?');
    chooseDestination('azure');
    editField('Monthly cost to stay', '8000');
    editField('Monthly cost after moving', '6000');
    editField('One-time migration cost', '0');
    expect(text()).toContain('Oracle Cloud → Azure over 36 months');
    expect(text()).toContain('$72,000 less than staying');

    clickButton('Load example');
    expect(text()).toContain('Oracle Cloud → GCP over 36 months');
    expect(text()).toContain('Move at expiry costs least');
    expect(text()).toContain('$36,000 less than staying');

    toggleSection('Cost assumptions');
    editField('Monthly cost to stay', '9000');
    expect(text()).toContain('Oracle Cloud → GCP over 36 months');

    clickButton('Restore my inputs');
    expect(text()).toContain('Oracle Cloud → Azure over 36 months');
    expect(text()).toContain('$72,000 less than staying');
    expect(text()).not.toContain('Example mode');
    expect(text()).not.toContain('Move at expiry');
  });
});
