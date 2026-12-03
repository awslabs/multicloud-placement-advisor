/**
 * HTTP client for the backend API: every request the frontend makes goes through the `api` axios instance here.
 *
 * Main entry points: configuration reads and writes (`getConfigDocument`, `putConfigDocument`, `getQuestions`,
 * `getDrivers`, `getProviders`), the analysis (`submitAnalysis`, which polls the asynchronous job), the Review &
 * Adjust re-score (`postRecompute`), answer checks (`validateAnswer`), the analysis chat and the audit PDF.
 * The base URL comes from `VITE_API_URL` (default `http://localhost:8000`). Request interceptors add the
 * Cognito token when sign-in is on; response interceptors remove the backend's `{data, meta}` envelope.
 */
import { flattenQuestionsDoc, rememberQuestionIndex } from '../utils/questionSections';
import axios from 'axios';
import type { Question, Driver, AnalysisResponse } from '../types';
import type {
  AiFailure,
  AnalysisPollResponse,
  AnalysisRequestWire,
  AnalysisSubmitResponse,
  AnswerValidationRequest,
  AnswerValidationResponse,
  ProviderEntry,
  RecomputeRequestWire,
  ReportFileWire,
} from '../types/contracts';

export type { ProviderEntry } from '../types/contracts';
import {
  analysisResponseFromWire,
  workloadContextFromWire,
  workloadContextToWire,
} from '../utils/adapters';

const API_URL = (import.meta as any).env?.VITE_API_URL || 'http://localhost:8000';

/** The shared axios instance, with the sign-in and envelope interceptors below. */
export const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// When the build has sign-in on (VITE_COGNITO_* set), send the Cognito JWT that react-oidc-context keeps in
// sessionStorage as a Bearer token. Without those variables requests go out unchanged.
const COGNITO_ISSUER = (import.meta as any).env?.VITE_COGNITO_ISSUER;
const COGNITO_CLIENT_ID = (import.meta as any).env?.VITE_COGNITO_CLIENT_ID;
api.interceptors.request.use((config) => {
  if (COGNITO_ISSUER && COGNITO_CLIENT_ID) {
    try {
      const raw = sessionStorage.getItem(`oidc.user:${COGNITO_ISSUER}:${COGNITO_CLIENT_ID}`);
      if (raw) {
        const u = JSON.parse(raw);
        const token = u.id_token || u.access_token;
        if (token) {
          config.headers = config.headers || {};
          (config.headers as any).Authorization = `Bearer ${token}`;
        }
      }
    } catch {
      /* An unreadable token entry sends the request without a token. */
    }
  }
  return config;
});

// Remove the backend's response envelope, {data, meta: {requestId, ...}}, so callers receive the inner data.
// Only responses with that exact shape are changed; any other response passes through as it is.
api.interceptors.response.use((response) => {
  const d = response.data;
  if (
    typeof d === 'object'
    && d !== null
    && 'data' in d
    && 'meta' in d
    && typeof d.meta === 'object'
    && d.meta !== null
    && 'requestId' in d.meta
  ) {
    response.data = d.data;
  }
  return response;
});

/** The configuration documents that `/api/v1/config/{name}` reads and writes. */
export type ConfigDocumentName = 'factors' | 'drivers' | 'questions' | 'requirements' | 'model' | 'synergies';

export interface ConfigDocumentResult<T> {
  data: T;
}

interface ConfigWriteResponse {
  status: 'saved';
}

/** Fetch one configuration document as the backend stores it. */
export const getConfigDocument = async <T>(
  document: ConfigDocumentName,
): Promise<ConfigDocumentResult<T>> => {
  const response = await api.get<T>(`/api/v1/config/${document}`);
  return { data: response.data };
};

/** Save one configuration document; the backend validates it with the rest of the configuration. */
export const putConfigDocument = async <T>(
  document: ConfigDocumentName,
  data: T,
): Promise<void> => {
  // The configuration has a single writer, so the last write wins and no concurrency token is sent.
  await api.put<ConfigWriteResponse>(`/api/v1/config/${document}`, data);
};

/** One administrator change the server removed because it no longer applies to the deployed configuration. */
export interface RemovedConfigChange {
  /** The configuration file it changed, such as `drivers.json`. */
  document: string;
  /** Where in that file: object keys, and `{ id }` for an item in a list of items with ids. */
  path: Array<string | { id: string }>;
  op: 'set' | 'remove' | 'add';
  value?: unknown;
  changed_at?: string;
  changed_by?: string;
}

