/**
 * The Provider Gravity section of pages/ReviewAdjust, and the helpers that page uses to build its gravity
 * edits. seedGravityEdits turns an analysis result's gravity sources into one editable score per
 * (question, named provider); the component shows provider tiles, a question map and a score panel, and
 * reports each change through `onScore` and `onRationale`. Provider totals are recalculated here from the
 * reviewed scores; nothing is sent to the backend from this file.
 */
import { sectionKeyOf, type QuestionSection, type SectionedQuestion } from '../utils/questionSections';
import React from 'react';
import { displayProviderName } from '../utils/providerDisplay';
import { AnswerText, type AnswerSource } from './AnswerText';
import Box from '@cloudscape-design/components/box';
import SpaceBetween from '@cloudscape-design/components/space-between';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import FormField from '@cloudscape-design/components/form-field';
import Textarea from '@cloudscape-design/components/textarea';
import Badge from '@cloudscape-design/components/badge';
import TierGrid from './TierGrid';
import type { SeverityTier } from '../api/client';
import type { AnalysisResponse, GravitySource } from '../types';
import UnvalidatedReview from './UnvalidatedReview';
import {
  isOpenUnvalidated, ROC_UNVALIDATED_SOURCE, UNVALIDATED_MARK, UNVALIDATED_REVIEW_RATIONALE,
  type UnvalidatedResolution,
} from '../utils/unvalidated';

type Tier = 'Large' | 'Medium' | 'Small';
import { scoreChangeText } from '../utils/overrideLabels';
import { configuredBands, tierForGravityScore, type TierBands } from '../utils/tierBands';
import TierBandLabels from './TierBandLabels';

/** One reviewable (question, named provider) gravity score, with the AI original. */
export interface GravityEdit {
  tier: Tier | null;
  score: number;
  aiTier: Tier | null;
  aiScore: number;
  rationale: string;
  aiRationale: string;
  inverted: boolean;
  /** Where the original came from (ai_provider_score, roc_unvalidated). */
  aiSource?: string;
  /** The answer was not validated, so the score was calculated by ROC; `resolution` is the user's decision on it. */
  unvalidated?: boolean;
  resolution?: UnvalidatedResolution;
}

/** The edit-map key for a (question, provider) pair: "<question id>|<provider id>". */
export const gravityKey = (questionId: string, provider: string): string => `${questionId}|${provider}`;

export { tierForGravityScore };

type GravityByDriver = Record<string, { sources?: GravitySource[] }>;

/** [provider, gravity by driver] pairs: a review-stage result's review_gravity, else (an accepted or saved
 *  result, whose review_gravity is empty) its provider rankings. */
const gravityByProvider = (result: AnalysisResponse | null): Array<[string, GravityByDriver]> =>
  result?.review_gravity && Object.keys(result.review_gravity).length > 0
    ? Object.entries(result.review_gravity as Record<string, GravityByDriver>)
    : ((result?.provider_gravity?.provider_rankings ?? []) as Array<{ provider: string; gravity_details?: GravityByDriver }>)
      .map((ranking) => [ranking.provider, ranking.gravity_details ?? {}] as [string, GravityByDriver]);

/** Every gravity source in an analysis result, with the provider it counts for. */
export const gravitySources = (result: AnalysisResponse | null): Array<GravitySource & { target: string; driverId: string }> =>
  gravityByProvider(result)
    .flatMap(([provider, details]) => Object.entries(details)
      .flatMap(([driverId, detail]) => (detail.sources ?? [])
        .map((source) => ({ ...source, target: provider, driverId }))));

/** A source's weighted gravity with the reviewed score. The backend computes weighted = score ×
 *  (driver priority ÷ total priority) × gravity scale (src/engine/gravity_extractor.py `_add_link`), which is
 *  linear in the score, so an edited score rescales the weighted value in proportion. */
export const reviewedWeightedGravity = (
  source: GravitySource & { target: string }, edits: Record<string, GravityEdit>,
): number => {
  const weighted = source.weighted_gravity ?? 0;
  const edit = source.question_id ? edits[gravityKey(source.question_id, source.scored_provider ?? source.target)] : undefined;
  if (!edit || typeof source.score !== 'number' || source.score === 0) return weighted;
  return weighted * (edit.score / source.score);
};

