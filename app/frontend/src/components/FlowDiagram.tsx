/**
 * The readiness breakdown on pages/Results, read from the top down: the overall readiness score and its
 * MAUT (Multi-Attribute Utility Theory) working, then, once the readiness tile is opened, driver tiles,
 * factor tiles and question chips, each with an expandable detail. Every number comes from the accepted
 * analysis result and its configuration snapshot; the saved Review & Adjust edits are read from session
 * storage only to label the user's overrides. Nothing is recalculated except the displayed working.
 */
import { configuredLabels } from '../utils/configLabels';
import { configuredBands } from '../utils/tierBands';
import { factorHeatClass, factorTileClass } from '../utils/factorHeat';
import { groupBySection } from '../utils/questionSections';
import { priorityExponent, readinessRows } from '../utils/readinessWeights';
import { resultPriorityRange } from '../utils/priorityScale';
import type { ModelConfigSnapshot } from '../types/contracts';
import { useState, useMemo, useCallback } from 'react';
import { AnswerText } from './AnswerText';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Box from '@cloudscape-design/components/box';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import StatusIndicator from '@cloudscape-design/components/status-indicator';
import { bandRange, readinessBand, READINESS_MAX } from '../utils/readiness';
import Table from '@cloudscape-design/components/table';
import Badge from '@cloudscape-design/components/badge';
import type { AnalysisResponse, DriverDetail, ReadinessBand, RequirementAssessment } from '../types';
import InfoTip from './InfoTip';
import RecordTable from './RecordTable';
import { useTheme } from '../ThemeContext';
import { activatedRequirements } from '../utils/requirements';
import { factorEffect, factorEffectLabel, weightStrength } from '../utils/factorEffect';
import { factorContributionRationale, factorOverrideLines } from '../utils/overrideLabels';
import { linkAssessment } from '../utils/linkAssessment';
import { NOT_LINKED_SOURCE } from '../utils/unvalidated';
import { lensFactorRows, questionChipView } from '../utils/questionLens';
import RequirementLinksTable from './RequirementLinksTable';
import { readSessionJson } from '../utils/session';
import type { ReviewEditsWire } from '../types/contracts';
import { synergyConditionMet } from '../utils/synergyConditions';

// ── Constants ──

/** Driver and factor labels come from the result's configuration (utils/configLabels). */
const resultLabels = (results: AnalysisResponse) => configuredLabels(
  (results as { model_configuration?: unknown }).model_configuration,
);

/** The explanation term for each question section's InfoTip, keyed by section label. */
const CATEGORY_INFOTIP_TERM: Record<string, string> = {
  'Workload Context': 'workload_context',
  'Gravity': 'data_gravity',
  'Differentiation': 'differentiation',
  'Commercial': 'commercial',
  'Organizational': 'organisational',
};


// ── Helpers ──

/** The text colour for a signed impact: green above 0, red below, grey at 0 (lighter shades in the dark theme). */
const impactColor = (val: number, isDark: boolean): string =>
  val > 0
    ? isDark ? '#4ade80' : '#15803d'
    : val < 0
      ? isDark ? '#f87171' : '#b91c1c'
      : isDark ? '#9ca3af' : '#6b7280';

/** True when the click came from an InfoTip inside a tile; such a click must not toggle the tile. */
const isInfoTipClick = (e: React.MouseEvent): boolean =>
  !!(e.target as HTMLElement).closest?.('.infotip-wrapper');

/** Tile class per readiness band status (styling only; which status a score gets comes from config). */
const TILE_CLASS_BY_STATUS: Record<ReadinessBand['status'], string> = {
  success: 'heatmap-tile--good', warning: 'heatmap-tile--moderate', error: 'heatmap-tile--poor',
};

/** A driver score's tile colour: the status of the configured readiness band it falls in (the same bands as
    the headline readiness score, checked highest first). A result without bands shows the neutral tile. */
export const driverTileClass = (score: number, bands: ReadinessBand[]): string => {
  const band = [...bands].sort((x, y) => y.min - x.min).find((b) => score >= b.min);
  return band ? TILE_CLASS_BY_STATUS[band.status] : 'heatmap-tile--neutral';
};

/** A factor tile's colour class from its score and the top of its Large band (utils/factorHeat). */
const factorHeatmapClass = (score: number, largeMax: number): string => factorTileClass(score, largeMax);
/** A question chip's colour class from its score and the top of the factor's Large band (utils/factorHeat). */
const chipHeatmapClass = (score: number, largeMax: number): string => factorHeatClass('chip', score, largeMax);

/** A number with an explicit plus sign when it is positive. */
const signed = (n: number): string => (n > 0 ? `+${n}` : `${n}`);

/** Map the compounding-difficulty parameter k to the level label of the nearest step on the Config page's slider. */
const compoundingLevelLabel = (k: number): string => {
  const steps = [0, 0.25, 0.5, 0.75, 1.0];
  const labels = ['None', 'Low', 'Medium', 'High', 'Full'];
  let best = 0;
  for (let i = 1; i < steps.length; i++) {
    if (Math.abs(steps[i] - k) < Math.abs(steps[best] - k)) best = i;
  }
  return labels[best];
};

/**
 * The base-score working for a driver, the same calculation as the engine's `_calculate_base_score`
 * (src/engine/calculator.py): range = driver_max for a positive or zero adjustment, |driver_min| for a
 * negative one (at least 1); base = clamp(50 + (adjustment / range) × 50, 0, 100).
 */
interface BaseScoreWorking { adjustment: number; range: number; positive: boolean; unclamped: number; clamped: number; }
const baseScoreWorking = (
  adjustment: number, driverMin: number, driverMax: number,
): BaseScoreWorking => {
  const positive = adjustment >= 0;
  const bound = positive ? driverMax : driverMin;
  const range = Math.max(positive ? bound : Math.abs(bound), 1);
  const unclamped = 50 + (adjustment / range) * 50;
  const clamped = Math.max(0, Math.min(100, unclamped));
  return { adjustment, range, positive, unclamped, clamped };
};

/** Where a per-(question, factor) value came from, shown in the Source column of the factor and question tables.
    The engine writes one of the sources named here on every contribution; any other is shown as written. */
const SourceCell = ({ source, rocResult }: { source: string; rocResult?: number }) => {
  if (source === 'user') {
    return (<><Badge color="blue">USER SET</Badge>{typeof rocResult === 'number' ? ` absence credit was ${signed(rocResult)}` : ''}</>);
  }
  if (source === 'tier_max_no') return <>Tier maximum{typeof rocResult === 'number' ? ` (${rocResult})` : ''}</>;
  // Results shows a result accepted in Review & Adjust, which needs every section accepted, so each
  // unvalidated value was changed or accepted by the user; no warning is shown.
  if (source === 'roc_unvalidated') return <>ROC (accepted by you){typeof rocResult === 'number' ? ` (${rocResult})` : ''}</>;
  if (source === 'ai') return <>AI</>;
  if (source === 'not_linked') return <>Not linked</>;
  return <>{source}</>;
};
/** A priority as filled and empty stars out of five. */
const stars = (n: number): string => '★'.repeat(n) + '☆'.repeat(Math.max(0, 5 - n));

// ── Normalised driver accessor ──

interface NormalisedDriver {
  id: string;
  name: string;
  score: number;
  priority: number;
  difficulty: number;
  difficultySource: string;
  difficultyDivisor: number;
  baseScore: number;
  driverMin: number;
  driverMax: number;
  difficultyImpact: number;
  factorAdjustment: number;
  contributingFactors: Record<string, { name: string; factor_score: number; weight: number; contribution: number; rationale?: string }>;
  formula: string;
  requirements: RequirementAssessment[];
  synergyBonus: number;
  synergiesConfig: any[]; // eslint-disable-line @typescript-eslint/no-explicit-any
  factorScores: Record<string, number>;
  compoundingK: number;
  baseScoreBound: BaseScoreBound;
}

