/**
 * Workload Context → providers: providers.json fills both choices, the current-provider list with the providers
 * flagged isCurrent and the target list with those flagged isTarget ("Not Deployed" is current only); "Other" adds
 * one current provider or any number of targets. The
 * workload saves the name of every selected provider (providerLabels), which every later screen reads.
 * A name typed with "Other" is checked after a short pause: a name that produces a listed id shows an error and
 * only Cancel; a name that resembles a provider shows a warning with Confirm and Cancel.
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

/** Wait past the pause after typing, so the name's check is shown. */
const settle = async () => {
  await act(async () => { await new Promise(resolve => setTimeout(resolve, 600)); });
};

const buttonNamed = (page: ReturnType<typeof createWrapper>, label: string) =>
  page.findAllButtons().find(b => b.getElement().textContent?.trim() === label);

/** How many buttons carry `label` (the target list's "Other providers" field always has a Cancel). */
const countNamed = (page: ReturnType<typeof createWrapper>, label: string) =>
  page.findAllButtons().filter(b => b.getElement().textContent?.trim() === label).length;

const optionLabels = (dropdown: ReturnType<ReturnType<typeof createWrapper>['findSelect']>) =>
  (dropdown!.findDropdown().findOptions() ?? []).map(o => o.getElement().textContent?.trim());

/** The "Other provider name" input of the current provider: the first input with the Other placeholder
 *  (the target list's "Other providers" input comes after it). */
const currentOtherInput = (page: ReturnType<typeof createWrapper>) =>
  page.findAllInputs().find(i => i.findNativeInput().getElement().placeholder === 'e.g., Oracle Cloud Infrastructure');

/** The target list's "Other providers" input: the last input with the Other placeholder. */
const targetOtherInput = (page: ReturnType<typeof createWrapper>) =>
  page.findAllInputs().filter(i => i.findNativeInput().getElement().placeholder === 'e.g., Oracle Cloud Infrastructure').pop();

const selectCurrentOther = (page: ReturnType<typeof createWrapper>) => {
  const current = page.findSelect()!;
  act(() => current.openDropdown());
  act(() => current.selectOptionByValue('other'));
};

const fillWorkload = (page: ReturnType<typeof createWrapper>) => {
  act(() => page.findAllInputs()[0].setInputValue('Payments'));
  act(() => page.findTextarea()!.setTextareaValue('Card payments'));
  const targets = page.findMultiselect()!;
  act(() => targets.openDropdown());
  act(() => targets.selectOptionByValue('aws'));
  act(() => targets.selectOptionByValue('on-premises'));
};

const startButton = (page: ReturnType<typeof createWrapper>) => buttonNamed(page, 'Start Assessment')!;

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
    await settle();
    expect(host.textContent).toContain('“Edge Only” can\'t be added. This name produces the provider ID “edge-only”, which Edge Only already uses.');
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
    await settle();
    expect(host.textContent).toContain('which Azure already uses');
    expect(buttonNamed(page, 'Confirm')).toBeUndefined();
    expect(countNamed(page, 'Cancel')).toBe(2);
  });

  it('shows the check only after the pause in typing', async () => {
    const page = await render();
    act(() => targetOtherInput(page)!.setInputValue('Azure Stack'));
    expect(host.textContent).not.toContain('may be a duplicate');
    await settle();
    expect(host.textContent).toContain('“Azure Stack” may be a duplicate of Azure.');
  });

  it('refuses a typed target whose id is in use: only Cancel, which clears the name', async () => {
    const page = await render();
    act(() => targetOtherInput(page)!.setInputValue('ON PREMISES'));
    await settle();
    expect(host.textContent).toContain('provider ID “on-premises”, which On-Premises already uses');
    expect(buttonNamed(page, 'Add')).toBeUndefined();
    expect(buttonNamed(page, 'Confirm')).toBeUndefined();
    act(() => buttonNamed(page, 'Cancel')!.click());
    expect(targetOtherInput(page)!.getInputValue()).toBe('');
  });

  it('adds a similar typed target only after Confirm', async () => {
    const page = await render();
    act(() => targetOtherInput(page)!.setInputValue('Azure Stack'));
    act(() => buttonNamed(page, 'Add')!.click());   // before the pause: the check runs at once and warns
    expect(host.textContent).toContain('“Azure Stack” may be a duplicate of Azure.');
    expect(page.findTokenGroup()).toBeNull();
    expect(buttonNamed(page, 'Add')).toBeUndefined();
    act(() => buttonNamed(page, 'Confirm')!.click());
    expect(page.findTokenGroup()!.findTokens().map(t => t.getElement().textContent?.trim())).toEqual(['Azure Stack']);
    expect(targetOtherInput(page)!.getInputValue()).toBe('');
  });

  it('refuses a typed target that repeats a name added earlier', async () => {
    const page = await render();
    act(() => targetOtherInput(page)!.setInputValue('Oracle Cloud'));
    act(() => buttonNamed(page, 'Add')!.click());
    act(() => targetOtherInput(page)!.setInputValue('oracle-cloud'));
    await settle();
    expect(host.textContent).toContain('which Oracle Cloud already uses');
  });

  it('needs Confirm before a similar typed current provider counts, and again after an edit', async () => {
    const page = await render();
    fillWorkload(page);
    selectCurrentOther(page);
    act(() => currentOtherInput(page)!.setInputValue('Azure Stack'));
    await settle();
    expect(host.textContent).toContain('“Azure Stack” may be a duplicate of Azure.');
    expect(startButton(page).isDisabled()).toBe(true);

    act(() => buttonNamed(page, 'Confirm')!.click());
    expect(host.textContent).not.toContain('may be a duplicate');
    expect(startButton(page).isDisabled()).toBe(false);

    act(() => currentOtherInput(page)!.setInputValue('Azure Stacks'));
    await settle();
    expect(host.textContent).toContain('“Azure Stacks” may be a duplicate of Azure.');
    expect(startButton(page).isDisabled()).toBe(true);
  });

  it('clears a typed current provider on Cancel so one can be selected from the list', async () => {
    const page = await render();
    selectCurrentOther(page);
    act(() => currentOtherInput(page)!.setInputValue('Azure Stack'));
    await settle();
    act(() => buttonNamed(page, 'Cancel')!.click());
    expect(host.textContent).not.toContain('Other provider name');
    expect(page.findSelect()!.findTrigger().getElement().textContent).toContain('Select current provider');
  });

  it('shows no Confirm or Cancel beside a typed current provider that matches nothing', async () => {
    const page = await render();
    selectCurrentOther(page);
    act(() => currentOtherInput(page)!.setInputValue('Oracle Cloud'));
    await settle();
    expect(buttonNamed(page, 'Confirm')).toBeUndefined();
    expect(countNamed(page, 'Cancel')).toBe(1);
  });

  it('shows the priority scale from the drivers configuration', async () => {
    await render();
    expect(host.textContent).toContain('from 1 (low) to 5 (high)');
  });
});