/** Seed the edit map from the analysis result: one entry per (question, named provider), from its first
 *  source. An unvalidated (ROC-scored) source starts with the pre-filled unvalidated rationale. */
export const seedGravityEdits = (result: AnalysisResponse | null): Record<string, GravityEdit> => {
  const edits: Record<string, GravityEdit> = {};
  for (const source of gravitySources(result)) {
    const qid = source.question_id;
    const provider = source.scored_provider ?? source.target;
    if (!qid || typeof source.score !== 'number') continue;
    const key = gravityKey(qid, provider);
    if (edits[key]) continue;
    // A source without a tier gets one from the gravity bands the result was produced with.
    const tier = (source.tier ?? tierForGravityScore(source.score, configuredBands(result?.model_configuration).gravity)) as Tier | null;
    const aiRationale = source.score_rationale || '';
    const unvalidated = source.score_source === ROC_UNVALIDATED_SOURCE;
    edits[key] = {
      tier, score: source.score, aiTier: tier, aiScore: source.score,
      rationale: unvalidated ? UNVALIDATED_REVIEW_RATIONALE : aiRationale, aiRationale, inverted: Boolean(source.inverted),
      aiSource: source.score_source === 'user' ? undefined : source.score_source,
      ...(unvalidated ? { unvalidated } : {}),
    };
  }
  return edits;
};

/** Chip shade for a score: none at 0, strong from the start of the configured Large band, otherwise normal. */
const chipClass = (score: number | null, bands: TierBands): string => {
  if (score === null || score <= 0) return 'heatmap-chip--inactive';
  return score >= bands.Large.min ? 'heatmap-chip--strong-positive' : 'heatmap-chip--positive';
};

/** The colour of a provider's tile: positive when it has gravity, otherwise neutral. */
const tileClass = (gravity: number): string =>
  (gravity > 0 ? 'heatmap-tile--positive' : 'heatmap-tile--neutral');

/** True when the user changed the score from the AI's. */
const isChanged = (edit: GravityEdit): boolean => edit.score !== edit.aiScore;

export interface ProviderGravityReviewProps {
  current: AnalysisResponse | null;
  edits: Record<string, GravityEdit>;
  questions: Array<{ id: string; label: string } & SectionedQuestion>;
  /** The decision sections, in configured order (utils/questionSections). */
  categories: QuestionSection[];
  questionInfo: (qid: string) => { text: string; answer: AnswerSource | null };
  providerAnswer: (qid: string, provider: string) => string;
  tierGrids: Record<string, SeverityTier[]>;
  onOpenQuestion: (qid: string | null) => void;
  onScore: (qid: string, provider: string, score: number) => void;
  onRationale: (qid: string, provider: string, rationale: string) => void;
  /** The configured gravity tier bands (gravity.tier_bands). */
  bands: TierBands;
  panelStyle: React.CSSProperties;
}

/** Provider Gravity section of Review & Adjust: provider tiles, a question map (the strongest score per
 *  question, or one provider's scores once a tile is selected), and a question panel with the severity tiers,
 *  a score from 0 to the top of the configured Large band, and a rationale. Links come from the providers the
 *  answer names, so there is no Link/Unlink; a score of 0 removes a provider's gravity for that question. */