/* The step-by-step working behind a driver's scaling range (the base-score denominator), as the result's
   driver_details[].base_score_bound carries it. The backend builds it with driver_bound_breakdown
   (src/engine/calculator.py), which mirrors compute_driver_bounds, so the UI shows how the range is reached
   and from which factors without recalculating it. */
interface BaseScoreBoundTerm {
  factor_id: string; name: string; ceiling: number; weight: number;
  reach_best: number; reach_worst: number; max_contribution: number; min_contribution: number;
}
interface BaseScoreBound {
  method: string; terms: BaseScoreBoundTerm[]; synergy_ceiling: number; max: number; min: number;
}

/** One entry for each configured driver from the result's `driver_details`, with its score, priority, difficulty, working and the requirements that activate it. */
function normaliseDrivers(results: AnalysisResponse): NormalisedDriver[] {
  const labels = resultLabels(results);
  const driverIds = labels.driverIds;
  const allReqs = activatedRequirements(results.requirement_assessments);

  const fa = results.factor_assessments ?? {};
  const factorScores: Record<string, number> = {};
  for (const [fid, raw] of Object.entries(fa)) {
    factorScores[fid] = raw.score;
  }

  // The synergies and compounding k come from the result's configuration snapshot, which the response type does not declare.
  const synergiesConfig: any[] = (results as any).model_configuration?.synergies?.synergies ?? []; // eslint-disable-line @typescript-eslint/no-explicit-any
  const compoundingK: number = (results as any).model_configuration?.model_config?.driver_assessment?.compounding_difficulty_k // eslint-disable-line @typescript-eslint/no-explicit-any
    ?? 0;

  return driverIds.map((id) => {
    const detail: DriverDetail = results.driver_details[id];
    const score = detail.final_score;
    const priority = detail.priority;
    const difficulty = detail.difficulty;
    const difficultySource = detail.difficulty_provenance.source;
    const difficultyDivisor = detail.difficulty_divisor;
    const baseScore = detail.base_score;
    const driverMin = detail.driver_min;
    const driverMax = detail.driver_max;
    const difficultyImpact = detail.difficulty_impact;
    const factorAdjustment = detail.factor_adjustment;
    const contributingFactors = detail.contributing_factors;
    const formula = detail.formula;
    const synergyBonus = detail.synergy_bonus;
    const baseScoreBound = detail.base_score_bound as BaseScoreBound;

    const requirements = allReqs.filter((r) => r.affected_drivers?.includes(id));

    return { id, name: labels.driver(id), score, priority, difficulty, difficultySource, difficultyDivisor, baseScore, driverMin, driverMax, difficultyImpact, factorAdjustment, contributingFactors, formula, requirements, synergyBonus, synergiesConfig, factorScores, compoundingK, baseScoreBound };
  });
}

// ── Sub-components ──

interface DriverTileProps {
  driver: NormalisedDriver;
  /** The configured readiness bands (results.readiness.bands). */
  readinessBands: ReadinessBand[];
  isExpanded: boolean;
  onToggle: () => void;
}

/** A driver's tile: its score out of 100, priority stars and difficulty; click to open its detail. */
function DriverTile({ driver, readinessBands, isExpanded, onToggle }: DriverTileProps) {
  return (
    <div
      className={driverTileClass(driver.score, readinessBands)}
      style={{ padding: '12px 16px', borderRadius: 8, border: '1px solid', cursor: 'pointer', minWidth: 0, position: 'relative', paddingLeft: '20px' }}
      onClick={(e: React.MouseEvent) => { if (!isInfoTipClick(e)) onToggle(); }}
      role="button"
      tabIndex={0}
      onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onToggle(); } }}
      aria-expanded={isExpanded}
    >
      <span style={{ position: 'absolute', top: 6, left: 8, fontSize: '16px', color: '#0972d3' }}>{isExpanded ? '▾' : '▸'}</span>
      <div style={{ fontSize: '11px', opacity: 0.8 }}>{driver.id}</div>
      <div style={{ fontWeight: 700, fontSize: '14px' }}>{driver.name}</div>
      <div style={{ fontSize: '20px', fontWeight: 700, marginTop: 2 }}>{driver.score.toFixed(1)}/100</div>
      <div style={{ fontSize: '12px', opacity: 0.8 }}>Priority: <InfoTip term="driver_priority" /> {stars(driver.priority)}</div>
      <div style={{ fontSize: '12px', opacity: 0.8 }}>Difficulty: <InfoTip term="hyperbolic_penalty" /> {driver.difficulty.toFixed(1)}</div>
    </div>
  );
}

interface DriverDetailPanelProps {
  driver: NormalisedDriver;
  isDark: boolean;
  /** The saved Review & Adjust edits (read-only), for the requirement links' overrides and removals. */
  reviewEdits: ReviewEditsWire | null;
  /** A question's short label. */
  questionLabel: (questionId: string) => string;
  /** The top of the priority scale (drivers' priorityRange). */
  priorityTop: number;
}

