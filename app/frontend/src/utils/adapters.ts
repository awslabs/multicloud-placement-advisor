/**
 * Conversion and validation between the wire formats (scenario files, saved reports, API results) and the
 * browser's own state (WorkloadInfo, StoredAnswer in sessionStorage).
 *
 * Main entry points: scenarioFromWire and reportFromWire validate an uploaded file; analysisResponseFromWire
 * validates an analysis result (review-stage or accepted); workloadContextToWire and questionResponsesFromStored
 * build the wire form from the session; scenarioToInternal turns a scenario into session state. Provider ids and
 * names are normalised here (normalizeTargetProviderId, resolveProviderLabel). Invalid input throws an Error
 * whose message names the field.
 */

import { isDecisionId } from './questionSections';
import { providerIdFromName } from './providerMatching';
import type { AnalysisResponse, ProviderRanking } from '../types';
import {
  type Confidence,
  type DriverPriorities,
  type FactorEditWire,
  type GravityEditWire,
  type ModelConfigSnapshot,
  type OperatingModel,
  type ProviderTierWire,
  type QuestionCompletion,
  type QuestionResponseWire,
  type UploadedReport,
  type RequirementEditWire,
  type ReviewEditsWire,
  type ScenarioFileWire,
  type StoredAnswer,
  type Tier,
  type WorkloadContextWire,
  type WorkloadInfo,
} from '../types/contracts';

/** Whether the value is a plain object (not null, not an array). */
const isRecord = (value: unknown): value is Record<string, unknown> =>
  typeof value === 'object' && value !== null && !Array.isArray(value);

/** A field read by its snake_case name, else its camelCase name. */
const field = (value: Record<string, unknown>, snakeCase: string, camelCase: string): unknown =>
  value[snakeCase] ?? value[camelCase];

const TARGET_PROVIDER_ID_PATTERN = /^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$/;
const MAX_TARGET_PROVIDERS = 10;
/** Longest custom provider name kept (matches the backend's MAX_TARGET_PROVIDER_NAME_LENGTH). */
const MAX_PROVIDER_LABEL_LENGTH = 80;

/** A provider id for any provider name, listed or typed (providerIdFromName): lower-case letters, digits and
    single hyphens. */
export const normalizeTargetProviderId = (value: unknown): string =>
  typeof value === 'string' ? providerIdFromName(value) : '';

/**
 * The current provider's id, normalised like a target: any provider the user selected or typed ("none" means
 * not deployed).
 */
export const normalizeCurrentProvider = (value: unknown): string => normalizeTargetProviderId(value);

/** Why a provider name is not usable (empty, over 80 characters, or no letters or numbers), or null when it is. */
const targetProviderValidationError = (value: unknown): string | null => {
  if (typeof value !== 'string' || !value.trim()) return 'Enter a target platform name.';
  if (value.trim().length > 80) return 'Target platform names must be 80 characters or fewer.';
  const provider = normalizeTargetProviderId(value);
  if (!provider || provider.length > 64 || !TARGET_PROVIDER_ID_PATTERN.test(provider)) {
    return 'Use a platform name containing letters or numbers.';
  }
  return null;
};

/**
 * Display label for a provider id: the name saved with the workload (providerLabels: the configured name of a
 * listed provider, or the name typed for an "Other" one; every selected provider has one). Use this anywhere a
 * provider is shown (question screens, results, charts).
 */
export const resolveProviderLabel = (
  provider: string,
  providerLabels?: Record<string, string> | null,
): string => {
  if (providerLabels) {
    const custom = providerLabels[provider] ?? providerLabels[normalizeTargetProviderId(provider)];
    if (custom && custom.trim()) return custom.trim();
  }
  return provider;
};

/** The valid, distinct target ids in ``value`` (none when it is not a list): no provider is assumed. */
export const normalizeTargetProviders = (value: unknown): string[] => {
  if (!Array.isArray(value)) return [];
  return [...new Set(value
    .filter(provider => targetProviderValidationError(provider) === null)
    .map(normalizeTargetProviderId))];
};

/** The target provider ids of a file, normalised and without repeats; throws unless there are 2 to 10 usable, distinct ones. */
const strictTargetProvidersFromWire = (value: unknown): string[] => {
  if (!Array.isArray(value) || value.length < 2) {
    throw new Error('target_platforms must contain at least two distinct providers.');
  }
  if (value.length > MAX_TARGET_PROVIDERS) {
    throw new Error(`target_platforms supports at most ${MAX_TARGET_PROVIDERS} providers.`);
  }
  const normalized = value.map(provider => {
    const error = targetProviderValidationError(provider);
    if (error) throw new Error(`Invalid target platform: ${error}`);
    return normalizeTargetProviderId(provider);
  });
  const repeated = normalized.filter((provider, i) => normalized.indexOf(provider) !== i);
  if (repeated.length > 0) {
    throw new Error(`target_platforms lists ${[...new Set(repeated)].join(', ')} more than once.`);
  }
  return normalized;
};