export const ProviderGravityReview: React.FC<ProviderGravityReviewProps> = (props) => {
  const { current, edits, questions, categories } = props;
  const [selProvider, setSelProvider] = React.useState<string | null>(null);
  const [openQ, setOpenQ] = React.useState<string | null>(null);

  const providers = React.useMemo(() => providerList(current, edits), [current, edits]);
  const totals = React.useMemo(() => providerTotals(current, edits), [current, edits]);

  /** Open a question's panel here and tell the page, which fetches the question's severity grid. */
  const openQuestion = (qid: string | null) => { setOpenQ(qid); props.onOpenQuestion(qid); };
  /** Select a provider, or deselect it when it is already selected, and close the open question. */
  const selectProvider = (provider: string) => {
    setSelProvider((p) => (p === provider ? null : provider));
    openQuestion(null);
  };

  /** The score a question's chip shows: the selected provider's, else the highest across providers; null when none is scored. */
  const chipScore = (qid: string): number | null => {
    if (selProvider) return edits[gravityKey(qid, selProvider)]?.score ?? null;
    const scores = providers.map((p) => edits[gravityKey(qid, p)]?.score).filter((s): s is number => typeof s === 'number');
    return scores.length ? Math.max(...scores) : null;
  };
  /** True when the question has an unvalidated score still to decide (the selected provider's, or any provider's). */
  const marked = (qid: string): boolean => (selProvider
    ? isOpenUnvalidated(edits[gravityKey(qid, selProvider)])
    : providers.some((p) => isOpenUnvalidated(edits[gravityKey(qid, p)])));
  /** True when the provider has an unvalidated score still to decide. */
  const providerMarked = (provider: string): boolean =>
    Object.entries(edits).some(([key, edit]) => key.endsWith(`|${provider}`) && isOpenUnvalidated(edit));
  /** The text of a question's chip: its score, with the tier when a provider is selected, or a dash when it is not scored. */
  const chipLabel = (qid: string, label: string): string => {
    const score = chipScore(qid);
    if (score === null) return `${label} —`;
    if (!selProvider) return `${label} ${formatScore(score)}`;
    const tier = edits[gravityKey(qid, selProvider)]?.tier;
    return score > 0 ? `${label} ${tier ?? ''} ${formatScore(score)}`.replace('  ', ' ') : `${label} 0`;
  };

  return (
    <SpaceBetween size="m">
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 12 }}>
        {providers.map((provider) => (
          <ProviderTile key={provider} provider={provider} gravity={totals[provider] ?? 0}
            selected={selProvider === provider} onSelect={() => selectProvider(provider)} marked={providerMarked(provider)} />
        ))}
      </div>
      <Box variant="h4">Question map {selProvider ? `— ${displayProviderName(selProvider)}` : '— strongest provider score per question'}</Box>
      <SpaceBetween size="m">
        {categories.map(({ label, key }) => {
          const qs = questions.filter((q) => sectionKeyOf(q) === key);
          if (qs.length === 0) return null;
          return (
            <div key={`gravity-${label}`}>
              <Box variant="h4" margin={{ bottom: 'xs' }}>{label}</Box>
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
                {qs.map((q) => {
                  const open = openQ === q.id;
                  return (
                    <button key={q.id} type="button" title={marked(q.id) ? `${q.id}: not validated - review needed` : q.id}
                      className={`heatmap-chip ${chipClass(chipScore(q.id), props.bands)}${open ? ' heatmap-chip--selected' : ''}`}
                      onClick={() => openQuestion(open ? null : q.id)}>
                      {open ? '▾ ' : '▸ '}
                      {marked(q.id) && <span className="unvalidated-mark" aria-label="not validated">{UNVALIDATED_MARK} </span>}
                      {chipLabel(q.id, q.label)}
                    </button>
                  );
                })}
              </div>
            </div>
          );
        })}
        {openQ && <QuestionPanel {...props} qid={openQ} provider={selProvider} providers={providers} />}
      </SpaceBetween>
    </SpaceBetween>
  );
};

/** A score as a whole number, or with one decimal when it is not whole. */
const formatScore = (score: number): string => (Number.isInteger(score) ? `${score}` : score.toFixed(1));

/** The providers to show: those in the result's gravity first, then any other provider with a scored link. */
const providerList = (current: AnalysisResponse | null, edits: Record<string, GravityEdit>): string[] => {
  const ranked = gravityByProvider(current).map(([provider]) => provider);
  const scored = Object.keys(edits).map((key) => key.split('|')[1]);
  return [...new Set([...ranked, ...scored])];
};

/** Each provider's total gravity with the reviewed scores, computed in the browser so the tiles follow every edit. */
export const providerTotals = (current: AnalysisResponse | null, edits: Record<string, GravityEdit> = {}): Record<string, number> => {
  const totals: Record<string, number> = {};
  for (const source of gravitySources(current)) {
    totals[source.target] = (totals[source.target] ?? 0) + reviewedWeightedGravity(source, edits);
  }
  return totals;
};