/** HTTP statuses for which the prune call does not apply: not a model administrator (403), or no
 * configuration bucket, as in a local run (503). */
const PRUNE_NOT_APPLICABLE = new Set([401, 403, 503]);

/** Ask the server to delete the administrator changes that no longer apply, and return them. Returns null when
 * the call does not apply to this caller or deployment (401, 403 or 503); throws on any other failure. */
export const pruneConfigOverrides = async (): Promise<RemovedConfigChange[] | null> => {
  try {
    const response = await api.post<{ removed?: RemovedConfigChange[] }>('/api/v1/config/overrides/prune');
    return Array.isArray(response.data?.removed) ? response.data.removed : [];
  } catch (error) {
    const status = axios.isAxiosError(error) ? error.response?.status : undefined;
    if (status !== undefined && PRUNE_NOT_APPLICABLE.has(status)) return null;
    throw error;
  }
};

/** Remove every saved configuration change, so the configuration is the deployed files again. Returns how many
 * saved changes were removed; throws when the server refuses (403 for a non-administrator, 503 in a local run). */
export const resetConfigOverrides = async (): Promise<number> => {
  const response = await api.delete<{ removed?: number }>('/api/v1/config/overrides');
  return typeof response.data?.removed === 'number' ? response.data.removed : 0;
};

const isRecord = (value: unknown): value is Record<string, unknown> =>
  typeof value === 'object' && value !== null && !Array.isArray(value);

const hasNonEmptyString = (value: unknown, key: string): boolean =>
  isRecord(value) && typeof value[key] === 'string' && value[key].trim().length > 0;

const hasQuestionShape = (value: unknown): boolean =>
  hasNonEmptyString(value, 'id')
  && hasNonEmptyString(value, 'text')
  && hasNonEmptyString(value, 'category');

const hasDriverShape = (value: unknown): boolean =>
  hasNonEmptyString(value, 'id')
  && hasNonEmptyString(value, 'name')
  && hasNonEmptyString(value, 'description');

/**
 * Fetch questions.json and flatten it into one list of questions.
 *
 * Also stores each question's type and section in sessionStorage (`rememberQuestionIndex`) for code that has
 * only a question id.
 * @throws Error when the document is missing its question lists or a question lacks id, text or category
 */
export const getQuestions = async (): Promise<Question[]> => {
  const response = await api.get<unknown>('/api/v1/config/questions');
  const data = response.data;
  if (!isRecord(data) || !Array.isArray(data.workloadContextQuestions)
    || !isRecord(data.decisionPointQuestions)) {
    throw new Error('Questions configuration has an invalid structure.');
  }

  for (const category of Object.values(data.decisionPointQuestions)) {
    if (!Array.isArray(category)) {
      throw new Error('Questions configuration contains an invalid category.');
    }
  }
  // Each decision question carries the list it sits in (its group); the type and section come from config.
  const flat = flattenQuestionsDoc<Record<string, unknown>>(data);
  if (flat.length === 0 || !flat.every(hasQuestionShape)) {
    throw new Error('Questions configuration is empty or malformed.');
  }
  rememberQuestionIndex(flat as unknown as Question[]);
  return flat as unknown as Question[];
};

/** Fetch the drivers. Throws when the list is empty or a driver lacks id, name or description. */
export const getDrivers = async (): Promise<Driver[]> => {
  const response = await api.get<unknown>('/api/v1/config/drivers');
  const data = response.data;
  const drivers = isRecord(data) ? data.drivers : data;
  if (!Array.isArray(drivers) || drivers.length === 0 || !drivers.every(hasDriverShape)) {
    throw new Error('Drivers configuration is empty or malformed.');
  }
  return drivers as Driver[];
};

/** Fetch the explanation texts (explanations.json) that InfoTips show, keyed by explanation id. */
export const getExplanations = async (): Promise<Record<string, string>> => {
  const response = await api.get('/api/v1/config/explanations');
  return response.data;
};

/** One row of a question's severity grid. */
export interface SeverityTier {
  tier: 'Large' | 'Medium' | 'Small';
  description: string;
  resolves?: string;
}

/** Fetch the full Small/Medium/Large severity grid for a single question. */
export const getQuestionSeverityTiers = async (
  questionId: string,
): Promise<SeverityTier[]> => {
  const response = await api.get<unknown>(
    `/api/v1/config/questions/${encodeURIComponent(questionId)}/severity-tiers`,
  );
  const data = response.data;
  if (!isRecord(data) || !Array.isArray(data.tiers)) return [];
  return (data.tiers as unknown[]).filter(
    (t): t is SeverityTier =>
      isRecord(t) && typeof t.tier === 'string' && typeof t.description === 'string',
  );
};


