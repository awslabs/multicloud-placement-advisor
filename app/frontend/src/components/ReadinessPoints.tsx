/**
 * The "Readiness considerations" detail of the readiness tile on pages/Results: where readiness points are
 * lost, per driver. pointsLostByDriver derives the rows from the accepted result's driver_details and
 * requirement_assessments; nothing is fetched or sent from here.
 */
import { resultPriorityRange } from '../utils/priorityScale';
import type { FC } from 'react';
import Box from '@cloudscape-design/components/box';
import Container from '@cloudscape-design/components/container';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Table from '@cloudscape-design/components/table';
import InfoTip from './InfoTip';
import RecordTable from './RecordTable';
import type { AnalysisResponse } from '../types';

/** One driver's share of the readiness points lost, split by cause. `score` is the driver's final score and
 *  `factorScore` its factor-only (base) score, before requirement difficulty is applied. */
export interface DriverPointsLost {
  id: string;
  name: string;
  priority: number;
  weight: number;
  weightShare: number;
  score: number;
  factorScore: number;
  lost: number;
  fromFactors: number;
  fromDifficulty: number;
  worstFactor: { name: string; contribution: number } | null;
  hardestRequirement: { id: string; text: string; difficulty: number } | null;
}

/** The summary table's text size: small enough for seven columns to fit the tile detail without scrolling. */
const SUMMARY_TABLE_FONT_PX = 12;

type Record_ = Record<string, unknown>;
/** Whether the value is a plain object (not null, not an array). */
const isRecord = (value: unknown): value is Record_ => typeof value === 'object' && value !== null && !Array.isArray(value);
/** The value when it is a finite number, else 0. */
const num = (value: unknown): number => (typeof value === 'number' && Number.isFinite(value) ? value : 0);

/** The applicable requirement with the highest difficulty that activates this driver. */
const hardestRequirementFor = (driverId: string, requirements: unknown[]): DriverPointsLost['hardestRequirement'] => {
  let hardest: DriverPointsLost['hardestRequirement'] = null;
  for (const item of requirements) {
    if (!isRecord(item) || item.applicable !== true) continue;
    const activated = item.activated_drivers;
    const drivers = Array.isArray(activated) ? activated : isRecord(activated) ? Object.keys(activated) : [];
    const difficulty = num(item.difficulty_level);
    if (!drivers.includes(driverId) || difficulty <= 0) continue;
    if (!hardest || difficulty > hardest.difficulty) {
      hardest = { id: String(item.requirement_id ?? ''), text: String(item.requirement_text ?? item.requirement_id ?? ''), difficulty };
    }
  }
  return hardest;
};

/** The factor pulling this driver down most (most negative contribution), if any pulls it down. */
const worstFactorFor = (contributing: unknown): DriverPointsLost['worstFactor'] => {
  if (!isRecord(contributing)) return null;
  let worst: DriverPointsLost['worstFactor'] = null;
  for (const value of Object.values(contributing)) {
    if (!isRecord(value)) continue;
    const contribution = num(value.contribution);
    if (contribution < 0 && (!worst || contribution < worst.contribution)) {
      worst = { name: String(value.name ?? ''), contribution };
    }
  }
  return worst;
};

/**
 * Where readiness points are lost, by the MAUT (Multi-Attribute Utility Theory) weighted sum. Readiness is
 * SUM(weight x score) / SUM(weight), so 100 - readiness = SUM(weight share x (100 - score)): each driver's
 * loss is its weight share times its shortfall from 100, and the losses add up to 100 - readiness. Each loss
 * splits into the shortfall of the factor-only score (base score) and the drag of requirement difficulty
 * (base score - final score). Returns no rows when the total weight is 0.
 *
 * @param results - The accepted analysis.
 * @returns One row per driver, largest loss first (ties by name).
 */