/** The current provider id of a file; throws when it is missing or not a usable provider name. */
const strictCurrentProviderFromWire = (value: unknown): string => {
  if (typeof value !== 'string' || !value.trim()) {
    throw new Error('current_provider must be a provider name.');
  }
  const error = targetProviderValidationError(value);
  if (error) throw new Error(`Invalid current_provider: ${error}`);
  return normalizeTargetProviderId(value);
};

/** The operating model, or `distributed` when the value is not one of the three. */
const normalizeOperatingModel = (value: unknown): OperatingModel =>
  value === 'primary_secondary' || value === 'single' || value === 'distributed'
    ? value
    : 'distributed';

/** The operating model of a file: `distributed` when it is missing; throws when it is not one of the three. */
const strictOperatingModelFromWire = (value: unknown): OperatingModel => {
  if (value === undefined) return 'distributed';
  if (value === 'primary_secondary' || value === 'single' || value === 'distributed') return value;
  throw new Error('operating_model must be primary_secondary, single, or distributed.');
};

/**
 * The provider names that apply to this workload: one per target and one for the current provider. Names are
 * trimmed and capped; anything else is dropped.
 *
 * @param value - The labels map, from the session or a file (untrusted).
 * @param targetPlatforms - The workload's target provider ids.
 * @param currentProvider - The workload's normalised current provider.
 * @returns { providerId: name } for the providers a name can belong to.
 */
export const providerLabelsFor = (
  value: unknown,
  targetPlatforms: string[],
  currentProvider: string,
): Record<string, string> => {
  if (!isRecord(value)) return {};
  const allowed = new Set([...targetPlatforms, currentProvider]);
  return Object.fromEntries(Object.entries(value)
    .filter(([id, name]) => allowed.has(id) && typeof name === 'string' && name.trim().length > 0)
    .map(([id, name]) => [id, (name as string).trim().slice(0, MAX_PROVIDER_LABEL_LENGTH)]));
};

/**
 * Every selected provider's name, or an error naming the providers without one (a file or session must carry a
 * name for each target and the current provider, as Workload Context saves them).
 */
const requireProviderLabels = (
  labels: Record<string, string>,
  targetPlatforms: string[],
  currentProvider: string,
): Record<string, string> => {
  const missing = [...new Set([...targetPlatforms, currentProvider])].filter(id => id && !labels[id]);
  if (missing.length > 0) throw new Error(`provider_labels has no name for: ${missing.join(', ')}.`);
  return labels;
};

/**
 * The session's WorkloadInfo from a workload context.
 *
 * @param value - The workload context (snake_case or camelCase keys).
 * @param options - With `strictTargets`, invalid providers, operating model or missing provider names throw;
 *   without it, invalid values are dropped or defaulted.
 */
export const workloadContextFromWire = (
  value: unknown,
  options?: { strictTargets?: boolean },
): WorkloadInfo => {
  const data = isRecord(value) ? value : {};
  const currentProvider = options?.strictTargets
    ? strictCurrentProviderFromWire(field(data, 'current_provider', 'currentProvider'))
    : normalizeCurrentProvider(field(data, 'current_provider', 'currentProvider'));
  const targetPlatforms = options?.strictTargets
    ? strictTargetProvidersFromWire(field(data, 'target_platforms', 'targetPlatforms'))
    : normalizeTargetProviders(field(data, 'target_platforms', 'targetPlatforms'));
  const labels = providerLabelsFor(field(data, 'provider_labels', 'providerLabels'), targetPlatforms, currentProvider);
  const providerLabels = options?.strictTargets ? requireProviderLabels(labels, targetPlatforms, currentProvider) : labels;
  return {
    name: typeof data.name === 'string' ? data.name : '',
    description: typeof data.description === 'string' ? data.description : '',
    currentProvider,
    targetPlatforms,
    operatingModel: options?.strictTargets
      ? strictOperatingModelFromWire(field(data, 'operating_model', 'operatingModel'))
      : normalizeOperatingModel(field(data, 'operating_model', 'operatingModel')),
    providerLabels,
  };
};

/** The wire workload context from the session's WorkloadInfo; throws when the targets or provider names are
    invalid. */
export const workloadContextToWire = (value: WorkloadInfo): WorkloadContextWire => {
  const currentProvider = normalizeCurrentProvider(value.currentProvider);
  const targetPlatforms = strictTargetProvidersFromWire(value.targetPlatforms);
  const labels = requireProviderLabels(providerLabelsFor(value.providerLabels, targetPlatforms, currentProvider),
    targetPlatforms, currentProvider);
  return {
    name: value.name || 'Unnamed Workload',
    description: value.description || '',
    current_provider: currentProvider,
    target_platforms: targetPlatforms,
    operating_model: normalizeOperatingModel(value.operatingModel),
    provider_labels: labels,
  };
};

/** The definitive Yes/No: a file's answer must be true or false, never text. */
const answerValue = (value: unknown): boolean => {
  if (typeof value === 'boolean') return value;
  throw new Error('Each question response answer must be true or false; its text goes in provider_answers or workload_answer.');
};

