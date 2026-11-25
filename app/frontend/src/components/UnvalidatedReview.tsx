/**
 * The ⚠ note shown on an unvalidated value in Review & Adjust (used by ProviderGravityReview). The rules for
 * when a value is unvalidated and how it is resolved live in utils/unvalidated.
 */
import type { FC } from 'react';
import Box from '@cloudscape-design/components/box';
import SpaceBetween from '@cloudscape-design/components/space-between';
import StatusIndicator from '@cloudscape-design/components/status-indicator';
import { UNVALIDATED_MARK, type UnvalidatedResolution } from '../utils/unvalidated';

interface UnvalidatedReviewProps {
  /** What is being reviewed, e.g. "gravity score", "factor contribution", "requirement". */
  thing: string;
  resolution: UnvalidatedResolution | undefined;
}

/**
 * The note an unvalidated (ROC-scored) value shows in Review & Adjust, plus its status once resolved. There is
 * no per-item accept: changing the tier/score or the rationale makes it the user's own value, and the
 * section's accept button accepts any that are left as unvalidated.
 * @param props what is reviewed and how it has been resolved so far
 * @returns the note and the item's status
 */
const UnvalidatedReview: FC<UnvalidatedReviewProps> = ({ thing, resolution }) => (
  <div className="unvalidated-review" data-testid="unvalidated-review">
    <SpaceBetween size="xs">
      <Box variant="small">
        <strong>{UNVALIDATED_MARK} Not validated.</strong> This answer did not complete validation, so its tier and
        score were calculated by ROC from the authored tier examples. Change the tier, score or rationale to use your
        own value, or accept the section as unvalidated to keep the calculated value.
      </Box>
      {resolution === 'unvalidated' && <StatusIndicator type="warning">Accepted unvalidated {thing}</StatusIndicator>}
      {resolution === 'override' && <StatusIndicator type="success">Your {thing}</StatusIndicator>}
    </SpaceBetween>
  </div>
);

export default UnvalidatedReview;
