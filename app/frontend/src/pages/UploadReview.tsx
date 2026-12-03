/**
 * Upload Review page: checks an uploaded scenario file and runs the analysis on it.
 *
 * Home stores the parsed file in sessionStorage as `uploadedScenario`. The page first runs a local completeness
 * check against questions.json. A complete scenario goes straight on; an incomplete one stops so the user can
 * return to the assessment or continue with "No" for every unanswered question. Every Yes answer with text is then
 * sent to the answer check (`validateAnswer`), and the analysis runs (`submitAnalysis`). The result is stored as
 * `analysisResults` and Review & Adjust opens. Failed checks, answers that need clarification and a failed
 * analysis each stop the flow with their own screen.
 */
import { isDecisionId } from '../utils/questionSections';
import { useEffect, useRef, useState } from 'react';
import { AnswerText, type AnswerSource } from '../components/AnswerText';
import { useNavigate } from 'react-router-dom';
import { failureFromError, getQuestions, submitAnalysis, validateAnswer } from '../api/client';
import StageProgress from '../components/StageProgress';
import FailurePanel from '../components/FailurePanel';
import type { Question } from '../types';
import type { AiFailure, ScenarioFileWire, QuestionCompletion, QuestionResponseWire } from '../types/contracts';
import { providerTiersFromWire, scenarioFromWire, scenarioToInternal, storedAnswerFromResponse } from '../utils/adapters';
import { computeCompletionSummary, type CompletionSummary } from '../utils/assessmentCompletion';
import {
  createAnswerValidationEvent,
  mergeAnswerValidationMetadata,
  recordAnswerValidationEvent,
} from '../utils/answerValidation';
import { clearAssessmentSession, PENDING_CLARIFICATIONS_KEY, readSessionJson } from '../utils/session';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Button from '@cloudscape-design/components/button';
import Box from '@cloudscape-design/components/box';
import StatusIndicator from '@cloudscape-design/components/status-indicator';
import Alert from '@cloudscape-design/components/alert';
import ContentLayout from '@cloudscape-design/components/content-layout';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import { REVIEW_RESULT_KEY } from '../utils/reviewReturn';

// Messages shown in turn during the completeness check, with the same StageProgress view as the analysis.
const COMPLETION_CHECK_STAGES = [
  'Checking question completion…',
  'Checking assessment progress…',
  'Checking completed question sections…',
];

// Messages shown in turn, on a short repeating interval, while the answers are checked before the analysis.
const VALIDATION_STAGES = [
  'Checking your question responses…',
  'Validating answer sufficiency…',
  'Gathering supporting evidence…',
  'Applying your saved overrides…',
  'Preparing the analysis…',
];

interface ClarificationIssue {
  questionId: string;
  question: Question;
  currentAnswer: AnswerSource;
  followUpQuestions: string[];
}

/** Phases of the upload flow. 'checking' is the completeness check (it loads questions.json but runs no
 *  answer check or analysis). A complete scenario goes straight on to 'validating' and 'analysing'; only an
 *  incomplete one stops at 'choice' so the user decides how to continue. */
type Phase = 'checking' | 'choice' | 'validating' | 'analysing' | 'clarifications' | 'check_failed'
  | 'analysis_failed' | 'error';

/** How many answer checks run at the same time. */
const CHECK_CONCURRENCY = 5;

type ValidatableEntry = { response: QuestionResponseWire; question: Question };

/** A response's text in the answer-check request's shape: its named object, never a joined string. */
const checkFieldsOf = (response: QuestionResponseWire) =>
  isDecisionId(response.question_id, { providerAnswers: response.provider_answers })
    ? { provider_answers: response.provider_answers ?? {} }
    : { workload_answer: response.workload_answer ?? '' };

/** True when a Yes response carries text in the object for its question type. */
const hasText = (response: QuestionResponseWire): boolean => {
  const texts = isDecisionId(response.question_id, { providerAnswers: response.provider_answers })
    ? Object.values(response.provider_answers ?? {})
    : [response.workload_answer ?? ''];
  return response.answer && texts.some((text) => text.trim().length > 0);
};

