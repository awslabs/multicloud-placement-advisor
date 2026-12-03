/**
 * The "How solid is the lead?" panel on pages/Results. It draws and puts into words the `LeadRobustness` the
 * analysis returns (computed in src/engine/lead_robustness.py); nothing is recalculated here.
 */
import type { FC } from 'react';
import Box from '@cloudscape-design/components/box';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Table from '@cloudscape-design/components/table';
import InfoTip from './InfoTip';
import type { LeadRobustness } from '../types';

interface LeadSolidityProps {
  lead: LeadRobustness;
  /** Display label for a provider id (honours custom target names). */
  providerLabel: (provider: string) => string;
}

/** A share as a percentage with one decimal. */
const percent = (share: number): string => `${(share * 100).toFixed(1)}%`;
/** A number with up to one decimal and thousands separators. */
const count = (value: number): string => value.toLocaleString('en-GB', { maximumFractionDigits: 1 });
/** "A", "A and B", "A, B and C". */
const join = (items: string[]): string =>
  items.length <= 1 ? (items[0] ?? '') : `${items.slice(0, -1).join(', ')} and ${items[items.length - 1]}`;

/** Tied providers' draw shares in name order, e.g. "50.1% and 49.9%". */
const tiedShares = (lead: LeadRobustness): string =>
  join([...lead.leaders].sort().map(p => percent(lead.acceptability.find(row => row.provider === p)?.share ?? 0)));

/** The sentence for a tie: what the draws say about it. The tied providers' gravity moves together, their
 *  shares are within the sampling margin, they differ without a cause, or one leans. */
export const tieNarrative = (lead: LeadRobustness, label: (p: string) => string): string => {
  const names = join([...lead.leaders].sort().map(label));
  const tied = `${names} have exactly the same gravity as scored, so neither leads.`;
  const tie = lead.tie;
  if (!tie) return tied;
  if (tie.reason === 'move_together') {
    return `${tied} Their gravity moves together in every draw (it comes from the same answers, or from scores that do not vary), so the draws cannot separate them either.`;
  }
  if (tie.reason === 'within_margin') {
    return `${tied} Across the draws each comes out on top about equally often (${tiedShares(lead)}), within the ±${(tie.margin * 100).toFixed(1)}% sampling margin, so neither is ahead.`;
  }
  if (tie.reason === 'no_cause') {
    return `${tied} Across the draws the shares are ${tiedShares(lead)}, a little outside the ±${(tie.margin * 100).toFixed(1)}% sampling margin, but no provider's scores have more room to rise in their tiers than the others', so nothing in your answers explains the difference and neither is ahead.`;
  }
  const lean = label(tie.lean ?? '');
  const share = percent(lead.acceptability.find(row => row.provider === tie.lean)?.share ?? 0);
  return `${tied} It leans ${lean}: ${lean} comes out on top in ${share} of draws, beyond the ±${(tie.margin * 100).toFixed(1)}% sampling margin, because its scores sit lower in their tiers and so have more room to rise. This is a lean, not a lead.`;
};

/** The sentence under the bars: who leads, how often, and whether the lead is firm. */
const leadNarrative = (lead: LeadRobustness, label: (p: string) => string): string => {
  if (lead.leaders.length === 0) return 'None of your answers gives any provider gravity, so no provider leads.';
  if (lead.leaders.length > 1) return tieNarrative(lead, label);
  const leader = label(lead.leaders[0]);
  const share = percent(lead.leader_share ?? 0);
  const firmText = lead.firm
    ? `That reaches the ${percent(lead.threshold)} a firm lead needs, so the lead is firm.`
    : `That is below the ${percent(lead.threshold)} a firm lead needs, so the lead is not firm${lead.runner_up ? `: ${label(lead.runner_up)} is close behind` : ''}.`;
  return `${leader} has the most gravity in ${share} of ${count(lead.draws)} draws. ${firmText}`;
};

