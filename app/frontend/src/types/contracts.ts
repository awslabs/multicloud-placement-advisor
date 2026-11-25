/**
 * Shapes of the data the frontend exchanges with the backend and writes to files.
 *
 * Types ending in `Wire` are the JSON the API sends and receives and the scenario and report files hold
 * (snake_case). `WorkloadInfo` and `StoredAnswer` are the camelCase forms kept in sessionStorage;
 * utils/adapters converts between the two.
 */
import type { AiAnalysisMetadata, AnalysisResponse, ConfigProvenance } from './index';

/** A provider from providers.json. Workload Context offers it as a current provider when `isCurrent` is true
 *  and as a target when `isTarget` is true. */
export interface ProviderEntry {
  id: string;
  name: string;
  isCurrent: boolean;
  isTarget: boolean;
}

/** How sure the user is of an answer. */
export type Confidence = 'high' | 'medium' | 'low';
export type OperatingModel = 'primary_secondary' | 'distributed' | 'single';

/** The workload context as kept in sessionStorage (`workloadInfo`). */
export interface WorkloadInfo {
  name: string;
  description: string;
  currentProvider: string;
  targetPlatforms: string[];
  /** The name of every provider selected on Workload Context: { providerId: name }, for each target and the
   *  current provider: the configured name of a listed provider, or the name typed for an "Other" one. Every
   *  screen names a provider from here. */
  providerLabels: Record<string, string>;
  operatingModel: OperatingModel;
}

/** The workload context as the API and the scenario file carry it. */
export interface WorkloadContextWire {
  name: string;
  description: string;
  current_provider: string;
  target_platforms: string[];
  operating_model: OperatingModel;
  /** The name of every selected provider (see WorkloadInfo.providerLabels). */
  provider_labels: Record<string, string>;
}

/** One answered question. ``answer`` is the definitive Yes/No; a Yes carries its text in the object
 *  for its question type, and only there: provider_answers (decision question) or workload_answer
 *  (workload question). A No carries no text. Text is never joined into one string. */
export interface QuestionResponseWire {
  question_id: string;
  answer: boolean;
  confidence: Confidence;
  /** A workload context question's one answer text (Yes only). */
  workload_answer?: string;
  severity_tier?: string;
  supporting_finding_id?: string;
  supporting_evidence?: string;
  /** A decision question's answer per provider ({provider id: text}) (Yes only). Gravity links come from
   *  these keys. */
  provider_answers?: Record<string, string>;
  /** The answer check's judgement of each provider's entry. */
  provider_tiers?: ProviderTierWire[];
}

export type Tier = 'Large' | 'Medium' | 'Small';

/** The answer check's (Pass 1) judgement of one provider's entry: sufficiency
 *  and tier only. The score within the tier is set at analysis. */
export interface ProviderTierWire {
  provider: string;
  severity_tier: Tier | 'None';
  is_sufficient?: boolean;
  rationale?: string;
}

/** One answer as kept in sessionStorage (`answers`, keyed by question id), with any answer-check result. */
export interface StoredAnswer {
  hasDependency: boolean;     // the Yes/No answer: true is Yes
  confidence?: Confidence;
  /** A workload question's answer text (Yes only). */
  workloadAnswer?: string;
  severityTier?: string;
  supportingFindingId?: string;
  supportingEvidence?: string;
  providerAnswers?: Record<string, string>;
  providerTiers?: ProviderTierWire[];
}

/** The user's priority for each driver, by driver id (the ids in drivers.json; the API checks them). */
export type DriverPriorities = Record<string, number>;

/** The body of POST /api/v1/analyses. */
export interface AnalysisRequestWire {
  workload_context: WorkloadContextWire;
  question_responses: QuestionResponseWire[];
  driver_priorities: DriverPriorities;
}

/** A reviewed (question, factor) contribution sent to recompute. */
export interface FactorContributionWire {
  question_id: string;
  factor_id: string;
  tier: 'Large' | 'Medium' | 'Small';
  value: number;
  /** The rationale from the Review & Adjust box: why the impact exists. */
  rationale?: string;
  /** Why the analysis linked this pair, carried through unchanged with an "ai" value. */
  link_rationale?: string;
  /** "ai" carries an untouched analysis AI value through recompute; "user" is a change; "not_linked" carries an
   *  untouched candidate the analysis found no plausible link for (impact 0). */
  source?: 'ai' | 'user' | 'not_linked';
}

