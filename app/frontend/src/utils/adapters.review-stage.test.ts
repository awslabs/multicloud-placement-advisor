/**
 * Tests that analysisResponseFromWire accepts a review-stage analysis response and enforces the stage rules.
 * The fixture is a real backend response (run_analysis, serialised as the API sends it). A review-stage result
 * carries nothing calculated (overall_score is null), so the validator must not require a full result for it.
 */
import { describe, expect, it } from 'vitest';
import { analysisResponseFromWire } from './adapters';
import reviewResponse from './__fixtures__/review-stage-response.json';
import { MODEL_CONFIGURATION } from './__fixtures__/modelConfiguration';

/** The fixture holds the response without its configuration snapshot; the API always sends one. */
const reviewStage = { ...reviewResponse, model_configuration: MODEL_CONFIGURATION };

describe('analysisResponseFromWire, review stage', () => {
  it('accepts a real review-stage response with nothing calculated', () => {
    const result = analysisResponseFromWire(reviewStage);
    expect(result.stage).toBe('review');
    expect(result.overall_score).toBeNull();
    expect(Object.keys(result.review_gravity ?? {})).toEqual(['azure', 'gcp']);
    expect((result.requirement_assessments ?? []).length).toBe(17);
  });

  it('requires a full result when the stage is accepted, and a stage on every result', () => {
    expect(() => analysisResponseFromWire({ ...reviewStage, stage: 'accepted' })).toThrow(/overall_score/);
    const { stage: _stage, ...noStage } = reviewStage;
    expect(() => analysisResponseFromWire(noStage)).toThrow(/stage must be/);
  });

  it('rejects an unknown stage and a review result without its gravity', () => {
    expect(() => analysisResponseFromWire({ ...reviewStage, stage: 'draft' })).toThrow(/stage/);
    const { review_gravity: _gravity, ...noGravity } = reviewStage;
    expect(() => analysisResponseFromWire(noGravity)).toThrow(/review_gravity/);
  });
});
