/**
 * The "How is gravity spread?" panel on pages/Results. It draws the `GravitySpread` the analysis returns
 * (each provider's share of the total gravity); nothing is recalculated here.
 */
import type { FC } from 'react';
import Box from '@cloudscape-design/components/box';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Table from '@cloudscape-design/components/table';
import InfoTip from './InfoTip';
import type { GravitySpread } from '../types';

interface GravitySpreadViewProps {
  spread: GravitySpread;
  /** Display label for a provider id (honours custom target names). */
  providerLabel: (provider: string) => string;
}

/** A number with one decimal place and an explicit + or − sign. */
const signed = (value: number): string => `${value >= 0 ? '+' : '−'}${Math.abs(value).toFixed(1)}`;

/**
 * "How is gravity spread?": a bar per provider comparing its share of the total gravity with an equal
 * share, and a "How is this calculated?" section showing the Percentage Share working.
 */
const GravitySpreadView: FC<GravitySpreadViewProps> = ({ spread, providerLabel }) => {
  const top = spread.shares[0];
  const topRows = top ? spread.shares.filter(row => row.share === top.share) : [];
  const scaleMax = Math.max(...spread.shares.map(row => row.share), spread.equal_share, 1);
  const equalPct = (spread.equal_share / scaleMax) * 100;
  const hasGravity = spread.total > 0;
  return (
    <Container header={<Header variant="h3">How is gravity spread? <InfoTip term="gravity_spread" /></Header>}>
      <SpaceBetween size="m">
        <Box variant="p" color="text-body-secondary">
          {hasGravity
            ? <>Your answers created {spread.total.toFixed(1)} gravity points across all providers. Spread equally, each provider would hold {spread.equal_share.toFixed(1)}% <InfoTip term="equal_share" />.</>
            : 'None of your answers gives any provider gravity.'}
        </Box>

        {hasGravity && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            {spread.shares.map(row => {
              const isAbove = row.difference >= 0;
              const barPct = (row.share / scaleMax) * 100;
              const deviationPct = (Math.abs(row.difference) / scaleMax) * 100;
              return (
                <div key={row.provider}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                    <span style={{ width: '50px', fontSize: '13px', fontWeight: 700 }}>{providerLabel(row.provider)}</span>
                    <div style={{ flex: 1, position: 'relative', height: '16px', background: 'var(--color-border-divider-default, #e9ebed)', borderRadius: '4px' }}>
                      {isAbove ? (
                        <>
                          <div style={{ position: 'absolute', left: 0, top: 0, height: '16px', borderRadius: '4px 0 0 4px', width: `${equalPct}%`, background: '#9ba7b6' }} />
                          <div style={{ position: 'absolute', left: `${equalPct}%`, top: 0, height: '16px', borderRadius: '0 4px 4px 0', width: `${deviationPct}%`, background: '#6ee7b7' }} />
                        </>
                      ) : (
                        <>
                          <div style={{ position: 'absolute', left: 0, top: 0, height: '16px', borderRadius: '4px 0 0 4px', width: `${barPct}%`, background: '#9ba7b6' }} />
                          <div style={{ position: 'absolute', left: `${barPct}%`, top: 0, height: '16px', width: `${deviationPct}%`, background: '#fca5a5', borderRadius: '0 4px 4px 0' }} />
                        </>
                      )}
                      <div style={{ position: 'absolute', left: `${equalPct}%`, top: '-4px', height: '24px', width: '3px', background: '#0972d3', borderRadius: '1px', zIndex: 1 }} />
                    </div>
                    <span style={{ width: '56px', fontSize: '13px', fontWeight: 700, textAlign: 'right' }}>{row.share.toFixed(1)}%</span>
                  </div>
                  <div style={{ paddingLeft: '62px', fontSize: '12px', opacity: 0.7 }}>
                    {row.gravity.toFixed(1)} points, {signed(row.difference)} points {isAbove ? 'above' : 'below'} an equal share
                  </div>
                </div>
              );
            })}
          </div>
        )}

        {hasGravity && (
          <div style={{ display: 'flex', gap: '16px', alignItems: 'center', flexWrap: 'wrap', fontSize: '12px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
              <div style={{ width: '12px', height: '12px', background: '#9ba7b6', borderRadius: '2px' }} />
              <span>Share</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
              <div style={{ width: '12px', height: '12px', background: '#6ee7b7', borderRadius: '2px' }} />
              <span>Above an equal share</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
              <div style={{ width: '12px', height: '12px', background: '#fca5a5', borderRadius: '2px' }} />
              <span>Below an equal share</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
              <div style={{ width: '3px', height: '12px', background: '#0972d3', borderRadius: '1px' }} />
              <span>Equal share ({spread.equal_share.toFixed(1)}%)</span>
            </div>
          </div>
        )}

        {hasGravity && top && (
          <ExpandableSection headerText="How is this calculated?">
            <SpaceBetween size="m">
              <div>
                <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Percentage Share <InfoTip term="percentage_share" /></div>
                <div style={{ fontSize: '13px', marginBottom: 8 }}>
                  We use the Percentage Share to show how the total gravity is divided between the providers. The method works by dividing each
                  provider's gravity by the gravity of all providers together and multiplying by 100, then comparing the result with the share
                  each provider would hold if gravity were spread equally:
                </div>
                <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                  <div>Share = Provider Total ÷ SUM(All Provider Totals) × 100</div>
                  <div>Equal Share = 100 ÷ number of providers</div>
                  <div>Difference = Share − Equal Share</div>
                </div>
              </div>

              <div>
                <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Total Gravity</div>
                <div style={{ fontSize: '13px', marginBottom: 8 }}>Add up every provider's gravity total.</div>
                <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                  <div>{spread.shares.map(row => row.gravity.toFixed(1)).join(' + ')} = {spread.total.toFixed(1)}</div>
                </div>
              </div>

              <div>
                <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Shares</div>
                <div style={{ fontSize: '13px', marginBottom: 8 }}>Divide each provider's total by the total gravity and multiply by 100.</div>
                <Table
                  variant="embedded"
                  columnDefinitions={[
                    { id: 'provider', header: 'Provider', cell: (item) => providerLabel(item.provider) },
                    { id: 'gravity', header: 'Gravity', cell: (item) => item.gravity.toFixed(1) },
                    { id: 'div', header: '÷ Total', cell: () => spread.total.toFixed(1) },
                    { id: 'share', header: '× 100 = Share', cell: (item) => `${item.share.toFixed(1)}%` },
                  ]}
                  items={spread.shares}
                />
              </div>

              <div>
                <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Against an Equal Share <InfoTip term="equal_share" /></div>
                <div style={{ fontSize: '13px', marginBottom: 8 }}>
                  Spread equally, each of the {spread.shares.length} providers would hold 100 ÷ {spread.shares.length} = {spread.equal_share.toFixed(1)}%. Subtract that from each share.
                </div>
                <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                  {spread.shares.map(row => (
                    <div key={row.provider}>{providerLabel(row.provider)}: {row.share.toFixed(1)} − {spread.equal_share.toFixed(1)} = {signed(row.difference)} points</div>
                  ))}
                  <div style={{ fontWeight: 700, marginTop: 4 }}>
                    {topRows.map(row => providerLabel(row.provider)).join(' and ')} {topRows.length > 1 ? 'hold' : 'holds'} the largest share: {top.share.toFixed(1)}% ({signed(top.difference)} points against an equal share).
                  </div>
                </div>
              </div>
            </SpaceBetween>
          </ExpandableSection>
        )}
      </SpaceBetween>
    </Container>
  );
};

export default GravitySpreadView;
