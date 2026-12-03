/**
 * Home page: the three ways into the app.
 *
 * Start Interactive Assessment opens the workload form. Upload Scenario reads a saved scenario file into
 * sessionStorage (`uploadedScenario`) and opens Upload Review. Upload Analysis Report reads an exported report
 * into the sessionStorage keys that Results reads, then opens Results.
 */
import { useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Button from '@cloudscape-design/components/button';
import Box from '@cloudscape-design/components/box';
import ContentLayout from '@cloudscape-design/components/content-layout';
import { reportFromWire, scenarioFromWire, scenarioToInternal } from '../utils/adapters';
import { clearAssessmentSession } from '../utils/session';
import { getQuestions } from '../api/client';
import { computeCompletionSummary } from '../utils/assessmentCompletion';
import { REVIEW_RESULT_KEY } from '../utils/reviewReturn';

/** Render the home page and handle the scenario and report file uploads. */
export default function Home() {
  const navigate = useNavigate();
  const scenarioInputRef = useRef<HTMLInputElement>(null);
  const reportInputRef = useRef<HTMLInputElement>(null);

  /** Read a scenario file: validate it, clear the earlier assessment, keep it as `uploadedScenario` and open Upload Review. An invalid file shows an alert. */
  const handleScenarioUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (e) => {
      try {
        const scenario = scenarioFromWire(JSON.parse(e.target?.result as string));
        clearAssessmentSession();
        sessionStorage.setItem('uploadedScenario', JSON.stringify(scenario));
        navigate('/upload-review');
      } catch (error) {
        alert(error instanceof Error ? `Invalid scenario file: ${error.message}` : 'Invalid scenario JSON file.');
      }
    };
    reader.readAsText(file);
  };

  /** Read a saved report: validate it, clear the earlier assessment, put its result, workload, priorities, answers, review edits, completion and configuration into the session keys Results reads, and open Results. A report built on an incomplete assessment is flagged for acknowledgement. An invalid file shows an alert. */
  const handleReportUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = async (e) => {
      try {
        const rawReport = JSON.parse(e.target?.result as string) as Record<string, unknown>;
        const report = reportFromWire(rawReport);
        const { workloadInfo, answers } = scenarioToInternal(report);
        clearAssessmentSession();
        sessionStorage.setItem('analysisResults', JSON.stringify(report.analysis_results));
        sessionStorage.removeItem(REVIEW_RESULT_KEY); // a new result: no earlier review to return to
        sessionStorage.setItem('workloadInfo', JSON.stringify(workloadInfo));
        sessionStorage.setItem('driverPriorities', JSON.stringify(report.driver_priorities));
        sessionStorage.setItem('answers', JSON.stringify(answers));
        // Load the user's Review & Adjust overrides and rationale from the report, as a scenario upload does,
        // so the Review screen shows what they set. A report without review edits clears any left in session.
        if (report.review_edits) {
          sessionStorage.setItem('reviewEdits', JSON.stringify(report.review_edits));
        } else {
          sessionStorage.removeItem('reviewEdits');
        }
        // Keep per-question completion so a re-download preserves it and the completeness check below can
        // flag a report built on a partial assessment.
        if (report.question_completion) {
          sessionStorage.setItem('questionCompletion', JSON.stringify(report.question_completion));
        } else {
          sessionStorage.removeItem('questionCompletion');
        }
        sessionStorage.setItem('importedReportInfo', JSON.stringify({
          reportVersion: report.report_version,
          exportedAt: report.exported_at,
        }));
        sessionStorage.setItem('reportModelConfig', JSON.stringify(report.model_configuration));
        // Completeness check: when the report was built on an assessment with unanswered questions, Results
        // asks the user to acknowledge that before showing the report.
        try {
          const questions = await getQuestions();
          const summary = computeCompletionSummary(questions, report.question_completion);
          if (!summary.complete) {
            sessionStorage.setItem('reportIncompleteAck', JSON.stringify({ answered: summary.answered, total: summary.total }));
          } else {
            sessionStorage.removeItem('reportIncompleteAck');
          }
        } catch {
          // When the questions cannot be loaded, the report opens without the completeness check.
          sessionStorage.removeItem('reportIncompleteAck');
        }
        navigate('/results');
      } catch (error) {
        alert(error instanceof Error ? `Invalid report file: ${error.message}` : 'Invalid report JSON file.');
      }
    };
    reader.readAsText(file);
  };

  return (
    <ContentLayout
      header={
        <Header variant="h1" description="Workload Placement Assessment">
          Multicloud Placement Advisor
        </Header>
      }
    >
      <Container>
        <SpaceBetween size="l" alignItems="center">
          <Box textAlign="center" padding={{ top: 'l', bottom: 'l' }}>
            <SpaceBetween size="l" alignItems="center">
              <Button
                variant="primary"
                onClick={() => navigate('/workload-context')}
                fullWidth
              >
                Start Interactive Assessment
              </Button>
              <Box variant="small" color="text-body-secondary" textAlign="center">Answer guided questions about your workload to generate placement findings.</Box>

              <SpaceBetween size="xs" alignItems="center">
                <input
                  ref={scenarioInputRef}
                  type="file"
                  accept=".json"
                  onChange={handleScenarioUpload}
                  style={{ display: 'none' }}
                />
                <Button
                  variant="normal"
                  fullWidth
                  onClick={() => scenarioInputRef.current?.click()}
                >
                  Upload Scenario
                </Button>
                <Box variant="small" color="text-body-secondary" textAlign="center">Re-run analysis on a previously saved set of inputs.</Box>

                <input
                  ref={reportInputRef}
                  type="file"
                  accept=".json"
                  onChange={handleReportUpload}
                  style={{ display: 'none' }}
                />
                <Button
                  variant="normal"
                  fullWidth
                  onClick={() => reportInputRef.current?.click()}
                >
                  Upload Analysis Report
                </Button>
                <Box variant="small" color="text-body-secondary" textAlign="center">View the results of a previously exported full analysis.</Box>
              </SpaceBetween>
            </SpaceBetween>
          </Box>
        </SpaceBetween>
      </Container>
    </ContentLayout>
  );
}
