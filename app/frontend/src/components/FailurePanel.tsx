/**
 * The error panel for a failed AI step, used by pages/Assessment and pages/UploadReview. It renders the
 * `AiFailure` the backend returns (its kind and its causes per stage) with a Retry button.
 */
import type { FC, ReactNode } from 'react';
import Alert from '@cloudscape-design/components/alert';
import Box from '@cloudscape-design/components/box';
import Button from '@cloudscape-design/components/button';
import SpaceBetween from '@cloudscape-design/components/space-between';
import type { AiFailure, AiFailureCause, AiFailureKind } from '../types/contracts';

/** Plain names for the stages a cause can come from; an unknown stage is shown by its id. */
const STAGE_LABEL: Record<string, string> = {
  requirement_analysis: 'Requirement analysis',
  factor_tiering: 'Factor impacts',
  provider_scoring: 'Gravity scores',
  answer_validation: 'Answer check',
  analysis: 'Analysis',
  service: 'Service',
};

/** What retrying can do, per failure kind. The panel uses the transport text for an unknown kind. */
export const RETRY_ADVICE: Record<AiFailureKind, string> = {
  transport: 'The AI service was unavailable or slow. Retrying in a moment usually succeeds.',
  content: 'The AI response did not pass its checks. Retrying usually succeeds.',
  config: 'This is a configuration problem; retrying will not help until it is fixed. Contact the administrator.',
};

/** Items listed per cause before the rest are summarised as "+N more". */
const MAX_ITEMS_SHOWN = 6;

/**
 * Merge causes into one per (stage, cause code). A stage split into batches reports a cause per batch,
 * which would read as repetition, so the items of matching causes are merged in order without duplicates.
 * Each group keeps the message of its first cause.
 * @param causes the failure's causes
 * @returns the grouped causes
 */
export const groupCauses = (causes: AiFailureCause[]): AiFailureCause[] => {
  const groups = new Map<string, AiFailureCause>();
  for (const cause of causes) {
    const key = `${cause.stage}|${cause.code}`;
    const existing = groups.get(key);
    if (!existing) {
      groups.set(key, { ...cause, items: [...(cause.items ?? [])] });
    } else {
      existing.items = [...new Set([...(existing.items ?? []), ...(cause.items ?? [])])];
    }
  }
  return [...groups.values()];
};

interface FailurePanelProps {
  header: string;
  failure: AiFailure;
  /** Label of the retry button (e.g. "Retry analysis", "Retry check"). */
  retryLabel: string;
  onRetry: () => void;
  retrying?: boolean;
  /** Extra actions beside Retry (e.g. "Continue without validation"). */
  secondary?: ReactNode;
}

/**
 * The red panel shown when an analysis or answer check fails: what failed and why (one line per
 * cause, with up to six affected items), what retrying can do, and a Retry button. An analysis fails as a
 * whole when any AI stage fails (there are no fallback numbers), so there is no partial result to show.
 * @param props header, the failure, and the retry action
 * @returns the failure panel
 */
const FailurePanel: FC<FailurePanelProps> = ({ header, failure, retryLabel, onRetry, retrying, secondary }) => (
  <Alert
    type="error"
    header={header}
    action={(
      <SpaceBetween size="xs" direction="horizontal">
        <Button onClick={onRetry} loading={retrying} disabled={retrying}>{retryLabel}</Button>
        {secondary}
      </SpaceBetween>
    )}
  >
    <SpaceBetween size="xs">
      <ul style={{ margin: 0, paddingLeft: '20px' }} data-testid="failure-causes">
        {groupCauses(failure.causes).map((cause, index) => {
          const items = cause.items ?? [];
          const shown = items.slice(0, MAX_ITEMS_SHOWN).join(', ');
          const more = items.length > MAX_ITEMS_SHOWN ? ` +${items.length - MAX_ITEMS_SHOWN} more` : '';
          return (
            <li key={`${cause.stage}-${cause.code}-${index}`}>
              <strong>{STAGE_LABEL[cause.stage] ?? cause.stage}:</strong> {cause.message}
              {items.length > 0 && <> ({shown}{more})</>}
            </li>
          );
        })}
      </ul>
      <Box variant="small">{RETRY_ADVICE[failure.kind] ?? RETRY_ADVICE.transport}</Box>
    </SpaceBetween>
  </Alert>
);

export default FailurePanel;
