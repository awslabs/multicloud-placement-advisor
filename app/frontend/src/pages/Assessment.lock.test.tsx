/**
 * Assessment → the answer is locked while it is checked. While the answer check runs, the question card cannot be
 * changed, so the check result always belongs to the text the user sees. A failed check unlocks the card. Rendered
 * with two workload questions; validateAnswer is mocked and held open until the test settles it.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const { validateAnswer } = vi.hoisted(() => ({ validateAnswer: vi.fn() }));

vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  return {
    ...actual,
    getQuestions: async () => ['WCQ001', 'WCQ002'].map((id) => ({
      id, text: `Question ${id}?`, shortLabel: id, category: 'workload_context', type: 'yes_no',
    })),
    validateAnswer: (...args: unknown[]) => validateAnswer(...args),
  };
});

import Assessment from './Assessment';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const PASS = {
  is_complete: true, needs_clarification: false, follow_up_questions: [],
  ai_metadata: { severity_tier: 'Medium', supporting_finding_id: 'F1', supporting_evidence: 'quote' },
};

let host: HTMLDivElement;
let root: Root;
const flush = () => new Promise((resolve) => setTimeout(resolve, 20));

/** A promise the test settles by hand, so the page stays mid-call. */
const held = <T,>() => {
  let resolve!: (value: T) => void;
  let reject!: (error: unknown) => void;
  const promise = new Promise<T>((res, rej) => { resolve = res; reject = rej; });
  return { promise, resolve, reject };
};

const render = async () => {
  await act(async () => {
    root.render(
      <MemoryRouter><Assessment /></MemoryRouter>,
    );
    await flush();
  });
};
const button = (label: string) =>
  [...host.querySelectorAll('button')].find((b) => b.textContent?.trim() === label) as HTMLButtonElement | undefined;
/** Click without waiting for the call it starts, which the test holds open. */
const press = async (label: string) => {
  const found = button(label);
  expect(found, `button "${label}"`).toBeTruthy();
  await act(async () => { found!.click(); await flush(); });
};
const settle = async (fn: () => void) => { await act(async () => { fn(); await flush(); await flush(); }); };
const answer = async (text: string) => {
  const yes = host.querySelector('input[type="radio"][value="yes"]') as HTMLInputElement;
  if (!host.querySelector('textarea')) await act(async () => { yes.click(); await flush(); });
  const area = host.querySelector('textarea') as HTMLTextAreaElement;
  await act(async () => {
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value')!.set!.call(area, text);
    area.dispatchEvent(new Event('input', { bubbles: true }));
    await flush();
  });
};
const onQuestion = (id: string) => host.textContent?.includes(`Question ${id}?`) ?? false;
/** Whether the card's Yes/No choice and answer text are both locked (true), both open (false), or mixed. */
const cardLocked = () => {
  const controls = [...host.querySelectorAll('input[type="radio"], textarea')] as (HTMLInputElement | HTMLTextAreaElement)[];
  expect(controls.length).toBeGreaterThan(0);
  if (controls.every((c) => c.disabled)) return true;
  if (controls.every((c) => !c.disabled)) return false;
  return 'mixed';
};

beforeEach(() => {
  sessionStorage.clear();
  validateAnswer.mockReset();
  sessionStorage.setItem('workloadInfo', JSON.stringify({
    name: 'Payments', description: 'Card payments', currentProvider: 'aws', targetPlatforms: ['azure', 'gcp'],
    providerLabels: { aws: 'AWS', azure: 'Azure', gcp: 'GCP' }, operatingModel: 'distributed',
  }));
  sessionStorage.setItem('driverPriorities', JSON.stringify({ DRV001: 5 }));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});

afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('the answer card while its answer is in use', () => {
  it('is locked while the check runs, and the next question opens unlocked', async () => {
    const check = held<typeof PASS>();
    validateAnswer.mockReturnValueOnce(check.promise);
    await render();
    await answer('first answer');
    expect(cardLocked()).toBe(false);

    await press('Validate & Continue');
    expect(onQuestion('WCQ001')).toBe(true);
    expect(cardLocked()).toBe(true);

    await settle(() => check.resolve(PASS));
    expect(onQuestion('WCQ002')).toBe(true);
    expect(cardLocked()).toBe(false);
  });

  it('is unlocked again when the check fails', async () => {
    const check = held<typeof PASS>();
    validateAnswer.mockReturnValueOnce(check.promise);
    await render();
    await answer('first answer');
    await press('Validate & Continue');
    expect(cardLocked()).toBe(true);

    await settle(() => check.reject(new Error('network down')));
    expect(onQuestion('WCQ001')).toBe(true);
    expect(host.textContent).toContain('This answer could not be checked');
    expect(cardLocked()).toBe(false);
  });
});
