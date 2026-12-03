/**
 * Assessment → an answer that is not validated: once the user changes an answer, Back, a click on the progress bar
 * and Save Scenario are blocked with a warning until they select Validate & Continue or Continue without
 * validation, on the last question as on the others. The block is only on the open question, a question with no edit is not blocked, the mark survives a
 * reload (it opens at that question), and it is never written to the scenario file. The API module is mocked: the
 * answer check passes, and nothing else is called.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const { validateAnswer, downloadJson } = vi.hoisted(() => ({ validateAnswer: vi.fn(), downloadJson: vi.fn() }));

vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  return {
    ...actual,
    getQuestions: async () => ['WCQ001', 'WCQ002', 'WCQ003'].map((id) => ({
      id, text: `Question ${id}?`, shortLabel: id, category: 'workload_context', type: 'yes_no',
    })),
    validateAnswer: (...args: unknown[]) => validateAnswer(...args),
  };
});
vi.mock('../utils/scenarioFile', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  return { ...actual, downloadJson: (...args: unknown[]) => downloadJson(...args) };
});

import Assessment from './Assessment';
import { UNVALIDATED_ANSWER_KEY } from '../utils/session';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const WARNING = 'Your answer is not validated';

let host: HTMLDivElement;
let root: Root;

const flush = () => new Promise((resolve) => setTimeout(resolve, 20));

const render = async () => {
  await act(async () => {
    root.render(<MemoryRouter><Assessment /></MemoryRouter>);
    await flush();
  });
};

const button = (label: string) =>
  [...host.querySelectorAll('button')].find((b) => b.textContent?.trim() === label) as HTMLButtonElement | undefined;
const click = async (label: string) => {
  const found = button(label);
  expect(found, `button "${label}"`).toBeTruthy();
  await act(async () => { found!.click(); await flush(); });
};
const clickCell = async (id: string) => {
  const cell = [...host.querySelectorAll('nav button')].find((b) => b.getAttribute('aria-label')?.startsWith(id)) as HTMLButtonElement;
  await act(async () => { cell.click(); await flush(); });
};

/** Pick Yes and type into the answer box, the way React sees it. */
const answer = async (text: string) => {
  const yes = host.querySelector('input[type="radio"][value="yes"]') as HTMLInputElement;
  if (!(host.querySelector('textarea'))) await act(async () => { yes.click(); await flush(); });
  const area = host.querySelector('textarea') as HTMLTextAreaElement;
  await act(async () => {
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value')!.set!.call(area, text);
    area.dispatchEvent(new Event('input', { bubbles: true }));
    await flush();
  });
};

const onQuestion = (id: string) => host.textContent?.includes(`Question ${id}?`) ?? false;
const stored = () => JSON.parse(sessionStorage.getItem('answers') ?? '{}');
const completion = () => JSON.parse(sessionStorage.getItem('questionCompletion') ?? '{}');

beforeEach(() => {
  sessionStorage.clear();
  validateAnswer.mockReset();
  downloadJson.mockReset();
  validateAnswer.mockResolvedValue({
    is_complete: true, needs_clarification: false, follow_up_questions: [],
    ai_metadata: { severity_tier: 'Medium', supporting_finding_id: 'F1', supporting_evidence: 'quote' },
  });
  sessionStorage.setItem('workloadInfo', JSON.stringify({
    name: 'Payments', description: 'Card payments', currentProvider: 'aws', targetPlatforms: ['aws', 'azure'],
    providerLabels: { aws: 'AWS', azure: 'Azure' }, operatingModel: 'distributed',
  }));
  sessionStorage.setItem('driverPriorities', JSON.stringify({ DRV001: 3 }));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});

afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

/** Validate Q1 and Q2 with the page's own buttons, then come back to Q2. Returns on Q2 with a validated answer. */
const validatedQuestionTwo = async () => {
  await render();
  await answer('first answer');
  await click('Validate & Continue');
  await answer('second answer');
  await click('Validate & Continue');
  await click('Back');
  expect(onQuestion('WCQ002')).toBe(true);
};

const cellLabel = (id: string) =>
  [...host.querySelectorAll('nav button')].find((b) => b.getAttribute('aria-label')?.startsWith(id))?.getAttribute('aria-label') ?? '';

