/**
 * Workload Context → providers: providers.json fills both choices, the current-provider list with the providers
 * flagged isCurrent and the target list with those flagged isTarget ("Not Deployed" is current only); "Other" adds
 * one current provider or any number of targets. The
 * workload saves the name of every selected provider (providerLabels), which every later screen reads.
 * getDrivers and getProviders are mocked with a small fixed list.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import createWrapper from '@cloudscape-design/components/test-utils/dom';

vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  return {
    ...actual,
    getDrivers: async () => [
      { id: 'DRV001', name: 'Resilience', description: '', priorityRange: { min: 1, max: 5 } },
    ],
    getProviders: async () => [
      { id: 'aws', name: 'Amazon Web Services', isCurrent: true, isTarget: true },
      { id: 'azure', name: 'Azure', isCurrent: true, isTarget: true },
      { id: 'on-premises', name: 'On-Premises', isCurrent: true, isTarget: true },
      { id: 'none', name: 'Not Deployed', isCurrent: true, isTarget: false },
      { id: 'edge-only', name: 'Edge Only', isCurrent: false, isTarget: true },
    ],
  };
});

import { WorkloadContext } from './WorkloadContext';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

let host: HTMLDivElement;
let root: Root;

const render = async () => {
  await act(async () => {
    root.render(<MemoryRouter><WorkloadContext /></MemoryRouter>);
    for (let i = 0; i < 20 && !host.textContent?.includes('Target Providers'); i += 1) {
      await new Promise(resolve => setTimeout(resolve, 10));
    }
  });
  return createWrapper(host);
};

const optionLabels = (dropdown: ReturnType<ReturnType<typeof createWrapper>['findSelect']>) =>
  (dropdown!.findDropdown().findOptions() ?? []).map(o => o.getElement().textContent?.trim());

/** The "Other provider name" input of the current provider: the first input with the Other placeholder
 *  (the target list's "Other providers" input comes after it). */
const currentOtherInput = (page: ReturnType<typeof createWrapper>) =>
  page.findAllInputs().find(i => i.findNativeInput().getElement().placeholder === 'e.g., Oracle Cloud Infrastructure');

beforeEach(() => {
  sessionStorage.clear();
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});

afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Workload Context providers', () => {
  it('lists the isCurrent providers as current and the isTarget providers as targets, Other in both', async () => {
    const page = await render();
    const current = page.findSelect()!;
    act(() => current.openDropdown());
    expect(optionLabels(current)).toEqual(['Amazon Web Services', 'Azure', 'On-Premises', 'Not Deployed', 'Other']);

    const targets = page.findMultiselect()!;
    act(() => targets.openDropdown());
    expect((targets.findDropdown().findOptions() ?? []).map(o => o.getElement().textContent?.trim()))
      .toEqual(['Amazon Web Services', 'Azure', 'On-Premises', 'Edge Only']);
    expect(host.textContent).toContain('Other providers');
  });

  it('rejects a typed provider whose name is in the file but not in that list', async () => {
    const page = await render();
    const current = page.findSelect()!;
    act(() => current.openDropdown());
    act(() => current.selectOptionByValue('other'));
    act(() => currentOtherInput(page)!.setInputValue('Edge Only'));
    expect(host.textContent).toContain('“Edge Only” is already in the provider list.');
  });

  it('saves the name of every selected provider: configured names for listed ones, the typed name for Other', async () => {
    const page = await render();
    const inputs = page.findAllInputs();
    act(() => inputs[0].setInputValue('Payments'));
    act(() => page.findTextarea()!.setTextareaValue('Card payments'));

    const current = page.findSelect()!;
    act(() => current.openDropdown());
    act(() => current.selectOptionByValue('other'));
    const otherName = currentOtherInput(page);
    act(() => otherName!.setInputValue('Oracle Cloud'));

    const targets = page.findMultiselect()!;
    act(() => targets.openDropdown());
    act(() => targets.selectOptionByValue('aws'));   // the list stays open for more choices
    act(() => targets.selectOptionByValue('on-premises'));

    const start = page.findAllButtons().find(b => b.getElement().textContent?.includes('Start Assessment'))!;
    act(() => start.click());

    const saved = JSON.parse(sessionStorage.getItem('workloadInfo') ?? '{}');
    expect(saved.currentProvider).toBe('oracle-cloud');
    expect(saved.targetPlatforms).toEqual(['aws', 'on-premises']);
    expect(saved.providerLabels).toEqual({
      aws: 'Amazon Web Services', 'on-premises': 'On-Premises', 'oracle-cloud': 'Oracle Cloud',
    });
  });

  it('rejects a typed current provider that is already in the list', async () => {
    const page = await render();
    const current = page.findSelect()!;
    act(() => current.openDropdown());
    act(() => current.selectOptionByValue('other'));
    const otherName = currentOtherInput(page);
    act(() => otherName!.setInputValue('Azure'));
    expect(host.textContent).toContain('“Azure” is already in the provider list.');
  });

  it('shows the priority scale from the drivers configuration', async () => {
    await render();
    expect(host.textContent).toContain('from 1 (low) to 5 (high)');
  });
});