/** Why the analysis linked, or did not link, one Yes answer to a requirement (src/engine/requirement_critique). */
export interface RequirementLinkAssessmentWire {
  linked: boolean;
  reason: string;
  decided_by: 'link' | 'critique' | 'check';
}

/** A reviewed requirement difficulty assessment sent to recompute. */
export interface RequirementAssessmentWire {
  requirement_id: string;
  applicable: boolean;
  difficulty_level: number;
  difficulty_tier?: 'Large' | 'Medium' | 'Small' | null;
  informing_questions: string[];
  activated_drivers: Record<string, string>;
  notes?: string;
  /** Per linked question: the accepted tier, score and rationale, and which links are unvalidated.
   *  Recompute carries them into its result, so a later Review & Adjust seeds from real values. */
  informing_question_tiers?: Record<string, Tier>;
  informing_question_scores?: Record<string, number>;
  informing_question_rationales?: Record<string, string>;
  /** The AI's evidence for each link it made (the user's words it quoted, the criterion met). */
  informing_question_quotes?: Record<string, string>;
  informing_question_conditions?: Record<string, string>;
  informing_question_unvalidated?: string[];
  /** The analysis's judgement of each Yes answer for this requirement (linked or not); carried unchanged. */
  link_assessments?: Record<string, RequirementLinkAssessmentWire>;
  /** "user" when the user changed this requirement in Review & Adjust. */
  source?: 'user';
}

/** The body of POST /api/v1/recompute: the analysis inputs plus the user's reviewed numbers. */
export interface RecomputeRequestWire {
  workload_context: WorkloadContextWire;
  question_responses: QuestionResponseWire[];
  driver_priorities: DriverPriorities;
  factor_contributions: FactorContributionWire[];
  requirement_assessments: RequirementAssessmentWire[];
  /** Gravity scores the user changed, plus the untouched AI scores from the analysis. */
  gravity_scores?: GravityScoreWire[];
  /** The review result's run record, echoed back unchanged. */
  run_record: import("./index").RunRecord;
}

/** A user-reviewed score for one (question, named provider) gravity link. */
export interface GravityScoreWire {
  question_id: string;
  provider: string;
  tier?: Tier | null;
  score: number;
  rationale?: string;
  /** "ai" carries an untouched analysis AI score through recompute; "user" is a change. */
  source?: 'ai' | 'user';
}

/** The 202 response of POST /api/v1/analyses when the analysis runs as a job. */
export interface AnalysisSubmitResponse {
  job_id: string;
  status: 'pending';
}

/** Why an AI stage could not produce a usable result (src/engine/ai_failure.py). */
export type AiFailureKind = 'transport' | 'content' | 'config';

/** One reason an AI stage failed. */
export interface AiFailureCause {
  stage: string;
  code: string;
  kind: AiFailureKind;
  detail?: string;
  items?: string[];
  /** User-facing text for the code. */
  message: string;
}

/** An analysis or answer check that failed. No substitute numbers are produced. */
export interface AiFailure {
  kind: AiFailureKind;
  summary: string;
  causes: AiFailureCause[];
}

/** The response of GET /api/v1/analyses/{job_id}. `deadline_in_s` is the seconds left before the server fails the job. */
export type AnalysisPollResponse =
  | { status: 'pending' | 'running'; result?: never; detail?: never; stage?: string; deadline_in_s?: number }
  | { status: 'done'; result: AnalysisResponse; detail?: never }
  | { status: 'error'; result?: never; detail?: string; failure?: AiFailure };

/** The body of POST /api/v1/answer-validations. */
export interface AnswerValidationRequest {
  question_id: string;
  priorities: DriverPriorities;
  workload_info: string;     // the workload context as a JSON string
  /** A decision answer, per provider, so Pass 1 and Pass 2 judge each provider separately. */
  provider_answers?: Record<string, string>;
  /** A workload answer's one text. */
  workload_answer?: string;
}

/** Where a follow-up question's knowledge came from. */
export interface KnowledgeAttribution {
  knowledge_source: 'organisational' | 'external' | 'general' | 'mixed';
  finding_id: string | null;
  evidence: string | null;
}

/** The answer check's verdict, with follow-up questions when the answer needs more detail. */
export interface AnswerValidationResponse {
  is_complete: boolean;
  needs_clarification: boolean;
  follow_up_questions: string[];
  knowledge_attributions?: KnowledgeAttribution[];
  enriched_notes?: string;
  ai_metadata?: AiAnalysisMetadata;
  config_provenance?: ConfigProvenance;
}