/** The live configuration's fingerprint (its SHA-256 hash), read fresh: compared with a result's
 *  config_provenance.hash to tell whether the configuration has changed since the analysis ran. */
export const getConfigProvenance = async (): Promise<{ hash: string; generation: string }> => {
  const response = await api.get<{ hash: string; generation: string }>('/api/v1/config/provenance');
  if (typeof response.data?.hash !== 'string' || !response.data.hash) {
    throw new Error('The configuration fingerprint is missing from the response.');
  }
  return response.data;
};

/** True for a providers.json entry: a string id and name and the two boolean list flags. */
const isProviderEntry = (value: unknown): value is ProviderEntry =>
  isRecord(value)
  && typeof value.id === 'string'
  && typeof value.name === 'string'
  && typeof value.isCurrent === 'boolean'
  && typeof value.isTarget === 'boolean';

/** Fetch the configured providers, each with the Workload Context lists it belongs in. Throws when the list is
 *  empty or an entry has no name or no boolean list flags. */
export const getProviders = async (): Promise<ProviderEntry[]> => {
  const response = await api.get<unknown>('/api/v1/config/providers');
  const data = response.data;
  const providers = isRecord(data) ? data.providers : data;
  if (!Array.isArray(providers) || providers.length === 0 || !providers.every(isProviderEntry)) {
    throw new Error('Providers configuration is empty or malformed.');
  }
  return providers;
};

const isAsyncSubmission = (value: unknown): value is AnalysisSubmitResponse =>
  typeof value === 'object'
  && value !== null
  && typeof (value as AnalysisSubmitResponse).job_id === 'string'
  && (value as AnalysisSubmitResponse).status === 'pending';

/** Resolve after `ms` milliseconds; reject with an AbortError when `signal` aborts first. */
const wait = (ms: number, signal?: AbortSignal): Promise<void> => new Promise((resolve, reject) => {
  if (signal?.aborted) {
    reject(new DOMException('Analysis cancelled', 'AbortError'));
    return;
  }
  const onAbort = () => {
    window.clearTimeout(timeout);
    reject(new DOMException('Analysis cancelled', 'AbortError'));
  };
  const timeout = window.setTimeout(() => {
    signal?.removeEventListener('abort', onAbort);
    resolve();
  }, ms);
  signal?.addEventListener('abort', onAbort, { once: true });
});

/** Whether an error comes from a request the caller cancelled, rather than from a failure to report. */
export const isRequestCancelled = (error: unknown, signal?: AbortSignal): boolean =>
  signal?.aborted === true
  || axios.isCancel(error)
  || (error instanceof DOMException && error.name === 'AbortError')
  || (typeof error === 'object' && error !== null && 'code' in error
    && (error as { code?: unknown }).code === 'ERR_CANCELED');

/** An analysis or answer check failed; carries the server's causes so the UI can show them and offer Retry. */
export class AiFailedError extends Error {
  readonly failure: AiFailure;

  /** Keep the failure; the message is its summary, or "The analysis failed" when it has none. */
  constructor(failure: AiFailure) {
    super(failure.summary || 'The analysis failed');
    this.name = 'AiFailedError';
    this.failure = failure;
  }
}

/** True for a structured failure as the server sends it: a text `summary` and a list of `causes`. */
const isAiFailure = (value: unknown): value is AiFailure =>
  isRecord(value) && typeof value.summary === 'string' && Array.isArray(value.causes);

/**
 * The structured failure behind any error from an analysis or answer check: the server's causes
 * (503 AI_FAILED, or a failed job) when it sent them, else one cause describing what went wrong.
 * @param error what the request threw
 * @returns a failure with at least one cause to show the user
 */
export const failureFromError = (error: unknown): AiFailure => {
  if (error instanceof AiFailedError) return error.failure;
  const body = axios.isAxiosError(error) ? error.response?.data : undefined;
  const sent = isRecord(body) && isRecord(body.error) ? body.error.failure : undefined;
  if (isAiFailure(sent)) return sent;
  const status = axios.isAxiosError(error) ? error.response?.status : undefined;
  const serverMessage = isRecord(body) && isRecord(body.error) && typeof body.error.message === 'string'
    ? body.error.message : undefined;
  const message = serverMessage
    ?? (axios.isAxiosError(error) && !error.response ? 'The service could not be reached'
      : error instanceof Error && error.message ? error.message : 'The request failed');
  const kind = status !== undefined && status >= 400 && status < 500 && status !== 429 ? 'config' : 'transport';
  return { kind, summary: message, causes: [{ stage: 'service', code: 'service_error', kind, message }] };
};