/** One provider's tile: its name and total gravity, selectable with the keyboard. */
const ProviderTile: React.FC<{ provider: string; gravity: number; selected: boolean; onSelect: () => void; marked: boolean }> = (
  { provider, gravity, selected, onSelect, marked },
) => (
  <div className={tileClass(gravity)} role="button" tabIndex={0} aria-pressed={selected}
    style={{ padding: '12px 14px', borderRadius: 8, border: selected ? '2px solid #0972d3' : '1px solid', cursor: 'pointer', position: 'relative', paddingLeft: 20 }}
    onClick={onSelect}
    onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onSelect(); } }}>
    <span style={{ position: 'absolute', top: 6, left: 8, fontSize: 16, color: '#0972d3' }}>{selected ? '▾' : '▸'}</span>
    <div style={{ fontSize: 11, opacity: 0.8 }}>Provider</div>
    <div style={{ fontWeight: 700, fontSize: 14 }}>
      {marked && <span className="unvalidated-mark" title="Has unvalidated scores to review" aria-label="Has unvalidated scores to review">{UNVALIDATED_MARK} </span>}
      {displayProviderName(provider)}
    </div>
    <div style={{ fontSize: 20, fontWeight: 700, marginTop: 4 }}>{Math.round(gravity)}</div>
  </div>
);

type PanelProps = ProviderGravityReviewProps & { qid: string; provider: string | null; providers: string[] };

/** The panel of an open question: every provider's score when none is selected, else that provider's ScorePanel. */
const QuestionPanel: React.FC<PanelProps> = (props) => {
  const { qid, provider, providers, edits, panelStyle } = props;
  const info = props.questionInfo(qid);
  const common = (<><Box>{info.text}</Box><Box variant="small"><strong>Your response:</strong> <AnswerText source={info.answer} provider={provider} /></Box></>);
  if (!provider) {
    const named = providers.filter((p) => edits[gravityKey(qid, p)]);
    return (
      <div style={panelStyle}><SpaceBetween size="xs">
        <Box variant="h4">{qid}</Box>{common}
        <Box variant="small" color="text-body-secondary">
          {named.length
            ? `This answer creates gravity for ${named.map(displayProviderName).join(', ')}. Select a provider above to review its score.`
            : 'This answer does not name a provider, so it creates no gravity.'}
        </Box>
      </SpaceBetween></div>
    );
  }
  const edit = edits[gravityKey(qid, provider)];
  if (!edit) {
    return (
      <div style={panelStyle}><SpaceBetween size="xs">
        <Box variant="h4">{qid}</Box>{common}
        <Box variant="small" color="text-body-secondary">This answer does not name {displayProviderName(provider)}, so it creates no gravity for it.</Box>
      </SpaceBetween></div>
    );
  }
  return <ScorePanel {...props} provider={provider} edit={edit} common={common} />;
};

/** The panel of one (question, provider) score: the provider's own answer, the slider, the rationale and how it was calculated. */
const ScorePanel: React.FC<PanelProps & { provider: string; edit: GravityEdit; common: React.ReactNode }> = (props) => {
  const { qid, provider, edit, panelStyle, common } = props;
  const name = displayProviderName(provider);
  const ownAnswer = props.providerAnswer(qid, provider);
  const changed = isChanged(edit);
  return (
    <div style={panelStyle}><SpaceBetween size="xs">
      <Box variant="h4">{qid} → {name}</Box>
      {common}
      {ownAnswer && <Box variant="small"><strong>Your answer for {name}:</strong> {ownAnswer}</Box>}
      {edit.inverted && <ConcentrationNote {...props} />}
      <TierGrid tiers={props.tierGrids[qid] ?? []} selected={edit.aiTier ?? undefined} />
      {edit.unvalidated && (
        <UnvalidatedReview thing="gravity score" resolution={edit.resolution} />
      )}
      {edit.aiRationale && !changed && <Box variant="small"><strong>{edit.unvalidated ? 'How it was calculated' : 'Rationale'}:</strong> {edit.aiRationale}</Box>}
      <HowCalculated {...props} />
      <div style={{ display: 'flex', alignItems: 'flex-start', gap: 24, marginTop: 4, flexWrap: 'wrap' }}>
        <ScoreSlider edit={edit} bands={props.bands} onChange={(score) => props.onScore(qid, provider, score)} />
        {(changed || edit.unvalidated) && (
          <div style={{ flex: 1, minWidth: 240 }}>
            <FormField label="Your rationale"
              description="Explain why this score applies. Saved with your assessment and shown on the analysis with a “user set” label.">
              <Textarea value={edit.rationale} rows={3}
                onChange={({ detail }) => props.onRationale(qid, provider, detail.value)}
                placeholder="e.g. Only 8TB, refreshed weekly, so moving it is a small task." />
            </FormField>
          </div>
        )}
      </div>
      {changed && (
        <Box variant="small" color="text-status-info">
          {scoreChangeText(edit)}
          {edit.score === 0 ? ' (no gravity for this provider on this question)' : ''}
        </Box>
      )}
    </SpaceBetween></div>
  );
};