/** Validate one question response from a file; confidence defaults to "high". */
export const questionResponseFromWire = (value: unknown): QuestionResponseWire => {
  if (!isRecord(value)) throw new Error('Each question response must be an object.');
  const questionId = value.question_id;
  if (typeof questionId !== 'string' || !questionId.trim()) {
    throw new Error('Each question response must include a question_id.');
  }
  if (value.confidence !== undefined
    && value.confidence !== 'high'
    && value.confidence !== 'medium'
    && value.confidence !== 'low') {
    throw new Error('Question response confidence must be high, medium, or low.');
  }
  const confidence: Confidence = value.confidence === 'medium' || value.confidence === 'low'
    ? value.confidence
    : 'high';
  return {
    question_id: questionId,
    answer: answerValue(value.answer),
    confidence,
    ...optionalAnswerCheckFields(value),
  };
};

/** Most characters one answer text takes (the API's per-answer limit, PER_ANSWER_MAX_CHARS). */
export const ANSWER_MAX_CHARS = 2000;

/** The value cut to `maxLength` when it is a string with text, else undefined. */
const optionalString = (value: unknown, maxLength: number): string | undefined =>
  typeof value === 'string' && value.trim() ? value.slice(0, maxLength) : undefined;

/** Tolerantly parse {provider id: text}; non-string entries are dropped. */
export const providerAnswersFromWire = (value: unknown): Record<string, string> | undefined => {
  if (!isRecord(value)) return undefined;
  const entries = Object.entries(value)
    .filter(([key, text]) => key.trim() && typeof text === 'string' && text.trim())
    .map(([key, text]) => [normalizeTargetProviderId(key) || key, text as string]);
  return entries.length > 0 ? Object.fromEntries(entries) : undefined;
};

const PROVIDER_TIER_VALUES = new Set(['Large', 'Medium', 'Small', 'None']);

/** Tolerantly parse the answer check's per-provider judgements. */
export const providerTiersFromWire = (value: unknown): ProviderTierWire[] | undefined => {
  if (!Array.isArray(value)) return undefined;
  const tiers = value.flatMap((item): ProviderTierWire[] => {
    if (!isRecord(item) || typeof item.provider !== 'string') return [];
    const tier = typeof item.severity_tier === 'string' && PROVIDER_TIER_VALUES.has(item.severity_tier)
      ? item.severity_tier as ProviderTierWire['severity_tier'] : 'None';
    return [{
      provider: item.provider, severity_tier: tier,
      ...(typeof item.is_sufficient === 'boolean' ? { is_sufficient: item.is_sufficient } : {}),
      ...(typeof item.rationale === 'string' ? { rationale: item.rationale } : {}),
    }];
  });
  return tiers.length > 0 ? tiers : undefined;
};

/** Answer-check fields a saved scenario carries per response (kept on upload). */
const optionalAnswerCheckFields = (value: Record<string, unknown>): Partial<QuestionResponseWire> => {
  const severity = optionalString(value.severity_tier, 20);
  const findingId = optionalString(value.supporting_finding_id, 50);
  const evidence = optionalString(value.supporting_evidence, 5000);
  const providerAnswers = providerAnswersFromWire(value.provider_answers);
  const providerTiers = providerTiersFromWire(value.provider_tiers);
  const workloadAnswer = optionalString(value.workload_answer, ANSWER_MAX_CHARS);
  return {
    ...(workloadAnswer ? { workload_answer: workloadAnswer } : {}),
    ...(severity ? { severity_tier: severity } : {}),
    ...(findingId ? { supporting_finding_id: findingId } : {}),
    ...(evidence ? { supporting_evidence: evidence } : {}),
    ...(providerAnswers ? { provider_answers: providerAnswers } : {}),
    ...(providerTiers ? { provider_tiers: providerTiers } : {}),
  };
};

/** The session's StoredAnswer for a wire question response. */
export const storedAnswerFromResponse = (response: QuestionResponseWire): StoredAnswer => ({
  hasDependency: response.answer,
  confidence: response.confidence,
  ...(response.answer && response.workload_answer ? { workloadAnswer: response.workload_answer } : {}),
  ...(response.severity_tier ? { severityTier: response.severity_tier } : {}),
  ...(response.supporting_finding_id ? { supportingFindingId: response.supporting_finding_id } : {}),
  ...(response.supporting_evidence ? { supportingEvidence: response.supporting_evidence } : {}),
  ...(response.provider_answers ? { providerAnswers: response.provider_answers } : {}),
  ...(response.provider_tiers ? { providerTiers: response.provider_tiers } : {}),
});

/** The separate texts of a Yes: per provider (decision question) or { workload: text }. Never joined. */
export const answerTexts = (questionId: string, answer: Pick<StoredAnswer, 'hasDependency' | 'providerAnswers' | 'workloadAnswer'>): Record<string, string> => {
  if (!answer.hasDependency) return {};
  if (isDecisionId(questionId, answer)) return answer.providerAnswers ?? {};
  const text = (answer.workloadAnswer ?? '').trim();
  return text ? { workload: text } : {};
};

