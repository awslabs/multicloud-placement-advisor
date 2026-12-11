/**
 * Ask About This Report (ChatDrawer), rendered with a small accepted result; chatAboutAnalysis is mocked. The panel
 * draws nothing while closed. An example question names the two highest-gravity targets. A message goes with the
 * last 20 messages, each cut at 2,000 characters, and a context made of the result, the saved Review & Adjust edits
 * and the provider names. A reply is shown with the AI Derived badge; a failed request shows an apology.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import createWrapper from '@cloudscape-design/components/test-utils/dom';

const { chatAboutAnalysis } = vi.hoisted(() => ({ chatAboutAnalysis: vi.fn() }));

vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  return { ...actual, chatAboutAnalysis: (...args: unknown[]) => chatAboutAnalysis(...args) };
});

import ChatDrawer from './ChatDrawer';
import type { AnalysisResponse } from '../types';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
// jsdom has no layout, so it has no scrollIntoView; the panel scrolls to its last message with it.
Element.prototype.scrollIntoView = () => {};

const RESULTS = {
  stage: 'accepted',
  overall_score: 61,
  provider_gravity: { provider_rankings: [
    { provider: 'azure', gravity_score: 12, gravity_details: {} },
    { provider: 'gcp', gravity_score: 5, gravity_details: {} },
  ] },
} as unknown as AnalysisResponse;
const REVIEW_EDITS = { factor_edits: [], requirement_edits: [], gravity_edits: [] };
const LABELS = { aws: 'AWS', azure: 'Azure', gcp: 'GCP' };

let host: HTMLDivElement;
let root: Root;
const flush = () => new Promise((resolve) => setTimeout(resolve, 10));

const render = async (isOpen = true) => {
  await act(async () => { root.render(<ChatDrawer results={RESULTS} isOpen={isOpen} />); await flush(); });
  return createWrapper(host);
};
const sendText = async (text: string) => {
  const page = createWrapper(host);
  act(() => page.findInput()!.setInputValue(text));
  const send = [...host.querySelectorAll('button')].find((b) => b.textContent?.trim() === 'Send')!;
  await act(async () => { send.click(); await flush(); });
};

beforeEach(() => {
  sessionStorage.clear();
  chatAboutAnalysis.mockReset();
  chatAboutAnalysis.mockImplementation(async (message: string) => ({ response: `Reply to: ${message.slice(0, 20)}` }));
  sessionStorage.setItem('reviewEdits', JSON.stringify(REVIEW_EDITS));
  sessionStorage.setItem('workloadInfo', JSON.stringify({ providerLabels: LABELS }));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});

afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Ask About This Report', () => {
  it('draws nothing while closed', async () => {
    await render(false);
    expect(host.textContent).toBe('');
  });

  it('sends an example question with the result, the review edits and the provider names as context', async () => {
    await render();
    const example = [...host.querySelectorAll('button')].find((b) => b.textContent?.startsWith('Why does'))!;
    expect(example.textContent).toMatch(/more gravity than/);
    await act(async () => { example.click(); await flush(); });

    expect(chatAboutAnalysis).toHaveBeenCalledTimes(1);
    const [message, history, context] = chatAboutAnalysis.mock.calls[0];
    expect(message).toBe(example.textContent);
    expect(history).toEqual([]);
    expect(context).toEqual(expect.objectContaining({
      overall_score: 61, review_edits: REVIEW_EDITS, provider_labels: LABELS,
    }));
    expect(host.textContent).toContain('AI Derived');
    expect(host.textContent).toContain('Reply to:');
  });

  it('sends the last 20 messages, each cut at 2,000 characters', async () => {
    await render();
    await sendText('x'.repeat(3000));
    for (let i = 1; i <= 11; i += 1) await sendText(`question ${i}`);

    // Before the last question there are 22 messages (11 questions and 11 replies); only the most recent 20 go, so
    // the first exchange (the long question and its reply) is left out.
    const history = chatAboutAnalysis.mock.calls[chatAboutAnalysis.mock.calls.length - 1][1] as Array<{ role: string; content: string }>;
    expect(history).toHaveLength(20);
    expect(history[0]).toEqual({ role: 'user', content: 'question 1' });
    expect(chatAboutAnalysis.mock.calls[1][1][0]).toEqual({ role: 'user', content: 'x'.repeat(2000) });
  });

  it('shows an apology when the request fails', async () => {
    chatAboutAnalysis.mockRejectedValueOnce(new Error('503'));
    await render();
    await sendText('What drives my score?');
    expect(host.textContent).toContain('Sorry, something went wrong. Please try again.');
    expect(host.textContent).not.toContain('AI Derived');
  });

  it('sends nothing for an empty message', async () => {
    await render();
    await sendText('   ');
    expect(chatAboutAnalysis).not.toHaveBeenCalled();
  });
});
