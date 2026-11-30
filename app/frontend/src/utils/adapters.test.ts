/* Tests the wire adapters: scenario and report validation, review edits (including unvalidated fields), analysis
   result validation and provider labels. Fixtures are built inline; no network. */
import { describe, expect, it } from 'vitest';
import type { AnalysisResponse } from '../types';
import {
  analysisResponseFromWire,
  resolveProviderLabel,
  getExportedAnalysisMetadata,
  questionResponsesFromStored,
  reportFromWire,
  scenarioFromWire,
  scenarioToInternal,
  workloadContextToWire,
} from './adapters';
import { MODEL_CONFIGURATION } from './__fixtures__/modelConfiguration';

const priorities = { DRV001: 1, DRV002: 2, DRV003: 3, DRV004: 4, DRV005: 5 };

/** A name for every provider the scenarios below select (only the selected ones are kept). */
const SCENARIO_LABELS = {
  aws: 'AWS', azure: 'Azure', gcp: 'GCP', 'oracle-cloud-infrastructure': 'Oracle Cloud Infrastructure',
  'oracle-cloud': 'Oracle Cloud', 'on-premises': 'On-Premises', none: 'Not Deployed',
};

const scenario = (targets: unknown = [
  'Azure',
  'Oracle Cloud Infrastructure',
  'AWS',
]) => ({
  workload_context: {
    name: 'payments',
    description: 'critical',
    current_provider: 'AWS',
    target_platforms: targets,
    operating_model: 'single',
    provider_labels: SCENARIO_LABELS,
  },
  question_responses: [
    { question_id: 'WCQ001', answer: true, confidence: 'low', workload_answer: '  preserve exactly  ' },
    { question_id: 'false', answer: false, confidence: 'medium' },
    { question_id: 'true', answer: true, confidence: 'high' },
  ],
  driver_priorities: priorities,
});

const analysisResult = (metadata?: AnalysisResponse['analysis_metadata']): AnalysisResponse => ({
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
    highest_gravity_provider: 'azure',
    provider_rankings: [],
  },
  question_impacts: {},
  factor_driver_weights: {},
  driver_details: {},
  driver_priorities: priorities,
  ...(metadata ? { analysis_metadata: metadata } : {}),
});

