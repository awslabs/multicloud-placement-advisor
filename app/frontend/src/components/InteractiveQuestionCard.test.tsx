/**
 * Tests for InteractiveQuestionCard and AnswerText, rendered into a real DOM node with React and a workload
 * in sessionStorage (no backend). A Yes reports its text by question type: providerAnswers per provider for a
 * decision question, workloadAnswer for a workload question, never a joined string. Every box shows how many
 * of its 2,000 characters are used and stops at 2,000. With `disabled`, every control in the card is locked. AnswerText shows each provider's entry beside its label.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { InteractiveQuestionCard, characterCount, type CardAnswer } from './InteractiveQuestionCard';
import { AnswerText } from './AnswerText';
import { ANSWER_MAX_CHARS } from '../utils/adapters';
import type { Question } from '../types';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

let host: HTMLDivElement;
let root: Root;

beforeEach(() => {
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
  sessionStorage.setItem('workloadInfo', JSON.stringify({ currentProvider: 'aws', targetPlatforms: ['aws', 'azure'], providerLabels: { aws: 'AWS', azure: 'Azure' } }));
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
  sessionStorage.clear();
});

const render = (node: React.ReactNode) => act(() => root.render(node));
// These fixtures set the configured category from the id: an id starting "DPQ" is a decision-point question.
const question = (id: string) => ({ id, text: `Question ${id}?`,
  category: id.startsWith('DPQ') ? 'decision_point' : 'workload_context' }) as Question;

/** Type into a textarea the way React sees it (native value setter + input event). */
const type = (area: HTMLTextAreaElement, text: string) => act(() => {
  Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value')!.set!.call(area, text);
  area.dispatchEvent(new Event('input', { bubbles: true }));
});

const lastAnswer = (onAnswer: ReturnType<typeof vi.fn>): CardAnswer => onAnswer.mock.calls[onAnswer.mock.calls.length - 1][0];

describe('InteractiveQuestionCard', () => {
  it('a workload answer goes in workloadAnswer, with a counter, capped at 2,000 characters', () => {
    const onAnswer = vi.fn();
    render(<InteractiveQuestionCard question={question('WCQ001')} answer={{ hasDependency: true, workloadAnswer: 'abc' }} onAnswer={onAnswer} />);
    expect(host.textContent).toContain('3 / 2,000 characters');
    type(host.querySelector('textarea')!, 'x'.repeat(ANSWER_MAX_CHARS + 100));
    const answer = lastAnswer(onAnswer);
    expect(answer.workloadAnswer).toHaveLength(ANSWER_MAX_CHARS);
    expect(answer).not.toHaveProperty('notes');
    expect(answer.providerAnswers).toBeUndefined();
    expect(host.textContent).toContain('2,000 / 2,000 characters');
  });

  it('a decision answer goes in providerAnswers per provider, never as joined text', () => {
    const onAnswer = vi.fn();
    render(<InteractiveQuestionCard question={question('DPQ_G001')} answer={{ hasDependency: true, providerAnswers: { aws: '8TB' } }} onAnswer={onAnswer} />);
    expect(host.textContent).toContain('3 / 2,000 characters');
    type(host.querySelector('textarea')!, '8TB in S3; we replicate to Azure: 2TB');
    const answer = lastAnswer(onAnswer);
    expect(answer).toEqual({ hasDependency: true, providerAnswers: { aws: '8TB in S3; we replicate to Azure: 2TB' } });
  });

  it('a No reports no text', () => {
    const onAnswer = vi.fn();
    render(<InteractiveQuestionCard question={question('DPQ_G001')} answer={{ hasDependency: true, providerAnswers: { aws: '8TB' } }} onAnswer={onAnswer} />);
    const no = [...host.querySelectorAll('input[type="radio"]')].find((r) => (r as HTMLInputElement).value === 'no') as HTMLInputElement;
    act(() => no.click());
    expect(lastAnswer(onAnswer)).toEqual({ hasDependency: false });
  });

  it('with disabled, locks the Yes/No choice, the provider toggles and the answer text', () => {
    const onAnswer = vi.fn();
    const props = { question: question('DPQ_G001'), answer: { hasDependency: true, providerAnswers: { aws: '8TB' } }, onAnswer };
    render(<InteractiveQuestionCard {...props} disabled />);
    const radios = [...host.querySelectorAll('input[type="radio"]')] as HTMLInputElement[];
    const toggles = [...host.querySelectorAll('input[type="checkbox"]')] as HTMLInputElement[];
    expect(radios).toHaveLength(2);
    expect(toggles.length).toBeGreaterThan(0);
    expect(radios.every((r) => r.disabled)).toBe(true);
    expect(toggles.every((t) => t.disabled)).toBe(true);
    expect((host.querySelector('textarea') as HTMLTextAreaElement).disabled).toBe(true);

    render(<InteractiveQuestionCard {...props} />);
    expect(radios.some((r) => r.disabled)).toBe(false);
    expect(toggles.some((t) => t.disabled)).toBe(false);
    expect((host.querySelector('textarea') as HTMLTextAreaElement).disabled).toBe(false);
  });

  it('with disabled, locks the text of a workload question', () => {
    render(<InteractiveQuestionCard question={question('WCQ001')} answer={{ hasDependency: true, workloadAnswer: 'abc' }} onAnswer={vi.fn()} disabled />);
    expect((host.querySelector('textarea') as HTMLTextAreaElement).disabled).toBe(true);
  });

  it('counts characters with thousands separators', () => {
    expect(characterCount('x'.repeat(1240))).toBe('1,240 / 2,000 characters');
  });
});

describe('AnswerText', () => {
  it('shows each provider entry beside its own label, or only the scored provider', () => {
    const source = { answer: true, provider_answers: { aws: '8TB, replicated to Azure', azure: '2TB' } };
    render(<AnswerText source={source} />);
    expect([...host.querySelectorAll('span')].map((s) => s.textContent)).toEqual(['AWS — 8TB, replicated to Azure', 'Azure — 2TB']);
    render(<AnswerText source={source} provider="azure" />);
    expect(host.textContent).toBe('Azure — 2TB');
  });

  it('shows a workload answer as its text and a No as No', () => {
    render(<AnswerText source={{ answer: true, workload_answer: 'GPU-bound' }} />);
    expect(host.textContent).toBe('GPU-bound');
    render(<AnswerText source={{ answer: false }} />);
    expect(host.textContent).toBe('No');
  });
});