/** The slider that changes a gravity score from 0 to the top of the Large band, with the tier it falls in. */
const ScoreSlider: React.FC<{ edit: GravityEdit; bands: TierBands; onChange: (score: number) => void }> = ({ edit, bands, onChange }) => (
  <div style={{ width: '25%', minWidth: 160 }}>
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 2 }}>
      <span style={{ fontSize: 13, fontWeight: 700 }}>Tier: {edit.tier ?? 'None'}</span>
      <span style={{ fontSize: 12, opacity: 0.7 }}>drag to adjust</span>
    </div>
    <input type="range" min={0} max={bands.Large.max} step={1} value={Math.round(edit.score)} style={{ width: '100%' }}
      aria-label="Gravity score" onChange={(ev) => onChange(Number(ev.target.value))} />
    <div style={{ textAlign: 'center', fontSize: 18, fontWeight: 700 }}>{formatScore(edit.score)}</div>
    <TierBandLabels bands={bands} />
  </div>
);

/** The concentration-risk note for an inverted question: the answer names a provider that already hosts the
 *  service, so its score pushes gravity to the other targets, not to that provider. */
const ConcentrationNote: React.FC<PanelProps & { provider: string }> = ({ current, qid, provider }) => {
  const targets = [...new Set(gravitySources(current)
    .filter((s) => s.question_id === qid && (s.scored_provider ?? s.target) === provider)
    .map((s) => s.target))];
  return (
    <Box variant="small" color="text-status-warning">
      <Badge color="red">Concentration risk</Badge>{' '}
      This answer names {displayProviderName(provider)} as already hosting the related service, so this score pushes gravity
      {targets.length ? ` to ${targets.map(displayProviderName).join(' and ')}` : ' to the other providers'}, not to {displayProviderName(provider)}.
    </Box>
  );
};

const SCORE_SOURCE_TEXT: Record<string, string> = {
  ai_provider_score: 'The analysis AI scored how strongly this answer ties the workload to this provider, within the tier the answer check validated.',
  [ROC_UNVALIDATED_SOURCE]: "This answer was not validated, so the score was calculated by ROC from the question's authored tier examples (no AI judgement).",
  user: 'You set this score in Review & Adjust.',
};

/** The "How is this calculated?" section of a gravity score: where the score came from, and its weighted result for each driver. */
const HowCalculated: React.FC<PanelProps & { provider: string; edit: GravityEdit }> = ({ current, qid, provider, edit, bands }) => {
  const lines = gravitySources(current)
    .filter((s) => s.question_id === qid && (s.scored_provider ?? s.target) === provider);
  // Where this score came from, as the result records it; a score with no recorded source is an error.
  const source = lines[0]?.score_source ?? edit.aiSource;
  if (!source) throw new Error(`Gravity score ${qid}/${provider} has no score source in the result.`);
  return (
    <ExpandableSection headerText="How is this calculated?">
      <SpaceBetween size="s">
        <div style={{ fontSize: 13 }}>
          {SCORE_SOURCE_TEXT[source]} The score runs from {bands.Small.min} to {bands.Large.max} within the
          question's severity tiers ({displayProviderName(provider)}). Each driver the question affects then gets:
        </div>
        <div style={{ fontSize: 13, paddingLeft: 8 }}>points = score × (driver priority ÷ sum of all priorities) × scale</div>
        <div style={{ fontSize: 13, fontFamily: 'monospace', paddingLeft: 8 }}>
          {lines.length
            ? lines.map((s, i) => <div key={i}>{s.driverId} → {displayProviderName(s.target)}: {s.formula || `${(s.weighted_gravity ?? 0).toFixed(1)}`}</div>)
            : <div>No gravity at score {formatScore(edit.score)}.</div>}
        </div>
      </SpaceBetween>
    </ExpandableSection>
  );
};

export default ProviderGravityReview;
