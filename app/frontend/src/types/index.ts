/**
 * Shapes of the configuration the frontend reads and of the analysis result (`AnalysisResponse`) the backend
 * returns from POST /api/v1/analyses and POST /api/v1/recompute. Field names follow the backend's JSON.
 * Request, file and session shapes are in types/contracts.ts.
 */

/** A question from questions.json, flattened into one list (api/client getQuestions). */
export interface Question {
  id: string;
  text: string;
  shortLabel?: string;
  /** workload_context or decision_point (from questions.json). */
  category: string;
  /** The decisionPointQuestions list a decision question sits in (from questions.json). */
  group?: string;
  type: string;
  options?: string[];
  context?: string;
  examples?: string[];
}

/** A driver from drivers.json. */
export interface Driver {
  id: string;
  name: string;
  description: string;
  /** The priority scale (drivers.json priorityRange; the same for every driver). */
  priorityRange: { min: number; max: number };
}

/** What an AI stage reports about its run; other keys vary by stage. */
export interface AiAnalysisMetadata {
  component?: string;
  outcome?: string;
  degraded?: boolean;
  result_count?: number;
  [key: string]: unknown;
}

/** Which configuration produced a result: its fingerprint (`hash`, made with `algorithm`) and files. */
export interface ConfigProvenance {
  hash?: string;
  algorithm?: string;
  files?: string[];
  [key: string]: unknown;
}

/** One answer check, recorded in the browser and merged into the result's analysis metadata. */
export interface AnswerValidationEvent {
  question_id: string;
  source: 'assessment' | 'upload-review';
  outcome: 'complete' | 'clarification' | 'skipped';
  degraded: boolean;
  ai_metadata?: AiAnalysisMetadata;
  config_provenance?: ConfigProvenance;
}

export interface AnswerValidationMetadata {
  degraded: boolean;
  skipped: boolean;
  events: AnswerValidationEvent[];
}

export interface AnalysisMetadata {
  ai_status?: string;
  config_status?: string;
  status?: string;
  warnings?: string[];
  ai_metadata?: AiAnalysisMetadata;
  config_provenance?: ConfigProvenance;
  answer_validation?: AnswerValidationMetadata;
  [key: string]: unknown;
}

/** One scored link in the rank-acceptability draws (src/engine/lead_robustness.py). */
export interface LeadLink {
  question_id: string;
  short_label: string;
  scored_provider: string;
  credited_to: string[];
  inverted: boolean;
  score: number;
  tier: string | null;
  score_source: string;
  /** True when the score is drawn within its tier band (an AI score); user and ROC scores stay fixed. */
  varied: boolean;
  range_min: number;
  range_max: number;
}

/** How solid the highest-gravity provider's lead is: rank acceptability and leave-one-out. */
export interface LeadRobustness {
  draws: number;
  seed: number;
  /** Rank acceptability (0-1) at or above which a lead is firm (gravity.firm_lead_threshold). */
  threshold: number;
  /** Providers with the most gravity: one leader, several on an exact tie, none without gravity. */
  leaders: string[];
  totals: Record<string, number>;
  acceptability: Array<{ provider: string; first_draws: number; share: number }>;
  leader_share: number | null;
  firm: boolean;
  runner_up: string | null;
  links: LeadLink[];
  leave_one_out: Array<{ question_id: string; short_label: string; totals: Record<string, number>; leaders: string[]; changes_lead: boolean }>;
  /** Question ids whose removal changes the leader. */
  deciding: string[];
  /** What the draws say about providers tied on gravity as scored; null without a tie. */
  tie?: TieReading | null;
}

/** A tie read from the draws (src/engine/lead_robustness._tie_reading). */
export interface TieReading {
  /** move_together: equal in every draw; within_margin: the top share is within the margin of an equal share;
   *  lean: one comes out on top clearly more often and its scores have the most room to rise;
   *  no_cause: one comes out on top beyond the margin but its scores have no more room to rise (noise). */
  reason: 'move_together' | 'within_margin' | 'lean' | 'no_cause';
  lean: string | null;
  /** Sampling margin on a share (0-1): two standard errors of an equal share. */
  margin: number;
  /** The share (0-1) each tied provider would have if the draws split evenly. */
  equal_share: number;
  /** Average change in each tied provider's total across the draws (room to rise within its tiers). */
  expected_shift: Record<string, number>;
}