/** The answer-check request's text fields: the object for the question type, never a joined string. */
export const answerCheckFields = (questionId: string, answer: Pick<StoredAnswer, 'hasDependency' | 'providerAnswers' | 'workloadAnswer'>):
  { provider_answers: Record<string, string> } | { workload_answer: string } =>
  isDecisionId(questionId, answer)
    ? { provider_answers: answerTexts(questionId, answer) }
    : { workload_answer: answerTexts(questionId, answer).workload ?? '' };

/** True when a Yes carries text in the object for its question type. */
export const hasAnswerText = (questionId: string, answer: Pick<StoredAnswer, 'hasDependency' | 'providerAnswers' | 'workloadAnswer'>): boolean =>
  Object.values(answerTexts(questionId, answer)).some(text => text.trim().length > 0);

/** The wire question responses for the session's answers. A Yes sends its text in the object for its question
    type (provider_answers for a decision question, workload_answer otherwise). */
export const questionResponsesFromStored = (answers: Record<string, StoredAnswer>): QuestionResponseWire[] =>
  Object.entries(answers).map(([questionId, answer]) => ({
    question_id: questionId,
    answer: answer.hasDependency,
    confidence: answer.confidence || 'high',
    ...(answer.hasDependency && !isDecisionId(questionId, answer) && answer.workloadAnswer?.trim()
      ? { workload_answer: answer.workloadAnswer } : {}),
    ...(answer.severityTier ? { severity_tier: answer.severityTier } : {}),
    ...(answer.supportingFindingId ? { supporting_finding_id: answer.supportingFindingId } : {}),
    ...(answer.supportingEvidence ? { supporting_evidence: answer.supportingEvidence } : {}),
    ...(answer.hasDependency && isDecisionId(questionId, answer) && answer.providerAnswers
      && Object.keys(answer.providerAnswers).length > 0
      ? { provider_answers: answer.providerAnswers } : {}),
    ...(answer.hasDependency && answer.providerTiers && answer.providerTiers.length > 0
      ? { provider_tiers: answer.providerTiers } : {}),
  }));

/** Validate driver priorities: at least one entry, each a whole number from 1 to 10. The ids are not checked
    here: the analysis checks them against the configured drivers. */
const driverPrioritiesFromWire = (value: unknown): DriverPriorities => {
  if (!isRecord(value)) throw new Error('Expected a driver_priorities object.');
  const entries = Object.entries(value);
  if (entries.length === 0) throw new Error('driver_priorities must have at least one driver.');
  for (const [driverId, priority] of entries) {
    // Outer bounds only (as the API's): the analysis checks each priority against the configured priorityRange.
    if (typeof priority !== 'number' || !Number.isInteger(priority) || priority < 1 || priority > 10) {
      throw new Error(`${driverId} priority must be a whole number from 1 to 10.`);
    }
  }
  return Object.fromEntries(entries) as DriverPriorities;
};

/**
 * Validate a scenario file (also the scenario part of a report).
 *
 * @param value - The parsed file.
 * @param options - `strictTargets` (the default) makes invalid providers throw; see workloadContextFromWire.
 * @returns The scenario in wire form, with its workload context normalised.
 */
export const scenarioFromWire = (
  value: unknown,
  options: { strictTargets?: boolean } = { strictTargets: true },
): ScenarioFileWire => {
  if (!isRecord(value)) throw new Error('Scenario must be a JSON object.');
  const responses = value.question_responses;
  if (!Array.isArray(responses)) throw new Error('Expected a question_responses array.');
  const workload = value.workload_context;
  if (!isRecord(workload)) throw new Error('Expected a workload_context object.');
  const reviewEdits = reviewEditsFromWire(value.review_edits);
  const questionCompletion = questionCompletionFromWire(value.question_completion);
  return {
    workload_context: workloadContextToWire(workloadContextFromWire(workload, {
      strictTargets: options.strictTargets !== false,
    })),
    question_responses: responses.map(questionResponseFromWire),
    driver_priorities: driverPrioritiesFromWire(value.driver_priorities),
    ...(reviewEdits ? { review_edits: reviewEdits } : {}),
    ...(questionCompletion ? { question_completion: questionCompletion } : {}),
  };
};

const COMPLETION_VALUES = new Set<QuestionCompletion>(['validated', 'skipped', 'not_answered']);
/** Parse the question_completion map: every value is a known completion state. */
const questionCompletionFromWire = (value: unknown): Record<string, QuestionCompletion> | null => {
  if (value === undefined) return null;
  const map = requireRecord(value, 'question_completion');
  for (const [qid, state] of Object.entries(map)) {
    if (typeof state !== 'string' || !COMPLETION_VALUES.has(state as QuestionCompletion)) {
      throw new Error(`question_completion.${qid} must be validated, skipped or not_answered.`);
    }
  }
  return map as Record<string, QuestionCompletion>;
};

