/**
 * Tests for seedGravityEdits (pure function, no rendering). Review & Adjust seeds its gravity edits from the
 * review-stage result's review_gravity, or, when a user returns to Review & Adjust from Results, from the
 * accepted result's provider rankings (its review_gravity is empty). Without them, Accept would send no AI
 * gravity scores and the recompute would fail, because a validated link with no AI score is an error.
 */
import { describe, expect, it } from 'vitest';
import type { AnalysisResponse } from '../types';
import { seedGravityEdits } from './ProviderGravityReview';

const source = { question_id: 'DPQ_G001', score: 8, tier: 'Large', score_source: 'ai', score_rationale: 'lake on S3' };

describe('seedGravityEdits', () => {
  it('reads a review-stage result from review_gravity', () => {
    const result = { review_gravity: { aws: { DRV001: { sources: [source] } } } } as unknown as AnalysisResponse;
    expect(seedGravityEdits(result)['DPQ_G001|aws']).toMatchObject({ score: 8, aiScore: 8, aiSource: 'ai' });
  });

  it('reads an accepted result from its provider rankings when review_gravity is empty', () => {
    const result = {
      review_gravity: {},
      provider_gravity: { provider_rankings: [{ provider: 'aws', gravity_details: { DRV001: { sources: [source] } } }] },
    } as unknown as AnalysisResponse;
    expect(seedGravityEdits(result)['DPQ_G001|aws']).toMatchObject({ score: 8, aiScore: 8, aiSource: 'ai' });
  });
});