describe('scenario and report adapters', () => {
  it.each([
    undefined,
    null,
    [],
    ['aws'],
    ['AWS', 'aws'],
    ['aws', 'gcp', 'aws'],
    ['aws', '!!!'],
  ])(
    'rejects invalid scenario targets: %j',
    targets => {
      const input = scenario(targets);
      if (targets === undefined) delete (input.workload_context as Record<string, unknown>).target_platforms;
      expect(() => scenarioFromWire(input)).toThrow(/target platform|target_platforms/i);
    },
  );

  it.each([
    undefined,
    null,
    [],
    ['gcp'],
    ['GCP', 'gcp'],
    ['gcp', '!!!'],
  ])(
    'applies the same strict target parser to reports: %j',
    targets => {
      const input = {
        report_version: '1.0',
        exported_at: '2026-01-01T00:00:00Z',
        ...scenario(targets),
        analysis_results: analysisResult(),
      };
      if (targets === undefined) delete (input.workload_context as Record<string, unknown>).target_platforms;
      expect(() => reportFromWire(input)).toThrow(/target platform|target_platforms/i);
    },
  );

  it('names the provider id that a scenario lists more than once', () => {
    expect(() => scenarioFromWire(scenario(['AWS', 'azure', 'aws']))).toThrow('target_platforms lists aws more than once.');
  });

  it('accepts any listed or typed provider as current or target, on-premises and not deployed included', () => {
    const input = scenario(['on-premises', 'none', 'oracle-cloud']);
    (input.workload_context as Record<string, unknown>).current_provider = 'oracle-cloud';
    const parsed = scenarioFromWire(input);
    expect(parsed.workload_context.target_platforms).toEqual(['on-premises', 'none', 'oracle-cloud']);
    expect(parsed.workload_context.current_provider).toBe('oracle-cloud');
  });

  it('preserves target subset order, provider ids, booleans, exact strings, and confidence', () => {
    const parsed = scenarioFromWire(scenario());
    expect(parsed.workload_context.target_platforms).toEqual([
      'azure', 'oracle-cloud-infrastructure', 'aws',
    ]);
    expect(parsed.workload_context.current_provider).toBe('aws');
    expect(workloadContextToWire({
      name: 'custom comparison',
      description: '',
      currentProvider: 'aws',
      targetPlatforms: ['AWS', 'Oracle Cloud'],
      providerLabels: { aws: 'AWS', 'oracle-cloud': 'Oracle Cloud' },
      operatingModel: 'distributed',
    }).target_platforms).toEqual(['aws', 'oracle-cloud']);

    const internal = scenarioToInternal(parsed);
    expect(workloadContextToWire(internal.workloadInfo)).toEqual(parsed.workload_context);
    expect(questionResponsesFromStored(internal.answers)).toEqual(parsed.question_responses);
  });

  it('accepts driver priorities for any driver ids, each a whole number from 1 to 10', () => {
    const custom = { PERF: 1, COST: 10 };
    expect(scenarioFromWire({ ...scenario(), driver_priorities: custom }).driver_priorities).toEqual(custom);
    expect(scenarioFromWire(scenario()).driver_priorities).toEqual(priorities);
  });

  it.each([
    [{}, /at least one driver/],
    [{ DRV001: 0 }, /DRV001 priority must be a whole number from 1 to 10/],
    [{ DRV001: 11 }, /DRV001 priority/],
    [{ DRV001: 2.5 }, /DRV001 priority/],
    [{ DRV001: '3' }, /DRV001 priority/],
    [[3], /driver_priorities object/],
    [null, /driver_priorities object/],
  ])('rejects invalid driver priorities: %j', (value, message) => {
    expect(() => scenarioFromWire({ ...scenario(), driver_priorities: value })).toThrow(message);
  });

  it('round-trips question_completion', () => {
    const completion = { WCQ001: 'validated', WCQ002: 'skipped', DPQ_G001: 'not_answered' };
    const parsed = scenarioFromWire({ ...scenario(['gcp', 'azure']), question_completion: completion });
    expect(parsed.question_completion).toEqual(completion);
  });

  it('rejects an unknown question_completion state', () => {
    expect(() => scenarioFromWire({ ...scenario(['gcp', 'azure']), question_completion: { BAD: 'nonsense' } }))
      .toThrow('question_completion.BAD must be validated, skipped or not_answered.');
  });

  it('omits question_completion when absent', () => {
    expect(scenarioFromWire(scenario(['gcp', 'azure'])).question_completion).toBeUndefined();
  });

  it('round-trips factor and requirement rationale through review_edits', () => {
    const parsed = scenarioFromWire({
      ...scenario(['gcp', 'azure']),
      review_edits: {
        factor_edits: [
          {
            question_id: 'WCQ001', factor_id: 'F001', tier: 'Large', value: 9,
            ai_tier: 'Medium', ai_value: 5, sign: 1, source: 'user',
            rationale: 'No compute lock-in; portability enables switching.', ai_rationale: 'AI said so.',
          },
          // A factor edit with no rationale must parse (rationale omitted).
          { question_id: 'WCQ002', factor_id: 'F002', tier: 'Small', value: 2, ai_tier: 'Small', ai_value: 2, sign: -1, source: 'ai',
            ai_rationale: '' },
        ],
        requirement_edits: [
          {
            question_id: 'WCQ003', requirement_id: 'REQ001', tier: 'Large', score: 8,
            ai_tier: 'Large', ai_score: 8, linked: true, ai_linked: true,
            rationale: 'Data-residency constraint drives this requirement.',
          },
        ],
        gravity_edits: [],
      },
    });
    const fe = parsed.review_edits?.factor_edits ?? [];
    expect(fe.find(f => f.question_id === 'WCQ001')?.rationale)
      .toBe('No compute lock-in; portability enables switching.');
    expect(fe.find(f => f.question_id === 'WCQ002')?.rationale).toBeUndefined();
    expect(parsed.review_edits?.requirement_edits?.[0]?.rationale)
      .toBe('Data-residency constraint drives this requirement.');
  });

  it('merges top-level report metadata without discarding nested metadata', () => {
    const report = reportFromWire({
      report_version: '1.0',
      exported_at: '2026-01-01T00:00:00Z',
      ...scenario(['gcp', 'azure']),
      analysis_metadata: {
        answer_validation: { degraded: true, skipped: false, events: [] },
        top_level: 'kept',
      },
      analysis_results: analysisResult({ nested: 'wins', top_level: 'nested-value' }),
      model_configuration: MODEL_CONFIGURATION,
    });

    expect(report.analysis_results.analysis_metadata).toMatchObject({
      answer_validation: { degraded: true },
      top_level: 'nested-value',
      nested: 'wins',
    });
    expect(getExportedAnalysisMetadata(report.analysis_results)).toEqual({
      ...report.analysis_results.analysis_metadata,
      ai_metadata: report.analysis_results.ai_metadata,
      config_provenance: report.analysis_results.config_provenance,
    });
  });
});