export const pointsLostByDriver = (results: AnalysisResponse): DriverPointsLost[] => {
  const details: Record_ = isRecord(results.driver_details) ? (results.driver_details as unknown as Record_) : {};
  const requirements = Array.isArray(results.requirement_assessments) ? results.requirement_assessments : [];
  const entries = Object.entries(details).filter(([, d]) => isRecord(d)) as Array<[string, Record_]>;
  const totalWeight = entries.reduce((sum, [, d]) => sum + num(d.overall_weight), 0);
  if (totalWeight <= 0) return [];
  return entries.map(([id, d]) => {
    const weight = num(d.overall_weight);
    const weightShare = weight / totalWeight;
    const score = num(d.final_score);
    const factorScore = num(d.base_score);
    return {
      id, name: String(d.name ?? id), priority: num(d.priority), weight, weightShare, score, factorScore,
      lost: weightShare * (100 - score),
      fromFactors: weightShare * (100 - factorScore),
      fromDifficulty: weightShare * (factorScore - score),
      worstFactor: worstFactorFor(d.contributing_factors),
      hardestRequirement: hardestRequirementFor(id, requirements),
    };
  }).sort((a, b) => b.lost - a.lost || a.name.localeCompare(b.name));
};

/** A source of loss smaller than this (it shows as 0.0) is left out of the summary sentence. */
const SHOWN_LOSS_FLOOR = 0.05;

/**
 * The summary sentence for the driver that loses the most: the table's row for it in words. Its points
 * lost, then each source that shows (its factors, requirement difficulty) with its points and, where there
 * is one, what the "Biggest cause" column names for it: the factor pulling it down most, the hardest
 * requirement.
 *
 * @param top - The driver with the largest loss.
 * @returns e.g. "Performance loses the most (12.6 points): 8.6 from its factors, the one pulling it down most
 *   being Hardware/Platform Specifics (-5.0), and 4.1 from requirement difficulty, the hardest being
 *   Provider concentration risk mitigation (difficulty 9)."
 */
export const topDriverSentence = (top: DriverPointsLost): string => {
  const parts: string[] = [];
  if (top.fromFactors >= SHOWN_LOSS_FLOOR) {
    const factor = top.worstFactor;
    parts.push(`${top.fromFactors.toFixed(1)} from its factors`
      + (factor ? `, the one pulling it down most being ${factor.name} (${factor.contribution.toFixed(1)})` : ''));
  }
  if (top.fromDifficulty >= SHOWN_LOSS_FLOOR) {
    const req = top.hardestRequirement;
    parts.push(`${top.fromDifficulty.toFixed(1)} from requirement difficulty`
      + (req ? `, the hardest being ${req.text} (difficulty ${req.difficulty})` : ''));
  }
  const lead = `${top.name} loses the most (${top.lost.toFixed(1)} points)`;
  return parts.length ? `${lead}: ${parts.join(', and ')}.` : `${lead}.`;
};

interface ReadinessPointsProps {
  results: AnalysisResponse;
}

/**
 * "Readiness considerations": the readiness tile's detail. Shows each driver's share of the points lost
 * from 100, why (factors short of 100, requirement difficulty), and the biggest single cause, with the
 * MAUT working in "How is this calculated?".
 */