/** The sentence naming the answers the lead depends on. */
const decidingNarrative = (lead: LeadRobustness, label: (p: string) => string): string => {
  const rows = lead.leave_one_out.filter(row => row.changes_lead);
  if (rows.length === 0) return 'No single answer changes which provider leads.';
  return rows.map(row => {
    const without = row.leaders.length === 0 ? 'no provider has gravity'
      : row.leaders.length > 1 ? `${join(row.leaders.map(label))} tie`
        : `${label(row.leaders[0])} leads`;
    return `Without your answer to ${row.short_label}, ${without}.`;
  }).join(' ');
};

/**
 * "How solid is the lead?": rank acceptability bars against the firm-lead threshold, the answers the lead
 * depends on, and the working in "How is this calculated?": rank acceptability by Stochastic Multicriteria
 * Acceptability Analysis (SMAA), then one-at-a-time sensitivity analysis.
 */
const LeadSolidity: FC<LeadSolidityProps> = ({ lead, providerLabel }) => {
  // On a tie the tied providers come first in name order, so the bar order never suggests a leader.
  const rows = lead.leaders.length > 1
    ? [...lead.acceptability].sort((a, b) =>
      Number(lead.leaders.includes(b.provider)) - Number(lead.leaders.includes(a.provider))
      || (lead.leaders.includes(a.provider) ? a.provider.localeCompare(b.provider) : b.share - a.share))
    : lead.acceptability;
  const providers = rows.map(row => row.provider);
  const thresholdPct = lead.threshold * 100;
  const variedCount = lead.links.filter(link => link.varied).length;
  return (
    <Container header={<Header variant="h3">How solid is the lead? <InfoTip term="lead_solidity" /></Header>}>
      <SpaceBetween size="m">
        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          {rows.map(row => (
            <div key={row.provider} style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
              <span style={{ width: '50px', fontSize: '13px', fontWeight: 700 }}>{providerLabel(row.provider)}</span>
              <div style={{ flex: 1, position: 'relative', height: '16px', background: 'var(--color-border-divider-default, #e9ebed)', borderRadius: '4px' }}>
                <div style={{ position: 'absolute', left: 0, top: 0, height: '16px', borderRadius: '4px', width: `${row.share * 100}%`, background: row.share >= lead.threshold ? '#6ee7b7' : '#9ba7b6' }} />
                <div style={{ position: 'absolute', left: `${thresholdPct}%`, top: '-4px', height: '24px', width: '3px', background: '#0972d3', borderRadius: '1px', zIndex: 1 }} />
              </div>
              <span style={{ width: '56px', fontSize: '13px', fontWeight: 700, textAlign: 'right' }}>{percent(row.share)}</span>
            </div>
          ))}
        </div>
        <div style={{ display: 'flex', gap: '16px', alignItems: 'center', flexWrap: 'wrap', fontSize: '12px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
            <div style={{ width: '12px', height: '12px', background: '#9ba7b6', borderRadius: '2px' }} />
            <span>Rank acceptability <InfoTip term="rank_acceptability" /></span>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
            <div style={{ width: '12px', height: '12px', background: '#6ee7b7', borderRadius: '2px' }} />
            <span>At or above the firm-lead threshold</span>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
            <div style={{ width: '3px', height: '12px', background: '#0972d3', borderRadius: '1px' }} />
            <span>Firm-lead threshold ({percent(lead.threshold)}) <InfoTip term="firm_lead_threshold" /></span>
          </div>
        </div>
        <Box variant="p">
          {leadNarrative(lead, providerLabel)}
          {lead.leaders.length === 1 && <> {decidingNarrative(lead, providerLabel)}</>}
        </Box>

        <ExpandableSection headerText="How is this calculated?">
          <SpaceBetween size="m">
            <div>
              <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Stochastic Multicriteria Acceptability Analysis <InfoTip term="smaa_method" /></div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                We use Stochastic Multicriteria Acceptability Analysis (SMAA) to test how much the lead depends on the exact scores the AI gave.
                The method works by treating each AI score as uncertain within the tier it was validated in, drawing every score at random from
                its tier many times, recomputing each provider's gravity with the same weights each time, and counting how often each provider
                has the most gravity. That share is the provider's rank acceptability <InfoTip term="rank_acceptability" />:
              </div>
              <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                <div>score in each draw = a random value from the tier's minimum to its maximum</div>
                <div>gravity = score × weight × scale <em style={{ opacity: 0.7 }}>(the same weights as Provider Gravity)</em></div>
                <div>Rank Acceptability = draws in which the provider has the most gravity ÷ all draws</div>
              </div>
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Score Ranges <InfoTip term="score_range" /></div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                Each AI score can take any value in its tier; a score you set and a ROC score stay fixed ({variedCount} of {lead.links.length} scores vary).
              </div>
              <Table
                variant="embedded"
                columnDefinitions={[
                  { id: 'question', header: 'Question', cell: (item) => item.short_label || item.question_id },
                  { id: 'scored', header: 'Provider scored', cell: (item) => providerLabel(item.scored_provider) },
                  { id: 'credited', header: 'Gravity to', cell: (item) => item.credited_to.map(providerLabel).join(', ') },
                  { id: 'score', header: 'Score', cell: (item) => `${item.score}${item.tier ? ` (${item.tier})` : ''}` },
                  { id: 'range', header: 'Range in draws', cell: (item) => (item.varied ? `${item.range_min} to ${item.range_max}` : `fixed at ${item.score}`) },
                ]}
                items={lead.links}
              />
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Simulated Draws</div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                Every score is drawn {count(lead.draws)} times from its range, with a seed taken from the workload's name so the same workload always gives the same result,
                and each draw counts for the provider with the most gravity (shared equally on a tie).
              </div>
              <Table
                variant="embedded"
                columnDefinitions={[
                  { id: 'provider', header: 'Provider', cell: (item) => providerLabel(item.provider) },
                  { id: 'gravity', header: 'Gravity (as scored)', cell: (item) => (lead.totals[item.provider] ?? 0).toFixed(1) },
                  { id: 'draws', header: 'Draws with the most gravity', cell: (item) => count(item.first_draws) },
                ]}
                items={lead.acceptability}
              />
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Rank Acceptability</div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                Divide each provider's draws by all draws, and compare the leader with the firm-lead threshold <InfoTip term="firm_lead_threshold" />.
              </div>
              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                {lead.acceptability.map(row => (
                  <div key={row.provider}>{providerLabel(row.provider)}: {count(row.first_draws)} ÷ {count(lead.draws)} = {percent(row.share)}</div>
                ))}
                <div style={{ fontWeight: 700, marginTop: 4 }}>{leadNarrative(lead, providerLabel)}</div>
              </div>
            </div>

            {lead.leaders.length === 1 && (
              <div>
                <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>
                  4. Deciding Answers: One-at-a-Time Sensitivity Analysis <InfoTip term="one_at_a_time_sensitivity" />
                </div>
                <div style={{ fontSize: '13px', marginBottom: 8 }}>
                  We use One-at-a-Time Sensitivity Analysis to find the answers the lead depends on. The method works by removing one answer at a
                  time, recomputing every provider's gravity without it, and checking whether a different provider then has the most gravity:
                </div>
                <div style={{ fontSize: '13px', paddingLeft: 8, marginBottom: 8 }}>
                  <div>Provider Total without an answer = Provider Total − that answer's gravity points</div>
                </div>
                <Table
                  variant="embedded"
                  columnDefinitions={[
                    { id: 'question', header: 'Answer removed', cell: (item) => item.short_label || item.question_id },
                    ...providers.map(provider => ({
                      id: `p-${provider}`,
                      header: providerLabel(provider),
                      cell: (item: LeadRobustness['leave_one_out'][number]) => (item.totals[provider] ?? 0).toFixed(1),
                    })),
                    { id: 'leader', header: 'Most gravity without it', cell: (item) => (item.leaders.length ? item.leaders.map(providerLabel).join(' and ') : 'None') },
                    { id: 'changes', header: 'Lead changes?', cell: (item) => (item.changes_lead ? 'Yes' : 'No') },
                  ]}
                  items={lead.leave_one_out}
                />
                <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8, marginTop: 8, fontWeight: 700 }}>
                  {decidingNarrative(lead, providerLabel)}
                </div>
              </div>
            )}
          </SpaceBetween>
        </ExpandableSection>
      </SpaceBetween>
    </Container>
  );
};

export default LeadSolidity;
