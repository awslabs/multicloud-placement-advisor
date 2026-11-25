/**
 * Tests for ReviewReturnGate, rendered into a real DOM node with React and a MemoryRouter. The config
 * provenance call is mocked (its hash is set per test) and the results sit in sessionStorage. Coming back to
 * Review & Adjust from Results, the gate offers keep or start again when the configuration is unchanged, and
 * a re-run when it has changed.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const { live } = vi.hoisted(() => ({ live: { hash: 'abc' } }));
vi.mock('../api/client', async (importOriginal) => ({
  ...(await importOriginal<Record<string, unknown>>()),
  getConfigProvenance: async () => ({ hash: live.hash, generation: 'g' }),
}));

import ReviewReturnGate from './ReviewReturnGate';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
let host: HTMLDivElement;
let root: Root;

const render = async (onReady = vi.fn()) => {
  await act(async () => {
    root.render(<MemoryRouter><ReviewReturnGate onReady={onReady} /></MemoryRouter>);
    await new Promise(resolve => setTimeout(resolve, 20));
  });
  return onReady;
};
const click = (label: string) => {
  const button = [...host.querySelectorAll('button')].find(b => b.textContent?.includes(label));
  expect(button, label).toBeTruthy();
  act(() => button!.click());
};

beforeEach(() => {
  sessionStorage.clear();
  sessionStorage.setItem('analysisResults', JSON.stringify({ stage: 'accepted', config_provenance: { hash: 'abc' } }));
  sessionStorage.setItem('reviewResult', JSON.stringify({ stage: 'review', config_provenance: { hash: 'abc' } }));
  sessionStorage.setItem('reviewEdits', '{}');
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => { act(() => root.unmount()); host.remove(); });

describe('ReviewReturnGate', () => {
  it('offers keep or start again when the configuration is unchanged', async () => {
    live.hash = 'abc';
    const onReady = await render();
    expect(host.textContent).toContain('You have already accepted this review');
    click('Keep my changes');
    expect(onReady).toHaveBeenCalled();
    expect(JSON.parse(sessionStorage.getItem('analysisResults')!).stage).toBe('review');
    expect(sessionStorage.getItem('reviewEdits')).toBe('{}');
  });

  it('start again clears the saved edits', async () => {
    live.hash = 'abc';
    await render();
    click("Start again from the AI's values");
    expect(sessionStorage.getItem('reviewEdits')).toBeNull();
  });

  it('asks for a re-run when the configuration has changed', async () => {
    live.hash = 'xyz';
    const onReady = await render();
    expect(host.textContent).toContain('The configuration has changed');
    click('Run the analysis again');
    expect(onReady).not.toHaveBeenCalled();
    expect(sessionStorage.getItem('rerunAnalysis')).toBe('true');
    expect(sessionStorage.getItem('reviewEdits')).toBeNull();
  });

  it('opens Review & Adjust directly when there is no review to return to', async () => {
    sessionStorage.removeItem('reviewResult');
    const onReady = await render();
    expect(onReady).toHaveBeenCalled();
  });
});