/** The unvalidated fields of a review edit (`unvalidated`, `unvalidated_resolution`), when the edit carries them. */
const unvalidatedFieldsFromWire = (
  item: Record<string, unknown>, label: string,
): { unvalidated?: boolean; unvalidated_resolution?: 'unvalidated' | 'override' } => {
  if (item.unvalidated !== undefined && item.unvalidated !== true) throw new Error(`${label}.unvalidated must be true when present.`);
  const resolution = item.unvalidated_resolution;
  if (resolution !== undefined && resolution !== 'unvalidated' && resolution !== 'override') {
    throw new Error(`${label}.unvalidated_resolution must be "unvalidated" or "override".`);
  }
  return {
    ...(item.unvalidated === true ? { unvalidated: true } : {}),
    ...(resolution !== undefined ? { unvalidated_resolution: resolution } : {}),
  };
};

const TIERS = new Set(['Large', 'Medium', 'Small']);
/** The value as a tier; throws unless it is Large, Medium or Small. */
const requireTier = (v: unknown, label: string): Tier => {
  if (typeof v !== 'string' || !TIERS.has(v)) throw new Error(`${label} must be Large, Medium or Small.`);
  return v as Tier;
};
/** The value as a tier, or null when it is null; throws for anything else. */
const requireTierOrNull = (v: unknown, label: string): Tier | null => (v === null ? null : requireTier(v, label));
/** The value when it is true or false; throws otherwise. */
const requireBoolean = (v: unknown, label: string): boolean => {
  if (typeof v !== 'boolean') throw new Error(`${label} must be true or false.`);
  return v;
};
/** A string field an edit may leave out (a link the user added has no AI rationale, quote or condition). */
const optionalStringField = (item: Record<string, unknown>, name: string, label: string): Record<string, string> => {
  if (item[name] === undefined) return {};
  return { [name]: requireString(item[name], `${label}.${name}`) };
};
/** The value when it is an array; throws otherwise. */
const requireArray = (value: unknown, label: string): unknown[] => {
  if (!Array.isArray(value)) throw new Error(`${label} must be an array.`);
  return value;
};

/** Validate one saved factor edit: ids, tier, value, sign (1 or -1), the AI's original and the rationales. */
const factorEditFromWire = (value: unknown, label: string): FactorEditWire => {
  const item = requireRecord(value, label);
  const sign = requireFiniteNumber(item.sign, `${label}.sign`);
  if (sign !== 1 && sign !== -1) throw new Error(`${label}.sign must be 1 or -1.`);
  return {
    question_id: requireString(item.question_id, `${label}.question_id`),
    factor_id: requireString(item.factor_id, `${label}.factor_id`),
    tier: requireTier(item.tier, `${label}.tier`),
    value: requireFiniteNumber(item.value, `${label}.value`),
    ai_tier: requireTier(item.ai_tier, `${label}.ai_tier`),
    ai_value: requireFiniteNumber(item.ai_value, `${label}.ai_value`),
    sign,
    source: requireString(item.source, `${label}.source`),
    ...optionalStringField(item, 'rationale', label),
    ai_rationale: requireString(item.ai_rationale, `${label}.ai_rationale`),
    ...unvalidatedFieldsFromWire(item, label),
  };
};

/** Validate one saved requirement-link edit: ids, tier, score, linked state, the AI's original and its evidence. */
const requirementEditFromWire = (value: unknown, label: string): RequirementEditWire => {
  const item = requireRecord(value, label);
  return {
    question_id: requireString(item.question_id, `${label}.question_id`),
    requirement_id: requireString(item.requirement_id, `${label}.requirement_id`),
    tier: requireTier(item.tier, `${label}.tier`),
    score: requireFiniteNumber(item.score, `${label}.score`),
    ai_tier: requireTier(item.ai_tier, `${label}.ai_tier`),
    ai_score: requireFiniteNumber(item.ai_score, `${label}.ai_score`),
    linked: requireBoolean(item.linked, `${label}.linked`),
    ai_linked: requireBoolean(item.ai_linked, `${label}.ai_linked`),
    rationale: requireString(item.rationale, `${label}.rationale`),
    ...optionalStringField(item, 'ai_rationale', label),
    ...optionalStringField(item, 'ai_quote', label),
    ...optionalStringField(item, 'ai_condition', label),
    ...unvalidatedFieldsFromWire(item, label),
  };
};

/** Validate one saved gravity edit: question and provider ids, tier, score, the AI's original and the rationales. */
const gravityEditFromWire = (value: unknown, label: string): GravityEditWire => {
  const item = requireRecord(value, label);
  return {
    question_id: requireString(item.question_id, `${label}.question_id`),
    provider: requireString(item.provider, `${label}.provider`),
    tier: requireTierOrNull(item.tier, `${label}.tier`),
    score: requireFiniteNumber(item.score, `${label}.score`),
    ai_tier: requireTierOrNull(item.ai_tier, `${label}.ai_tier`),
    ai_score: requireFiniteNumber(item.ai_score, `${label}.ai_score`),
    rationale: requireString(item.rationale, `${label}.rationale`),
    ai_rationale: requireString(item.ai_rationale, `${label}.ai_rationale`),
    ...unvalidatedFieldsFromWire(item, label),
  };
};

