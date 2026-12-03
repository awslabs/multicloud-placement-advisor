/**
 * Assessment in upload mode → only the questions Upload Review flagged are shown, and Get Findings counts only them.
 * A flagged question is pending until the user validates it or continues without validation here, so it counts as
 * not answered even when the uploaded file marks it validated. Continuing from the last flagged question opens the
 * first flagged one. Rendered with three workload questions, two of them flagged; validateAnswer and
 * submitAnalysis are mocked.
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
    getQuestions: async () => ['WCQ001', 'WCQ002', 'WCQ003'].map((id) => ({
      id, text: `Question ${id}?`, shortLabel: id, category: 'workload_context', type: 'yes_no',
    })),
    getDrivers: async () => [{ id: 'DRV001', name: 'Resilience', description: '', priorityRange: { min: 1, max: 5 } }],
    validateAnswer: (...args: unknown[]) => validateAnswer(...args),
    submitAnalysis: (...args: unknown[]) => submitAnalysis(...args),
  };
});

import Assessment from './Assessment';
import { PENDING_CLARIFICATIONS_KEY } from '../utils/session';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

const PASS = {
  is_complete: true, needs_clarification: false, follow_up_questions: [],
  ai_metadata: { severity_tier: 'Medium', supporting_finding_id: 'F1', supporting_evidence: 'quote' },
};
const RESULT = { stage: 'review', factor_assessments: {}, requirement_assessments: [] };

let host: HTMLDivElement;
let root: Root;
const flush = () => new Promise((resolve) => setTimeout(resolve, 20));

const render = async () => {
  await act(async () => {
    root.render(
      <MemoryRouter initialEntries={['/assessment']}>
        <Routes>
          <Route path="/assessment" element={<Assessment />} />
          <Route path="/review" element={<div>REVIEW PAGE</div>} />
        </Routes>
      </MemoryRouter>,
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
  // As Upload Review leaves it: WCQ001 and WCQ003 flagged, all three marked validated in the uploaded file.
  sessionStorage.setItem('answers', JSON.stringify(Object.fromEntries(['WCQ001', 'WCQ002', 'WCQ003'].map((id) => [
    id, { hasDependency: true, workloadAnswer: `answer ${id}`, severityTier: 'Large' },
  ]))));
  sessionStorage.setItem('questionCompletion', JSON.stringify({ WCQ001: 'validated', WCQ002: 'validated', WCQ003: 'validated' }));
  sessionStorage.setItem('uploadMode', 'true');
  sessionStorage.setItem('validationIssues', JSON.stringify([
    { questionId: 'WCQ001', followUpQuestions: ['Which region?'] },
    { questionId: 'WCQ003', followUpQuestions: ['How much data?'] },
  ]));
  sessionStorage.setItem(PENDING_CLARIFICATIONS_KEY, JSON.stringify(['WCQ001', 'WCQ003']));
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});

afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('Get Findings in upload mode', () => {
  it('counts only the flagged questions, each pending until it is validated or skipped here', async () => {
    await render();
    expect(onQuestion('WCQ001')).toBe(true);
    expect(onQuestion('WCQ002')).toBe(false);
    expect(button('Get Findings')!.disabled).toBe(true);
    expect(host.textContent).toContain('Answer every question to get findings: 2 not answered');

    await click('Validate & Continue');
    expect(onQuestion('WCQ003')).toBe(true);
    expect(host.textContent).toContain('Answer every question to get findings: 1 not answered');
    expect(JSON.parse(sessionStorage.getItem(PENDING_CLARIFICATIONS_KEY)!)).toEqual(['WCQ003']);

    await click('Continue without validation');
    expect(onQuestion('WCQ001')).toBe(true);
    expect(button('Get Findings')!.disabled).toBe(false);
    expect(host.textContent).toContain('AI cannot score unvalidated answers, they get fixed ROC values instead: 1 not validated');
    expect(JSON.parse(sessionStorage.getItem(PENDING_CLARIFICATIONS_KEY)!)).toEqual([]);
    expect(submitAnalysis).not.toHaveBeenCalled();

    await click('Get Findings');
    expect(submitAnalysis).toHaveBeenCalledTimes(1);
    expect(host.textContent).toContain('REVIEW PAGE');
    expect(sessionStorage.getItem(PENDING_CLARIFICATIONS_KEY)).toBeNull();
  });

  it('keeps a question pending through a reload until it is resolved', async () => {
    await render();
    await click('Validate & Continue');
    act(() => root.unmount());
    root = createRoot(host);
    await render();
    expect(host.textContent).toContain('Answer every question to get findings: 1 not answered');
  });
});
