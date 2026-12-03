/**
 * Upload Review: an uploaded scenario is checked for completeness, every Yes answer with text goes to the answer
 * check, and the analysis runs. Rendered with a two-question scenario; getQuestions, validateAnswer and
 * submitAnalysis are mocked. Covered: a complete scenario goes straight to Review & Adjust with the check
 * results; an incomplete one stops at the choice and, on Review & Adjust, analyses the unanswered question as
 * No; a failed check stops with Retry failed checks and Continue without validation (which drops that answer's
 * tier); an answer that needs more detail stops at the clarifications screen and is kept as pending clarification;
 * a failed analysis offers Retry analysis, which does not check the answers again.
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
    validateAnswer: (...args: unknown[]) => validateAnswer(...args),
    submitAnalysis: (...args: unknown[]) => submitAnalysis(...args),
  };
});

import UploadReview from './UploadReview';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const PASS = {
  is_complete: true, needs_clarification: false, follow_up_questions: [],
  ai_metadata: { severity_tier: 'Medium', supporting_finding_id: 'F1', supporting_evidence: 'quote' },
};
const RESULT = { stage: 'review', factor_assessments: {}, requirement_assessments: [] };

const scenario = (completion: Record<string, string>, responses = [
  { question_id: 'WCQ001', answer: true, confidence: 'high', workload_answer: 'first answer' },
  { question_id: 'WCQ002', answer: true, confidence: 'high', workload_answer: 'second answer' },
]) => ({
  workload_context: {
    name: 'Payments', description: 'Card payments', current_provider: 'aws', target_platforms: ['azure', 'gcp'],
    operating_model: 'distributed', provider_labels: { aws: 'AWS', azure: 'Azure', gcp: 'GCP' },
  },
  question_responses: responses,
  driver_priorities: { DRV001: 3 },
  question_completion: completion,
});

let host: HTMLDivElement;
let root: Root;
const sleep = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

/** Render the page and wait for it to leave the completeness check (it holds that view for 1.4 seconds). */
const render = async (until: string) => {
  await act(async () => {
    root.render(
      <MemoryRouter initialEntries={['/upload-review']}>
        <Routes>
          <Route path="/upload-review" element={<UploadReview />} />
          <Route path="/review" element={<div>REVIEW PAGE</div>} />
          <Route path="/assessment" element={<div>ASSESSMENT PAGE</div>} />
        </Routes>
      </MemoryRouter>,
    );
  });
  await waitFor(until);
};
const waitFor = async (text: string) => {
  for (let i = 0; i < 60 && !host.textContent?.includes(text); i += 1) {
    await act(async () => { await sleep(50); });
  }
  expect(host.textContent).toContain(text);
};
const click = async (label: string) => {
  const found = [...host.querySelectorAll('button')].find((b) => b.textContent?.trim() === label) as HTMLButtonElement | undefined;
  expect(found, `button "${label}"`).toBeTruthy();
  await act(async () => { found!.click(); await sleep(20); });
};
const sentResponses = (call = 0) => submitAnalysis.mock.calls[call][0].question_responses as Array<Record<string, unknown>>;
const sentFor = (id: string, call = 0) => sentResponses(call).find((r) => r.question_id === id)!;

beforeEach(() => {
  sessionStorage.clear();
  validateAnswer.mockReset();
  submitAnalysis.mockReset();
  validateAnswer.mockResolvedValue(PASS);
  submitAnalysis.mockResolvedValue(RESULT);
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});

afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Upload Review', () => {
  it('checks a complete scenario, runs the analysis with the check results, and opens Review & Adjust', async () => {
    sessionStorage.setItem('uploadedScenario', JSON.stringify(scenario({ WCQ001: 'validated', WCQ002: 'validated' })));
    await render('REVIEW PAGE');

    expect(validateAnswer).toHaveBeenCalledTimes(2);
    expect(validateAnswer.mock.calls.map((c) => c[0].workload_answer).sort()).toEqual(['first answer', 'second answer']);
    expect(sentFor('WCQ001')).toEqual(expect.objectContaining({ severity_tier: 'Medium', supporting_evidence: 'quote' }));
    expect(JSON.parse(sessionStorage.getItem('analysisResults')!).stage).toBe('review');
  });

  it('stops an incomplete scenario at the choice, and analyses the unanswered question as No on Review & Adjust', async () => {
    sessionStorage.setItem('uploadedScenario', JSON.stringify(scenario(
      { WCQ001: 'validated' },
      [{ question_id: 'WCQ001', answer: true, confidence: 'high', workload_answer: 'first answer' }],
    )));
    await render('This assessment is incomplete');
    expect(validateAnswer).not.toHaveBeenCalled();
    expect(submitAnalysis).not.toHaveBeenCalled();

    await click('Review & Adjust');
    await waitFor('REVIEW PAGE');
    expect(sentFor('WCQ002')).toEqual(expect.objectContaining({ answer: false }));
  });

  it('opens the first unanswered question on Assessment, with no check or analysis', async () => {
    sessionStorage.setItem('uploadedScenario', JSON.stringify(scenario(
      { WCQ001: 'validated' },
      [{ question_id: 'WCQ001', answer: true, confidence: 'high', workload_answer: 'first answer' }],
    )));
    await render('This assessment is incomplete');
    await click('Assessment');
    await waitFor('ASSESSMENT PAGE');
    expect(sessionStorage.getItem('resumeQuestionId')).toBe('WCQ002');
    expect(validateAnswer).not.toHaveBeenCalled();
  });

  it('stops on a failed check; Retry failed checks repeats only it; Continue without validation drops its tier', async () => {
    validateAnswer.mockImplementation(async (request: { question_id: string }) => {
      if (request.question_id === 'WCQ002') throw new Error('service unavailable');
      return PASS;
    });
    sessionStorage.setItem('uploadedScenario', JSON.stringify(scenario({ WCQ001: 'validated', WCQ002: 'validated' }, [
      { question_id: 'WCQ001', answer: true, confidence: 'high', workload_answer: 'first answer' },
      { question_id: 'WCQ002', answer: true, confidence: 'high', workload_answer: 'second answer', severity_tier: 'Large' } as never,
    ])));
    await render('1 answer could not be checked');
    expect(submitAnalysis).not.toHaveBeenCalled();

    await click('Retry failed checks');
    await waitFor('1 answer could not be checked');
    expect(validateAnswer.mock.calls.map((c) => c[0].question_id)).toEqual(['WCQ001', 'WCQ002', 'WCQ002']);

    await click('Continue without validation');
    await waitFor('REVIEW PAGE');
    expect(sentFor('WCQ002').severity_tier).toBeUndefined();
    expect(sentFor('WCQ001').severity_tier).toBe('Medium');
    expect(JSON.parse(sessionStorage.getItem('questionCompletion')!).WCQ002).toBe('skipped');
  });

  it('stops at the clarifications screen when an answer needs more detail', async () => {
    validateAnswer.mockImplementation(async (request: { question_id: string }) => (request.question_id === 'WCQ002'
      ? { is_complete: false, needs_clarification: true, follow_up_questions: ['Which region?'], ai_metadata: {} }
      : PASS));
    sessionStorage.setItem('uploadedScenario', JSON.stringify(scenario({ WCQ001: 'validated', WCQ002: 'validated' })));
    await render('1 area requires clarification');
    expect(host.textContent).toContain('Which region?');
    expect(submitAnalysis).not.toHaveBeenCalled();
    expect(sessionStorage.getItem('uploadMode')).toBe('true');
    // The flagged answer is pending until it is validated or skipped on the Assessment page, whatever the file says.
    expect(JSON.parse(sessionStorage.getItem('pendingClarifications')!)).toEqual(['WCQ002']);

    await click('Provide Clarifications');
    await waitFor('ASSESSMENT PAGE');
  });

  it('shows a failed analysis with Retry analysis, which does not check the answers again', async () => {
    submitAnalysis.mockRejectedValueOnce(new Error('analysis failed'));
    sessionStorage.setItem('uploadedScenario', JSON.stringify(scenario({ WCQ001: 'validated', WCQ002: 'validated' })));
    await render('The analysis failed');
    expect(validateAnswer).toHaveBeenCalledTimes(2);

    await click('Retry analysis');
    await waitFor('REVIEW PAGE');
    expect(validateAnswer).toHaveBeenCalledTimes(2);
    expect(submitAnalysis).toHaveBeenCalledTimes(2);
    expect(sentFor('WCQ001', 1).severity_tier).toBe('Medium');
  });

  it('returns to the home page without an uploaded scenario', async () => {
    await act(async () => {
      root.render(
        <MemoryRouter initialEntries={['/upload-review']}>
          <Routes>
            <Route path="/upload-review" element={<UploadReview />} />
            <Route path="/" element={<div>HOME PAGE</div>} />
          </Routes>
        </MemoryRouter>,
      );
    });
    await waitFor('HOME PAGE');
  });
});