/** Parse the review_edits block a reviewed scenario carries (as editsToWire writes it). */
const reviewEditsFromWire = (value: unknown): ReviewEditsWire | null => {
  if (value === undefined) return null;
  const edits = requireRecord(value, 'review_edits');
  return {
    factor_edits: requireArray(edits.factor_edits, 'review_edits.factor_edits')
      .map((item, i) => factorEditFromWire(item, `review_edits.factor_edits[${i}]`)),
    requirement_edits: requireArray(edits.requirement_edits, 'review_edits.requirement_edits')
      .map((item, i) => requirementEditFromWire(item, `review_edits.requirement_edits[${i}]`)),
    gravity_edits: requireArray(edits.gravity_edits, 'review_edits.gravity_edits')
      .map((item, i) => gravityEditFromWire(item, `review_edits.gravity_edits[${i}]`)),
  };
};

/** The session's workload and answers for a validated scenario. */
export const scenarioToInternal = (scenario: ScenarioFileWire): {
  workloadInfo: WorkloadInfo;
  answers: Record<string, StoredAnswer>;
} => ({
  workloadInfo: workloadContextFromWire(scenario.workload_context),
  answers: Object.fromEntries(
    scenario.question_responses.map(response => [response.question_id, storedAnswerFromResponse(response)]),
  ),
});

/** The value when it is a plain object; throws naming `label` otherwise. */
const requireRecord = (value: unknown, label: string): Record<string, unknown> => {
  if (!isRecord(value)) throw new Error(`${label} must be an object.`);
  return value;
};

/** The value when it is a finite number; throws naming `label` otherwise. */
const requireFiniteNumber = (value: unknown, label: string): number => {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new Error(`${label} must be a finite number.`);
  }
  return value;
};

/** The value when it is a string; throws naming `label` otherwise. */
const requireString = (value: unknown, label: string): string => {
  if (typeof value !== 'string') throw new Error(`${label} must be a string.`);
  return value;
};

/** The value when it is an array of strings; throws naming `label` otherwise. */
const requireStringArray = (value: unknown, label: string): string[] => {
  if (!Array.isArray(value) || !value.every(item => typeof item === 'string')) {
    throw new Error(`${label} must be an array of strings.`);
  }
  return value;
};

/** The record when every entry is a finite number; throws naming the entry otherwise. */
const validateNumericRecord = (value: unknown, label: string): Record<string, unknown> => {
  const record = requireRecord(value, label);
  for (const [key, item] of Object.entries(record)) {
    requireFiniteNumber(item, `${label}.${key}`);
  }
  return record;
};

/** The provider rankings of a result; throws when they are not an array of objects with text lists. Undefined when absent. */
const parseProviderRankings = (value: unknown): ProviderRanking[] | undefined => {
  if (value === undefined) return undefined;
  if (!Array.isArray(value)) throw new Error('provider_rankings must be an array.');
  return value.map((item, index) => {
    const ranking = requireRecord(item, `provider_rankings[${index}]`);
    if (ranking.considerations !== undefined) {
      requireStringArray(ranking.considerations, `provider_rankings[${index}].considerations`);
    }
    if (ranking.strengths !== undefined) {
      requireStringArray(ranking.strengths, `provider_rankings[${index}].strengths`);
    }
    if (ranking.gravity_details !== undefined) {
      const details = requireRecord(ranking.gravity_details, `provider_rankings[${index}].gravity_details`);
      for (const [driverId, driverValue] of Object.entries(details)) {
        const driver = requireRecord(driverValue, `provider_rankings[${index}].gravity_details.${driverId}`);
        requireFiniteNumber(driver.score, `provider_rankings[${index}].gravity_details.${driverId}.score`);
        if (!Array.isArray(driver.sources)) {
          throw new Error(`provider_rankings[${index}].gravity_details.${driverId}.sources must be an array.`);
        }
        driver.sources.forEach((source, sourceIndex) => {
          const sourceRecord = requireRecord(
            source,
            `provider_rankings[${index}].gravity_details.${driverId}.sources[${sourceIndex}]`,
          );
          requireString(sourceRecord.question_id, 'gravity source question_id');
          requireFiniteNumber(sourceRecord.weighted_gravity, 'gravity source weighted_gravity');
          requireString(sourceRecord.rationale, 'gravity source rationale');
        });
      }
    }
    return {
      ...ranking,
      provider: requireString(ranking.provider, `provider_rankings[${index}].provider`),
      gravity_score: requireFiniteNumber(
        ranking.gravity_score,
        `provider_rankings[${index}].gravity_score`,
      ),
    } as ProviderRanking;
  });
};

/** Sections every result carries, at either stage: factor scores, question impacts, priorities,
 *  requirements and metadata. */