describe('an answer that is not validated', () => {
  it('shows the question as not answered on the progress bar until it is validated, without changing the stored state', async () => {
    await validatedQuestionTwo();
    expect(cellLabel('WCQ002')).toContain('validated');
    expect(cellLabel('WCQ002')).not.toContain('not answered');
    expect(host.textContent).toMatch(/✓\s*2\s*validated/);

    await answer('second answer, changed');
    expect(cellLabel('WCQ002')).toContain('not answered');
    expect(host.textContent).toMatch(/✓\s*1\s*validated/);
    expect(completion().WCQ002).toBe('validated');

    await click('Validate & Continue');
    expect(cellLabel('WCQ002')).toContain('validated');
    expect(cellLabel('WCQ002')).not.toContain('not answered');
  });

  it('blocks Back after an edit, shows the warning, and lets Validate & Continue clear it', async () => {
    await validatedQuestionTwo();
    expect(host.textContent).not.toContain(WARNING);

    await answer('second answer, changed');
    await click('Back');

    expect(onQuestion('WCQ002')).toBe(true);
    expect(host.textContent).toContain(WARNING);
    expect(host.textContent).toContain('You cannot continue without selecting Validate & Continue or Continue without validation');
    expect(button('Validate & Continue')).toBeTruthy();
    expect(button('Continue without validation')).toBeTruthy();

    const checks = validateAnswer.mock.calls.length;
    await click('Validate & Continue');
    expect(validateAnswer.mock.calls.length).toBe(checks + 1);
    expect(onQuestion('WCQ003')).toBe(true);
    expect(host.textContent).not.toContain(WARNING);
    expect(sessionStorage.getItem(UNVALIDATED_ANSWER_KEY)).toBeNull();

    await click('Back');
    expect(onQuestion('WCQ002')).toBe(true);
  });

  it('blocks a click on the progress bar, and Continue without validation drops the check result', async () => {
    await validatedQuestionTwo();
    expect(stored().WCQ002.severityTier).toBe('Medium');

    await answer('second answer, changed');
    await clickCell('WCQ001');
    expect(onQuestion('WCQ002')).toBe(true);
    expect(host.textContent).toContain(WARNING);

    await click('Continue without validation');
    expect(onQuestion('WCQ003')).toBe(true);
    expect(completion().WCQ002).toBe('skipped');
    expect(stored().WCQ002.severityTier).toBeUndefined();
    expect(sessionStorage.getItem(UNVALIDATED_ANSWER_KEY)).toBeNull();

    await clickCell('WCQ001');
    expect(onQuestion('WCQ001')).toBe(true);
  });

  it('blocks Save Scenario, then saves after the answer is validated, with nothing about the block in the file', async () => {
    await validatedQuestionTwo();
    await answer('second answer, changed');

    await click('Save Scenario');
    expect(downloadJson).not.toHaveBeenCalled();
    expect(host.textContent).toContain(WARNING);

    await click('Validate & Continue');
    await click('Save Scenario');
    expect(downloadJson).toHaveBeenCalledTimes(1);
    expect(JSON.stringify(downloadJson.mock.calls[0][0]).toLowerCase()).not.toContain('unvalidated');
    expect(downloadJson.mock.calls[0][0].question_responses.find((r: { question_id: string }) => r.question_id === 'WCQ002')
      .workload_answer).toBe('second answer, changed');
  });

  it('does not block a question the user has not changed, and saves a partly complete scenario', async () => {
    await validatedQuestionTwo();
    await click('Save Scenario');
    expect(downloadJson).toHaveBeenCalledTimes(1);
    expect(host.textContent).not.toContain(WARNING);
    await click('Back');
    expect(onQuestion('WCQ001')).toBe(true);
    await clickCell('WCQ003');
    expect(onQuestion('WCQ003')).toBe(true);
  });

  it('keeps the block through a reload: the page opens at that question and still blocks', async () => {
    await validatedQuestionTwo();
    await answer('second answer, changed');
    expect(sessionStorage.getItem(UNVALIDATED_ANSWER_KEY)).toBe('WCQ002');

    act(() => root.unmount());
    root = createRoot(host);
    await render();

    expect(onQuestion('WCQ002')).toBe(true);
    await click('Back');
    expect(onQuestion('WCQ002')).toBe(true);
    expect(host.textContent).toContain(WARNING);
  });

  it('drops a mark for a question that is not shown', async () => {
    sessionStorage.setItem(UNVALIDATED_ANSWER_KEY, 'WCQ999');
    await render();
    expect(onQuestion('WCQ001')).toBe(true);
    expect(sessionStorage.getItem(UNVALIDATED_ANSWER_KEY)).toBeNull();
  });

  it('on the last question shows the same buttons and warning as the others', async () => {
    await validatedQuestionTwo();
    await click('Validate & Continue');
    expect(onQuestion('WCQ003')).toBe(true);
    await answer('third answer');
    await click('Back');

    expect(onQuestion('WCQ003')).toBe(true);
    expect(host.textContent).toContain('You cannot continue without selecting Validate & Continue or Continue without validation');
    expect(button('Validate & Continue')).toBeTruthy();
    expect(button('Continue without validation')).toBeTruthy();

    await click('Continue without validation');
    expect(onQuestion('WCQ001')).toBe(true);
  });

  it('keeps the question marked when the answer check says more detail is needed', async () => {
    validateAnswer.mockResolvedValue({
      is_complete: false, needs_clarification: true, follow_up_questions: ['Which region?'], knowledge_attributions: [],
      ai_metadata: {},
    });
    await render();
    await answer('too short');
    await click('Validate & Continue');
    expect(onQuestion('WCQ001')).toBe(true);
    expect(host.textContent).toContain('Which region?');
    expect(sessionStorage.getItem(UNVALIDATED_ANSWER_KEY)).toBe('WCQ001');
    expect(button('Continue without validation')).toBeTruthy();
    expect(host.textContent).not.toContain('Continue Without Update');
  });
});