describe('unvalidated review values', () => {
  it('round-trips the unvalidated fields of review edits', () => {
    const parsed = scenarioFromWire({
      ...scenario(['gcp', 'azure']),
      review_edits: {
        factor_edits: [{ question_id: 'DPQ_G001', factor_id: 'F005', tier: 'Medium', value: 5, ai_tier: 'Medium', ai_value: 5,
          sign: 1, source: 'roc_unvalidated', ai_rationale: '', unvalidated: true, unvalidated_resolution: 'unvalidated' }],
        requirement_edits: [{ question_id: 'DPQ_C001', requirement_id: 'REQ001', tier: 'Small', score: 3, ai_tier: 'Small',
          ai_score: 3, linked: true, ai_linked: true, rationale: '', unvalidated: true }],
        gravity_edits: [{ question_id: 'DPQ_G002', provider: 'aws', tier: 'Large', score: 8, ai_tier: 'Medium', ai_score: 6,
          rationale: 'Mine', ai_rationale: 'AI', unvalidated: true, unvalidated_resolution: 'override' }],
      },
    });
    const edits = parsed.review_edits;
    expect(edits?.factor_edits[0]).toMatchObject({ unvalidated: true, unvalidated_resolution: 'unvalidated' });
    expect(edits?.requirement_edits[0].unvalidated).toBe(true);
    expect(edits?.requirement_edits[0].unvalidated_resolution).toBeUndefined();
    expect(edits?.gravity_edits?.[0]).toMatchObject({ unvalidated: true, unvalidated_resolution: 'override' });
  });

  it('rejects an unknown unvalidated resolution', () => {
    expect(() => scenarioFromWire({
      ...scenario(['gcp', 'azure']),
      review_edits: {
        factor_edits: [],
        requirement_edits: [{ question_id: 'DPQ_C001', requirement_id: 'REQ001', tier: 'Small', score: 3, ai_tier: 'Small',
          ai_score: 3, linked: true, ai_linked: true, rationale: '', unvalidated: true, unvalidated_resolution: 'bogus' }],
        gravity_edits: [],
      },
    })).toThrow('review_edits.requirement_edits[0].unvalidated_resolution must be "unvalidated" or "override".');
  });
});


describe('analysis response validation', () => {
  it('rejects malformed required and render-critical result fields', () => {
    expect(() => analysisResponseFromWire({ stage: 'accepted' })).toThrow(/overall_score/);
    expect(() => analysisResponseFromWire({
      ...analysisResult(),
      factor_assessments: { F001: { score: 'not-a-number' } },
    })).toThrow(/factor_assessments\.F001\.score/);
    expect(() => reportFromWire({
      report_version: '1.0',
      exported_at: '2026-01-01T00:00:00Z',
      ...scenario(['gcp', 'azure']),
      analysis_results: { stage: 'accepted' },
      model_configuration: MODEL_CONFIGURATION,
    })).toThrow(/overall_score/);
  });

  it('accepts a tie (no highest provider) and keeps lead robustness and gravity spread', () => {
    const tied = analysisResponseFromWire({
      ...analysisResult(),
      provider_gravity: {
        highest_gravity_provider: null,
        equivalent_candidates: ['aws', 'gcp'],
        provider_rankings: [{ provider: 'aws', gravity_score: 5 }, { provider: 'gcp', gravity_score: 5 }],
        lead_robustness: { leaders: ['aws', 'gcp'], threshold: 0.9, acceptability: [] },
        gravity_spread: { total: 10, equal_share: 50, shares: [] },
      },
    });
    expect(tied.provider_gravity.highest_gravity_provider).toBeNull();
    expect(tied.provider_gravity.equivalent_candidates).toEqual(['aws', 'gcp']);
    expect(tied.provider_gravity.lead_robustness?.threshold).toBe(0.9);
    expect(tied.provider_gravity.gravity_spread?.equal_share).toBe(50);
  });

  it('rejects a result without provider gravity or with malformed lead robustness', () => {
    const { provider_gravity: _omitted, ...withoutGravity } = analysisResult();
    expect(() => analysisResponseFromWire(withoutGravity)).toThrow(/provider_gravity/);
    expect(() => analysisResponseFromWire({
      ...analysisResult(),
      provider_gravity: { ...analysisResult().provider_gravity, lead_robustness: { leaders: 'aws', threshold: 0.9, acceptability: [] } },
    })).toThrow(/lead_robustness.leaders/);
  });

  it('preserves the complete model snapshot in report 1.x', () => {
    const modelConfiguration = MODEL_CONFIGURATION;
    const report = reportFromWire({
      report_version: '1.7',
      exported_at: '2026-01-01T00:00:00Z',
      ...scenario(['gcp', 'azure']),
      analysis_results: analysisResult(),
      model_configuration: modelConfiguration,
    });
    expect(report.analysis_results.model_configuration).toEqual(modelConfiguration);
    expect(report.model_configuration).toEqual(modelConfiguration);
  });
});