const ReadinessPoints: FC<ReadinessPointsProps> = ({ results }) => {
  const rows = pointsLostByDriver(results);
  const priorityTop = resultPriorityRange(results).max;
  const totalLost = rows.reduce((sum, r) => sum + r.lost, 0);
  const totalWeight = rows.reduce((sum, r) => sum + r.weight, 0);
  const top = rows[0];
  return (
    <Container header={<Header variant="h3">Readiness considerations <InfoTip term="readiness_points_lost" /></Header>}>
      <SpaceBetween size="m">
        <Box variant="p">
          Readiness is {results.overall_score.toFixed(1)} out of 100: the drivers lose {totalLost.toFixed(1)} points between them.
          {top && top.lost > 0 && <> {topDriverSentence(top)}</>}
        </Box>
        <RecordTable<DriverPointsLost>
          fontSize={SUMMARY_TABLE_FONT_PX}
          columns={[
            { id: 'driver', header: 'Driver', cell: (r) => r.name },
            { id: 'priority', header: 'Priority', cell: (r) => `${r.priority}/${priorityTop}`, align: 'right' },
            { id: 'score', header: 'Score', cell: (r) => r.score.toFixed(1), align: 'right' },
            { id: 'lost', header: 'Points lost', cell: (r) => <strong>{r.lost.toFixed(1)}</strong>, align: 'right' },
            { id: 'factors', header: <>From factors <InfoTip term="readiness_from_factors" /></>, cell: (r) => r.fromFactors.toFixed(1), align: 'right' },
            { id: 'difficulty', header: <>From requirement difficulty <InfoTip term="readiness_from_difficulty" /></>, cell: (r) => r.fromDifficulty.toFixed(1), align: 'right' },
            { id: 'cause', header: 'Biggest cause', text: true, cell: (r) => [
              r.worstFactor ? `${r.worstFactor.name} (${r.worstFactor.contribution.toFixed(1)})` : null,
              r.hardestRequirement ? `${r.hardestRequirement.text} (difficulty ${r.hardestRequirement.difficulty})` : null,
            ].filter(Boolean).join('; ') || '—' },
          ]}
          items={rows}
        />

        <ExpandableSection headerText="How is this calculated?">
          <SpaceBetween size="m">
            <div>
              <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>MAUT Method <InfoTip term="workload_assessment" /></div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                We use the Multi-Attribute Utility Theory (MAUT) method to show where readiness points are lost. The method works by
                weighting each driver's shortfall from 100 by its share of the priority weights, so the shortfalls add up exactly to 100
                minus readiness, then splitting each driver's shortfall into what its factors leave short of 100 and what requirement
                difficulty takes off:
              </div>
              <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                <div>Weight Share = Weight ÷ SUM(Weight)</div>
                <div>Points Lost = Weight Share × (100 − Driver Score)</div>
                <div>From Factors = Weight Share × (100 − Factor-Only Score)</div>
                <div>From Requirement Difficulty = Weight Share × (Factor-Only Score − Driver Score)</div>
              </div>
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Weight Shares</div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>Each driver's priority weight divided by the sum of all weights.</div>
              <Table
                variant="embedded"
                columnDefinitions={[
                  { id: 'driver', header: 'Driver', cell: (r) => r.name },
                  { id: 'priority', header: 'Priority', cell: (r) => `${r.priority}/${priorityTop}` },
                  { id: 'weight', header: 'Weight', cell: (r) => r.weight.toFixed(2) },
                  { id: 'op', header: '', cell: () => '÷' },
                  { id: 'sum', header: 'SUM(Weight)', cell: () => totalWeight.toFixed(2) },
                  { id: 'eq', header: '', cell: () => '=' },
                  { id: 'share', header: 'Weight Share', cell: (r) => <strong>{r.weightShare.toFixed(3)}</strong> },
                ]}
                items={rows}
              />
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Points Lost</div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>Each driver's weight share times its shortfall from 100.</div>
              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                {rows.map(r => (
                  <div key={r.id}>{r.name}: {r.weightShare.toFixed(3)} × (100 − {r.score.toFixed(1)}) = {r.lost.toFixed(1)}</div>
                ))}
                <div style={{ fontWeight: 700, marginTop: 4 }}>
                  SUM(Points Lost) = {totalLost.toFixed(1)} = 100 − {results.overall_score.toFixed(1)}
                </div>
              </div>
            </div>

            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Split by Cause</div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                The factor-only score is the driver's score from its factors before requirement difficulty is applied.
              </div>
              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                {rows.map(r => (
                  <div key={r.id}>
                    {r.name}: {r.weightShare.toFixed(3)} × (100 − {r.factorScore.toFixed(1)}) + {r.weightShare.toFixed(3)} × ({r.factorScore.toFixed(1)} − {r.score.toFixed(1)}) = {r.fromFactors.toFixed(1)} + {r.fromDifficulty.toFixed(1)} = {r.lost.toFixed(1)}
                  </div>
                ))}
                {rows.length > 1 && (
                  <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 4, fontFamily: 'inherit' }}>Each value is shown to one decimal; the sums use the unrounded values.</div>
                )}
              </div>
            </div>
          </SpaceBetween>
        </ExpandableSection>
      </SpaceBetween>
    </Container>
  );
};

export default ReadinessPoints;