/** A driver's detail: how its score is made (factor adjustment, synergy, base score, difficulty penalty), the contributing factors and the requirements. */
function DriverDetailPanel({ driver, isDark, reviewEdits, questionLabel, priorityTop }: DriverDetailPanelProps) {
  const [showFactorMath, setShowFactorMath] = useState(false);
  const [showDifficulty, setShowDifficulty] = useState(false);
  const [showBaseScore, setShowBaseScore] = useState(false);
  const [showSynergy, setShowSynergy] = useState(false);
  const factors = Object.entries(driver.contributingFactors);
  const isAiDerived = driver.difficultySource === 'ai_requirement_analysis';
  // The engine's factor_adjustment includes the synergy bonus. Synergy has its own tile, so the
  // Factor Adj tile shows the factors' part only and nothing is counted twice.
  const factorsOnly = driver.factorAdjustment - driver.synergyBonus;
  const metricCard: React.CSSProperties = { padding: 8, borderRadius: 8, background: isDark ? '#111827' : '#f3f4f6', color: isDark ? '#d1d5db' : '#0f1b2d' };
  const detailPanel: React.CSSProperties = { marginTop: 8, padding: 16, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}`, borderRadius: 8, background: isDark ? '#1a2332' : '#ffffff', color: isDark ? '#d1d5db' : '#0f1b2d' };
  const cardGrid: React.CSSProperties = { display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', gap: 8 };

  const adjustment = driver.factorAdjustment;
  const bsw = baseScoreWorking(adjustment, driver.driverMin, driver.driverMax);

  return (
    <>
      {/* "How is this calculated?" sits between the driver tiles and the detail panel, as it does for readiness. */}
      <div style={{ marginTop: 16 }}>
        <ExpandableSection headerText="How is this calculated?">
          <SpaceBetween size="m">
            <div style={{ fontSize: '13px' }}>
              This driver's readiness score is built from your answers: we add up the factor signal, add any synergy bonus, place the result on a 0 to 100 scale (the base score), then reduce it by how difficult the driver's requirements are to meet. Each line below names its method; the boxes open the full working for this driver.
            </div>
            {(() => {
              const baseLine = `Base score (Linear Value Function) = 50 + (${adjustment.toFixed(1)} ÷ ${bsw.range.toFixed(1)}) × 50 = ${bsw.unclamped.toFixed(1)}${Math.abs(bsw.unclamped - driver.baseScore) > 0.05 ? ` → capped at ${driver.baseScore.toFixed(1)}` : ''}`;
              return (
                <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                  <div>Factor adjustment (factors + synergy) = {factorsOnly.toFixed(1)} {driver.synergyBonus >= 0 ? '+' : '−'} {Math.abs(driver.synergyBonus).toFixed(1)} = {adjustment.toFixed(1)}</div>
                  <div style={{ marginTop: 4 }}>Scaling range (Reachable envelope) = {bsw.range.toFixed(1)}</div>
                  <div style={{ marginTop: 4 }}>{baseLine}</div>
                  <div style={{ marginTop: 4 }}>Difficulty penalty (Hyperbolic) = 1 ÷ (1 + {driver.difficulty.toFixed(0)} ÷ {driver.difficultyDivisor}) = {driver.difficultyImpact.toFixed(3)}</div>
                  <div style={{ marginTop: 4, fontWeight: 700 }}>Final Score = {driver.baseScore.toFixed(1)} × {driver.difficultyImpact.toFixed(3)} = {driver.score.toFixed(1)}</div>
                </div>
              );
            })()}
          </SpaceBetween>
        </ExpandableSection>
      </div>

    <div style={detailPanel}>
      <SpaceBetween size="m">
        {/* Metric cards, left to right in the order they are applied to build the score. */}
        <div style={cardGrid}>
          <div style={metricCard}>
            <div style={{ fontSize: '12px', opacity: 0.7 }}>Priority <InfoTip term="driver_priority" /></div>
            <div style={{ fontSize: '20px', fontWeight: 700 }}>{driver.priority}/{priorityTop}</div>
          </div>
          <div
            style={{ ...metricCard, cursor: 'pointer' }}
            onClick={(e) => { e.stopPropagation(); setShowFactorMath((p) => !p); }}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setShowFactorMath((p) => !p); } }}
          >
            <div style={{ fontSize: '12px', opacity: 0.7 }}>Factor Adj <InfoTip term="factor_adjustment" /> {showFactorMath ? '▾' : '▸'}</div>
            <div style={{ fontSize: '20px', fontWeight: 700 }}>{factorsOnly.toFixed(1)}</div>
          </div>
          <div
            style={{ ...metricCard, cursor: 'pointer' }}
            onClick={(e) => { e.stopPropagation(); setShowSynergy((p) => !p); }}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setShowSynergy((p) => !p); } }}
          >
            <div style={{ fontSize: '12px', opacity: 0.7 }}>Synergy <InfoTip term="synergy_bonus" /> {showSynergy ? '▾' : '▸'}</div>
            <div style={{ fontSize: '20px', fontWeight: 700 }}>{driver.synergyBonus > 0 ? '+' : ''}{driver.synergyBonus.toFixed(1)}</div>
          </div>
          <div
            style={{ ...metricCard, cursor: 'pointer' }}
            onClick={(e) => { e.stopPropagation(); setShowBaseScore((p) => !p); }}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setShowBaseScore((p) => !p); } }}
          >
            <div style={{ fontSize: '12px', opacity: 0.7 }}>Base Score <InfoTip term="linear_value_function" /> {showBaseScore ? '▾' : '▸'}</div>
            <div style={{ fontSize: '20px', fontWeight: 700 }}>{driver.baseScore.toFixed(1)}</div>
          </div>
          <div
            style={{ ...metricCard, cursor: 'pointer' }}
            onClick={(e) => { e.stopPropagation(); setShowDifficulty((p) => !p); }}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setShowDifficulty((p) => !p); } }}
          >
            <div style={{ fontSize: '12px', opacity: 0.7 }}>Difficulty <InfoTip term="hyperbolic_penalty" /> {showDifficulty ? '▾' : '▸'}</div>
            <div style={{ fontSize: '20px', fontWeight: 700 }}>{driver.difficulty.toFixed(1)}</div>
          </div>
        </div>

        {/* Difficulty detail */}
        {showDifficulty && (
          <SpaceBetween size="m">
            <div style={{ fontSize: '13px' }}>
              This driver’s difficulty is produced in two steps. First we combine every applicable requirement into one effective difficulty (Diminishing-Returns Weighting). Then we convert that effective difficulty into a score penalty (Hyperbolic Difficulty Penalty). Each step names its method and shows the working for this driver.
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Source: Diminishing-Returns Weighting <InfoTip term="compounding_difficulty" /></div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                {driver.compoundingK <= 0
                  ? 'Only the hardest applicable requirement sets this driver\u2019s difficulty (Compounding Difficulty is set to None).'
                  : `A driver constrained by several requirements is harder to achieve than one constrained by a single requirement. We use diminishing-returns weighting to combine every applicable requirement into one effective difficulty: the difficulties are sorted hardest-first and summed, with each further requirement weighted by k to the power of its rank (k is the Compounding Difficulty parameter). Each extra requirement adds a shrinking amount (Compounding Difficulty is set to ${compoundingLevelLabel(driver.compoundingK)}).`}
              </div>
              {isAiDerived ? (
                <>
                  <div style={{ fontSize: '13px', marginBottom: 8 }}>Review &amp; Adjust passed through the following requirements affecting this driver:</div>
                  <RecordTable
                    columns={[
                      { id: 'id', header: 'ID', cell: (r) => r.requirement_id },
                      { id: 'text', header: 'Requirement', text: true, cell: (r) => r.requirement_text },
                      { id: 'diff', header: 'Difficulty', align: 'right', cell: (r) => `${r.difficulty_level}` },
                      { id: 'source', header: 'Source', width: 140, cell: (r) => <Badge color={r.source === 'user' ? 'green' : 'blue'}>{r.source === 'user' ? 'USER' : 'AI-DERIVED'}</Badge> },
                      { id: 'notes', header: 'Notes', text: true, cell: (r) => r.notes || '—' },
                    ]}
                    items={driver.requirements}
                  />
                  <RequirementLinksTable
                    requirements={driver.requirements as unknown as Parameters<typeof RequirementLinksTable>[0]['requirements']}
                    reviewEdits={reviewEdits}
                    questionLabel={questionLabel}
                  />
                  {(() => {
                    const diffs = driver.requirements
                      .map((r) => r.difficulty_level ?? 0)
                      .filter((v) => v > 0)
                      .sort((a, b) => b - a);
                    if (diffs.length <= 1 || driver.compoundingK <= 0) return null;
                    const k = driver.compoundingK;
                    const terms = diffs.map((d, i) => (i === 0 ? `${d}` : `${k}^${i}\u00d7${d}`)).join(' + ');
                    const rawSum = diffs.reduce((s, d, i) => s + d * k ** i, 0);
                    return (
                      <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8, marginTop: 8 }}>
                        <div>Effective difficulty = {terms} = {Number(rawSum.toFixed(2))}{Math.abs(rawSum - driver.difficulty) > 1e-9 ? ` \u2192 rounded to ${driver.difficulty}` : ''}</div>
                      </div>
                    );
                  })()}
                </>
              ) : (
                <div style={{ fontSize: '13px' }}>No requirement applies to this driver, so it has no difficulty penalty (difficulty {driver.difficulty.toFixed(0)}).</div>
              )}
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Penalty: Hyperbolic Difficulty Penalty <InfoTip term="hyperbolic_penalty" /></div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                The effective difficulty is converted into a score multiplier using a hyperbolic penalty: we divide 1 by (1 + difficulty ÷ divisor), so higher difficulty reduces the score but each additional point of difficulty removes less than the last. The multiplier is applied to the base score to produce the final driver score.
              </div>
              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                <div>Impact = 1 ÷ (1 + {driver.difficulty.toFixed(0)} ÷ {driver.difficultyDivisor}) = 1 ÷ {(1 + driver.difficulty / driver.difficultyDivisor).toFixed(2)} = {driver.difficultyImpact.toFixed(3)}</div>
                <div style={{ marginTop: 4, fontWeight: 700 }}>Final Score = {driver.baseScore.toFixed(1)} × {driver.difficultyImpact.toFixed(3)} = {driver.score.toFixed(1)}</div>
              </div>
            </div>
          </SpaceBetween>
        )}

        {/* Synergy detail */}
        {showSynergy && (
          <SpaceBetween size="m">
            <div>
              <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Synergy Bonus <InfoTip term="synergy_bonus" /></div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                When certain factors are both strong, they reinforce each other and create additional value for specific drivers. All conditions must be met for a bonus to apply. The bonus is added to the factor adjustment before the base score is calculated.
              </div>
            </div>
            {/* A synergy is active for this driver when it applies to the driver (or to all drivers) and every condition is met. */}
            {(() => {
              const activeSynergies = driver.synergiesConfig.filter((syn: any) => { // eslint-disable-line @typescript-eslint/no-explicit-any
                const affected = syn.affectedDrivers || [];
                if (affected.length > 0 && !affected.includes(driver.id)) return false;
                return (syn.conditions || []).every((cond: any) => { // eslint-disable-line @typescript-eslint/no-explicit-any
                  return synergyConditionMet(driver.factorScores[cond.factorId] ?? 0, cond.threshold ?? 0, cond.operator || '>');
                });
              });
              return (
                <>
                  <div>
                    <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Active Synergies</div>
                    <RecordTable
                      empty="No synergy conditions were met for this driver."
                      columns={[
                        { id: 'id', header: 'ID', cell: (syn: any) => syn.id }, // eslint-disable-line @typescript-eslint/no-explicit-any
                        { id: 'name', header: 'Synergy', cell: (syn: any) => syn.name }, // eslint-disable-line @typescript-eslint/no-explicit-any
                        { id: 'conds', header: 'Conditions met', text: true, cell: (syn: any) => // eslint-disable-line @typescript-eslint/no-explicit-any
                          (syn.conditions || []).map((cond: any) => // eslint-disable-line @typescript-eslint/no-explicit-any
                            `${cond.factorName} (${driver.factorScores[cond.factorId] ?? 0}) ${cond.operator} ${cond.threshold} ✓`).join('; ') },
                        { id: 'bonus', header: 'Bonus', align: 'right', cell: (syn: any) => `+${syn.bonus.toFixed(1)}` }, // eslint-disable-line @typescript-eslint/no-explicit-any
                      ]}
                      items={activeSynergies}
                    />
                  </div>
                  <div>
                    <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Impact</div>
                    <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                      <div>Factor Adj (factors only): {factorsOnly.toFixed(1)}</div>
                      <div>Synergy bonus: {driver.synergyBonus > 0 ? '+' : ''}{driver.synergyBonus.toFixed(1)}</div>
                      <div style={{ marginTop: 4, fontSize: '15px', fontWeight: 700 }}>Adjustment applied to the base score: {factorsOnly.toFixed(1)} + {driver.synergyBonus.toFixed(1)} = {driver.factorAdjustment.toFixed(1)}</div>
                    </div>
                  </div>
                </>
              );
            })()}
          </SpaceBetween>
        )}

        {/* Base Score detail: how the 0-100 base score is produced. */}
        {showBaseScore && (
          <div>
            <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Linear Value Function <InfoTip term="linear_value_function" /></div>
            <div style={{ fontSize: '13px', marginBottom: 8 }}>
              We use the Linear Value Function to calculate the base score — this driver's signal placed on a 0 to 100 scale. Every driver starts at 50, the neutral middle: 50 means your answers give no strong signal either way. A positive signal moves it up toward 100; a negative signal moves it down toward 0. Starting in the middle gives equal room to move either way, and the score is capped so it never leaves 0 to 100.
            </div>
            <div style={{ fontSize: '13px', marginBottom: 8 }}>
              Different drivers are affected by different factors, so the same raw signal could be large for one driver and small for another. To make every driver's score mean the same thing, we divide the signal by this driver's scaling range — the furthest its factors could move it — before placing it on the scale, so a score of 62 on one driver is directly comparable to 62 on another.
            </div>
            {(() => {
              const w = baseScoreWorking(driver.factorAdjustment, driver.driverMin, driver.driverMax);
              const adjustment = driver.factorAdjustment;
              const capped = Math.abs(w.unclamped - driver.baseScore) > 0.05;
              const bound = driver.baseScoreBound;
              const positive = adjustment >= 0;
              return (
                <>
                  <RecordTable
                    columns={[
                      { id: 'input', header: 'Input', text: true, cell: (r) => r.label },
                      { id: 'value', header: 'Value', align: 'right', cell: (r) => r.value },
                    ]}
                    items={[
                      { label: 'Neutral starting point', value: '50' },
                      { label: 'Factor adjustment (Factor Adj + Synergy)', value: `${adjustment >= 0 ? '+' : ''}${adjustment.toFixed(1)}` },
                      { label: 'Scaling range (furthest this driver\u2019s factors can move it)', value: w.range.toFixed(1) },
                    ]}
                  />
                  {/* How the scaling range is reached, in two steps, per factor from base_score_bound
                      (figures from the analysis; nothing is recalculated). */}
                  {bound.terms.length > 0 && (() => {
                    type Row = { key: string; label: string; ceiling: string; weight: string; contribution: number; isTotal: boolean };
                    const factorRows: Row[] = bound.terms.map((t) => ({
                      key: t.factor_id,
                      label: t.name,
                      ceiling: t.ceiling.toFixed(0),
                      weight: `${t.weight >= 0 ? '+' : ''}${t.weight.toFixed(2)}`,
                      contribution: positive ? t.max_contribution : t.min_contribution,
                      isTotal: false,
                    }));
                    const factorsSum = factorRows.reduce((s, r) => s + r.contribution, 0);
                    factorRows.push({ key: 'sum', label: 'Sum of factor reach', ceiling: '', weight: '', contribution: factorsSum, isTotal: true });
                    const synergy = positive ? bound.synergy_ceiling : 0;
                    const rangeTotal = positive ? bound.max : Math.abs(bound.min);
                    return (
                      <div style={{ marginTop: 10 }}>
                        <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Reachable Envelope <InfoTip term="reachable_envelope" /></div>
                        <div style={{ fontSize: '13px', marginBottom: 8 }}>
                          We use the Reachable Envelope method to calculate the scaling range — the furthest {driver.name}'s factors could ever move it — so every driver's base score is comparable on the same scale. It has two steps, shown with this driver's own figures.
                        </div>
                        <div style={{ fontSize: '13px', fontWeight: 600, marginBottom: 4 }}>1. For each linked factor, its tier maximum × this driver's weight, summed</div>
                        <RecordTable
                          isTotal={(row) => row.isTotal}
                          columns={[
                            { id: 'factor', header: 'Factor', text: true, cell: (r) => r.label },
                            { id: 'ceiling', header: 'Tier max', align: 'right', cell: (r) => r.ceiling },
                            { id: 'weight', header: 'Weight', align: 'right', cell: (r) => r.weight },
                            { id: 'contribution', header: 'Reach', align: 'right', cell: (r) => r.isTotal ? <strong>{r.contribution.toFixed(1)}</strong> : r.contribution.toFixed(1) },
                          ]}
                          items={factorRows}
                        />
                        <div style={{ fontSize: '13px', fontWeight: 600, marginTop: 8, marginBottom: 4 }}>2. Add the synergy ceiling to reach the scaling range</div>
                        <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                          Scaling range = {factorsSum.toFixed(1)} {synergy >= 0 ? '+' : '−'} {Math.abs(synergy).toFixed(1)} (synergy) = <strong>{rangeTotal.toFixed(1)}</strong>
                        </div>
                      </div>
                    );
                  })()}
                  <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8, marginTop: 8 }}>
                    <div>Base Score = 50 + (Factor adjustment ÷ Scaling range) × 50{capped ? ', capped at 0 to 100' : ''}</div>
                    <div style={{ marginTop: 4, fontWeight: 700 }}>= 50 + ({adjustment.toFixed(1)} ÷ {w.range.toFixed(1)}) × 50 = {w.unclamped.toFixed(1)}{capped ? ` → capped at ${driver.baseScore.toFixed(1)}` : ''}</div>
                  </div>
                </>
              );
            })()}
          </div>
        )}

        {/* Factor Adj detail: how the number is made. */}
        {showFactorMath && factors.length > 0 && (
          <div style={{ fontSize: '13px' }}>
            <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Factor Adjustment <InfoTip term="factor_adjustment" /></div>
            <div style={{ marginBottom: 4 }}>Each factor's score is multiplied by its weight for this driver; the factor adjustment is the sum (the Total row below). The synergy bonus is shown separately in Synergy.</div>
            <div style={{ fontFamily: 'monospace', paddingLeft: 8 }}>Factor Adj = SUM(factor score × weight) = {factorsOnly.toFixed(1)}</div>
          </div>
        )}

        {/* Factor influences: one table whose Total row equals the Factor Adj tile. */}
        {factors.length > 0 && (
          <div>
            <Box variant="h4">Factor Influences <InfoTip term="factor_influences" /></Box>
            <RecordTable
              isTotal={(row) => row.isTotal}
              columns={[
                { id: 'factor', header: 'Factor', cell: (row) => row.name },
                { id: 'score', header: 'Score', align: 'right', cell: (row) => (row.isTotal ? '' : row.factor_score.toFixed(1)) },
                { id: 'weight', header: 'Weight', align: 'right', cell: (row) => (row.isTotal ? '' : row.weight.toFixed(2)) },
                { id: 'contribution', header: 'Contribution', align: 'right', cell: (row) => (
                  <span style={{ color: impactColor(row.contribution, isDark) }}>{row.contribution >= 0 ? '+' : ''}{row.contribution.toFixed(2)}</span>) },
                { id: 'effect', header: 'Effect', cell: (row) => (row.isTotal ? '' : (
                  <strong style={{ color: impactColor(row.contribution, isDark) }}>{factorEffectLabel(factorEffect(row.factor_score, row.weight))}</strong>)) },
                { id: 'why', header: 'Explanation', text: true, cell: (row) => (row.isTotal ? 'Factor Adj (synergy shown separately)' : row.rationale || '—') },
              ]}
              items={[
                ...factors.map(([, f]) => ({ ...f, isTotal: false })),
                { name: 'Total', factor_score: 0, weight: 0, contribution: factors.reduce((sum, [, f]) => sum + f.contribution, 0), rationale: '', isTotal: true },
              ]}
            />
          </div>
        )}

      </SpaceBetween>
    </div>
    </>
  );
}

// ── Main component ──

interface FlowDiagramProps {
  results: AnalysisResponse;
  /** Called each time the user opens the readiness tile; Results counts it towards the journey bar's Analysis segment. */
  onExpandReadiness?: () => void;
}

/** The Results readiness breakdown for one accepted analysis result. */
export default function FlowDiagram({ results, onExpandReadiness }: FlowDiagramProps) {
  // The configured Priority Influence exponent the readiness weights use.
  const exponent = priorityExponent(results);
  // Configured tier bands from the result's configuration: each factor's Large max anchors its colours.
  const bands = useMemo(() => configuredBands((results as { model_configuration?: ModelConfigSnapshot }).model_configuration), [results]);
  // The saved Review & Adjust edits from session storage (written by Review & Adjust, or restored when a saved
  // scenario is uploaded). Where the user overrode a value, it is shown with what the AI said. Read-only.
  const reviewEdits = readSessionJson<ReviewEditsWire>('reviewEdits');
  /** The saved Review & Adjust edit for a (question, factor) contribution, to label the user's override. */
  const factorEditFor = (questionId: string, factorId: string) =>
    reviewEdits?.factor_edits.find((e) => e.question_id === questionId && e.factor_id === factorId);
  const { theme } = useTheme();
  const isDark = theme === 'dark';

  const [expandedDriver, setExpandedDriver] = useState<string | null>(null);
  const [expandedFactor, setExpandedFactor] = useState<string | null>(null);
  const [expandedQuestion, setExpandedQuestion] = useState<string | null>(null);
  const [showReadinessDetail, setShowReadinessDetail] = useState(false);

  // Toggle the readiness tile; notify the parent each time it is opened.
  const toggleReadinessDetail = useCallback(() => {
    setShowReadinessDetail((prev) => {
      if (!prev) onExpandReadiness?.();
      return !prev;
    });
  }, [onExpandReadiness]);

  const drivers = useMemo(() => normaliseDrivers(results), [results]);

  const factorEntries = useMemo(() => {
    const fa = results.factor_assessments ?? {};
    const labels = resultLabels(results);
    return labels.factorIds.map((fid) => {
      return { id: fid, name: labels.factor(fid), score: (fa[fid]?.score ?? 0) as number };
    });
  }, [results]);

  /* Applied per-(question, factor) contribution lookup, keyed "qid|fid", from
     factor_assessments.contributing_questions: the final applied value with its source (user override,
     ROC, tier maximum or AI). The configuration holds only each answer's direction, never a number. Each
     entry also carries the ROC value (magnitude_breakdown.result), so the ROC figure is shown even when a
     user override won.

     This is the single source for every per-(question, factor) number on this screen (question chips,
     the factor's Contributing Questions and the question's Factor Impacts), so overrides, ROC and AI values
     show consistently. question_impacts.linked_factors names the factors the answer moves; the number always
     comes from here. */
  const appliedContribution = useMemo(() => {
    const map: Record<string, { impact: number; source: string; rocResult?: number; rationale?: string; linkRationale?: string }> = {};
    const fa = (results.factor_assessments ?? {}) as Record<string, any>; // eslint-disable-line @typescript-eslint/no-explicit-any
    for (const [fid, raw] of Object.entries(fa)) {
      const cqs = raw && typeof raw === 'object' ? raw.contributing_questions : undefined;
      if (!Array.isArray(cqs)) continue;
      for (const cq of cqs) {
        if (!cq || typeof cq.question_id !== 'string') continue;
        map[`${cq.question_id}|${fid}`] = {
          impact: Number(cq.impact ?? 0),
          source: cq.source,
          rocResult: cq.magnitude_breakdown && typeof cq.magnitude_breakdown.result === 'number' ? cq.magnitude_breakdown.result : undefined,
          rationale: typeof cq.rationale === 'string' && cq.rationale.trim() ? cq.rationale.trim() : undefined,
          linkRationale: typeof cq.link_rationale === 'string' && cq.link_rationale.trim() ? cq.link_rationale.trim() : undefined,
        };
      }
    }
    return map;
  }, [results]);

  /* Factors a question is mapped to but configured as neutral for the answer given (question_impacts.neutral_factors),
     as in Review & Adjust: the chip shows 0 on the neutral colour and the Link assessment is Neutral. */
  const neutralFactorsFor = useCallback((qid: string): string[] =>
    (results.question_impacts?.[qid]?.neutral_factors ?? []).filter((fid) => !appliedContribution[`${qid}|${fid}`]),
  [results, appliedContribution]);

  /* The union of factor ids that apply to a question: the answer's linked factors, any factor with an applied
     contribution (for example a link the user added in Review & Adjust) and the factors configured as neutral. */
  const factorIdsForQuestion = useCallback((qid: string, linked: string[]): string[] => {
    const appliedFids = Object.keys(appliedContribution)
      .filter((k) => k.startsWith(`${qid}|`))
      .map((k) => k.slice(`${qid}|`.length));
    return Array.from(new Set([...(linked ?? []), ...appliedFids, ...neutralFactorsFor(qid)]));
  }, [appliedContribution, neutralFactorsFor]);

  /* The applied impact for a (question, factor). Every scored link has one; there is no authored number
     to fall back on, so a missing contribution is 0. */
  const appliedImpactFor = useCallback((qid: string, fid: string): number => {
    return appliedContribution[`${qid}|${fid}`]?.impact ?? 0;
  }, [appliedContribution]);

  /* The rationale for a (question, factor): why the impact exists. It survives a user override that
     changes only the number. Precedence:
       1. the user's own rationale (from contributing_questions), when the user wrote one in Review & Adjust;
       2. the AI's own rationale when the AI sized it (source 'ai');
       3. the template rationale (impact_rationales, built from the question and the factor's impact
          description), for ROC, tier-maximum and overridden-but-unexplained contributions;
       4. for a user-created link with no text anywhere, a "Question linked by user" note. */
  const rationaleFor = useCallback((qid: string, fid: string, authoredRationale?: string): string | undefined => {
    const applied = appliedContribution[`${qid}|${fid}`];
    if (applied?.source === 'user' && applied.rationale) return applied.rationale;
    const shown = factorContributionRationale(applied?.source, applied?.rationale, authoredRationale);
    if (shown) return shown;
    if (applied?.source === 'user') return 'Question linked by user';
    return undefined;
  }, [appliedContribution]);

  /* Question data. totalImpact is the sum of the applied contributions (user, ROC, tier maximum or AI),
     so a question's chip number and heatmap colour show what was actually scored. */
  const questionEntries = useMemo(() => {
    const qi = results.question_impacts ?? {};
    return Object.entries(qi).map(([qid, q]) => {
      const totalImpact = factorIdsForQuestion(qid, q.linked_factors ?? [])
        .reduce((sum, fid) => sum + appliedImpactFor(qid, fid), 0);
      return { id: qid, ...q, totalImpact };
    });
  }, [results, factorIdsForQuestion, appliedImpactFor]);

  const questionsByCategory = useMemo(() => {
    // Sections come from the configuration: the question's category and its decisionPointQuestions list (decision_type).
    return groupBySection(questionEntries).map((s) => ({ label: s.label, questions: s.items }));
  }, [questionEntries]);

  /* Question chip for the factor lens (utils/questionLens): with a factor selected, that factor's applied
     impact; with none, the question's total across all factors. */
  const questionChip = useCallback((qid: string, linked: string[], total: number): { cls: string; value: string } => {
    const candidates = factorIdsForQuestion(qid, linked);
    // As in Review & Adjust: "not linked" when every factor with a contribution was judged not linked (neutral
    // factors have none and do not count); a question with only neutral factors shows its total, 0.
    const scored = candidates.filter((fid) => appliedContribution[`${qid}|${fid}`]);
    const view = questionChipView({
      lensFactor: expandedFactor, factorIds: candidates,
      allNotLinked: scored.length > 0
        && scored.every((fid) => appliedContribution[`${qid}|${fid}`]?.source === NOT_LINKED_SOURCE),
      lensSource: expandedFactor ? appliedContribution[`${qid}|${expandedFactor}`]?.source : undefined,
      lensImpact: expandedFactor ? appliedImpactFor(qid, expandedFactor) : 0, total,
    });
    // A question this lens cannot move has no score: inactive, with no cut-off to look up.
    if (view.score === null) return { cls: 'heatmap-chip--inactive', value: view.text };
    // The lens factor's Large max; for a question's total across factors, the largest of its factors'.
    const largeMax = expandedFactor ? bands.factor(expandedFactor).Large.max
      : Math.max(...candidates.map((fid) => bands.factor(fid).Large.max));
    return { cls: chipHeatmapClass(view.score, largeMax), value: view.text };
  }, [expandedFactor, factorIdsForQuestion, appliedContribution, appliedImpactFor, bands]);

  const factorDriverWeights = results.factor_driver_weights ?? {};

  /* Factor → contributing questions lookup, from the applied contribution per (question, factor) with its
     source, so an override, ROC or AI value shows here too. Questions with zero impact are left out. */
  const factorQuestions = useMemo(() => {
    const map: Record<string, { id: string; impact: number; source: string; rocResult?: number; rationale?: string }[]> = {};
    for (const [qid, q] of Object.entries(results.question_impacts ?? {})) {
      for (const fid of factorIdsForQuestion(qid, q.linked_factors ?? [])) {
        const impact = appliedImpactFor(qid, fid);
        if (impact === 0) continue;
        const applied = appliedContribution[`${qid}|${fid}`];
        if (!map[fid]) map[fid] = [];
        map[fid].push({
          id: qid,
          impact,
          source: applied.source,
          rocResult: applied.rocResult,
          rationale: q.impact_rationales?.[fid],
        });
      }
    }
    return map;
  }, [results, appliedContribution, factorIdsForQuestion, appliedImpactFor]);

  const toggleDriver = useCallback((id: string) => setExpandedDriver((prev) => (prev === id ? null : id)), []);
  const toggleFactor = useCallback((id: string) => setExpandedFactor((prev) => (prev === id ? null : id)), []);
  const toggleQuestion = useCallback((id: string) => setExpandedQuestion((prev) => (prev === id ? null : id)), []);

  // ── Render ──

  return (
    <SpaceBetween size="l">
      {/* ---- Overall Score ---- */}
      <SpaceBetween size="m">
        {/* Score tile, left-aligned like the provider cards. */}
        <div
          style={{
            padding: '20px', paddingLeft: '24px', border: '2px solid var(--color-border-divider-default, #e9ebed)', borderRadius: '12px',
            cursor: 'pointer', position: 'relative', display: 'inline-block',
          }}
          onClick={(e) => { if (!isInfoTipClick(e)) toggleReadinessDetail(); }}
          role="button"
          tabIndex={0}
          onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggleReadinessDetail(); } }}
        >
          <span style={{ position: 'absolute', top: 10, left: 12, fontSize: '20px', color: '#0972d3' }}>{showReadinessDetail ? '▾' : '▸'}</span>
          <div>
            <Box fontSize="display-l" fontWeight="bold">
              {results.overall_score.toFixed(1)}
              <span style={{ fontSize: '16px', fontWeight: 400, opacity: 0.7 }}> / {READINESS_MAX}</span>
              <InfoTip>
                <div style={{ minWidth: 280 }}>
                  <div style={{ fontWeight: 700, marginBottom: 8 }}>Score Bands</div>
                  {(results.readiness?.bands ?? []).map((b, i, all) => (
                    <div key={b.category} style={{ display: 'flex', gap: 8, marginBottom: 4, fontSize: '13px' }}>
                      <strong style={{ minWidth: 50 }}>{bandRange(all, i)}</strong>
                      <span>{b.category}</span>
                    </div>
                  ))}
                </div>
              </InfoTip>
            </Box>
            <div style={{ width: '200px', height: '8px', background: 'var(--color-border-divider-default, #e9ebed)', borderRadius: '4px', overflow: 'hidden', marginTop: '8px', marginBottom: '8px' }}>
              <div style={{ height: '100%', width: `${Math.min(100, results.overall_score)}%`, background: '#0972d3', borderRadius: '4px', transition: 'width 0.3s' }} />
            </div>
            <StatusIndicator type={readinessBand(results.readiness)?.status ?? 'info'}>
                {results.interpretation}
              </StatusIndicator>
            </div>
          </div>

          <ExpandableSection headerText="How is this calculated?">
            <SpaceBetween size="m">
              {/* MAUT Method */}
              <div>
                <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>MAUT Method <InfoTip term="workload_assessment" /></div>
                <div style={{ fontSize: '13px', marginBottom: 8 }}>
                  We use the Multi-Attribute Utility Theory (MAUT) method to calculate the overall readiness. The method works by multiplying each driver's readiness score by a weight derived from the priority you assigned, then dividing the total contributions by the total weight:
                </div>
                <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                  <div>Weight = (Priority ÷ {resultPriorityRange(results).max})<sup>{exponent}</sup> <span style={{ color: 'var(--color-text-body-secondary, #5f6b7a)' }}>(the exponent is Priority Influence on Configure Model)</span></div>
                  <div>Contribution = Score × Weight</div>
                  <div>Overall = SUM(Contribution) ÷ SUM(Weight)</div>
                </div>
              </div>

              {(() => {
                const rows = readinessRows(results, drivers);
                const totalWeight = rows.reduce((s, r) => s + r.weight, 0);
                const totalContribution = rows.reduce((s, r) => s + r.contribution, 0);
                const overall = totalWeight > 0 ? totalContribution / totalWeight : 0;
                return (
                  <>
                    {/* 1. Contribution */}
                    <div>
                      <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Contribution</div>
                      <div style={{ fontSize: '13px', marginBottom: 8 }}>Each driver's contribution is its readiness score multiplied by its priority weight ((priority ÷ {resultPriorityRange(results).max})<sup>{exponent}</sup>).</div>
                      <Table
                        variant="embedded"
                        columnDefinitions={[
                          { id: 'driver', header: 'Driver', cell: (item) => item.name || '' },
                          { id: 'priority', header: 'Priority', cell: (item) => item.isTotal ? '' : `${item.priority}/${resultPriorityRange(results).max}` },
                          { id: 'score', header: 'Score', cell: (item) => item.isTotal ? '' : item.score.toFixed(1) },
                          { id: 'op', header: '', cell: (item) => item.isTotal ? '' : '×' },
                          { id: 'weight', header: 'Weight', cell: (item) => <strong>{item.weight.toFixed(2)}</strong> },
                          { id: 'eq', header: '', cell: (item) => item.isTotal ? '' : '=' },
                          { id: 'contribution', header: 'Contribution', cell: (item) => <strong>{item.contribution.toFixed(1)}</strong> },
                        ]}
                        items={[
                          ...rows.map(r => ({ ...r, isTotal: false })),
                          { name: '', priority: 0, score: 0, weight: totalWeight, contribution: totalContribution, isTotal: true },
                        ]}
                      />
                    </div>

                    {/* 2. MAUT Score */}
                    <div>
                      <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. MAUT Score</div>
                      <div style={{ fontSize: '13px', marginBottom: 8 }}>The overall readiness is the sum of all contributions divided by the sum of all weights.</div>
                      <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                        <div>SUM(Contribution) = {totalContribution.toFixed(1)}</div>
                        <div>SUM(Weight) = {totalWeight.toFixed(2)}</div>
                        <div style={{ marginTop: 4, fontSize: '15px', fontWeight: 700 }}>{totalContribution.toFixed(1)} ÷ {totalWeight.toFixed(2)} = {overall.toFixed(1)}</div>
                      </div>
                    </div>
                  </>
                );
              })()}
            </SpaceBetween>
          </ExpandableSection>
        </SpaceBetween>

      {showReadinessDetail && (<>
      {/* ---- Relationship: Drivers → Overall ---- */}
      <div style={{ textAlign: 'center', padding: '8px 0' }}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" style={{ display: 'block', margin: '0 auto' }}>
          <path d="M12 4L5 14h14L12 4z" fill="#0972d3" />
        </svg>
        <div style={{ fontSize: '13px', color: isDark ? '#8d9bab' : '#5f6b7a', marginTop: 4 }}>Your driver priorities and readiness scores determine the overall multicloud readiness</div>
      </div>

      {/* ---- Drivers ---- */}
      <Container header={
        <Header variant="h2">
          Driver Readiness <InfoTip term="driver_readiness" />
        </Header>
      }>
        <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap' }}>
          {drivers.map((d) => (
            <div key={d.id} style={{ flex: '1 1 160px', minWidth: 160 }}>
              <DriverTile
                driver={d}
                readinessBands={results.readiness?.bands ?? []}
                isExpanded={expandedDriver === d.id}
                onToggle={() => toggleDriver(d.id)}
              />
            </div>
          ))}
        </div>
        {expandedDriver && (() => {
          const selected = drivers.find((d) => d.id === expandedDriver);
          return selected ? (
            <DriverDetailPanel driver={selected} isDark={isDark} reviewEdits={reviewEdits ?? null}
              priorityTop={resultPriorityRange(results).max}
              questionLabel={(qid) => results.question_impacts?.[qid]?.short_label ?? qid} />
          ) : null;
        })()}
      </Container>

      {/* ---- Arrow ---- */}
      {/* ---- Relationship: Factors → Drivers ---- */}
      <div style={{ textAlign: 'center', padding: '8px 0' }}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" style={{ display: 'block', margin: '0 auto' }}>
          <path d="M12 4L5 14h14L12 4z" fill="#0972d3" />
        </svg>
        <div style={{ fontSize: '13px', color: isDark ? '#8d9bab' : '#5f6b7a', marginTop: 4 }}>Workload factors influence the readiness of each driver</div>
      </div>

      {/* ---- Factors ---- */}
      <Container header={
        <Header variant="h2">
          Factors <InfoTip term="factors_overview" />
        </Header>
      }>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 12 }}>
          {factorEntries.map((f) => (
            <div
              key={f.id}
              className={factorHeatmapClass(f.score, bands.factor(f.id).Large.max)}
              style={{ padding: '12px 14px', borderRadius: 8, border: '1px solid', cursor: 'pointer', position: 'relative', paddingLeft: '20px' }}
              onClick={(e) => { if (!isInfoTipClick(e)) toggleFactor(f.id); }}
              role="button"
              tabIndex={0}
              onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggleFactor(f.id); } }}
              aria-expanded={expandedFactor === f.id}
            >
              <span style={{ position: 'absolute', top: 6, left: 8, fontSize: '16px', color: '#0972d3' }}>{expandedFactor === f.id ? '▾' : '▸'}</span>
              <div style={{ fontSize: '11px', opacity: 0.8 }}>{f.id}</div>
              <div style={{ fontWeight: 700, fontSize: '14px' }}>{f.name} <InfoTip term={`factor_${f.id}`} /></div>
              <div style={{ fontSize: '20px', fontWeight: 700, marginTop: 4 }}>
                {signed(f.score)}
              </div>
            </div>
          ))}
        </div>
        {expandedFactor && (() => {
          const f = factorEntries.find((fe) => fe.id === expandedFactor);
          if (!f) return null;
          return (
            <div style={{ marginTop: 16, padding: 16, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}`, borderRadius: 8, background: isDark ? '#1a2332' : '#ffffff', color: isDark ? '#d1d5db' : '#0f1b2d' }}>
              <SpaceBetween size="s">
                {/* Interpretation */}
                <Box variant="small">
                  {f.score > 0 ? 'Positive readiness signal' : f.score < 0 ? 'Negative readiness signal' : 'Neutral signal'}
                </Box>

                {/* Contributing questions */}
                {factorQuestions[f.id]?.length ? (
                  <div>
                    <Box variant="h4">Contributing Questions <InfoTip term="factor_influences" /></Box>
                    <RecordTable
                      columns={[
                        { id: 'impact', header: 'Impact', align: 'right', cell: (cq) => (
                          <span style={{ color: impactColor(cq.impact, isDark), fontWeight: 700 }}>{signed(cq.impact)}</span>) },
                        { id: 'question', header: 'Question', cell: (cq) => (
                          <span title={cq.id}>{results.question_impacts?.[cq.id]?.short_label ?? cq.id}</span>) },
                        { id: 'source', header: 'Source', cell: (cq) => <SourceCell source={cq.source} rocResult={cq.rocResult} /> },
                        { id: 'why', header: 'Explanation', text: true, cell: (cq) => (
                          <>
                            <div>{rationaleFor(cq.id, f.id, cq.rationale) ?? '—'}</div>
                            {factorOverrideLines(factorEditFor(cq.id, f.id)).map((line, i) => <div key={i}>{line}</div>)}
                          </>) },
                      ]}
                      items={factorQuestions[f.id]}
                    />
                  </div>
                ) : null}

                {/* Driver influence weights */}
                {factorDriverWeights[f.id] && (
                  <div>
                    <Box variant="h4">Effect on Drivers <InfoTip term="factor_weights" /></Box>
                    <SpaceBetween size="xxs">
                      {/* Helps or hurts comes from factor score × weight for this workload, never from the weight's sign alone. */}
                      {Object.entries(factorDriverWeights[f.id].drivers ?? {}).map(([did, dw]) => {
                        const contribution = f.score * dw.weight;
                        const effect = factorEffect(f.score, dw.weight);
                        return (
                          <div key={did} style={{ display: 'flex', gap: 8 }}>
                            <span style={{ minWidth: 72, fontWeight: 600, color: impactColor(contribution, isDark) }}>{factorEffectLabel(effect)}</span>
                            <span>{dw.driver_name}{effect !== 'none' ? ` (${weightStrength(dw.weight)}, ${contribution >= 0 ? '+' : ''}${contribution.toFixed(1)})` : ''}</span>
                          </div>
                        );
                      })}
                    </SpaceBetween>
                  </div>
                )}
              </SpaceBetween>
            </div>
          );
        })()}
      </Container>

      {/* ---- Arrow ---- */}
      {/* ---- Relationship: Questions → Factors ---- */}
      <div style={{ textAlign: 'center', padding: '8px 0' }}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" style={{ display: 'block', margin: '0 auto' }}>
          <path d="M12 4L5 14h14L12 4z" fill="#0972d3" />
        </svg>
        <div style={{ fontSize: '13px', color: isDark ? '#8d9bab' : '#5f6b7a', marginTop: 4 }}>Your assessment answers shape each workload factor</div>
      </div>

      {/* ---- Questions ---- */}
      <Container header={
        <Header variant="h2">
          Questions <InfoTip term="questions" />
        </Header>
      }>
        <SpaceBetween size="m">
          {questionsByCategory.map(({ label, questions }) => (
            questions.length > 0 && (
              <div key={label}>
                <Box variant="h4" margin={{ bottom: 'xs' }}>{label} {CATEGORY_INFOTIP_TERM[label] && <InfoTip term={CATEGORY_INFOTIP_TERM[label]} />}</Box>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
                  {questions.map((q) => {
                    // The chip colour shows impact, not whether the answer was Yes or No. A "No" that nets a
                    // positive factor credit shows green; only a zero-impact question is neutral (grey). With a
                    // factor selected, the chip shows that factor's impact only (questionChip).
                    const chip = questionChip(q.id, q.linked_factors ?? [], q.totalImpact);

                    return (
                      <button
                        key={q.id}
                        type="button"
                        className={`heatmap-chip ${chip.cls}${expandedQuestion === q.id ? ' heatmap-chip--selected' : ''}`}
                        onClick={() => toggleQuestion(q.id)}
                        title={`${q.short_label ?? q.id}: ${chip.value}`}
                      >
                        {expandedQuestion === q.id ? '▾ ' : '▸ '}{q.short_label ?? q.id} {chip.value}
                      </button>
                    );
                  })}
                </div>

                {/* Expanded question detail */}
                {questions.map((q) =>
                  expandedQuestion === q.id ? (
                    <div key={`${q.id}-detail`} style={{ marginTop: 16, padding: 16, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}`, borderRadius: 8, background: isDark ? '#1a2332' : '#ffffff', color: isDark ? '#d1d5db' : '#0f1b2d' }}>
                      <SpaceBetween size="xs">
                        <Box variant="h4"><span title={q.id}>{q.short_label ?? q.id}</span></Box>
                        <Box>{q.text}</Box>
                        <Box variant="small" color="text-body-secondary">
                          Answer: <AnswerText source={q} />
                        </Box>
                        {(() => {
                          // The final applied contribution per factor (user override, ROC, tier maximum or AI).
                          // With a factor selected, only that factor's row (none if this question cannot move it).
                          const fids = lensFactorRows(factorIdsForQuestion(q.id, q.linked_factors ?? []), expandedFactor);
                          if (fids.length === 0) return null;
                          return (
                            <div>
                              <Box variant="small"><strong>Factor Impacts</strong></Box>
                              <RecordTable
                                columns={[
                                  { id: 'impact', header: 'Impact', align: 'right', cell: (fid: string) => {
                                    const impact = appliedImpactFor(q.id, fid);
                                    return <span style={{ color: impactColor(impact, isDark), fontWeight: 700 }}>{signed(impact)}</span>;
                                  } },
                                  { id: 'factor', header: 'Factor', cell: (fid: string) => resultLabels(results).factor(fid) },
                                  { id: 'source', header: 'Source', cell: (fid: string) => {
                                    const applied = appliedContribution[`${q.id}|${fid}`];
                                    if (!applied && neutralFactorsFor(q.id).includes(fid)) return <>Configuration (neutral)</>;
                                    return <SourceCell source={applied.source} rocResult={applied.rocResult} />;
                                  } },
                                  { id: 'link', header: 'Link', text: true, cell: (fid: string) => {
                                    // The same link assessment Review & Adjust shows; here it is read-only.
                                    const applied = appliedContribution[`${q.id}|${fid}`];
                                    const link = linkAssessment({
                                      contribution: applied ? { source: applied.source, value: Math.abs(applied.impact), linkRationale: applied.linkRationale,
                                                                aiRationale: applied.rationale } : undefined,
                                      factorName: resultLabels(results).factor(fid), questionId: q.id,
                                      configuredNeutral: !applied && neutralFactorsFor(q.id).includes(fid),
                                      answeredYes: typeof q.answer === 'boolean' ? q.answer : null });
                                    return <span><strong>{link.label}.</strong> {link.status === 'not_linked' ? (applied?.rationale ?? '') : link.detail}</span>;
                                  } },
                                  { id: 'why', header: 'Explanation', text: true, cell: (fid: string) =>
                                    appliedContribution[`${q.id}|${fid}`]?.source === NOT_LINKED_SOURCE
                                      ? '—' : (rationaleFor(q.id, fid, q.impact_rationales?.[fid]) ?? '—') },
                                ]}
                                items={fids}
                              />
                            </div>
                          );
                        })()}
                      </SpaceBetween>
                    </div>
                  ) : null,
                )}
              </div>
            )
          ))}
        </SpaceBetween>
      </Container>
      </>)}
    </SpaceBetween>
  );
}
