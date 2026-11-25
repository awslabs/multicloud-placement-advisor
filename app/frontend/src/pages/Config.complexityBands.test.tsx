/**
 * Tests for Configure Model → Scoring Parameters, rendered in jsdom with the configuration API mocked
 * (model_config.json from data/, every other document empty). The Migration Complexity Bands tile works the
 * same way as the Workload Readiness Bands tile (one slider per band boundary, each held between its
 * neighbours, the bottom band fixed at 0), sits beside it on the right, and the five single-slider tiles sit
 * two per row on the left. A read-only snapshot has no sliders. Save changes writes the moved boundaries to
 * migration_complexity.bands in the model document.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import modelConfig from '../../../../data/model_config.json';
import driversConfig from '../../../../data/drivers.json';

const { saved } = vi.hoisted(() => ({ saved: [] as Array<{ name: string; data: Record<string, unknown> }> }));
vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  const documents: Record<string, unknown> = {
    factors: { factors: [] }, drivers: driversConfig, questions: { workloadContextQuestions: [], decisionPointQuestions: {} },
    requirements: { requirements: [] }, synergies: { synergies: [] },
  };
  return {
    ...actual,
    getConfigDocument: async (name: string) => ({
      data: name === 'model' ? JSON.parse(JSON.stringify(modelConfig)) : documents[name], etag: `etag-${name}`,
    }),
    pruneConfigOverrides: async () => null,
    putConfigDocument: async (name: string, data: Record<string, unknown>) => {
      saved.push({ name, data: JSON.parse(JSON.stringify(data)) });
      return { data, etag: `etag-${name}-2` };
    },
  };
});

import Config from './Config';
import { ThemeProvider } from '../ThemeContext';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

let host: HTMLDivElement;
let root: Root;

/** Render Configure Model and open the (collapsed) Scoring Parameters section. */
const render = async (readonly = false) => {
  if (readonly) {
    // A read-only view shows a report's configuration snapshot, which the app keeps in sessionStorage.
    sessionStorage.setItem('reportModelConfig', JSON.stringify({
      questions: { workloadContextQuestions: [], decisionPointQuestions: {} }, drivers: driversConfig,
      factors: { factors: [] }, requirements: { requirements: [] }, model_config: modelConfig,
    }));
  }
  await act(async () => {
    root.render(<MemoryRouter><ThemeProvider><Config readonly={readonly} /></ThemeProvider></MemoryRouter>);
    for (let i = 0; i < 20 && !host.textContent?.includes('Scoring Parameters'); i += 1) {
      await new Promise(resolve => setTimeout(resolve, 10));
    }
  });
  // The innermost matching span carries the onClick (Cloudscape wraps the header in its own spans).
  const header = [...host.querySelectorAll('span')].filter(el => el.textContent?.trim().startsWith('▸Scoring Parameters')).pop();
  expect(header, 'Scoring Parameters header').toBeTruthy();
  act(() => (header as HTMLElement).click());
};

const slider = (label: string) => host.querySelector(`input[aria-label="${label}"]`) as HTMLInputElement | null;

/** Move a range input as a user does (React listens to the native input event). */
const move = (input: HTMLInputElement, value: number) => {
  const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')!.set!;
  act(() => {
    setter.call(input, String(value));
    input.dispatchEvent(new Event('input', { bubbles: true }));
  });
};

beforeEach(() => {
  saved.length = 0;
  sessionStorage.clear();
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Migration Complexity Bands tile', () => {
  it('shows each band with its range from model_config, highest first, the bottom band fixed', async () => {
    await render();
    const text = host.textContent ?? '';
    const { low, medium } = modelConfig.migration_complexity.bands;
    expect(text).toContain('Migration Complexity Bands');
    expect(text).toContain(`Highover ${medium}–100`);
    expect(text).toContain(`Mediumover ${low}–${medium}`);
    expect(text).toContain(`Low0–${low}`);
    expect(slider('High migration complexity lower bound')?.value).toBe(String(medium));
    expect(slider('Medium migration complexity lower bound')?.value).toBe(String(low));
    expect(slider('Low migration complexity lower bound')).toBeNull();   // bottom band: no slider
  });

  it('holds each boundary between its neighbours so the bands stay ordered', async () => {
    await render();
    const { low } = modelConfig.migration_complexity.bands;
    const high = slider('High migration complexity lower bound')!;
    const mediumBound = slider('Medium migration complexity lower bound')!;
    expect(Number(high.min)).toBe(low + 1);
    move(high, 70);
    expect(host.textContent).toContain('over 70–100');
    expect(Number(mediumBound.max)).toBe(69);   // after that move, Medium's boundary must stay below 70
    move(mediumBound, 30);
    expect(host.textContent).toContain('over 30–70');
    expect(host.textContent).toContain('0–30');
    expect(Number(high.min)).toBe(31);
  });

  it('writes the moved boundaries to migration_complexity.bands in model_config on Save', async () => {
    await render();
    move(slider('High migration complexity lower bound')!, 70);
    move(slider('Medium migration complexity lower bound')!, 30);
    const saveButton = [...host.querySelectorAll('button')].find(b => b.textContent?.trim() === 'Save changes');
    expect(saveButton, 'Save changes button').toBeTruthy();
    await act(async () => { (saveButton as HTMLButtonElement).click(); });
    expect(saved.map(s => s.name)).toEqual(['model']);
    const written = saved[0].data as { migration_complexity: { bands: Record<string, number> } };
    expect(written.migration_complexity.bands).toEqual({ low: 30, medium: 70 });
  });

  it('has no sliders in a read-only snapshot', async () => {
    await render(true);
    expect(host.textContent).toContain('Migration Complexity Bands');
    expect(slider('High migration complexity lower bound')).toBeNull();
    expect(slider('Medium migration complexity lower bound')).toBeNull();
  });

  it('sits beside Workload Readiness Bands, after the five single-slider tiles', async () => {
    await render();
    const text = host.textContent ?? '';
    const order = ['Difficulty Influence', 'Priority Influence', 'Compounding Difficulty', 'Firm Lead Threshold',
      'Migration Complexity Bands', 'Workload Readiness Bands'].map(label => text.indexOf(label));
    expect(order.every(index => index >= 0)).toBe(true);
    expect([...order].sort((a, b) => a - b)).toEqual(order);
  });
});
