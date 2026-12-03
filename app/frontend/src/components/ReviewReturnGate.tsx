/**
 * The gate pages/ReviewAdjust shows before opening, when the user comes back from Results. It compares the
 * live configuration hash (GET /api/v1/config/provenance) with the one the review-stage result was produced with,
 * and the choices it offers update session storage through utils/reviewReturn.
 */
import { useEffect, useState, type FC } from 'react';
import { useNavigate } from 'react-router-dom';
import ContentLayout from '@cloudscape-design/components/content-layout';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Box from '@cloudscape-design/components/box';
import Button from '@cloudscape-design/components/button';
import Alert from '@cloudscape-design/components/alert';
import Spinner from '@cloudscape-design/components/spinner';
import { getConfigProvenance } from '../api/client';
import type { AnalysisResponse } from '../types';
import { readSessionJson } from '../utils/session';
import {
  ANALYSIS_RESULTS_KEY, REVIEW_RESULT_KEY, keepChanges, prepareRerun, returnState, startAgain, type ReturnState,
} from '../utils/reviewReturn';

interface Props {
  /** Called once the session holds the result Review & Adjust should open with. */
  onReady: () => void;
}

/**
 * Shown when the user comes back to Review & Adjust from Results. It checks whether the configuration has changed
 * since the analysis ran and offers: keep my changes or start again when it has not, or run the analysis again
 * when it has. When there is nothing to return to, it calls `onReady` straight away.
 */
const ReviewReturnGate: FC<Props> = ({ onReady }) => {
  const navigate = useNavigate();
  const [state, setState] = useState<ReturnState | null>(null);
  const [error, setError] = useState<string | null>(null);

  /** Compare the live configuration's fingerprint with the review-stage result's. Opens Review & Adjust at once
   *  when there is nothing to return to; otherwise shows the choice for the state found. */
  const check = async () => {
    setError(null);
    setState(null);
    try {
      const { hash } = await getConfigProvenance();
      const next = returnState(readSessionJson<AnalysisResponse>(ANALYSIS_RESULTS_KEY),
        readSessionJson<AnalysisResponse>(REVIEW_RESULT_KEY), hash);
      if (next === 'not-a-return' || next === 'no-review-result') {
        onReady();
        return;
      }
      setState(next);
    } catch {
      setError('The configuration could not be checked. Check the service connection and try again.');
    }
  };

  useEffect(() => { void check(); }, []); // eslint-disable-line react-hooks/exhaustive-deps

  /** Apply the chosen session change, then let Review & Adjust open. */
  const choose = (apply: () => void) => { apply(); onReady(); };

  return (
    <ContentLayout header={<Header variant="h1">Review &amp; Adjust</Header>}>
      {error ? (
        <Alert type="error" header="Configuration check failed" action={<Button onClick={() => void check()}>Retry</Button>}>
          {error}
        </Alert>
      ) : state === null ? (
        <Box textAlign="center" padding={{ top: 'xxl' }}><Spinner size="large" /></Box>
      ) : state === 'unchanged' ? (
        <Container header={<Header variant="h2">You have already accepted this review</Header>}>
          <SpaceBetween size="m">
            <Box>Keep the changes you made, or start again from the AI's values. Either way, Accept and Continue calculates the result again.</Box>
            <SpaceBetween size="xs" direction="horizontal">
              <Button variant="primary" onClick={() => choose(keepChanges)}>Keep my changes</Button>
              <Button onClick={() => choose(startAgain)}>Start again from the AI's values</Button>
            </SpaceBetween>
          </SpaceBetween>
        </Container>
      ) : (
        <Container header={<Header variant="h2">The configuration has changed</Header>}>
          <SpaceBetween size="m">
            <Box>The configuration has changed since this analysis ran, so the AI's values may be different. The analysis runs again with your answers, and Review &amp; Adjust starts afresh.</Box>
            <SpaceBetween size="xs" direction="horizontal">
              <Button variant="primary" onClick={() => { prepareRerun(); navigate('/assessment'); }}>Run the analysis again</Button>
              <Button onClick={() => navigate('/results')}>Back to Results</Button>
            </SpaceBetween>
          </SpaceBetween>
        </Container>
      )}
    </ContentLayout>
  );
};

export default ReviewReturnGate;
