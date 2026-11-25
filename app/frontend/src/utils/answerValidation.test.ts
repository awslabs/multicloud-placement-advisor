/* Tests the answer validation record: events, degradation flags, the session copy and the merge into a result. */
import { beforeEach, describe, expect, it } from 'vitest';
import { MODEL_CONFIGURATION } from './__fixtures__/modelConfiguration';
import type { AnalysisResponse } from '../types';
import {
  ANSWER_VALIDATION_SESSION_KEY,
  createAnswerValidationEvent,
  mergeAnswerValidationMetadata,
  recordAnswerValidationEvent,
} from './answerValidation';

const result = (): AnalysisResponse => ({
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
    highest_gravity_provider: 'aws',
  },
  question_impacts: {},
  factor_driver_weights: {},
  driver_details: {},
  driver_priorities: {},
});

beforeEach(() => sessionStorage.clear());

describe('answer validation metadata', () => {
  it('accumulates Assessment and UploadReview metadata in session order', () => {
    recordAnswerValidationEvent(createAnswerValidationEvent('Q1', 'assessment', 'complete', {
      ai_metadata: { outcome: 'success' },
      config_provenance: { source: 'repository' },
    }));
    const metadata = recordAnswerValidationEvent(createAnswerValidationEvent('Q2', 'upload-review', 'clarification', {
      ai_metadata: { outcome: 'success', degraded: true },
    }));

    expect(metadata).toMatchObject({
      degraded: true,
      skipped: false,
      events: [
        { question_id: 'Q1', source: 'assessment', outcome: 'complete', degraded: false },
        { question_id: 'Q2', source: 'upload-review', outcome: 'clarification', degraded: true },
      ],
    });
    expect(JSON.parse(sessionStorage.getItem(ANSWER_VALIDATION_SESSION_KEY) ?? '{}')).toEqual(metadata);
  });

  it('records skips without falsely classifying them as degraded', () => {
    const metadata = recordAnswerValidationEvent(
      createAnswerValidationEvent('Q1', 'assessment', 'skipped'),
    );
    expect(metadata).toMatchObject({ degraded: false, skipped: true });
  });

  it('attaches accumulated provenance to result metadata without raw errors', () => {
    recordAnswerValidationEvent(createAnswerValidationEvent('Q1', 'upload-review', 'complete', {
      ai_metadata: { degraded: true },
    }));

    const merged = mergeAnswerValidationMetadata(result());
    expect(merged.analysis_metadata?.answer_validation).toMatchObject({ degraded: true });
    expect(JSON.stringify(merged.analysis_metadata?.answer_validation)).not.toMatch(/stack|exception|raw_error/i);
  });
});