const validateReviewInputs = (data: Record<string, unknown>): void => {
  const factorAssessments = requireRecord(data.factor_assessments, 'factor_assessments');
  for (const [factorId, item] of Object.entries(factorAssessments)) {
    const assessment = requireRecord(item, `factor_assessments.${factorId}`);
    requireFiniteNumber(assessment.score, `factor_assessments.${factorId}.score`);
  }
  const questionImpacts = requireRecord(data.question_impacts, 'question_impacts');
  for (const [questionId, item] of Object.entries(questionImpacts)) {
    const impact = requireRecord(item, `question_impacts.${questionId}`);
    requireString(impact.text, `question_impacts.${questionId}.text`);
    requireStringArray(impact.linked_factors, `question_impacts.${questionId}.linked_factors`);
    requireStringArray(impact.neutral_factors, `question_impacts.${questionId}.neutral_factors`);
    if (impact.impact_rationales !== undefined) {
      const rationales = requireRecord(impact.impact_rationales, `question_impacts.${questionId}.impact_rationales`);
      for (const [factorId, rationale] of Object.entries(rationales)) {
        requireString(rationale, `question_impacts.${questionId}.impact_rationales.${factorId}`);
      }
    }
  }
  validateNumericRecord(data.driver_priorities, 'driver_priorities');

  if (data.requirement_assessments !== undefined && !Array.isArray(data.requirement_assessments)) {
    throw new Error('requirement_assessments must be an array.');
  }
  requireRecord(data.ai_metadata, 'ai_metadata');
  requireRecord(data.config_provenance, 'config_provenance');
  const runRecord = requireRecord(data.run_record, 'run_record');
  for (const name of ['analysis_at', 'bedrock_model_id', 'app_version'] as const) requireString(runRecord[name], `run_record.${name}`);
  if (data.analysis_metadata !== undefined) requireRecord(data.analysis_metadata, 'analysis_metadata');
  if (!isModelConfigSnapshot(data.model_configuration)) {
    throw new Error('model_configuration is not a full configuration snapshot.');
  }

};

/** A review-stage result (POST /analyses): only Review & Adjust's inputs; the driver, readiness and provider
 *  sections are empty, and gravity arrives as review_gravity. */
const reviewResponseFromWire = (data: Record<string, unknown>): AnalysisResponse => {
  validateReviewInputs(data);
  const gravity = requireRecord(data.review_gravity, 'review_gravity');
  for (const [provider, byDriver] of Object.entries(gravity)) {
    for (const [driverId, detail] of Object.entries(requireRecord(byDriver, `review_gravity.${provider}`))) {
      const sources = requireRecord(detail, `review_gravity.${provider}.${driverId}`).sources;
      if (sources !== undefined && !Array.isArray(sources)) throw new Error(`review_gravity.${provider}.${driverId}.sources must be an array.`);
    }
  }
  if (!Array.isArray(data.requirement_assessments)) throw new Error('requirement_assessments must be an array.');
  return data as unknown as AnalysisResponse;
};

/** Validate an analysis result from the API or a saved report. A review-stage result is checked for what
 *  Review shows; an accepted result is a full result. */
export const analysisResponseFromWire = (value: unknown): AnalysisResponse => {
  const data = requireRecord(value, 'analysis_results');
  if (data.stage === 'review') return reviewResponseFromWire(data);
  if (data.stage !== 'accepted') throw new Error('stage must be "review" or "accepted".');
  requireFiniteNumber(data.overall_score, 'overall_score');
  requireString(data.interpretation, 'interpretation');
  requireString(data.category, 'category');

  const driverAssessments = requireRecord(data.driver_assessments, 'driver_assessments');
  for (const [driverId, item] of Object.entries(driverAssessments)) {
    const assessment = requireRecord(item, `driver_assessments.${driverId}`);
    requireFiniteNumber(assessment.score, `driver_assessments.${driverId}.score`);
  }
  validateReviewInputs(data);
  // Readiness is calculated on Accept, so only a full result carries it.
  if (data.readiness !== undefined) {
    const info = requireRecord(data.readiness, 'readiness');
    requireRecord(info.band, 'readiness.band');
    if (!Array.isArray(info.bands)) throw new Error('readiness.bands must be an array.');
  }
  const factorDriverWeights = requireRecord(data.factor_driver_weights, 'factor_driver_weights');
  for (const [factorId, item] of Object.entries(factorDriverWeights)) {
    const factor = requireRecord(item, `factor_driver_weights.${factorId}`);
    const drivers = requireRecord(factor.drivers, `factor_driver_weights.${factorId}.drivers`);
    for (const [driverId, driverValue] of Object.entries(drivers)) {
      const driver = requireRecord(driverValue, `factor_driver_weights.${factorId}.drivers.${driverId}`);
      requireFiniteNumber(driver.weight, `factor_driver_weights.${factorId}.drivers.${driverId}.weight`);
      requireString(driver.driver_name, `factor_driver_weights.${factorId}.drivers.${driverId}.driver_name`);
    }
  }
  const driverDetails = requireRecord(data.driver_details, 'driver_details');
  for (const [driverId, item] of Object.entries(driverDetails)) {
    const detail = requireRecord(item, `driver_details.${driverId}`);
    requireFiniteNumber(detail.final_score, `driver_details.${driverId}.final_score`);
    requireFiniteNumber(detail.factor_adjustment, `driver_details.${driverId}.factor_adjustment`);
    const contributingFactors = requireRecord(
      detail.contributing_factors,
      `driver_details.${driverId}.contributing_factors`,
    );
    for (const [factorId, factorValue] of Object.entries(contributingFactors)) {
      const factor = requireRecord(
        factorValue,
        `driver_details.${driverId}.contributing_factors.${factorId}`,
      );
      for (const fieldName of ['factor_score', 'weight', 'contribution'] as const) {
        requireFiniteNumber(
          factor[fieldName],
          `driver_details.${driverId}.contributing_factors.${factorId}.${fieldName}`,
        );
      }
    }
  }
  const gravity = requireRecord(data.provider_gravity, 'provider_gravity');
  if (gravity.highest_gravity_provider !== null) {
    requireString(gravity.highest_gravity_provider, 'highest_gravity_provider');
  }
  if (gravity.gravity_max_possible !== undefined) requireFiniteNumber(gravity.gravity_max_possible, 'gravity_max_possible');
  if (gravity.equivalent_candidates !== undefined) requireStringArray(gravity.equivalent_candidates, 'equivalent_candidates');
  if (gravity.lead_robustness !== undefined) {
    const lead = requireRecord(gravity.lead_robustness, 'lead_robustness');
    requireStringArray(lead.leaders, 'lead_robustness.leaders');
    requireFiniteNumber(lead.threshold, 'lead_robustness.threshold');
    if (!Array.isArray(lead.acceptability)) throw new Error('lead_robustness.acceptability must be an array.');
  }
  if (gravity.gravity_spread !== undefined) {
    const spread = requireRecord(gravity.gravity_spread, 'gravity_spread');
    requireFiniteNumber(spread.equal_share, 'gravity_spread.equal_share');
    if (!Array.isArray(spread.shares)) throw new Error('gravity_spread.shares must be an array.');
  }
  const rankings = parseProviderRankings(gravity.provider_rankings) ?? [];
  return {
    ...data,
    provider_gravity: {
      ...gravity,
      ...(gravity.provider_rankings !== undefined ? { provider_rankings: rankings } : {}),
    },
  } as unknown as AnalysisResponse;
};

