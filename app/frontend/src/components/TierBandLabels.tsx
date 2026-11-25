/**
 * The band labels shown under a tier/score slider in Review & Adjust (pages/ReviewAdjust and
 * ProviderGravityReview).
 */
import type { FC } from 'react';
import type { TierBands } from '../utils/tierBands';

const range = (b: { min: number; max: number }): string => (b.min === b.max ? `${b.min}` : `${b.min}–${b.max}`);

/** The Small / Medium / Large labels under a score slider, each with its score range from `bands`. */
export const TierBandLabels: FC<{ bands: TierBands }> = ({ bands }) => (
  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11, opacity: 0.7 }}>
    <span>Small ({range(bands.Small)})</span><span>Medium ({range(bands.Medium)})</span><span>Large ({range(bands.Large)})</span>
  </div>
);

export default TierBandLabels;