describe('strict supplied workflow metadata and config snapshot', () => {
  it.each([
    ['current_provider', '!!!'],
    ['operating_model', 'invalid-model'],
  ])('rejects invalid supplied workload %s', (fieldName, invalidValue) => {
    const input = scenario(['gcp', 'azure']);
    (input.workload_context as Record<string, unknown>)[fieldName] = invalidValue;
    expect(() => scenarioFromWire(input)).toThrow(new RegExp(fieldName, 'i'));
  });

  it('rejects invalid supplied confidence, report metadata, dates, and model snapshots', () => {
    const invalidConfidence = scenario(['gcp', 'azure']);
    invalidConfidence.question_responses[0].confidence = 'unknown';
    expect(() => scenarioFromWire(invalidConfidence)).toThrow(/confidence/i);

    const baseReport = {
      report_version: '1.0',
      exported_at: '2026-01-01T00:00:00Z',
      ...scenario(['gcp', 'azure']),
      analysis_results: analysisResult(),
      model_configuration: MODEL_CONFIGURATION,
    };
    expect(() => reportFromWire({ ...baseReport, exported_at: 'not-a-date' })).toThrow(/exported_at/);
    expect(() => reportFromWire({ ...baseReport, analysis_metadata: [] })).toThrow(/analysis_metadata/);
    expect(() => reportFromWire({ ...baseReport, model_configuration: { unrelated: true } }))
      .toThrow(/model_configuration/);
  });

  it('rejects a report whose model configuration is not a full snapshot', () => {
    expect(() => reportFromWire({
      report_version: '1.0',
      exported_at: '2026-01-01T00:00:00Z',
      ...scenario(['gcp', 'azure']),
      analysis_results: analysisResult(),
      model_configuration: { gravity: { scale: 100 } },
    })).toThrow('model_configuration is not a full configuration snapshot.');
  });
});
describe('resolveProviderLabel (custom "Other" target display names)', () => {
  const labels = { 'oracle-cloud-infrastructure': 'Oracle Cloud Infrastructure', 'ibm-cloud': 'IBM Cloud' };

  it('returns the user-typed name for a custom target id', () => {
    expect(resolveProviderLabel('oracle-cloud-infrastructure', labels)).toBe('Oracle Cloud Infrastructure');
    expect(resolveProviderLabel('ibm-cloud', labels)).toBe('IBM Cloud');
  });

  it('resolves even when passed a non-normalized form of the id', () => {
    expect(resolveProviderLabel('Oracle Cloud Infrastructure', labels)).toBe('Oracle Cloud Infrastructure');
  });

  it('shows the id when the map has no name for it (every selected provider has one)', () => {
    expect(resolveProviderLabel('aws', labels)).toBe('aws');
    expect(resolveProviderLabel('some-other-id')).toBe('some-other-id');
  });

  it('is safe with no label map', () => {
    expect(resolveProviderLabel('gcp')).toBe('gcp');
    expect(resolveProviderLabel('gcp', null)).toBe('gcp');
  });
});
