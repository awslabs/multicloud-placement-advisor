/**
 * Review & Adjust → Accept and Continue, rendered with a small review-stage result and the shipped configuration
 * (no backend: postRecompute is mocked). The page seeds one edit for each factor contribution, requirement link
 * and gravity score, puts the user's saved edits on top, and Accept and Continue is enabled only once the three
 * sections are accepted. The recompute payload sends a changed value as source "user", an untouched AI value as
 * "ai", an untouched not-linked judgement as "not_linked", and leaves an untouched ROC value out. A successful
 * recompute keeps the review-stage result as reviewResult, stores the accepted result and opens Results; a failed
 * one keeps the page and stores nothing.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { MODEL_CONFIGURATION } from '../utils/__fixtures__/modelConfiguration';

const { postRecompute } = vi.hoisted(() => ({ postRecompute: vi.fn() }));

vi.mock('../api/client', async (importOriginal) => {
  const actual = await importOriginal<Record<string, unknown>>();
  return {
    ...actual,
    postRecompute: (...args: unknown[]) => postRecompute(...args),
    getQuestionSeverityTiers: async () => [],
  };
});

import ReviewAdjust from './ReviewAdjust';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

/** A review-stage result: F001 has an AI contribution from WCQ001, a ROC one from WCQ002 and a not-linked one from
 *  WCQ003; REQ001 is linked to WCQ001; azure has an AI gravity score from DPQ_G001. */
const reviewResult = () => ({
  stage: 'review',
  factor_assessments: {
    F001: {
      score: 0,
      interpretation: '',
      contributing_questions: [
        { question_id: 'WCQ001', impact: -5, source: 'ai', tier: 'Medium', rationale: 'AI reason', link_rationale: 'AI link' },
        { question_id: 'WCQ002', impact: -3, source: 'roc_unvalidated', tier: 'Small', magnitude_breakdown: { result: 3 } },
        { question_id: 'WCQ003', impact: 0, source: 'not_linked', sign: -1, rationale: 'Not linked: no support' },
      ],
    },
  },
  requirement_assessments: [{
    requirement_id: 'REQ001', applicable: true, difficulty_level: 5, difficulty_tier: 'Medium',
    informing_questions: ['WCQ001'], activated_drivers: { DRV001: 'reason' }, notes: '',
    informing_question_tiers: { WCQ001: 'Medium' }, informing_question_scores: { WCQ001: 5 },
    informing_question_rationales: { WCQ001: 'AI requirement reason' }, informing_question_quotes: { WCQ001: 'a quote' },
    informing_question_conditions: {}, link_assessments: {},
  }],
  review_gravity: {
    azure: {
      DRV001: {
        score: 1,
        sources: [{ question_id: 'DPQ_G001', score: 6, tier: 'Medium', score_source: 'ai_provider_score', score_rationale: 'AI gravity reason', scored_provider: 'azure', weighted_gravity: 1 }],
      },
    },
  },
  question_impacts: {},
  driver_priorities: { DRV001: 3 },
  ai_metadata: { degraded: false },
  config_provenance: { hash: 'abc' },
  model_configuration: MODEL_CONFIGURATION,
  run_record: { analysis_at: '2026-12-03T00:00:00Z', bedrock_model_id: 'test', app_version: 'test' },
});

const ACCEPTED = { stage: 'accepted', overall_score: 50, factor_assessments: {}, requirement_assessments: [] };

let host: HTMLDivElement;
let root: Root;
const flush = () => new Promise((resolve) => setTimeout(resolve, 20));