/** An answer check that failed, kept so Retry failed checks re-runs only these. */
interface FailedCheck {
  entry: ValidatableEntry;
  failure: AiFailure;
}

/** A response (wire or stored) without its answer-check result, so the analysis treats it as unvalidated. */
const withoutCheckResult = <T extends object>(response: T): T => {
  const copy = { ...response } as Record<string, unknown>;
  for (const key of ['severity_tier', 'supporting_finding_id', 'supporting_evidence', 'provider_tiers',
    'severityTier', 'supportingFindingId', 'supportingEvidence', 'providerTiers']) {
    delete copy[key];
  }
  return copy as T;
};

/** Wire fields from an answer check's metadata (tier, evidence, per-provider tiers). */
const answerCheckFields = (aiMeta: Record<string, unknown>): Partial<QuestionResponseWire> => {
  const providerTiers = providerTiersFromWire(aiMeta.provider_tiers);
  return {
    severity_tier: String(aiMeta.severity_tier || ''),
    supporting_finding_id: String(aiMeta.supporting_finding_id || ''),
    supporting_evidence: String(aiMeta.supporting_evidence || ''),
    ...(providerTiers ? { provider_tiers: providerTiers } : {}),
  };
};

/** Write the scenario's workload, priorities, answers, review edits and completion into sessionStorage. */
const storeScenarioSession = (scenario: ScenarioFileWire): void => {
  const { workloadInfo, answers } = scenarioToInternal(scenario);
  sessionStorage.setItem('workloadInfo', JSON.stringify(workloadInfo));
  sessionStorage.setItem('driverPriorities', JSON.stringify(scenario.driver_priorities));
  sessionStorage.setItem('answers', JSON.stringify(answers));
  // Keep the user's saved Review & Adjust overrides so the Review screen shows what they set. A file without
  // review edits clears any left in session.
  if (scenario.review_edits) {
    sessionStorage.setItem('reviewEdits', JSON.stringify(scenario.review_edits));
  } else {
    sessionStorage.removeItem('reviewEdits');
  }
  // Restore per-question completion so the assessment progress bar shows how far the user got. Without it every
  // question counts as not_answered (shown grey).
  if (scenario.question_completion) {
    sessionStorage.setItem('questionCompletion', JSON.stringify(scenario.question_completion));
  } else {
    sessionStorage.removeItem('questionCompletion');
  }
};

