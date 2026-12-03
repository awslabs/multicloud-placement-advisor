/**
 * Configure Model → Save changes and Cancel, rendered in jsdom with the configuration API mocked (model_config.json
 * and drivers.json from data/, the other documents empty). An edit is shown as unsaved and sets the in-app
 * unsaved-changes guard. Cancel restores the last-saved values and sends nothing. A save that the server refuses
 * shows its message and keeps the edit, so Save can be tried again; a later save that succeeds clears the guard.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import modelConfig from '../../../../data/model_config.json';
import driversConfig from '../../../../data/drivers.json';

const { put } = vi.hoisted(() => ({ put: vi.fn() }));
vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  const documents: Record<string, unknown> = {
    factors: { factors: [] }, drivers: driversConfig, questions: { workloadContextQuestions: [], decisionPointQuestions: {} },
    requirements: { requirements: [] }, synergies: { synergies: [] },
  };
  return {
    ...actual,
    getConfigDocument: async (name: string) => ({ data: JSON.parse(JSON.stringify(name === 'model' ? modelConfig : documents[name])) }),
    putConfigDocument: (...args: unknown[]) => put(...args),
    pruneConfigOverrides: async () => null,
  };
});

import Config from './Config';
import { ThemeProvider } from '../ThemeContext';
import { confirmDiscardUnsaved } from '../utils/unsavedGuard';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const HIGH = 'High migration complexity lower bound';
const { medium } = modelConfig.migration_complexity.bands;

let host: HTMLDivElement;
let root: Root;
const settle = async () => {
  await act(async () => { for (let i = 0; i < 10; i += 1) await new Promise((r) => setTimeout(r, 10)); });
};
/** Render Configure Model and open the (collapsed) Scoring Parameters section, which holds the sliders. */
const render = async () => {
  await act(async () => {
    root.render(<MemoryRouter><ThemeProvider><Config /></ThemeProvider></MemoryRouter>);
  });
  await settle();
  // The innermost matching span carries the onClick (Cloudscape wraps the header in its own spans).
  const header = [...host.querySelectorAll('span')].filter((el) => el.textContent?.trim().startsWith('▸Scoring Parameters')).pop();
  expect(header, 'Scoring Parameters header').toBeTruthy();
  act(() => (header as HTMLElement).click());
};
const slider = (label: string) => host.querySelector(`input[aria-label="${label}"]`) as HTMLInputElement;
const move = (input: HTMLInputElement, value: number) => {
  const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')!.set!;
  act(() => {
    setter.call(input, String(value));
    input.dispatchEvent(new Event('input', { bubbles: true }));
  });
};
const button = (label: string) =>
  [...host.querySelectorAll('button')].find((b) => b.textContent?.trim() === label) as HTMLButtonElement | undefined;
const click = async (label: string) => {
  const target = button(label);
  expect(target, label).toBeTruthy();
  await act(async () => { target!.click(); });
  await settle();
};
/** Whether leaving would be guarded: with a guard set, the confirm runs (and is answered No here). */
const leavingIsGuarded = () => {
  const confirm = vi.spyOn(window, 'confirm').mockReturnValue(false);
  const allowed = confirmDiscardUnsaved();
  const asked = confirm.mock.calls.length > 0;
  confirm.mockRestore();
  return asked && !allowed;
};

beforeEach(() => {
  put.mockReset();
  put.mockResolvedValue(undefined);
  sessionStorage.clear();
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Configure Model → Save changes and Cancel', () => {
  it('shows an edit as unsaved and guards leaving the page', async () => {
    await render();
    expect(host.textContent).not.toContain('You have unsaved configuration changes');
    expect(leavingIsGuarded()).toBe(false);

    move(slider(HIGH), 70);
    expect(host.textContent).toContain('You have unsaved configuration changes');
    expect(leavingIsGuarded()).toBe(true);
  });

  it('restores the last-saved values on Cancel and sends nothing', async () => {
    await render();
    move(slider(HIGH), 70);
    await click('Cancel');

    expect(put).not.toHaveBeenCalled();
    expect(slider(HIGH).value).toBe(String(medium));
    expect(host.textContent).not.toContain('You have unsaved configuration changes');
    expect(leavingIsGuarded()).toBe(false);
  });

  it('keeps the edit and shows the message when the server refuses the save, and saves on a retry', async () => {
    put.mockRejectedValueOnce(Object.assign(new Error('Request failed with status code 422'), {
      response: { data: { detail: 'Invalid configuration document or cross-reference' } },
    }));
    await render();
    move(slider(HIGH), 70);
    await click('Save changes');

    expect(put).toHaveBeenCalledTimes(1);
    expect(host.textContent).toContain('Error: Invalid configuration document or cross-reference');
    expect(slider(HIGH).value).toBe('70');
    expect(host.textContent).toContain('You have unsaved configuration changes');
    expect(leavingIsGuarded()).toBe(true);

    await click('Save changes');
    expect(put).toHaveBeenCalledTimes(2);
    expect(put.mock.calls[1][0]).toBe('model');
    expect(host.textContent).toContain('Configuration saved successfully.');
    expect(host.textContent).not.toContain('You have unsaved configuration changes');
    expect(leavingIsGuarded()).toBe(false);
  });
});
