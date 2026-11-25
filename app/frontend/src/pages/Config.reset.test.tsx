/**
 * Tests for Reset to Default Configuration on Configure Model: the button sits in the page header (not in a
 * read-only report snapshot), opens a warning that must be accepted, and Reset removes every saved change on the
 * server, reloads the documents and says how many were removed; Cancel changes nothing. Rendered in jsdom with
 * the configuration API mocked.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import modelConfig from '../../../../data/model_config.json';
import driversConfig from '../../../../data/drivers.json';

const { reset, loads } = vi.hoisted(() => ({ reset: vi.fn(), loads: { count: 0 } }));
vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  const documents: Record<string, unknown> = {
    factors: { factors: [] }, drivers: driversConfig, questions: { workloadContextQuestions: [], decisionPointQuestions: {} },
    requirements: { requirements: [] }, synergies: { synergies: [] },
  };
  return {
    ...actual,
    getConfigDocument: async (name: string) => {
      if (name === 'model') loads.count += 1;
      return { data: name === 'model' ? modelConfig : documents[name] };
    },
    putConfigDocument: async () => undefined,
    pruneConfigOverrides: async () => null,
    resetConfigOverrides: reset,
  };
});

import Config from './Config';
import { ThemeProvider } from '../ThemeContext';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

let host: HTMLDivElement;
let root: Root;

const settle = async () => {
  await act(async () => { for (let i = 0; i < 10; i += 1) await new Promise(r => setTimeout(r, 10)); });
};

const render = async (readonly = false) => {
  if (readonly) {
    sessionStorage.setItem('reportModelConfig', JSON.stringify({
      questions: { workloadContextQuestions: [], decisionPointQuestions: {} }, drivers: driversConfig,
      factors: { factors: [] }, requirements: { requirements: [] }, model_config: modelConfig,
    }));
  }
  await act(async () => {
    root.render(<MemoryRouter><ThemeProvider><Config readonly={readonly} /></ThemeProvider></MemoryRouter>);
  });
  await settle();
};

const button = (label: string) =>
  [...document.querySelectorAll('button')].find(b => b.textContent?.trim() === label) as HTMLButtonElement | undefined;

const click = async (label: string) => {
  const target = button(label);
  expect(target, label).toBeTruthy();
  await act(async () => { target!.click(); });
  await settle();
};

beforeEach(() => {
  reset.mockReset();
  loads.count = 0;
  sessionStorage.clear();
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Reset to Default Configuration', () => {
  it('warns first, then removes every saved change, reloads and reports how many', async () => {
    reset.mockResolvedValue(3);
    await render();
    await click('Reset to Default Configuration');
    expect(document.body.textContent).toContain('This will reset all non-default configuration');
    expect(reset).not.toHaveBeenCalled();

    await click('Reset');
    expect(reset).toHaveBeenCalledTimes(1);
    expect(loads.count).toBe(2);
    expect(host.textContent).toContain('The configuration is back to the deployed defaults (3 saved changes removed).');
  });

  it('changes nothing on Cancel', async () => {
    await render();
    await click('Reset to Default Configuration');
    await click('Cancel');
    expect(reset).not.toHaveBeenCalled();
    expect(loads.count).toBe(1);
  });

  it('shows the error when the server refuses', async () => {
    reset.mockRejectedValue(new Error('Model administrator access required'));
    await render();
    await click('Reset to Default Configuration');
    await click('Reset');
    expect(host.textContent).toContain('Model administrator access required');
    expect(host.textContent).not.toContain('Configuration reset');
  });

  it('is not offered on a read-only report snapshot', async () => {
    await render(true);
    expect(button('Reset to Default Configuration')).toBeUndefined();
  });
});
