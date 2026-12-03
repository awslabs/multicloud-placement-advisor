/**
 * Assessment → the failed answer check and the analysis. Rendered with two workload questions; validateAnswer,
 * getDrivers and submitAnalysis are mocked. A failed check shows its panel with Retry check and Continue without
 * validation, and the user cannot move on otherwise. Get Findings, at the top of the page, stays disabled (with a
 * count of the questions not answered) until every question is validated or continued without validation, and a
 * changed answer disables it again; continuing from the last question opens the first. One line shows under it: the
 * count not answered while any question is grey, then the count not validated, with an ⓘ on the ROC method. Get Findings runs the
 * analysis: the request carries every driver's priority (the middle of the range when none was set) and each
 * validated answer's check result, an answer continued without validation is counted under Get Findings and sent
 * with no check result, the result is stored with the answer checks merged in, and Review & Adjust opens. A failed
 * analysis shows its panel, and Retry analysis runs it again.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const { validateAnswer, submitAnalysis } = vi.hoisted(() => ({ validateAnswer: vi.fn(), submitAnalysis: vi.fn() }));

vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  return {
    ...actual,
    getQuestions: async () => ['WCQ001', 'WCQ002'].map((id) => ({
      id, text: `Question ${id}?`, shortLabel: id, category: 'workload_context', type: 'yes_no',
    })),
    getDrivers: async () => [
      { id: 'DRV001', name: 'Resilience', description: '', priorityRange: { min: 1, max: 5 } },
      { id: 'DRV002', name: 'Cost', description: '', priorityRange: { min: 1, max: 5 } },
    ],
    validateAnswer: (...args: unknown[]) => validateAnswer(...args),
    submitAnalysis: (...args: unknown[]) => submitAnalysis(...args),
    getExplanations: async () => ({ roc_method: 'Rank-Order Centroid (ROC) text' }),
  };
});

import Assessment from './Assessment';
import { ExplanationsProvider } from '../components/ExplanationsProvider';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const PASS = {
  is_complete: true, needs_clarification: false, follow_up_questions: [],
  ai_metadata: { severity_tier: 'Medium', supporting_finding_id: 'F1', supporting_evidence: 'quote' },
};
const RESULT = { stage: 'review', factor_assessments: {}, requirement_assessments: [] };
/** A failure as the API reports it (503 AI_FAILED): an axios-like error carrying the structured failure. */
const aiFailure = () => Object.assign(new Error('Request failed with status code 503'), {
  isAxiosError: true,
  response: { status: 503, data: { error: { code: 'AI_FAILED', message: 'pass1: throttled', failure: {
    kind: 'transport', summary: 'pass1: throttled',
    causes: [{ stage: 'pass1', code: 'throttled', kind: 'transport', message: 'The AI service was busy' }],
  } } } },
});

let host: HTMLDivElement;
let root: Root;
const flush = () => new Promise((resolve) => setTimeout(resolve, 20));

const render = async () => {
  await act(async () => {
    root.render(
      <ExplanationsProvider>
        <MemoryRouter initialEntries={['/assessment']}>
          <Routes>
            <Route path="/assessment" element={<Assessment />} />
            <Route path="/review" element={<div>REVIEW PAGE</div>} />
          </Routes>
        </MemoryRouter>
      </ExplanationsProvider>,
    );
    await flush();
  });
};
const button = (label: string) =>
  [...host.querySelectorAll('button')].find((b) => b.textContent?.trim() === label) as HTMLButtonElement | undefined;
const click = async (label: string) => {
  const found = button(label);
  expect(found, `button "${label}"`).toBeTruthy();
  await act(async () => { found!.click(); await flush(); await flush(); });
};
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

beforeEach(() => {
  sessionStorage.clear();
  validateAnswer.mockReset();
  submitAnalysis.mockReset();
  validateAnswer.mockResolvedValue(PASS);
  submitAnalysis.mockResolvedValue(RESULT);
  sessionStorage.setItem('workloadInfo', JSON.stringify({
    name: 'Payments', description: 'Card payments', currentProvider: 'aws', targetPlatforms: ['azure', 'gcp'],
    providerLabels: { aws: 'AWS', azure: 'Azure', gcp: 'GCP' }, operatingModel: 'distributed',
  }));
  sessionStorage.setItem('driverPriorities', JSON.stringify({ DRV001: 5 }));
  sessionStorage.setItem('reviewResult', JSON.stringify({ stage: 'review' }));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});

afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('a failed answer check', () => {
  it('shows the cause with Retry check, and a retry that passes moves on', async () => {
    validateAnswer.mockRejectedValueOnce(aiFailure());
    await render();
    await answer('first answer');
    await click('Validate & Continue');

    expect(onQuestion('WCQ001')).toBe(true);
    expect(host.textContent).toContain('This answer could not be checked');
    expect(button('Validate & Continue')).toBeUndefined();
    expect(button('Continue without validation')).toBeTruthy();

    await click('Retry check');
    expect(validateAnswer).toHaveBeenCalledTimes(2);
    expect(onQuestion('WCQ002')).toBe(true);
    expect(JSON.parse(sessionStorage.getItem('questionCompletion')!).WCQ001).toBe('validated');
  });

  it('lets the user continue without validation, marking the answer skipped', async () => {
    validateAnswer.mockRejectedValueOnce(aiFailure());
    await render();
    await answer('first answer');
    await click('Validate & Continue');
    await click('Continue without validation');

    expect(onQuestion('WCQ002')).toBe(true);
    expect(JSON.parse(sessionStorage.getItem('questionCompletion')!).WCQ001).toBe('skipped');
    expect(JSON.parse(sessionStorage.getItem('answers')!).WCQ001.severityTier).toBeUndefined();
  });
});