/** Each provider's share of the total gravity against an equal share. */
export interface GravitySpread {
  total: number;
  /** Percent each provider would hold if gravity were spread equally. */
  equal_share: number;
  shares: Array<{ provider: string; gravity: number; share: number; difference: number }>;
}

export interface GravitySource {
  question_id?: string;
  question_text?: string;
  short_label?: string;
  rationale?: string;
  weighted_gravity?: number;
  priority?: number;
  formula?: string;
  weighting_source?: GravityScoreSource;
  rationale_source?: 'configuration';
  requirement_ids?: string[];
  /** The score used for this link, its tier and where it came from. */
  score?: number;
  tier?: 'Large' | 'Medium' | 'Small' | null;
  score_source?: GravityScoreSource;
  score_rationale?: string;
  /** The provider the answer names (differs from the gravity target only on
   *  concentration-risk questions, where gravity goes to the other providers). */
  scored_provider?: string;
  inverted?: boolean;
  [key: string]: unknown;
}

/** user: set in Review & Adjust; ai_provider_score: the analysis AI; roc_unvalidated: ROC for an unvalidated answer. */
export type GravityScoreSource = 'user' | 'ai_provider_score' | 'roc_unvalidated';

export interface GravityDriverDetail {
  score?: number;
  driver_name?: string;
  sources?: GravitySource[];
  [key: string]: unknown;
}

export interface DifficultyProvenance {
  source: 'ai_requirement_analysis' | 'no_requirements';
  requirement_ids: string[];
}

export interface ProviderRanking {
  provider: string;
  total_score?: number;
  gravity_bonus?: number;
  gravity_score: number;
  strengths?: string[];
  considerations?: string[];
  gravity_details?: Record<string, GravityDriverDetail>;
  /** Driver-keyed risks, each naming the question it comes from (src/engine/provider_scorer._risk_record). */
  risk_sources?: DriverRiskSource[];
  [key: string]: unknown;
}

/** One driver risk for a provider. `provider` is where the risk comes from; a concentration risk also says which
    providers its gravity was credited to (`credited_to`: every other target). */
export interface DriverRiskSource {
  driver_id: string;
  driver_name: string;
  kind: 'own' | 'concentration' | 'missing_gravity';
  question_id: string;
  short_label: string;
  provider: string;
  gravity: number;
  rationale: string;
  /** The driver's configured rationale for the question (basis of the summary line). */
  config_rationale?: string;
  credited_to?: string[];
}

/** One requirement's difficulty assessment in a result. */
export interface RequirementAssessment {
  requirement_id: string;
  applicable: boolean;
  difficulty_level: number;
  notes: string;
  /** Present and "user" only when the user changed this requirement in Review & Adjust; otherwise AI-derived. */
  source?: 'user' | 'ai';
  informing_questions: string[];
  activated_drivers?: Record<string, string> | string[];
  requirement_text: string;
  affected_drivers: string[];
  difficulty_max: number;
  /** Why each Yes answer is, or is not, linked to this requirement (question id -> judgement). */
  link_assessments?: Record<string, { linked: boolean; reason: string; decided_by: 'link' | 'critique' | 'check' }>;
  field_provenance?: Partial<Record<
    'difficulty_level' | 'notes' | 'informing_questions' | 'activated_drivers' |
    'requirement_text' | 'affected_drivers' | 'difficulty_max',
    'ai_requirement_analysis' | 'configuration'
  >>;
}

export interface DriverDetail {
  name: string;
  priority: number;
  difficulty: number;
  difficulty_provenance: DifficultyProvenance;
  factor_adjustment: number;
  synergy_bonus: number;
  base_score: number;
  difficulty_divisor: number;
  difficulty_impact: number;
  driver_min: number;
  driver_max: number;
  factor_adjustment_bounds: { min: number; max: number };
  base_score_bound: {
    method: string;
    terms: { factor_id: string; name: string; ceiling: number; weight: number; reach_best: number; reach_worst: number; max_contribution: number; min_contribution: number }[];
    synergy_ceiling: number;
    max: number;
    min: number;
  };
  final_score: number;
  overall_weight: number;
  overall_weighted_contribution: number;
  contributing_factors: Record<string, {
    name: string;
    factor_score: number;
    weight: number;
    contribution: number;
    rationale: string;
  }>;
  formula: string;
}

export interface DriverAssessment {
  score: number;
  priority: number;
  difficulty: number;
  difficulty_provenance: DifficultyProvenance;
  factor_adjustment: number;
  synergy_bonus: number;
  base_score: number;
  difficulty_impact: number;
  difficulty_divisor: number;
  driver_min: number;
  driver_max: number;
}