/** The configuration a result was scored with: a copy of each configuration document. */
export interface ModelConfigSnapshot {
  questions: Record<string, unknown>;
  drivers: Record<string, unknown>;
  factors: Record<string, unknown>;
  requirements: Record<string, unknown>;
  model_config: Record<string, unknown>;
  synergies?: Record<string, unknown>;
}

/** Per-question completion state, kept so a saved assessment can be continued. `validated` (shown green): the
 *  user went on with Validate & Continue and the answer passed its check or had no text to check. `skipped`
 *  (amber): the user continued without validation. `not_answered` (grey): not answered, including a "No"
 *  filled in for an unanswered question. A question with no entry counts as not_answered. */
export type QuestionCompletion = 'validated' | 'skipped' | 'not_answered';

/** A saved scenario file: the analysis inputs plus the review edits and completion state. */
export interface ScenarioFileWire {
  workload_context: WorkloadContextWire;
  question_responses: QuestionResponseWire[];
  driver_priorities: DriverPriorities;
  /** The user's Review & Adjust overrides, so a saved scenario keeps what they set. A scenario that has not
   *  been reviewed omits it. Each edit includes the AI's original (ai_tier, ai_value or ai_score, ai_linked),
   *  so "AI picked X, you set Y" can still be shown after the file is loaded again. */
  review_edits?: ReviewEditsWire;
  /** Per-question completion state, keyed by question id. It is kept apart from question_responses because
   *  the backend's analysis request rejects unknown fields; only the frontend uses it. */
  question_completion?: Record<string, QuestionCompletion>;
}

/** A single reviewed (question, factor) factor contribution, with AI original. */
export interface FactorEditWire {
  question_id: string;
  factor_id: string;
  tier: 'Large' | 'Medium' | 'Small';
  value: number;
  ai_tier: 'Large' | 'Medium' | 'Small';
  ai_value: number;
  sign: number;
  source: string;
  /** The user's rationale for this contribution, kept in the saved scenario. Omitted when there is none. */
  rationale?: string;
  /** The AI's (or authored) rationale the user saw before changing it. */
  ai_rationale: string;
  /** The answer was not validated, so the value comes from its rank-order centroid (ROC). */
  unvalidated?: boolean;
  /** How the user resolved it: accepted the ROC value as unvalidated, or set their own. */
  unvalidated_resolution?: 'unvalidated' | 'override';
}

/** A single reviewed (question, requirement) link, with AI original. */
export interface RequirementEditWire {
  question_id: string;
  requirement_id: string;
  tier: 'Large' | 'Medium' | 'Small';
  score: number;
  ai_tier: 'Large' | 'Medium' | 'Small';
  ai_score: number;
  linked: boolean;
  ai_linked: boolean;
  rationale: string;
  /** What the AI said for this link: its rationale, the user's words it quoted, and the criterion met.
   *  A link the user added omits them. */
  ai_rationale?: string;
  ai_quote?: string;
  ai_condition?: string;
  /** The answer was not validated, so the value comes from its rank-order centroid (ROC). */
  unvalidated?: boolean;
  /** How the user resolved it: accepted the ROC value as unvalidated, or set their own. */
  unvalidated_resolution?: 'unvalidated' | 'override';
}

/** The complete set of user overrides from the Review & Adjust screen. */
export interface ReviewEditsWire {
  factor_edits: FactorEditWire[];
  requirement_edits: RequirementEditWire[];
  gravity_edits: GravityEditWire[];
}

/** A single reviewed (question, named provider) gravity score, with AI original. */
export interface GravityEditWire {
  question_id: string;
  provider: string;
  tier: Tier | null;
  score: number;
  ai_tier: Tier | null;
  ai_score: number;
  rationale: string;
  /** The AI's rationale the user saw before changing it. */
  ai_rationale: string;
  /** The answer was not validated, so the value comes from its rank-order centroid (ROC). */
  unvalidated?: boolean;
  /** How the user resolved it: accepted the ROC value as unvalidated, or set their own. */
  unvalidated_resolution?: 'unvalidated' | 'override';
}

/** A saved report as written to the file: the result without its snapshot, which is kept once at the top. */
export interface ReportFileWire extends ScenarioFileWire {
  report_version: string;
  exported_at: string;
  analysis_results: Omit<AnalysisResponse, 'model_configuration'>;
  analysis_metadata?: AnalysisResponse['analysis_metadata'];
  model_configuration: ModelConfigSnapshot;
}

/** A report as read back (adapters.reportFromWire): its result carries the report's snapshot again. */
export interface UploadedReport extends ReportFileWire {
  analysis_results: AnalysisResponse;
}
