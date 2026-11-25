/**
 * Tests for the API client: analysis submission and polling (with fake timers), configuration reads and
 * writes, the prune of saved changes that no longer apply, failure mapping, the two-pass answer check and the audit PDF download. `api.get`/`api.post` are
 * replaced with spies, so no request leaves the test.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { MODEL_CONFIGURATION } from '../utils/__fixtures__/modelConfiguration';
import type { AnalysisResponse } from '../types';
import type { AnalysisRequestWire, ReportFileWire } from '../types/contracts';
import { AxiosError, AxiosHeaders } from 'axios';
import {
  AiFailedError,
  api,
  downloadAuditPdf,
  failureFromError,
  validateAnswer,
  getConfigDocument,
  isRequestCancelled,
  pruneConfigOverrides,
  putConfigDocument,
  resetConfigOverrides,
  submitAnalysis,
} from './client';

const request: AnalysisRequestWire = {
  workload_context: {
    name: 'test',
    description: '',
    current_provider: 'aws',
    target_platforms: ['gcp', 'azure'],
    operating_model: 'single',
    provider_labels: { aws: 'AWS', gcp: 'GCP', azure: 'Azure' },
  },
  question_responses: [],
  driver_priorities: { DRV001: 1, DRV002: 2, DRV003: 3, DRV004: 4, DRV005: 5 },
};

const result: AnalysisResponse = {
  stage: 'accepted',
  run_record: { analysis_at: '2026-11-14T10:00:00Z', bedrock_model_id: 'm', app_version: 'v' },
  ai_metadata: {},
  config_provenance: { source: 'repository' },
  model_configuration: MODEL_CONFIGURATION,
  overall_score: 50,
  interpretation: 'test',
  category: 'test',
  driver_assessments: {},
  factor_assessments: {},
  provider_gravity: {
    highest_gravity_provider: 'gcp',
  },
  question_impacts: {},
  factor_driver_weights: {},
  driver_details: {},
  driver_priorities: {},
};

beforeEach(() => vi.useFakeTimers());
afterEach(() => {
  vi.useRealTimers();
  vi.restoreAllMocks();
});

describe('submitAnalysis polling', () => {
  it('returns a synchronous typed analysis response without polling', async () => {
    const post = vi.spyOn(api, 'post').mockResolvedValue({ data: result });
    const get = vi.spyOn(api, 'get');

    await expect(submitAnalysis({
      ...request,
      workload_context: {
        ...request.workload_context,
        target_platforms: ['Google Cloud Platform', 'Oracle Cloud'],
        provider_labels: { aws: 'AWS', gcp: 'GCP', 'oracle-cloud': 'Oracle Cloud' },
      },
    })).resolves.toEqual(result);
    expect(post).toHaveBeenCalledWith('/api/v1/analyses', {
      ...request,
      workload_context: {
        ...request.workload_context,
        target_platforms: ['gcp', 'oracle-cloud'],
        provider_labels: { aws: 'AWS', gcp: 'GCP', 'oracle-cloud': 'Oracle Cloud' },
      },
    }, expect.any(Object));
    expect(get).not.toHaveBeenCalled();
  });

  it('sends only the analysis fields when given a whole scenario file', async () => {
    const post = vi.spyOn(api, 'post').mockResolvedValue({ data: result });
    const scenarioFile = {
      ...request,
      question_completion: { WCQ001: 'validated' as const },
      review_edits: { factor_edits: [], requirement_edits: [] },
    };
    await submitAnalysis(scenarioFile);
    const sent = post.mock.calls[0][1] as Record<string, unknown>;
    expect(Object.keys(sent).sort()).toEqual(['driver_priorities', 'question_responses', 'workload_context']);
  });

  it('rejects malformed synchronous analysis payloads at the API boundary', async () => {
    vi.spyOn(api, 'post').mockResolvedValue({
      data: { stage: 'accepted', overall_score: 50, provider_gravity: {} },
    });

    await expect(submitAnalysis(request)).rejects.toThrow(/interpretation/);
  });

  it('polls pending jobs until a typed done result arrives', async () => {
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    const get = vi.spyOn(api, 'get')
      .mockResolvedValueOnce({ data: { status: 'running' } })
      .mockResolvedValueOnce({ data: { status: 'done', result } });
    const onPending = vi.fn();

    const pending = submitAnalysis(request, { intervalMs: 100, timeoutMs: 1000, onPending });
    await vi.advanceTimersByTimeAsync(100);
    expect(onPending).toHaveBeenCalledWith('running', undefined);
    await vi.advanceTimersByTimeAsync(100);

    await expect(pending).resolves.toEqual(result);
    expect(get).toHaveBeenCalledTimes(2);
  });

  it('has no timer of its own: waits as long as the server says the job can still finish', async () => {
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    const get = vi.spyOn(api, 'get').mockResolvedValue({ data: { status: 'pending', stage: 'ai_stages', deadline_in_s: 300 } });
    const onPending = vi.fn();

    const pending = submitAnalysis(request, { intervalMs: 1000, onPending });
    await vi.advanceTimersByTimeAsync(9 * 60 * 1000);       // nine minutes: the client sets no timeout of its own
    expect(onPending).toHaveBeenLastCalledWith('pending', 'ai_stages');
    get.mockResolvedValue({ data: { status: 'done', result } });
    await vi.advanceTimersByTimeAsync(1000);
    await expect(pending).resolves.toEqual(result);
  });

  it("reports the server's failure for an overdue job", async () => {
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    vi.spyOn(api, 'get').mockResolvedValue({ data: { status: 'error', detail: 'Analysis did not complete within 600 seconds' } });
    const pending = submitAnalysis(request, { intervalMs: 100 });
    const rejection = expect(pending).rejects.toThrow('Analysis did not complete within 600 seconds');
    await vi.advanceTimersByTimeAsync(100);
    await rejection;
  });

  it("carries the server's structured AI failure from a failed job", async () => {
    const failure = {
      kind: 'content', summary: 'factor_tiering: The AI response failed its evidence checks (DPQ_G001/F005)',
      causes: [{ stage: 'factor_tiering', code: 'checks_failed', kind: 'content', items: ['DPQ_G001/F005'],
        message: 'The AI response failed its evidence checks' }],
    };
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    vi.spyOn(api, 'get').mockResolvedValue({ data: { status: 'error', detail: failure.summary, failure } });
    const pending = submitAnalysis(request, { intervalMs: 100 });
    const rejection = expect(pending).rejects.toBeInstanceOf(AiFailedError);
    await vi.advanceTimersByTimeAsync(100);
    await rejection;
    await expect(pending.catch((e) => failureFromError(e))).resolves.toEqual(failure);
  });

  it('stops shortly after the server reports its deadline reached if it never gives a verdict', async () => {
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    vi.spyOn(api, 'get').mockResolvedValue({ data: { status: 'pending', deadline_in_s: 0 } });
    const pending = submitAnalysis(request, { intervalMs: 1000 });
    const rejection = expect(pending).rejects.toThrow('Analysis timed out');
    await vi.advanceTimersByTimeAsync(35_000);
    await rejection;
  });

  it('aborts during a polling wait without issuing a poll request', async () => {
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    const get = vi.spyOn(api, 'get');
    const controller = new AbortController();

    const pending = submitAnalysis(request, {
      intervalMs: 100,
      timeoutMs: 1000,
      signal: controller.signal,
    });
    await Promise.resolve();
    controller.abort();

    await expect(pending).rejects.toMatchObject({ name: 'AbortError' });
    expect(get).not.toHaveBeenCalled();
  });

  it('stops exactly at the timeout instead of polling beyond the deadline', async () => {
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    const get = vi.spyOn(api, 'get');

    const pending = submitAnalysis(request, { intervalMs: 500, timeoutMs: 100 });
    const rejection = expect(pending).rejects.toThrow('Analysis timed out');
    await vi.advanceTimersByTimeAsync(100);

    await rejection;
    expect(get).not.toHaveBeenCalled();
  });

  it('bounds an in-flight submit request with the overall timeout', async () => {
    vi.spyOn(api, 'post').mockImplementation((_url, _data, config) => new Promise((_resolve, reject) => {
      const signal = config?.signal as AbortSignal | undefined;
      signal?.addEventListener('abort', () => reject({ code: 'ERR_CANCELED' }), { once: true });
    }));

    const pending = submitAnalysis(request, { intervalMs: 10, timeoutMs: 100 });
    const rejection = expect(pending).rejects.toThrow('Analysis timed out');
    await vi.advanceTimersByTimeAsync(100);
    await rejection;
  });

  it('bounds an in-flight poll request with the remaining overall timeout', async () => {
    vi.spyOn(api, 'post').mockResolvedValue({ data: { job_id: 'job-1', status: 'pending' } });
    vi.spyOn(api, 'get').mockImplementation((_url, config) => new Promise((_resolve, reject) => {
      const signal = config?.signal as AbortSignal | undefined;
      signal?.addEventListener('abort', () => reject({ code: 'ERR_CANCELED' }), { once: true });
    }));

    const pending = submitAnalysis(request, { intervalMs: 10, timeoutMs: 100 });
    const rejection = expect(pending).rejects.toThrow('Analysis timed out');
    await vi.advanceTimersByTimeAsync(10);
    await vi.advanceTimersByTimeAsync(90);
    await rejection;
  });

  it('recognizes DOM and Axios-style request cancellation', () => {
    expect(isRequestCancelled(new DOMException('cancelled', 'AbortError'))).toBe(true);
    expect(isRequestCancelled({ code: 'ERR_CANCELED' })).toBe(true);
    expect(isRequestCancelled(new Error('ordinary failure'))).toBe(false);
  });

  it('rejects invalid polling timing before making a request', async () => {
    const post = vi.spyOn(api, 'post');
    await expect(submitAnalysis(request, { intervalMs: 0 })).rejects.toThrow(/must be positive/);
    expect(post).not.toHaveBeenCalled();
  });

  it.each([
    ['a singleton', ['aws']],
    ['aliases that collapse to a singleton', ['AWS', 'Amazon Web Services']],
  ])('rejects %s before posting', async (_label, targetPlatforms) => {
    const post = vi.spyOn(api, 'post');
    await expect(submitAnalysis({
      ...request,
      workload_context: {
        ...request.workload_context,
        target_platforms: targetPlatforms,
      },
    })).rejects.toThrow(/at least two distinct providers/i);
    expect(post).not.toHaveBeenCalled();
  });
});

describe('configuration GET/PUT (single-writer, last-write-wins)', () => {
  it('returns config data without requiring a generation header', async () => {
    vi.spyOn(api, 'get').mockResolvedValue({ data: { drivers: [] }, headers: {} });

    await expect(getConfigDocument('drivers')).resolves.toEqual({
      data: { drivers: [] },
    });
  });

  it('PUTs the document with no If-Match header', async () => {
    const put = vi.spyOn(api, 'put').mockResolvedValue({
      data: { status: 'saved' },
      headers: {},
    });

    await expect(putConfigDocument('drivers', { drivers: [] })).resolves.toBeUndefined();
    expect(put).toHaveBeenCalledWith('/api/v1/config/drivers', { drivers: [] });
  });
});
const axiosError = (status: number | undefined, data?: unknown): AxiosError => {
  const error = new AxiosError('Request failed', status ? 'ERR_BAD_RESPONSE' : 'ERR_NETWORK');
  if (status) {
    error.response = { status, data, statusText: '', headers: {}, config: { headers: new AxiosHeaders() } };
  }
  return error;
};

describe('pruneConfigOverrides', () => {
  it('POSTs the prune route and returns the removed changes', async () => {
    const removed = [{ document: 'drivers.json', path: ['drivers', { id: 'DRV9' }], op: 'remove' }];
    const post = vi.spyOn(api, 'post').mockResolvedValue({ data: { removed } });
    await expect(pruneConfigOverrides()).resolves.toEqual(removed);
    expect(post).toHaveBeenCalledWith('/api/v1/config/overrides/prune');
  });

  it.each([401, 403, 503])('returns null when the call does not apply (%i)', async (status) => {
    vi.spyOn(api, 'post').mockRejectedValue(axiosError(status));
    await expect(pruneConfigOverrides()).resolves.toBeNull();
  });

  it('throws on any other failure', async () => {
    vi.spyOn(api, 'post').mockRejectedValue(axiosError(500));
    await expect(pruneConfigOverrides()).rejects.toBeInstanceOf(AxiosError);
  });
});

describe('resetConfigOverrides', () => {
  it('DELETEs the saved changes and returns how many were removed', async () => {
    const del = vi.spyOn(api, 'delete').mockResolvedValue({ data: { removed: 3 } });
    await expect(resetConfigOverrides()).resolves.toBe(3);
    expect(del).toHaveBeenCalledWith('/api/v1/config/overrides');
  });

  it('throws when the server refuses', async () => {
    vi.spyOn(api, 'delete').mockRejectedValue(axiosError(403));
    await expect(resetConfigOverrides()).rejects.toBeInstanceOf(AxiosError);
  });
});

describe('failureFromError', () => {
  it('returns the causes from a 503 AI_FAILED response', () => {
    const failure = { kind: 'transport', summary: 'answer_validation: throttled',
      causes: [{ stage: 'answer_validation', code: 'throttled', kind: 'transport', message: 'busy' }] };
    expect(failureFromError(axiosError(503, { error: { code: 'AI_FAILED', message: 'x', failure } }))).toEqual(failure);
  });

  it('describes an unreachable service and a client error with one cause', () => {
    expect(failureFromError(axiosError(undefined))).toMatchObject({
      kind: 'transport', causes: [{ message: 'The service could not be reached' }],
    });
    expect(failureFromError(axiosError(400, { error: { code: 'BAD', message: 'Invalid question id' } }))).toMatchObject({
      kind: 'config', summary: 'Invalid question id',
    });
  });
});

describe('validateAnswer', () => {
  it('fails the check when the follow-up call fails (no stand-in follow-up)', async () => {
    vi.spyOn(api, 'post')
      .mockResolvedValueOnce({ data: { is_complete: false, needs_clarification: true, follow_up_questions: ['why?'],
        ai_metadata: { pass: 'pass1_insufficient' } } })
      .mockRejectedValueOnce(axiosError(503, { error: { code: 'AI_FAILED', message: 'no follow-ups' } }));
    await expect(validateAnswer({ question_id: 'Q', workload_answer: 'n', priorities: request.driver_priorities, workload_info: '{}' }))
      .rejects.toBeInstanceOf(AxiosError);
  });
});

describe('downloadAuditPdf', () => {
  beforeEach(() => vi.useRealTimers());   // FileReader completes on a real task
  const report = { report_version: '1.0', exported_at: '2026-11-14T12:00:00Z', ...request,
    analysis_results: result } as unknown as ReportFileWire;

  it('posts the report and returns the PDF blob', async () => {
    const pdf = new Blob(['%PDF-1.7'], { type: 'application/pdf' });
    const post = vi.spyOn(api, 'post').mockResolvedValue({ data: pdf });
    await expect(downloadAuditPdf(report)).resolves.toBe(pdf);
    expect(post).toHaveBeenCalledWith('/api/v1/reports/audit-pdf', report, { responseType: 'blob' });
  });

  it("decodes the server's JSON error from the blob body so its message is shown", async () => {
    const body = new Blob([JSON.stringify({ error: { code: 'SERVICE_UNAVAILABLE', message: 'The PDF renderer is not available' } })],
      { type: 'application/json' });
    vi.spyOn(api, 'post').mockRejectedValue(axiosError(503, body));
    const failure = await downloadAuditPdf(report).then(() => null, failureFromError);
    expect(failure?.summary).toBe('The PDF renderer is not available');
  });
});