// After the server reports its deadline as reached, how long to keep polling for its verdict.
const SERVER_DEADLINE_GRACE_MS = 30_000;

/**
 * Run an analysis and return its result.
 *
 * The backend either starts a job (202 with a `job_id`, when it has a jobs table) and this function polls
 * `/api/v1/analyses/{job_id}` every `intervalMs` (default 3 seconds), or it runs the analysis at once and
 * returns the result in the first response.
 * @throws AiFailedError when the job reports an error; Error when the analysis times out
 */
export const submitAnalysis = async (
  data: AnalysisRequestWire,
  opts?: {
    intervalMs?: number;
    /** Optional caller cap. By default there is none: the server owns the deadline (it fails a job
     *  that cannot finish and reports the seconds left), so the browser does not set its own timeout. */
    timeoutMs?: number;
    /** Called on each pending poll with the stage the worker last reported (if any). */
    onPending?: (status: AnalysisPollResponse['status'], stage?: string) => void;
    signal?: AbortSignal;
  },
): Promise<AnalysisResponse> => {
  const intervalMs = opts?.intervalMs ?? 3000;
  const timeoutMs = opts?.timeoutMs ?? Number.POSITIVE_INFINITY;
  if (intervalMs <= 0 || timeoutMs <= 0) {
    throw new Error('Analysis polling interval and timeout must be positive.');
  }

  // Send only the analysis request fields. Callers may pass a whole scenario file
  // (question_completion, review_edits), which the strict backend model rejects.
  const validatedData: AnalysisRequestWire = {
    workload_context: workloadContextToWire(workloadContextFromWire(
      data.workload_context,
      { strictTargets: true },
    )),
    question_responses: data.question_responses,
    driver_priorities: data.driver_priorities,
  };

  const deadline = Date.now() + timeoutMs;
  const controller = new AbortController();
  let timedOut = false;
  const cancelForTimeout = () => {
    timedOut = true;
    controller.abort();
  };
  const cancelForCaller = () => controller.abort();
  if (opts?.signal?.aborted) cancelForCaller();
  else opts?.signal?.addEventListener('abort', cancelForCaller, { once: true });
  const deadlineTimer = Number.isFinite(timeoutMs) ? window.setTimeout(cancelForTimeout, timeoutMs) : undefined;
  // Safety net only: the server fails an overdue job itself. If it still says pending this long after
  // reporting its deadline as reached, stop rather than poll forever.
  let pastServerDeadlineSince: number | null = null;

  try {
    const submit = await api.post<AnalysisResponse | AnalysisSubmitResponse>('/api/v1/analyses', validatedData, {
      signal: controller.signal,
    });

    if (!isAsyncSubmission(submit.data)) {
      return analysisResponseFromWire(submit.data);
    }

    while (Date.now() < deadline) {
      const remaining = deadline - Date.now();
      await wait(Math.min(intervalMs, remaining), controller.signal);
      if (Date.now() >= deadline) break;
      const poll = await api.get<AnalysisPollResponse>(`/api/v1/analyses/${submit.data.job_id}`, {
        signal: controller.signal,
      });
      if (poll.data.status === 'done') {
        return analysisResponseFromWire(poll.data.result);
      }
      if (poll.data.status === 'error') {
        const detail = poll.data.detail || 'Analysis failed';
        throw new AiFailedError(poll.data.failure ?? {
          kind: 'transport', summary: detail,
          causes: [{ stage: 'analysis', code: 'service_error', kind: 'transport', message: detail }],
        });
      }
      if (poll.data.status !== 'pending' && poll.data.status !== 'running') {
        throw new Error(`Analysis job returned an unknown status: ${String(poll.data.status)}`);
      }
      opts?.onPending?.(poll.data.status, poll.data.stage);
      if (poll.data.deadline_in_s === 0) {
        pastServerDeadlineSince ??= Date.now();
        if (Date.now() - pastServerDeadlineSince > SERVER_DEADLINE_GRACE_MS) break;
      } else {
        pastServerDeadlineSince = null;
      }
    }
    throw new Error('Analysis timed out. Please try again.');
  } catch (error) {
    if (timedOut) throw new Error('Analysis timed out. Please try again.');
    throw error;
  } finally {
    if (deadlineTimer !== undefined) window.clearTimeout(deadlineTimer);
    opts?.signal?.removeEventListener('abort', cancelForCaller);
  }
};

