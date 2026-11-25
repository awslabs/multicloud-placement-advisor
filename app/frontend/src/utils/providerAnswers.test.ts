/* Tests the scenario adapters for per-provider answer fields, workload answers and gravity edits through upload
   and save. */
import { describe, expect, it } from 'vitest';
import {
  questionResponsesFromStored,
  scenarioFromWire,
  scenarioToInternal,
} from './adapters';

const scenario = {
  workload_context: {
    name: 'w', description: 'd', current_provider: 'aws',
    target_platforms: ['aws', 'azure', 'gcp'], operating_model: 'single',
    provider_labels: { aws: 'AWS', azure: 'Azure', gcp: 'GCP' },
  },
  driver_priorities: { DRV001: 3, DRV002: 3, DRV003: 3, DRV004: 3, DRV005: 3 },
  question_responses: [{
    question_id: 'DPQ_G001',
    answer: true,
    confidence: 'high',
    severity_tier: 'Medium',
    supporting_finding_id: 'DPQ_G001-M1',
    supporting_evidence: 'evidence',
    provider_answers: { aws: '8TB', 'on-premises': '20TB', bad: 5 },
    provider_tiers: [
      { provider: 'aws', severity_tier: 'Small', is_sufficient: true, rationale: 'r' },
      { provider: 'on-premises', severity_tier: 'Bogus' },
      'not-an-object',
    ],
  }],
  review_edits: {
    factor_edits: [],
    requirement_edits: [],
    gravity_edits: [
      { question_id: 'DPQ_G001', provider: 'aws', tier: 'Large', score: 8, ai_tier: 'Small', ai_score: 3, rationale: 'mine',
        ai_rationale: 'AI pull' },
    ],
  },
};

describe('per-provider answer fields', () => {
  it('keep answer-check and per-provider fields through upload and save', () => {
    const parsed = scenarioFromWire(scenario);
    const response = parsed.question_responses[0];
    expect(response.severity_tier).toBe('Medium');
    expect(response.supporting_finding_id).toBe('DPQ_G001-M1');
    expect(response.provider_answers).toEqual({ aws: '8TB', 'on-premises': '20TB' });
    expect(response.provider_tiers).toEqual([
      { provider: 'aws', severity_tier: 'Small', is_sufficient: true, rationale: 'r' },
      { provider: 'on-premises', severity_tier: 'None' },
    ]);

    const { answers } = scenarioToInternal(parsed);
    expect(answers.DPQ_G001.providerAnswers).toEqual({ aws: '8TB', 'on-premises': '20TB' });
    const saved = questionResponsesFromStored(answers)[0];
    expect(saved.provider_answers).toEqual({ aws: '8TB', 'on-premises': '20TB' });
    expect(saved.provider_tiers?.[0].severity_tier).toBe('Small');
    expect(saved.severity_tier).toBe('Medium');
    expect(saved.answer).toBe(true);   // the Yes/No only; the text is in provider_answers, never joined
    expect(saved.workload_answer).toBeUndefined();
  });

  it('rejects a file whose answer is text (the text belongs in the named object)', () => {
    const bad = { ...scenario, question_responses: [{ ...scenario.question_responses[0], answer: 'AWS: 8TB' }] };
    expect(() => scenarioFromWire(bad)).toThrow(/true or false/);
  });

  it('round-trips a workload answer through workload_answer', () => {
    const parsed = scenarioFromWire({ ...scenario, question_responses: [
      { question_id: 'WCQ001', answer: true, confidence: 'high', workload_answer: 'GPU-bound' }] });
    const { answers } = scenarioToInternal(parsed);
    expect(answers.WCQ001.workloadAnswer).toBe('GPU-bound');
    const saved = questionResponsesFromStored(answers)[0];
    expect(saved).toMatchObject({ question_id: 'WCQ001', answer: true, workload_answer: 'GPU-bound' });
    expect(saved.provider_answers).toBeUndefined();
  });

  it('drops provider fields when the answer is No', () => {
    const saved = questionResponsesFromStored({
      DPQ_G001: { hasDependency: false, providerAnswers: { aws: 'x' } },
    })[0];
    expect(saved.answer).toBe(false);
    expect(saved.provider_answers).toBeUndefined();
  });

  it('parses gravity edits as saved', () => {
    const parsed = scenarioFromWire(scenario);
    expect(parsed.review_edits?.gravity_edits).toEqual([
      { question_id: 'DPQ_G001', provider: 'aws', tier: 'Large', score: 8, ai_tier: 'Small', ai_score: 3, rationale: 'mine',
        ai_rationale: 'AI pull' },
    ]);
  });

  it('rejects a malformed gravity edit', () => {
    const bad = { ...scenario, review_edits: { ...scenario.review_edits,
      gravity_edits: [{ question_id: 'DPQ_G001', provider: 'azure' }] } };
    expect(() => scenarioFromWire(bad)).toThrow('review_edits.gravity_edits[0].tier must be Large, Medium or Small.');
  });
});
