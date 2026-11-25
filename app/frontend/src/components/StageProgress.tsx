/**
 * A spinner with a line of text saying what the tool is doing, used by pages/Assessment and
 * pages/UploadReview while an analysis or check runs. For an analysis job the backend reports its stage
 * (starting, preparing, ai_stages, scoring, finishing), passed in as `stage`. A stage listed in
 * REPORTED_STAGE_TEXT is shown as it is. During ai_stages, which runs requirement analysis, factor tiering
 * and gravity scoring in parallel, and whenever no stage is reported, the text cycles through `stages`.
 */
import { useEffect, useState } from 'react';
import type { FC } from 'react';
import Spinner from '@cloudscape-design/components/spinner';
import Box from '@cloudscape-design/components/box';

/** Text for each non-AI stage an analysis job reports (set in the backend's job_service and analysis_service). */
export const REPORTED_STAGE_TEXT: Record<string, string> = {
  starting: 'Starting your analysis…',
  preparing: 'Preparing your answers…',
  scoring: 'Calculating your readiness score…',
  finishing: 'Building your results…',
};

// Default narration: what the analysis produces.
const DEFAULT_STAGES = [
  'Linking your answers to requirements…',
  'Scoring readiness factors…',
  'Calculating your readiness score…',
  'Calculating provider gravities…',
  'Gathering supporting evidence…',
  'Building heatmaps…',
];

interface StageProgressProps {
  active: boolean;
  stages?: string[];
  /** Milliseconds each narration line is shown; short, so the cycle passes through all of them. */
  intervalMs?: number;
  /** Stage the analysis job last reported; a stage in REPORTED_STAGE_TEXT is shown as it is. */
  stage?: string;
}

/** Shows the spinner and current text while `active`; renders nothing otherwise. */
const StageProgress: FC<StageProgressProps> = ({ active, stages = DEFAULT_STAGES, intervalMs = 1200, stage }) => {
  const [i, setI] = useState(0);

  useEffect(() => {
    if (!active) { setI(0); return; }
    const id = window.setInterval(() => setI((p) => (p + 1) % stages.length), intervalMs);
    return () => window.clearInterval(id);
  }, [active, stages.length, intervalMs]);

  if (!active) return null;

  return (
    <Box textAlign="center" padding={{ vertical: 'l' }}>
      <Spinner size="large" />
      <Box variant="p" margin={{ top: 's' }} fontWeight="bold">{(stage && REPORTED_STAGE_TEXT[stage]) || stages[i]}</Box>
      <Box variant="small" color="text-body-secondary" margin={{ top: 'xxs' }}>
        Working through the scoring pipeline — this takes a few moments.
      </Box>
    </Box>
  );
};

export default StageProgress;