/**
 * Re-score an analysis from the user's reviewed numbers (the second pass, after the AI analysis).
 *
 * The backend re-scores without AI and answers in the same response, so there is no polling. Review & Adjust
 * calls it on Accept and Continue.
 */
export const postRecompute = async (
  data: RecomputeRequestWire,
  opts?: { signal?: AbortSignal },
): Promise<AnalysisResponse> => {
  const validatedData: RecomputeRequestWire = {
    ...data,
    workload_context: workloadContextToWire(workloadContextFromWire(
      data.workload_context,
      { strictTargets: true },
    )),
  };
  const response = await api.post<AnalysisResponse>(
    '/api/v1/recompute',
    validatedData,
    { signal: opts?.signal },
  );
  return analysisResponseFromWire(response.data);
};

/**
 * Check whether an answer is detailed enough, and get follow-up questions when it is not.
 *
 * Pass 1 judges the answer. When it reports the answer insufficient, Pass 2 writes follow-up questions from
 * the question's knowledge. The result keeps Pass 1's per-provider judgements.
 */
export const validateAnswer = async (
  request: AnswerValidationRequest,
  signal?: AbortSignal,
): Promise<AnswerValidationResponse> => {
  const response = await api.post<AnswerValidationResponse>('/api/v1/answer-validations', request, { signal });
  
  // If Pass 1 says insufficient, call Pass 2 for knowledge-driven follow-ups. A Pass 2 failure fails
  // the check (no stand-in follow-up): the caller shows the cause and offers Retry check.
  if (response.data.needs_clarification && response.data.ai_metadata?.pass === 'pass1_insufficient') {
    const pass2Response = await api.post<AnswerValidationResponse>('/api/v1/answer-validations/follow-ups', {
      question_id: request.question_id,
      pass1_reasoning: response.data.ai_metadata?.pass1_reasoning || response.data.follow_up_questions?.[0] || '',
      priorities: request.priorities,
      workload_info: request.workload_info,
      ...(request.provider_answers ? { provider_answers: request.provider_answers } : {}),
      ...(request.workload_answer !== undefined ? { workload_answer: request.workload_answer } : {}),
    }, { signal });
    // Keep Pass 1's per-provider judgements (the quality gate) alongside the
    // Pass 2 follow-ups, so the caller still sees which providers are unresolved.
    const pass1Meta = response.data.ai_metadata;
    return {
      ...pass2Response.data,
      ai_metadata: {
        ...(pass2Response.data.ai_metadata ?? {}),
        ...(pass1Meta?.provider_tiers ? { provider_tiers: pass1Meta.provider_tiers } : {}),
        ...(pass1Meta?.pass1_reasoning ? { pass1_reasoning: pass1Meta.pass1_reasoning } : {}),
      } as AnswerValidationResponse['ai_metadata'],
    };
  }
  
  return response.data;
};

/** Send a chat message about an analysis, with the conversation so far, and return the reply. */
export const chatAboutAnalysis = async (
  message: string,
  conversationHistory: { role: string; content: string }[],
  analysisContext: AnalysisResponse
): Promise<{ response: string }> => {
  const res = await api.post('/api/v1/chat-messages', {
    message,
    conversation_history: conversationHistory,
    analysis_context: analysisContext,
  });
  return res.data;
};

/** A blob's text (FileReader: available in every browser and in the jsdom test environment). */
const blobText = (blob: Blob): Promise<string> => new Promise((resolve, reject) => {
  const reader = new FileReader();
  reader.onload = () => resolve(String(reader.result));
  reader.onerror = () => reject(reader.error);
  reader.readAsText(blob);
});

/**
 * The audit PDF of a saved, accepted report: POST the report (the same object Download Full Report saves)
 * and get the PDF/A file back, rendered on the server. An error's JSON body is decoded from the blob so
 * failureFromError can show the server's message.
 * @param report the report to print
 * @returns the PDF file
 */
export const downloadAuditPdf = async (report: ReportFileWire): Promise<Blob> => {
  try {
    const response = await api.post<Blob>('/api/v1/reports/audit-pdf', report, { responseType: 'blob' });
    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error) && error.response && error.response.data instanceof Blob) {
      try {
        error.response.data = JSON.parse(await blobText(error.response.data));
      } catch {
        /* not JSON: failureFromError falls back to the status */
      }
    }
    throw error;
  }
};