describe('the analysis', () => {
  const answerBoth = async () => {
    await render();
    await answer('first answer');
    await click('Validate & Continue');
    await answer('second answer');
    await click('Validate & Continue');
  };
  const getFindings = () => button('Get Findings')!;

  it('keeps Get Findings disabled, saying how many are not answered, until every question is answered', async () => {
    await render();
    expect(getFindings().disabled).toBe(true);
    expect(host.textContent).toContain('Answer every question to get findings: 2 not answered');

    await answer('first answer');
    await click('Validate & Continue');
    expect(getFindings().disabled).toBe(true);
    expect(host.textContent).toContain('Answer every question to get findings: 1 not answered');

    await answer('second answer');
    await click('Validate & Continue');
    expect(getFindings().disabled).toBe(false);
    expect(host.textContent).not.toContain('Answer every question to get findings');
    expect(submitAnalysis).not.toHaveBeenCalled();
  });

  it('opens the first question after the last, instead of running the analysis', async () => {
    await answerBoth();
    expect(onQuestion('WCQ001')).toBe(true);
    expect(submitAnalysis).not.toHaveBeenCalled();
  });

  it('disables Get Findings again while a changed answer is not validated', async () => {
    await answerBoth();
    await answer('first answer, changed');
    expect(getFindings().disabled).toBe(true);
    expect(host.textContent).toContain('Answer every question to get findings: 1 not answered');
  });

  it('runs on Get Findings, stores the result with the checks, and opens Review & Adjust', async () => {
    await answerBoth();
    await click('Get Findings');

    expect(submitAnalysis).toHaveBeenCalledTimes(1);
    const request = submitAnalysis.mock.calls[0][0];
    expect(request.driver_priorities).toEqual({ DRV001: 5, DRV002: 3 });
    expect(request.workload_context).toEqual(expect.objectContaining({ current_provider: 'aws', target_platforms: ['azure', 'gcp'] }));
    expect(request.question_responses).toEqual(expect.arrayContaining([
      expect.objectContaining({ question_id: 'WCQ001', workload_answer: 'first answer', severity_tier: 'Medium' }),
      expect.objectContaining({ question_id: 'WCQ002', workload_answer: 'second answer', severity_tier: 'Medium' }),
    ]));
    expect(host.textContent).toContain('REVIEW PAGE');
    const stored = JSON.parse(sessionStorage.getItem('analysisResults')!);
    expect(stored.stage).toBe('review');
    expect(stored.analysis_metadata?.answer_validation).toBeTruthy();
    expect(sessionStorage.getItem('reviewResult')).toBeNull();
  });

  it('shows only the not-answered line while a question is grey, then the not-validated line', async () => {
    await render();
    await answer('first answer');
    await click('Continue without validation');
    expect(onQuestion('WCQ002')).toBe(true);
    expect(host.textContent).toContain('Answer every question to get findings: 1 not answered');
    expect(host.textContent).not.toContain('AI cannot score unvalidated answers');

    await answer('second answer');
    await click('Validate & Continue');
    expect(host.textContent).not.toContain('Answer every question to get findings');
    expect(host.textContent).toContain('AI cannot score unvalidated answers, they get fixed ROC values instead: 1 not validated');
    // The ⓘ after the count explains the ROC method (explanations.json key roc_method).
    const line = [...host.querySelectorAll('div, span')].find((el) => el.textContent?.trim().startsWith('AI cannot score')
      && el.querySelector('[data-infotip="true"]'));
    expect(line).toBeTruthy();
  });

  it('counts answers continued without validation once nothing is grey, and sends no check result for them', async () => {
    await render();
    await answer('first answer');
    await click('Validate & Continue');
    await answer('second answer');
    await click('Continue without validation');

    expect(onQuestion('WCQ001')).toBe(true);
    expect(getFindings().disabled).toBe(false);
    expect(host.textContent).toContain('AI cannot score unvalidated answers, they get fixed ROC values instead: 1 not validated');

    await click('Get Findings');
    expect(submitAnalysis).toHaveBeenCalledTimes(1);
    const last = submitAnalysis.mock.calls[0][0].question_responses.find((r: { question_id: string }) => r.question_id === 'WCQ002');
    expect(last).toEqual(expect.objectContaining({ workload_answer: 'second answer' }));
    expect(last.severity_tier).toBeUndefined();
    expect(last.supporting_evidence).toBeUndefined();
  });

  it('shows a failed analysis with Retry analysis, which runs it again', async () => {
    submitAnalysis.mockRejectedValueOnce(aiFailure());
    await answerBoth();
    await click('Get Findings');

    expect(host.textContent).toContain('The analysis failed');
    expect(host.textContent).not.toContain('REVIEW PAGE');
    expect(sessionStorage.getItem('analysisResults')).toBeNull();

    await click('Retry analysis');
    expect(submitAnalysis).toHaveBeenCalledTimes(2);
    expect(host.textContent).toContain('REVIEW PAGE');
  });
});