/** True for a full configuration snapshot: the five required documents, and synergies when present. */
export const isModelConfigSnapshot = (value: unknown): value is ModelConfigSnapshot => {
  if (!isRecord(value)) return false;
  const required = ['questions', 'drivers', 'factors', 'requirements', 'model_config']
    .every(key => isRecord(value[key]));
  if (!required) return false;
  return value.synergies === undefined || isRecord(value.synergies);
};

/**
 * Validate a saved report (version 1.x): its scenario, its configuration snapshot and its analysis result. The
 * report's top-level analysis_metadata and the result's own are merged (the result's wins on a clash).
 */
export const reportFromWire = (value: unknown): UploadedReport => {
  if (!isRecord(value)) throw new Error('Report must be a JSON object.');
  const reportVersion = value.report_version;
  if (typeof reportVersion !== 'string' || reportVersion.split('.')[0] !== '1') {
    throw new Error('Only report version 1.x is supported.');
  }
  const analysisResults = value.analysis_results;
  const scenario = scenarioFromWire(value);
  const topLevelMetadata = value.analysis_metadata;
  if (topLevelMetadata !== undefined && !isRecord(topLevelMetadata)) {
    throw new Error('analysis_metadata must be an object.');
  }
  // The report's read-only copy of the configuration the result was scored with.
  const modelConfig = value.model_configuration;
  if (!isModelConfigSnapshot(modelConfig)) {
    throw new Error('model_configuration is not a full configuration snapshot.');
  }
  const results = analysisResponseFromWire({ ...requireRecord(analysisResults, 'analysis_results'), model_configuration: modelConfig });
  const nestedMetadata = isRecord(results.analysis_metadata) ? results.analysis_metadata : undefined;
  if (isRecord(topLevelMetadata) || nestedMetadata) {
    results.analysis_metadata = {
      ...(isRecord(topLevelMetadata) ? topLevelMetadata : {}),
      ...(nestedMetadata ?? {}),
    };
  }
  const exportedAt = value.exported_at;
  if (typeof exportedAt !== 'string' || Number.isNaN(Date.parse(exportedAt))) {
    throw new Error('exported_at must be a valid date-time string.');
  }
  return {
    ...scenario,
    report_version: reportVersion,
    exported_at: exportedAt,
    analysis_results: results,
    ...(results.analysis_metadata ? { analysis_metadata: results.analysis_metadata } : {}),
    model_configuration: modelConfig,
  };
};

/** The analysis metadata a report saves: the result's analysis_metadata plus its ai_metadata and
    config_provenance; undefined when there is none. */
export const getExportedAnalysisMetadata = (
  results: AnalysisResponse,
): AnalysisResponse['analysis_metadata'] => {
  const metadata = { ...(results.analysis_metadata ?? {}) };
  if (results.ai_metadata) metadata.ai_metadata = results.ai_metadata;
  if (results.config_provenance) metadata.config_provenance = results.config_provenance;
  return Object.keys(metadata).length > 0 ? metadata : undefined;
};