/** Render the upload flow for the scenario in `uploadedScenario`. */
export default function UploadReview() {
  const navigate = useNavigate();
  const [phase, setPhase] = useState<Phase>('checking');
  const [error, setError] = useState<string | null>(null);
  const [analysisStage, setAnalysisStage] = useState<string | undefined>(undefined);
  const [clarifications, setClarifications] = useState<ClarificationIssue[]>([]);
  const [summary, setSummary] = useState<CompletionSummary | null>(null);
  const [failedChecks, setFailedChecks] = useState<FailedCheck[]>([]);
  const [analysisFailure, setAnalysisFailure] = useState<AiFailure | null>(null);
  const scenarioRef = useRef<ScenarioFileWire | null>(null);
  // Kept across Retry failed checks and Retry analysis, so successful checks are not repeated.
  const analysisScenarioRef = useRef<ScenarioFileWire | null>(null);
  const checkedFieldsRef = useRef(new Map<string, Partial<QuestionResponseWire>>());
  const clarificationsRef = useRef<ClarificationIssue[]>([]);
  const failedChecksRef = useRef<FailedCheck[]>([]);
  const controllerRef = useRef<AbortController | null>(null);

  // ── Completeness check (no answer check or analysis) ──
  useEffect(() => {
    const scenarioStr = sessionStorage.getItem('uploadedScenario');
    if (!scenarioStr) { navigate('/'); return; }
    let scenario: ScenarioFileWire;
    try {
      scenario = scenarioFromWire(JSON.parse(scenarioStr));
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Invalid scenario file.');
      setPhase('error');
      return;
    }
    scenarioRef.current = scenario;
    storeScenarioSession(scenario);
    sessionStorage.removeItem('analysisResults');
    sessionStorage.removeItem('analysisModelConfig');
    sessionStorage.removeItem('reportModelConfig');
    sessionStorage.removeItem('importedReportInfo');

    let cancelled = false;
    const startedAt = Date.now();
    // The check itself is almost instant; this minimum time lets the progress view show its stages.
    const MIN_CHECK_MS = 1400;
    getQuestions()
      .then((questions) => {
        if (cancelled) return;
        const result = computeCompletionSummary(questions, scenario.question_completion);
        const settle = () => {
          if (cancelled) return;
          setSummary(result);
          // Complete: nothing to decide, so validate and analyse straight away.
          if (result.complete) void runAnalysis({ defaultUnansweredToNo: false });
          else setPhase('choice');
        };
        const elapsed = Date.now() - startedAt;
        if (elapsed >= MIN_CHECK_MS) settle();
        else window.setTimeout(settle, MIN_CHECK_MS - elapsed);
      })
      .catch((e) => {
        if (cancelled) return;
        setError(e instanceof Error ? e.message : 'Could not load the question set.');
        setPhase('error');
      });
    return () => { cancelled = true; };
  }, [navigate]);

  // ── Answer checks and analysis ──
  /** One answer check: a success stores its tier and evidence with the answer, and a response that needs
   *  clarification is kept for the clarifications screen; a failure is kept, with its causes, for Retry failed
   *  checks. No default tier is filled in. */
  const checkOne = async (entry: ValidatableEntry, signal: AbortSignal): Promise<void> => {
    const { response, question } = entry;
    const scenario = analysisScenarioRef.current;
    if (!scenario) return;
    try {
      const validation = await validateAnswer({
        question_id: response.question_id,
        priorities: scenario.driver_priorities,
        workload_info: JSON.stringify(scenarioToInternal(scenario).workloadInfo),
        ...checkFieldsOf(response),
      }, signal);
      const needsClarification = validation.needs_clarification
        || (!validation.is_complete && validation.follow_up_questions.length > 0);
      recordAnswerValidationEvent(createAnswerValidationEvent(
        response.question_id,
        'upload-review',
        needsClarification ? 'clarification' : 'complete',
        validation,
      ));
      if (needsClarification) {
        clarificationsRef.current.push({
          questionId: response.question_id,
          question,
          currentAnswer: response,
          followUpQuestions: validation.follow_up_questions,
        });
      }
      const aiMeta = validation.ai_metadata;
      if (aiMeta?.severity_tier) {
        const checked = answerCheckFields(aiMeta);
        checkedFieldsRef.current.set(response.question_id, checked);
        const stored = JSON.parse(sessionStorage.getItem('answers') || '{}');
        if (stored[response.question_id]) {
          stored[response.question_id] = { ...stored[response.question_id], ...storedAnswerFromResponse({
            ...response, ...checked,
          }) };
          sessionStorage.setItem('answers', JSON.stringify(stored));
        }
      }
    } catch (checkError) {
      if (signal.aborted) return;
      console.error(`Answer check failed for ${response.question_id}:`, checkError);
      failedChecksRef.current.push({ entry, failure: failureFromError(checkError) });
    }
  };

  /** Check the given answers (five at a time), then go on: failed checks stop here for the user, then
   *  clarifications, else the analysis. */
  const runChecks = async (entries: ValidatableEntry[]) => {
    const controller = new AbortController();
    controllerRef.current = controller;
    setPhase('validating');
    const rerun = new Set(entries);
    failedChecksRef.current = failedChecksRef.current.filter(({ entry }) => !rerun.has(entry));
    const queue = [...entries];
    const worker = async () => {
      for (let next = queue.shift(); next && !controller.signal.aborted; next = queue.shift()) {
        await checkOne(next, controller.signal);
      }
    };
    await Promise.all(Array.from({ length: CHECK_CONCURRENCY }, worker));
    if (controller.signal.aborted) return;
    proceedAfterChecks();
  };

  /** After a round of checks: show the failed checks, else the clarifications (and set `uploadMode`), else run the analysis. */
  const proceedAfterChecks = () => {
    if (failedChecksRef.current.length > 0) {
      setFailedChecks([...failedChecksRef.current]);
      setPhase('check_failed');
      return;
    }
    if (clarificationsRef.current.length > 0) {
      setClarifications([...clarificationsRef.current]);
      sessionStorage.setItem('uploadMode', 'true');
      sessionStorage.setItem('validationIssues', JSON.stringify(clarificationsRef.current));
      sessionStorage.setItem(PENDING_CLARIFICATIONS_KEY, JSON.stringify(clarificationsRef.current.map((c) => c.questionId)));
      setPhase('clarifications');
      return;
    }
    void analyse();
  };

  /** The user chooses to go on without the failed checks: those answers are unvalidated, so the analysis
   *  scores them by their rank-order centroid (ROC) value, and any tier saved in the file is dropped. */
  const continueWithoutFailedChecks = () => {
    const scenario = analysisScenarioRef.current;
    if (!scenario) return;
    const skipped = new Set(failedChecksRef.current.map(({ entry }) => entry.response.question_id));
    const stored = JSON.parse(sessionStorage.getItem('answers') || '{}');
    const completion = readSessionJson<Record<string, QuestionCompletion>>('questionCompletion') ?? {};
    for (const questionId of skipped) {
      recordAnswerValidationEvent(createAnswerValidationEvent(questionId, 'upload-review', 'skipped'));
      if (stored[questionId]) stored[questionId] = withoutCheckResult(stored[questionId]);
      completion[questionId] = 'skipped';
      checkedFieldsRef.current.delete(questionId);
    }
    sessionStorage.setItem('answers', JSON.stringify(stored));
    sessionStorage.setItem('questionCompletion', JSON.stringify(completion));
    analysisScenarioRef.current = {
      ...scenario,
      question_completion: completion,
      question_responses: scenario.question_responses.map(
        (response) => (skipped.has(response.question_id) ? withoutCheckResult(response) : response),
      ),
    };
    failedChecksRef.current = [];
    setFailedChecks([]);
    proceedAfterChecks();
  };

  /** The analysis on the checked answers. Success stores the result as `analysisResults` and opens Review &
   *  Adjust; a failure keeps the checks, so Retry analysis re-runs only the analysis. */
  const analyse = async () => {
    const scenario = analysisScenarioRef.current;
    if (!scenario) return;
    const controller = new AbortController();
    controllerRef.current = controller;
    sessionStorage.removeItem('uploadMode');
    sessionStorage.removeItem('validationIssues');
    sessionStorage.removeItem(PENDING_CLARIFICATIONS_KEY);
    sessionStorage.removeItem('analysisModelConfig');
    setAnalysisStage(undefined);
    setPhase('analysing');
    const checkedScenario = {
      ...scenario,
      question_responses: scenario.question_responses.map(
        (response) => ({ ...response, ...(checkedFieldsRef.current.get(response.question_id) ?? {}) }),
      ),
    };
    try {
      const analysisResult = await submitAnalysis(checkedScenario, {
        signal: controller.signal, onPending: (_status, stage) => setAnalysisStage(stage),
      });
      const resultWithValidation = mergeAnswerValidationMetadata(analysisResult);
      sessionStorage.setItem('analysisResults', JSON.stringify(resultWithValidation));
      sessionStorage.removeItem(REVIEW_RESULT_KEY); // a new result: no earlier review to return to
      navigate('/review');
    } catch (analysisError) {
      if (controller.signal.aborted) return;
      console.error('Scenario analysis failed:', analysisError);
      setAnalysisFailure(failureFromError(analysisError));
      setPhase('analysis_failed');
    }
  };

  /** Start the answer checks on the scenario. With `defaultUnansweredToNo` an unanswered question is analysed as
   *  "No" (its completion state does not change); then every Yes answer with text is checked. */
  const runAnalysis = async (opts: { defaultUnansweredToNo: boolean }) => {
    const scenario = scenarioRef.current;
    if (!scenario) return;
    setPhase('validating');
    let questions: Question[];
    try {
      questions = await getQuestions();
    } catch (loadError) {
      setError(loadError instanceof Error && loadError.message ? loadError.message : 'Could not load the question set.');
      setPhase('error');
      return;
    }

    // Build the scenario to analyse. For the "Review & Adjust" choice on an incomplete upload, add a "No" for
    // every not_answered question so the analysis runs on a complete set. question_completion is not changed,
    // so those questions stay not_answered and a re-downloaded scenario shows the incomplete screen again.
    let analysisScenario = scenario;
    if (opts.defaultUnansweredToNo) {
      const presentIds = new Set(scenario.question_responses.map((r) => r.question_id));
      const completion = scenario.question_completion ?? {};
      const defaults: QuestionResponseWire[] = [];
      for (const q of questions) {
        const state: QuestionCompletion = completion[q.id] ?? 'not_answered';
        if (state === 'not_answered' && !presentIds.has(q.id)) {
          defaults.push({ question_id: q.id, answer: false, confidence: 'high' });
        }
      }
      analysisScenario = { ...scenario, question_responses: [...scenario.question_responses, ...defaults] };
    }
    analysisScenarioRef.current = analysisScenario;
    checkedFieldsRef.current = new Map();
    clarificationsRef.current = [];

    const toValidate: ValidatableEntry[] = [];
    for (const response of analysisScenario.question_responses) {
      if (!hasText(response)) continue;
      const question = questions.find((item) => item.id === response.question_id);
      if (!question) continue;
      toValidate.push({ response, question });
    }
    await runChecks(toValidate);
  };

  /** "Return to Assessment": open the question flow at the earliest not-answered question. No analysis is run. */
  const returnToAssessment = () => {
    sessionStorage.removeItem('uploadMode');
    sessionStorage.removeItem('validationIssues');
    sessionStorage.removeItem(PENDING_CLARIFICATIONS_KEY);
    if (summary?.firstUnanswered) {
      sessionStorage.setItem('resumeQuestionId', summary.firstUnanswered);
    }
    navigate('/assessment');
  };

  // ── Render ──
  if (phase === 'checking' || phase === 'validating' || phase === 'analysing') {
    return (
      <ContentLayout header={<Header variant="h1">Scenario Validation</Header>}>
        <Box textAlign="center" padding={{ top: 'xxxl' }}>
          {phase === 'checking'
            ? <StageProgress active stages={COMPLETION_CHECK_STAGES} intervalMs={450} />
            : phase === 'analysing'
              ? <StageProgress active stage={analysisStage} />
              : <StageProgress active stages={VALIDATION_STAGES} />}
        </Box>
      </ContentLayout>
    );
  }

  if (phase === 'error') {
    return (
      <ContentLayout header={<Header variant="h1">Scenario Validation</Header>}>
        <Alert
          type="error"
          header="Scenario could not be processed"
          action={<Button onClick={() => window.location.reload()}>Retry</Button>}
        >
          {error} No analysis was started. Correct the scenario and try again.
        </Alert>
      </ContentLayout>
    );
  }

  if (phase === 'check_failed') {
    const count = failedChecks.length;
    return (
      <ContentLayout header={<Header variant="h1">Scenario Validation</Header>}>
        <SpaceBetween size="l">
          <Alert
            type="error"
            header={`${count} answer${count === 1 ? '' : 's'} could not be checked`}
            action={(
              <SpaceBetween size="xs" direction="horizontal">
                <Button onClick={() => void runChecks(failedChecks.map(({ entry }) => entry))}>Retry failed checks</Button>
                <Button onClick={continueWithoutFailedChecks}>Continue without validation</Button>
              </SpaceBetween>
            )}
          >
            The other answers were checked and are kept. Retry the failed checks, or continue without them:
            those answers are then treated as not validated, and their tier and score are calculated by ROC
            from the authored tier examples. No analysis has been started.
          </Alert>
          {failedChecks.map(({ entry, failure }) => (
            <FailurePanel
              key={entry.response.question_id}
              header={`${entry.response.question_id}: ${entry.question.text}`}
              failure={failure}
              retryLabel="Retry check"
              onRetry={() => void runChecks([entry])}
            />
          ))}
        </SpaceBetween>
      </ContentLayout>
    );
  }

  if (phase === 'analysis_failed' && analysisFailure) {
    return (
      <ContentLayout header={<Header variant="h1">Scenario Validation</Header>}>
        <FailurePanel
          header="The analysis failed"
          failure={analysisFailure}
          retryLabel="Retry analysis"
          onRetry={() => void analyse()}
        />
      </ContentLayout>
    );
  }

  if (phase === 'clarifications') {
    return (
      <ContentLayout header={<Header variant="h1">Scenario Validation</Header>}>
        <SpaceBetween size="l">
          <Alert type="info" header={`${clarifications.length} area${clarifications.length > 1 ? 's' : ''} require${clarifications.length === 1 ? 's' : ''} clarification`}>
            Please provide additional details for the following questions.
          </Alert>
          <Container>
            <SpaceBetween size="m">
              {clarifications.map((item, idx) => (
                <ExpandableSection key={item.questionId} headerText={`${idx + 1}. ${item.question.text}`} defaultExpanded>
                  <SpaceBetween size="xs">
                    <Box variant="small"><strong>Current answer:</strong> <AnswerText source={item.currentAnswer} /></Box>
                    <Alert type="info" header="Clarification needed:">
                      <ul style={{ margin: 0, paddingLeft: '20px' }}>
                        {item.followUpQuestions.map((question, index) => <li key={index}>{question}</li>)}
                      </ul>
                      <Box variant="small" margin={{ top: 'xs' }}>
                        Add these details to the answer in your own words; it is checked on its own, so a reply like &quot;c&quot; cannot be understood.
                      </Box>
                    </Alert>
                  </SpaceBetween>
                </ExpandableSection>
              ))}
            </SpaceBetween>
          </Container>
          <SpaceBetween size="xs" direction="horizontal">
            <Button onClick={() => { clearAssessmentSession(); navigate('/'); }}>Cancel</Button>
            <Button variant="primary" onClick={() => navigate('/assessment')}>Provide Clarifications</Button>
          </SpaceBetween>
        </SpaceBetween>
      </ContentLayout>
    );
  }

  // phase === 'choice': the scenario is incomplete and the user decides.
  return (
    <ContentLayout header={<Header variant="h1">Scenario Validation</Header>}>
      <SpaceBetween size="l">
        {summary && (
          <Box>
            <Box variant="h3" margin={{ bottom: 'xs' }}>Scenario completion</Box>
            <Box variant="p" margin={{ bottom: 'xs' }}>{summary.answered} of {summary.total} questions answered.</Box>
            <SpaceBetween size="xxs">
              {summary.bySection.filter((s) => s.total > 0).map((s) => (
                <StatusIndicator
                  key={s.key}
                  type={s.answered === s.total ? 'success' : s.answered === 0 ? 'stopped' : 'in-progress'}
                >
                  {s.label}: {s.answered} of {s.total}
                </StatusIndicator>
              ))}
            </SpaceBetween>
          </Box>
        )}
        <>
            <Alert type="warning" header="This assessment is incomplete">
              {summary ? `${summary.answered} of ${summary.total} questions answered.` : ''} You can return to the
              assessment to complete the remaining questions, or continue now — continuing confirms a “No” answer for
              every unanswered question and completes the assessment on that basis. Those questions stay marked “not
              answered”, so if you download this scenario you’ll be prompted to complete it again.
            </Alert>
            <SpaceBetween size="xs" direction="horizontal">
              <Button onClick={() => { clearAssessmentSession(); navigate('/'); }}>Cancel</Button>
              <Button onClick={returnToAssessment}>Assessment</Button>
              <Button variant="primary" onClick={() => void runAnalysis({ defaultUnansweredToNo: true })}>
                Review &amp; Adjust
              </Button>
            </SpaceBetween>
        </>
      </SpaceBetween>
    </ContentLayout>
  );
}
