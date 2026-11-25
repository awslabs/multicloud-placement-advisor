/** The severity-tier grid table, used by pages/ReviewAdjust and ProviderGravityReview. */
import Table from '@cloudscape-design/components/table';
import type { SeverityTier } from '../api/client';

type Tier = 'Large' | 'Medium' | 'Small';

/**
 * A question's full severity-tier grid (Small, Medium, Large), shown as a compact table in Review & Adjust so
 * the user can judge a value against every tier. `selected` marks the tier the AI assessed with ◄; callers
 * omit it when no single AI-assessed tier applies (for example a No answer's tier maximum, a ROC value or the user's own value).
 * Renders nothing when there are no tiers.
 */
const TierGrid = ({ tiers, selected }: { tiers: SeverityTier[]; selected?: Tier }) => {
  if (!tiers.length) return null;
  return (
    <div style={{ marginTop: 2, fontSize: 12 }}>
      <div style={{ fontSize: 13, fontWeight: 700, marginBottom: 4 }}>Severity tiers</div>
      <Table
        variant="embedded"
        contentDensity="compact"
        wrapLines
        columnDefinitions={[
          {
            id: 'tier',
            header: 'Tier',
            width: 90,
            cell: (t: SeverityTier) => (
              <span style={{ fontSize: 12, fontWeight: 700 }}>
                {t.tier}{selected === t.tier ? ' ◄' : ''}
              </span>
            ),
          },
          {
            id: 'means',
            header: 'What it means',
            cell: (t: SeverityTier) => <span style={{ fontSize: 12 }}>{t.description}</span>,
          },
          {
            id: 'resolves',
            header: 'Resolves this tier when the answer tells you',
            cell: (t: SeverityTier) => <span style={{ fontSize: 12 }}>{t.resolves ?? ''}</span>,
          },
        ]}
        items={tiers}
      />
      {selected && <div style={{ fontSize: 11, opacity: 0.75, marginTop: 2 }}>◄ AI assessed this tier</div>}
    </div>
  );
};
export default TierGrid;
