/**
 * Tests for Configure Model on opening: it asks the server to delete the saved changes that no longer apply to
 * the deployed configuration and lists any it removed; nothing is shown when the server says the call does not
 * apply (null: not a model administrator, or a local run), and a read-only report snapshot never asks. Rendered
 * in jsdom with the configuration API mocked.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import modelConfig from '../../../../data/model_config.json';
import driversConfig from '../../../../data/drivers.json';

const { prune } = vi.hoisted(() => ({ prune: vi.fn() }));
vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  const documents: Record<string, unknown> = {
    factors: { factors: [] }, drivers: driversConfig, questions: { workloadContextQuestions: [], decisionPointQuestions: {} },
    requirements: { requirements: [] }, synergies: { synergies: [] },
  };
  return {
    ...actual,
    getConfigDocument: async (name: string) => ({ data: name === 'model' ? modelConfig : documents[name] }),
    putConfigDocument: async () => undefined,
    pruneConfigOverrides: prune,
  };
});

import Config from './Config';
import { ThemeProvider } from '../ThemeContext';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

let host: HTMLDivElement;
let root: Root;

const render = async (readonly = false) => {
  if (readonly) {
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
};

beforeEach(() => {
  prune.mockReset();
  sessionStorage.clear();
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Configure Model removes saved changes that no longer apply', () => {
  it('lists each change the server removed', async () => {
    prune.mockResolvedValue([
      { document: 'drivers.json', path: ['drivers', { id: 'DRV009' }, 'description'], op: 'set',
        changed_at: '2026-11-20T10:00:00Z', changed_by: 'admin' },
    ]);
    await render();
    expect(prune).toHaveBeenCalledTimes(1);
    expect(host.textContent).toContain('Saved changes removed');
    expect(host.textContent).toContain('drivers.json › drivers › DRV009 › description: changed on 2026-11-20 by admin');
  });

  it.each([[[]], [null]])('shows nothing when nothing was removed or the call does not apply (%j)', async (answer) => {
    prune.mockResolvedValue(answer);
    await render();
    expect(prune).toHaveBeenCalledTimes(1);
    expect(host.textContent).not.toContain('Saved changes removed');
  });

  it('keeps the page working when the check fails', async () => {
    const logged = vi.spyOn(console, 'error').mockImplementation(() => undefined);
    prune.mockRejectedValue(new Error('500'));
    await render();
    expect(host.textContent).toContain('Scoring Parameters');
    expect(host.textContent).not.toContain('Saved changes removed');
    expect(logged).toHaveBeenCalled();
    logged.mockRestore();
  });

  it('never asks for a read-only report snapshot', async () => {
    await render(true);
    expect(prune).not.toHaveBeenCalled();
  });
});