const render = async () => {
  await act(async () => {
    root.render(
      <MemoryRouter initialEntries={['/review']}>
        <Routes>
          <Route path="/review" element={<ReviewAdjust />} />
          <Route path="/results" element={<div>RESULTS PAGE</div>} />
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
  await act(async () => { found!.click(); await flush(); });
};
const acceptAll = async () => {
  await click('Accept unvalidated factors');
  await click('Accept requirements');
  await click('Accept gravity');
};
const payload = () => postRecompute.mock.calls[0][0];

beforeEach(() => {
  sessionStorage.clear();
  postRecompute.mockReset();
  postRecompute.mockResolvedValue(ACCEPTED);
  sessionStorage.setItem('analysisResults', JSON.stringify(reviewResult()));
  sessionStorage.setItem('workloadInfo', JSON.stringify({
    name: 'Payments', description: 'Card payments', currentProvider: 'aws', targetPlatforms: ['azure', 'gcp'],
    providerLabels: { aws: 'AWS', azure: 'Azure', gcp: 'GCP' }, operatingModel: 'distributed',
  }));
  sessionStorage.setItem('answers', JSON.stringify({
    WCQ001: { hasDependency: true, workloadAnswer: 'one' },
    WCQ002: { hasDependency: true, workloadAnswer: 'two' },
    WCQ003: { hasDependency: true, workloadAnswer: 'three' },
    DPQ_G001: { hasDependency: true, providerAnswers: { azure: 'gravity text' } },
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

describe('Review & Adjust → Accept and Continue', () => {
  it('stays disabled until all three sections are accepted', async () => {
    await render();
    expect(button('Accept and Continue')?.disabled).toBe(true);
    await click('Accept unvalidated factors');
    await click('Accept requirements');
    expect(button('Accept and Continue')?.disabled).toBe(true);
    await click('Accept gravity');
    expect(button('Accept and Continue')?.disabled).toBe(false);
  });

  it('sends untouched AI values as "ai", not-linked as "not_linked", and leaves the untouched ROC value out', async () => {
    await render();
    await acceptAll();
    await click('Accept and Continue');

    expect(postRecompute).toHaveBeenCalledTimes(1);
    const sent = payload();
    expect(sent.factor_contributions).toEqual([
      expect.objectContaining({ question_id: 'WCQ001', factor_id: 'F001', tier: 'Medium', value: 5, source: 'ai', link_rationale: 'AI link' }),
      expect.objectContaining({ question_id: 'WCQ003', factor_id: 'F001', value: 0, source: 'not_linked' }),
    ]);
    expect(sent.gravity_scores).toEqual([
      expect.objectContaining({ question_id: 'DPQ_G001', provider: 'azure', score: 6, tier: 'Medium', source: 'ai' }),
    ]);
    expect(sent.requirement_assessments).toEqual([
      expect.objectContaining({ requirement_id: 'REQ001', applicable: true, difficulty_level: 5, informing_questions: ['WCQ001'],
        informing_question_quotes: { WCQ001: 'a quote' } }),
    ]);
    expect(sent.requirement_assessments[0].source).toBeUndefined();
    expect(sent.run_record).toEqual(reviewResult().run_record);
    expect(sent.workload_context).toEqual(expect.objectContaining({ current_provider: 'aws', target_platforms: ['azure', 'gcp'] }));
  });

  it('sends a value the user changed (a saved edit) as "user" with its rationale', async () => {
    sessionStorage.setItem('reviewEdits', JSON.stringify({
      factor_edits: [{ question_id: 'WCQ001', factor_id: 'F001', tier: 'Large', value: 8, ai_tier: 'Medium', ai_value: 5, sign: -1,
        source: 'ai', rationale: 'My reason', ai_rationale: 'AI reason' }],
      requirement_edits: [{ question_id: 'WCQ001', requirement_id: 'REQ001', tier: 'Large', score: 8, ai_tier: 'Medium', ai_score: 5,
        linked: true, ai_linked: true, rationale: 'My requirement reason', ai_rationale: 'AI requirement reason' }],
      gravity_edits: [{ question_id: 'DPQ_G001', provider: 'azure', tier: 'Small', score: 2, ai_tier: 'Medium', ai_score: 6,
        rationale: 'My gravity reason', ai_rationale: 'AI gravity reason' }],
    }));
    await render();
    await acceptAll();
    await click('Accept and Continue');

    const sent = payload();
    expect(sent.factor_contributions).toContainEqual(expect.objectContaining({
      question_id: 'WCQ001', factor_id: 'F001', tier: 'Large', value: 8, source: 'user', rationale: 'My reason',
    }));
    expect(sent.factor_contributions.find((c: { question_id: string }) => c.question_id === 'WCQ001').link_rationale).toBeUndefined();
    expect(sent.gravity_scores).toEqual([expect.objectContaining({ score: 2, tier: 'Small', source: 'user', rationale: 'My gravity reason' })]);
    expect(sent.requirement_assessments[0]).toEqual(expect.objectContaining({ difficulty_level: 8, difficulty_tier: 'Large', source: 'user' }));
  });

  it('keeps the review-stage result, stores the accepted result and opens Results', async () => {
    await render();
    await acceptAll();
    await click('Accept and Continue');

    expect(host.textContent).toContain('RESULTS PAGE');
    expect(JSON.parse(sessionStorage.getItem('analysisResults')!)).toEqual(ACCEPTED);
    expect(JSON.parse(sessionStorage.getItem('reviewResult')!).stage).toBe('review');
  });

  it('stays on the page and stores nothing when the recompute fails', async () => {
    postRecompute.mockRejectedValue(new Error('500'));
    await render();
    await acceptAll();
    await click('Accept and Continue');

    expect(host.textContent).not.toContain('RESULTS PAGE');
    expect(host.textContent).toContain('Could not recompute scores. Your edits are kept; adjust again to retry.');
    expect(JSON.parse(sessionStorage.getItem('analysisResults')!).stage).toBe('review');
    expect(sessionStorage.getItem('reviewResult')).toBeNull();
  });

  it('shows "No analysis to review" without a result', async () => {
    sessionStorage.removeItem('analysisResults');
    await render();
    expect(host.textContent).toContain('No analysis to review');
  });
});