/** The run that produced an analysis's AI values (empty fields when the runtime did not know them). */
export interface RunRecord {
  analysis_at: string;
  bedrock_model_id: string;
  app_version: string;
}

/** One Workload Readiness band (data/model_config.json readiness.bands). */
export interface ReadinessBand {
  min: number;
  category: string;
  /** The colour the UI shows for the band. */
  status: 'success' | 'warning' | 'error';
}

/** The readiness the API returns with every analysis: the score's band and every band (highest first). */
export interface ReadinessInfo {
  band: ReadinessBand;
  bands: ReadinessBand[];
}

/** An analysis result: review-stage from POST /api/v1/analyses, accepted from POST /api/v1/recompute. */
export interface AnalysisResponse {
  /** "review" comes from POST /analyses: only Review & Adjust's inputs, with the driver, readiness and provider
   *  sections empty. "accepted" comes from POST /recompute on Accept and Continue: the full calculation.
   *  Results only receives an accepted result. */
  stage: 'review' | 'accepted';
  /** Review stage: per-question, per-provider gravity, {provider: {driver_id: {score, sources}}}.
   *  The target platforms come first, then any other provider an answer named. */
  review_gravity?: Record<string, Record<string, { score?: number; sources?: any[] }>>;
  /** The readiness bands from the model configuration in use; the UI holds no thresholds of its own. */
  readiness?: ReadinessInfo;
  analysis_metadata?: AnalysisMetadata;
  ai_metadata: AiAnalysisMetadata;
  config_provenance: ConfigProvenance;
  model_configuration: import('./contracts').ModelConfigSnapshot;
  /** When the analysis ran, the Bedrock model the AI stages used and the app version; carried unchanged
   *  through Review & Adjust and Accept (backend services/run_record.py). */
  run_record: RunRecord;
  overall_score: number;
  interpretation: string;
  category: string;
  driver_assessments: Record<string, DriverAssessment>;
  factor_assessments: Record<string, any>;
  provider_gravity: {
    /** The provider with the most gravity; null when no provider has gravity or providers tie on top. */
    highest_gravity_provider: string | null;
    current_provider?: string | null;
    migration_complexity?: string | null;
    migration_complexity_details?: {
      score: number;
      alignment_score: number;
      alignment_contribution: number;
      portability_weight: number;
      current_gravity: number;
      normalized_gravity: number;
      /** Fixed maximum leaving cost (every leaving-cost question at the top score). */
      max_leaving_cost?: number;
      gravity_contribution: number;
      gravity_weight: number;
      /** One tie to the current provider per (leaving-cost question, driver): gravity = score × priority ÷ total_priority × gravity_scale. */
      leaving_cost_sources: Array<{
        question_id: string; question_text: string; short_label?: string; driver: string; driver_name?: string;
        gravity: number; score?: number; tier?: string; priority?: number;
        score_source?: string; score_rationale?: string; scored_provider?: string;
      }>;
      /** Each leaving-cost question's largest possible contribution (top score on every driver it affects); sums to max_leaving_cost. */
      leaving_cost_maximum?: Array<{ question_id: string; short_label: string; drivers: string[]; priority_sum: number; top_score: number; maximum: number }>;
      total_priority?: number;
      gravity_scale?: number;
      formula: string;
      bands: { low: string; medium: string; high: string };
    } | null;
    /** Providers tied on top (empty unless there is a tie). */
    equivalent_candidates?: string[];
    /** Largest gravity total any provider could reach from the answered gravity questions (strength index denominator). */
    gravity_max_possible?: number;
    provider_rankings?: ProviderRanking[];
    lead_robustness?: LeadRobustness;
    gravity_spread?: GravitySpread;
  };
  question_impacts: Record<string, {
    text: string;
    short_label?: string;
    answer: any;
    category: string;
    decision_type: string;
    /** Factors this answer moves (non-neutral links); the applied numbers are in factor_assessments. */
    linked_factors: string[];
    /** Factors the question is mapped to whose impact for this answer is neutral (configuration only). */
    neutral_factors: string[];
    impact_rationales: Record<string, string>;
    context: string;
  }>;
  factor_driver_weights: Record<string, {
    name: string;
    drivers: Record<string, { weight: number; driver_name: string }>;
  }>;
  driver_details: Record<string, DriverDetail>;
  driver_priorities: Record<string, number>;
  requirement_assessments?: RequirementAssessment[];
}
