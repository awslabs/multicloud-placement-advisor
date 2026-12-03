/**
 * Assessment page: one question at a time, each answer checked by the AI, then the analysis.
 *
 * Reads `workloadInfo`, `driverPriorities` and any saved `answers` from sessionStorage, and writes the answers
 * and each question's completion state back as the user goes. Validate & Continue sends the answer to the
 * answer check (`validateAnswer`) and opens the next question, the first one after the last. Get Findings, at the
 * top of the page, is enabled once every question shown is validated or continued without validation; it runs the
 * analysis (`handleSubmit`, `submitAnalysis`), stores the result as `analysisResults` and opens Review & Adjust. In
 * upload mode (from Upload Review) only the questions whose answers need more detail are shown.
 */
import { midPriority, priorityRangeOf } from '../utils/priorityScale';
import { useState, useEffect, useRef, type FC } from 'react';
import { useNavigate } from 'react-router-dom';
import { InteractiveQuestionCard, type CardAnswer } from '../components/InteractiveQuestionCard';
import ProgressBar from '../components/ProgressBar';
import InfoTip from '../components/InfoTip';
import JourneyBar from '../components/JourneyBar';
import StageProgress from '../components/StageProgress';
import FailurePanel from '../components/FailurePanel';
import { failureFromError, getDrivers, getQuestions, isRequestCancelled, submitAnalysis, validateAnswer } from '../api/client';
import type { Question } from '../types';
import type { AiFailure, StoredAnswer, WorkloadInfo, QuestionCompletion } from '../types/contracts';
import {
  answerCheckFields,
  hasAnswerText,
  providerTiersFromWire,
  questionResponsesFromStored,
  workloadContextFromWire,
  workloadContextToWire,
} from '../utils/adapters';
import { buildScenarioFromSession, downloadJson, scenarioFilename } from '../utils/scenarioFile';
import {
  createAnswerValidationEvent,
  mergeAnswerValidationMetadata,
  recordAnswerValidationEvent,
} from '../utils/answerValidation';
import { PENDING_CLARIFICATIONS_KEY, readSessionJson, UNVALIDATED_ANSWER_KEY } from '../utils/session';
import { completionOf, isAnswered } from '../utils/assessmentCompletion';
import { RERUN_ANALYSIS_KEY, REVIEW_RESULT_KEY } from '../utils/reviewReturn';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Button from '@cloudscape-design/components/button';
import Box from '@cloudscape-design/components/box';
import Alert from '@cloudscape-design/components/alert';
import Badge from '@cloudscape-design/components/badge';
import Spinner from '@cloudscape-design/components/spinner';
import ContentLayout from '@cloudscape-design/components/content-layout';
import Header from '@cloudscape-design/components/header';

/** Read the workload context from sessionStorage (`workloadInfo`) with the strict provider checks: at least two
 *  valid targets, a valid current provider and a name for every selected provider. Throws when it is missing or
 *  fails them. */
const readValidatedWorkloadInfo = (): WorkloadInfo => {
  const stored = sessionStorage.getItem('workloadInfo');
  if (!stored) throw new Error('Missing workload context.');
  return workloadContextFromWire(JSON.parse(stored), { strictTargets: true });
};

/** Whether the card's answer is the stored one: the same Yes or No and the same texts, whatever the order of the providers. */
const sameAnswer = (stored: StoredAnswer | undefined, card: CardAnswer): boolean => {
  const texts = (byProvider?: Record<string, string>) =>
    JSON.stringify(Object.entries(byProvider ?? {}).sort(([a], [b]) => a.localeCompare(b)));
  return stored !== undefined
    && stored.hasDependency === card.hasDependency
    && texts(stored.providerAnswers) === texts(card.providerAnswers)
    && (stored.workloadAnswer ?? '') === (card.workloadAnswer ?? '');
};

/** Store the answer check's per-provider scores on the answer. */
const providerTiersPatch = (raw: unknown): Pick<StoredAnswer, 'providerTiers'> => {
  const tiers = providerTiersFromWire(raw);
  return tiers ? { providerTiers: tiers } : {};
};

/** Render the question flow and run the analysis at the end. */
const Assessment: FC = () => {
  const navigate = useNavigate();
  const [questions, setQuestions] = useState<Question[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [answers, setAnswers] = useState<Map<string, StoredAnswer>>(new Map());
  const [completion, setCompletion] = useState<Record<string, QuestionCompletion>>(
    () => readSessionJson<Record<string, QuestionCompletion>>('questionCompletion') ?? {},
  );
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);
  const [analysisStage, setAnalysisStage] = useState<string | undefined>(undefined);
  const [error, setError] = useState<string | null>(null);
  const [validating, setValidating] = useState(false);
  const [followUpQuestions, setFollowUpQuestions] = useState<string[]>([]);
  const [followUpAttributions, setFollowUpAttributions] = useState<Array<{knowledge_source: string; finding_id: string | null; evidence: string | null}>>([]);
  const [uploadMode, setUploadMode] = useState(false);
  const [validationIssuesMap, setValidationIssuesMap] = useState<Map<string, string[]>>(new Map());
  // A failed answer check or analysis: shown with its causes and a Retry button. No substitute result is used.
  const [validationFailure, setValidationFailure] = useState<AiFailure | null>(null);
  const [analysisFailure, setAnalysisFailure] = useState<AiFailure | null>(null);
  // The question whose answer has changed since it was last validated or skipped, kept in sessionStorage too so a
  // reload keeps it. While it is the open question the user cannot leave it (see requestGoTo).
  const [unvalidatedQuestionId, setUnvalidatedQuestionId] = useState<string | null>(
    () => sessionStorage.getItem(UNVALIDATED_ANSWER_KEY),
  );
  // Questions an upload flagged for clarification that the user has not yet validated or skipped here. They count as
  // not answered, whatever completion the uploaded file gave them.
  const [pendingClarifications, setPendingClarifications] = useState<string[]>(
    () => readSessionJson<string[]>(PENDING_CLARIFICATIONS_KEY) ?? [],
  );
  // Set when the user tried to leave an unvalidated answer: shows the warning above the buttons.
  const [showUnvalidatedWarning, setShowUnvalidatedWarning] = useState(false);
  const controllerRef = useRef<AbortController | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    controllerRef.current = controller;
    try {
      const workloadInfo = readValidatedWorkloadInfo();
      sessionStorage.setItem('workloadInfo', JSON.stringify(workloadInfo));
    } catch (workloadError) {
      console.error('Invalid workload context:', workloadError);
      navigate('/workload-context');
      return () => controller.abort();
    }
    const isUploadMode = sessionStorage.getItem('uploadMode') === 'true';
    setUploadMode(isUploadMode);
    if (isUploadMode) {
      const issuesStr = sessionStorage.getItem('validationIssues');
      if (issuesStr) {
        const issues = JSON.parse(issuesStr);
        const issuesMap = new Map<string, string[]>();
        issues.forEach((issue: any) => { issuesMap.set(issue.questionId, issue.followUpQuestions); });
        setValidationIssuesMap(issuesMap);
      }
    }
    void loadData();
    return () => controller.abort();
  }, [navigate]);

  /** Mark a question as having an answer that is not validated, or clear the mark with null. The mark is kept in
   *  sessionStorage as well, so a reload keeps it. Setting or clearing it hides the warning. */
  const setUnvalidated = (questionId: string | null) => {
    setUnvalidatedQuestionId(questionId);
    setShowUnvalidatedWarning(false);
    if (questionId) sessionStorage.setItem(UNVALIDATED_ANSWER_KEY, questionId);
    else sessionStorage.removeItem(UNVALIDATED_ANSWER_KEY);
  };

  /** After a load or a reload, open the question whose answer is not validated, so the user meets it before
   *  anything else. A question that is not among the questions shown has nothing to leave, so its mark is dropped. */
  const openUnvalidatedQuestion = (shown: Question[]) => {
    const markedId = sessionStorage.getItem(UNVALIDATED_ANSWER_KEY);
    if (!markedId) return;
    const index = shown.findIndex((q) => q.id === markedId);
    if (index >= 0) setCurrentIndex(index);
    else setUnvalidated(null);
  };

  /** Load the questions and the saved answers. In upload mode only the questions Upload Review flagged are shown;
   *  otherwise all of them, opening at the question Upload Review stored as `resumeQuestionId` when there is one. */
  const loadData = async () => {
    setLoading(true);
    setError(null);
    try {
      const questionsData = await getQuestions();
      const storedAnswers = readSessionJson<Record<string, StoredAnswer>>('answers');
      if (storedAnswers) {
        setAnswers(new Map<string, StoredAnswer>(Object.entries(storedAnswers)));
      }
      const isUploadMode = sessionStorage.getItem('uploadMode') === 'true';
      if (isUploadMode) {
        const issuesStr = sessionStorage.getItem('validationIssues');
        if (issuesStr) {
          const issues = JSON.parse(issuesStr);
          const issueIds = issues.map((i: any) => i.questionId);
          const shown = questionsData.filter((q: Question) => issueIds.includes(q.id));
          setQuestions(shown);
          openUnvalidatedQuestion(shown);
        }
      } else {
        setQuestions(questionsData);
        // After "Return to Assessment" on an incomplete upload, open the earliest unanswered question, which
        // Upload Review stored as `resumeQuestionId`.
        const resumeId = sessionStorage.getItem('resumeQuestionId');
        if (resumeId) {
          sessionStorage.removeItem('resumeQuestionId');
          const resumeIdx = questionsData.findIndex((q: Question) => q.id === resumeId);
          if (resumeIdx >= 0) setCurrentIndex(resumeIdx);
        }
        openUnvalidatedQuestion(questionsData);
      }
    } catch (err) {
      console.error('Failed to load questions:', err);
      setQuestions([]);
      setError('Failed to load questions. Check the service connection and try again.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (uploadMode && questions.length > 0 && currentIndex < questions.length) {
      const followUps = validationIssuesMap.get(questions[currentIndex].id);
      if (followUps) setFollowUpQuestions(followUps);
    }
  }, [currentIndex, questions, uploadMode, validationIssuesMap]);

  /** Store the card's answer to the current question, in state and in sessionStorage (`answers`). The card's
   *  text objects replace the earlier ones; every other field, including an earlier check's result, is kept. When the
   *  answer differs from the stored one (Yes or No, or any text), the question is marked as not validated until the
   *  user validates it or continues without validation. */
  const handleAnswer = (value: CardAnswer) => {
    const questionId = questions[currentIndex].id;
    if (!sameAnswer(answers.get(questionId), value)) setUnvalidated(questionId);
    // The card's text objects replace the previous ones (a No, or a removed provider, clears them).
    const { providerAnswers: _providers, workloadAnswer: _workload, ...previous } = answers.get(questionId) ?? {};
    const newAnswers = new Map(answers);
    newAnswers.set(questionId, { ...previous, ...value });
    setAnswers(newAnswers);
    const answersObj: Record<string, any> = {};
    newAnswers.forEach((val, key) => { answersObj[key] = val; });
    sessionStorage.setItem('answers', JSON.stringify(answersObj));
  };

  /** Record a question's completion state (`validated` shows green, `skipped` amber) in state and in sessionStorage
   *  (`questionCompletion`), so it survives navigation and goes into the scenario and report files. */
  const markCompletion = (questionId: string, state: QuestionCompletion) => {
    setCompletion((prev) => {
      if (prev[questionId] === state) return prev;
      const next = { ...prev, [questionId]: state };
      sessionStorage.setItem('questionCompletion', JSON.stringify(next));
      return next;
    });
  };

  /** Keep the answers map in state and in sessionStorage (`answers`), where the scenario file and the analysis
   *  read it. */
  const storeAnswers = (updated: Map<string, StoredAnswer>) => {
    setAnswers(updated);
    sessionStorage.setItem('answers', JSON.stringify(Object.fromEntries(updated)));
  };

  /** Drop the check result (tier, supporting finding, evidence and per-provider tiers) from a question's answer, so
   *  the analysis sizes the unvalidated answer by its rank-order centroid (ROC) value. */
  const clearCheckResult = (questionId: string) => {
    const existing = answers.get(questionId);
    if (!existing) return;
    const { severityTier: _tier, supportingFindingId: _finding, supportingEvidence: _evidence,
      providerTiers: _providers, ...rest } = existing;
    storeAnswers(new Map(answers).set(questionId, rest));
  };

  /** Take a question off the flagged-for-clarification list once the user has validated it or continued without
   *  validation, in the page state and in sessionStorage. */
  const resolvePendingClarification = (questionId: string) => {
    if (!pendingClarifications.includes(questionId)) return;
    const remaining = pendingClarifications.filter((id) => id !== questionId);
    setPendingClarifications(remaining);
    sessionStorage.setItem(PENDING_CLARIFICATIONS_KEY, JSON.stringify(remaining));
  };

  /** Open the question after the open one; after the last question, the first. */
  const goToNext = () => goTo((currentIndex + 1) % questions.length);

  /** Open the question at `index` and clear any failed-check message. The moves `handleNext` and
   *  `handleSkipValidation` make use this; a move the user asks for (Back, the progress bar) goes through `requestGoTo`. */
  const goTo = (index: number) => {
    setValidationFailure(null);
    setCurrentIndex(index);
  };

  /** Check the current answer, then move on. An answer with text goes to the answer check (`validateAnswer`):
   *  a pass keeps its tier, supporting finding, evidence and per-provider tiers with the answer and marks the
   *  question `validated`; an insufficient answer shows its follow-up questions and stays on the question; a failed
   *  check shows the failure with Retry check. A question with no text to check is marked `validated`. Moving on
   *  clears the question's not-validated mark and opens the next question (the first one after the last); follow-up
   *  questions and a failed check leave the mark set. */
  const handleNext = async () => {
    const currentAnswer = answers.get(questions[currentIndex].id);
    const questionId = questions[currentIndex].id;
    if (currentAnswer && hasAnswerText(questionId, currentAnswer)) {
      setValidating(true);
      setValidationFailure(null);
      try {
        const prioritiesStr = sessionStorage.getItem('driverPriorities');
        const priorities = prioritiesStr ? JSON.parse(prioritiesStr) : {};
        const workloadInfoStr = sessionStorage.getItem('workloadInfo');
        const response = await validateAnswer({
          question_id: questionId,
          priorities,
          workload_info: workloadInfoStr || '{}',
          ...answerCheckFields(questionId, currentAnswer),
        }, controllerRef.current?.signal);
        const needsClarification = response.needs_clarification && response.follow_up_questions.length > 0;
        recordAnswerValidationEvent(createAnswerValidationEvent(
          questions[currentIndex].id,
          'assessment',
          needsClarification ? 'clarification' : 'complete',
          response,
        ));
        if (needsClarification) {
          setFollowUpQuestions(response.follow_up_questions);
          setFollowUpAttributions(response.knowledge_attributions || []);
          setValidating(false);
          return;
        }
        // Keep the check's severity tier, supporting finding and per-provider scores with the answer.
        const aiMeta = response.ai_metadata;
        if (aiMeta?.severity_tier) {
          const qId = questions[currentIndex].id;
          const updated = new Map(answers);
          const existing = updated.get(qId);
          if (existing) {
            updated.set(qId, {
              ...existing,
              severityTier: String(aiMeta.severity_tier || ''),
              supportingFindingId: String(aiMeta.supporting_finding_id || ''),
              supportingEvidence: String(aiMeta.supporting_evidence || ''),
              ...providerTiersPatch(aiMeta.provider_tiers),
            });
            storeAnswers(updated);
          }
        }
      } catch (validationError) {
        if (isRequestCancelled(validationError, controllerRef.current?.signal)) return;
        console.error('Validation failed:', validationError);
        // The user cannot go on from a failed check except by Retry check or, deliberately,
        // Continue without validation.
        setValidationFailure(failureFromError(validationError));
        setValidating(false);
        return;
      }
      setValidating(false);
    }
    setFollowUpQuestions([]);
    // The answer passed its check, or had no text to check: mark the question validated (green).
    setUnvalidated(null);
    resolvePendingClarification(questionId);
    markCompletion(questionId, 'validated');
    goToNext();
  };

  /** Move on without a check result: record a `skipped` check, mark the question `skipped`, drop its check result,
   *  clear its not-validated mark and open the next question (the first one after the last). */
  const handleSkipValidation = () => {
    const question = questions[currentIndex];
    if (question) {
      recordAnswerValidationEvent(createAnswerValidationEvent(
        question.id,
        'assessment',
        'skipped',
      ));
      // The user chose to continue without validation: mark it skipped (amber); the analysis uses ROC for it.
      markCompletion(question.id, 'skipped');
      clearCheckResult(question.id);
      setUnvalidated(null);
      resolvePendingClarification(question.id);
    }
    setFollowUpQuestions([]);
    goToNext();
  };

  /** Whether the open question has an answer that is not validated, so the user cannot leave it yet. */
  const isLeavingBlocked = () => unvalidatedQuestionId !== null && unvalidatedQuestionId === questions[currentIndex]?.id;

  /** Open another question on the user's request (Back, or a click on the progress bar). An answer that is not
   *  validated stays open and shows the warning: the user must validate it or continue without validation first. */
  const requestGoTo = (index: number) => {
    if (index === currentIndex) return;
    if (isLeavingBlocked()) { setShowUnvalidatedWarning(true); return; }
    goTo(index);
  };

  /** Open the previous question, unless the open question has an answer that is not validated (see `requestGoTo`). */
  const handleBack = () => { if (currentIndex > 0) requestGoTo(currentIndex - 1); };

  /** Save the assessment so far as a scenario file, built the same way as "Save Scenario" on Results.
   *  Unanswered questions are left out of the file and their completion stays not_answered. While the open question
   *  has an answer that is not validated, nothing is saved and the warning is shown. */
  const handleSaveScenario = () => {
    // An answer that is not validated is not saved with its old result: the user validates it or continues first.
    if (isLeavingBlocked()) { setShowUnvalidatedWarning(true); return; }
    const scenario = buildScenarioFromSession();
    downloadJson(scenario, scenarioFilename(scenario.workload_context.name));
  };

  // Review & Adjust sends the user here to run the analysis again after a configuration change
  // (utils/reviewReturn): run it once the questions and saved answers have loaded.
  useEffect(() => {
    if (loading || questions.length === 0 || sessionStorage.getItem(RERUN_ANALYSIS_KEY) !== 'true') return;
    sessionStorage.removeItem(RERUN_ANALYSIS_KEY);
    void handleSubmit();
  }, [loading, questions]); // eslint-disable-line react-hooks/exhaustive-deps

  /** Run the analysis (Get Findings, Retry analysis, or a rerun after a configuration change). Read the workload context and the priorities (a driver without one gets the middle of the range), submit the answers,
   *  keep the result in `analysisResults` with the answer checks merged in, and open Review & Adjust. An invalid
   *  workload context returns the user to Workload Context. A failure shows the failure panel with Retry analysis; a
   *  cancelled request shows nothing. */
  const handleSubmit = async () => {
    setAnalyzing(true);
    setAnalysisFailure(null);
    setAnalysisStage(undefined);
    try {
      let workloadInfo: WorkloadInfo;
      try {
        workloadInfo = readValidatedWorkloadInfo();
        sessionStorage.setItem('workloadInfo', JSON.stringify(workloadInfo));
      } catch (workloadError) {
        console.error('Invalid workload context before submission:', workloadError);
        navigate('/workload-context');
        return;
      }
      const prioritiesStr = sessionStorage.getItem('driverPriorities');
      const parsedPriorities: Record<string, number> = prioritiesStr ? JSON.parse(prioritiesStr) : {};
      // One priority for every configured driver: the one the user set, otherwise the middle of the range.
      const drivers = await getDrivers();
      const defaultPriority = midPriority(priorityRangeOf(drivers));
      const priorities = Object.fromEntries(
        drivers.map(driver => [driver.id, parsedPriorities[driver.id] ?? defaultPriority]),
      );
      const answersObject = Object.fromEntries(answers);
      sessionStorage.removeItem('reportModelConfig');
      sessionStorage.removeItem('importedReportInfo');
      sessionStorage.removeItem('analysisModelConfig');
      const result = await submitAnalysis({
        workload_context: workloadContextToWire(workloadInfo),
        question_responses: questionResponsesFromStored(answersObject),
        driver_priorities: priorities,
      }, { signal: controllerRef.current?.signal, onPending: (_status, stage) => setAnalysisStage(stage) });
      const resultWithValidation = mergeAnswerValidationMetadata(result);
      sessionStorage.removeItem('uploadMode');
      sessionStorage.removeItem('validationIssues');
      sessionStorage.removeItem(PENDING_CLARIFICATIONS_KEY);
      sessionStorage.setItem('analysisResults', JSON.stringify(resultWithValidation));
      sessionStorage.removeItem(REVIEW_RESULT_KEY); // a new result: no earlier review to return to
      navigate('/review');
    } catch (err) {
      if (isRequestCancelled(err, controllerRef.current?.signal)) return;
      console.error('Analysis error:', err);
      setAnalysisFailure(failureFromError(err));
      setAnalyzing(false);
    }
  };

  if (loading) {
    return <Box textAlign="center" padding={{ top: 'xxxl' }}><Spinner size="large" /><Box variant="p" margin={{ top: 's' }}>Loading assessment...</Box></Box>;
  }
  if (error) {
    return (
      <Box padding={{ top: 'l' }}>
        <Alert
          type="error"
          header="Unable to load assessment"
          action={<Button onClick={() => void loadData()}>Retry</Button>}
        >
          {error}
        </Alert>
      </Box>
    );
  }
  if (questions.length === 0) {
    return <Box textAlign="center" padding={{ top: 'xxxl' }}><Box variant="p">No questions to display.</Box></Box>;
  }

  const currentQuestion = questions[currentIndex];
  const currentAnswer = answers.get(currentQuestion.id) ?? null;
  const canProceed = !validating && currentAnswer !== null && (
    !currentAnswer.hasDependency || hasAnswerText(currentQuestion.id, currentAnswer) || followUpQuestions.length > 0
  );
  // The completion the progress bar draws: an answer that is not validated, and a flagged question not yet resolved,
  // count as not answered. Get Findings is enabled only when every question shown is validated or skipped. One line
  // shows under it: the count not answered while any is grey, then the count not validated.
  const shownCompletion: Record<string, QuestionCompletion> = { ...completion };
  for (const id of pendingClarifications) shownCompletion[id] = 'not_answered';
  if (unvalidatedQuestionId) shownCompletion[unvalidatedQuestionId] = 'not_answered';
  const notAnswered = questions.filter((q) => !isAnswered(completionOf(shownCompletion, q.id))).length;
  const notValidated = questions.filter((q) => completionOf(shownCompletion, q.id) === 'skipped').length;
  const canGetFindings = notAnswered === 0 && !validating;

  // While the analysis runs, show only the progress view: no question card, navigation buttons, question progress
  // bar or journey bar, as in the upload flow.
  if (analyzing) {
    return (
      <ContentLayout header={<Header variant="h1">Assessment</Header>}>
        <Box textAlign="center" padding={{ top: 'xxxl' }}>
          <StageProgress active stage={analysisStage} />
        </Box>
      </ContentLayout>
    );
  }

  return (
    <ContentLayout header={
      <Header
        variant="h1"
        actions={
          <SpaceBetween size="xxs" alignItems="end">
            <SpaceBetween size="xs" direction="horizontal">
              <Button onClick={handleSaveScenario} iconName="download">Save Scenario</Button>
              <Button variant="primary" onClick={() => void handleSubmit()} disabled={!canGetFindings}>Get Findings</Button>
            </SpaceBetween>
            {notAnswered > 0 && (
              <Box variant="small" color="text-body-secondary">
                Answer every question to get findings: {notAnswered} not answered
              </Box>
            )}
            {notAnswered === 0 && notValidated > 0 && (
              <Box variant="small" color="text-status-warning">
                AI cannot score unvalidated answers, they get fixed ROC values instead: {notValidated} not validated <InfoTip term="roc_method" />
              </Box>
            )}
          </SpaceBetween>
        }
      >
        Assessment
      </Header>
    }>
      <SpaceBetween size="l">
        {/* Per-question progress: one heatmap cell per question; selecting a cell opens that question. */}
        {/* An answer that is not validated, and a flagged question not yet resolved, show as not answered until they are
            validated or skipped. This is only how the bar draws them: the stored completion (and so every scenario and
            report file) is unchanged. */}
        <ProgressBar
          questions={questions}
          currentIndex={currentIndex}
          completion={shownCompletion}
          onSelect={requestGoTo}
        />

        {analysisFailure && !analyzing && (
          <FailurePanel
            header="The analysis failed"
            failure={analysisFailure}
            retryLabel="Retry analysis"
            onRetry={() => void handleSubmit()}
          />
        )}

        <InteractiveQuestionCard
          key={currentQuestion.id}
          question={currentQuestion}
          answer={currentAnswer}
          onAnswer={handleAnswer}
          disabled={validating}
        />

        {followUpQuestions.length > 0 && (
          <Alert type="info" header="Please add these details to your answer, in your own words:">
            <ul style={{ margin: 0, paddingLeft: '20px' }}>
              {followUpQuestions.map((q, i) => {
                const attr = followUpAttributions[i];
                const sourceLabel = attr?.knowledge_source === 'organisational'
                  ? 'ORG-KB'
                  : attr?.knowledge_source === 'external'
                    ? 'EXT-KB'
                    : attr?.knowledge_source === 'mixed'
                      ? 'MIXED-KB'
                      : 'AI-DERIVED';
                const badgeColor = attr?.knowledge_source === 'organisational'
                  ? 'green'
                  : attr?.knowledge_source === 'external'
                    ? 'blue'
                    : attr?.knowledge_source === 'mixed'
                      ? 'grey'
                      : 'severity-low';
                return (
                  <li key={i} style={{ marginBottom: '6px' }}>
                    {q} <Badge color={badgeColor}>{sourceLabel}</Badge>
                  </li>
                );
              })}
            </ul>
            <Box variant="small" margin={{ top: 'xs' }}>
              Edit your answer above to include them. Your answer is checked on its own, so a reply like &quot;c&quot; cannot be understood.
            </Box>
          </Alert>
        )}

        {validationFailure && (
          <FailurePanel
            header="This answer could not be checked"
            failure={validationFailure}
            retryLabel="Retry check"
            onRetry={() => void handleNext()}
            retrying={validating}
            secondary={(
              <Button onClick={handleSkipValidation} disabled={validating}>Continue without validation</Button>
            )}
          />
        )}

        {/* The user tried to leave (Back, the progress bar or Save Scenario) while this answer is not validated. */}
        {showUnvalidatedWarning && isLeavingBlocked() && !validationFailure && followUpQuestions.length === 0 && (
          <Alert type="warning" header="Your answer is not validated">
            You cannot continue without selecting <strong>Validate &amp; Continue</strong> or <strong>Continue without validation</strong>.
          </Alert>
        )}

        <SpaceBetween size="xs" direction="horizontal">
          <Button onClick={handleBack} disabled={currentIndex === 0}>Back</Button>

          {validationFailure ? null : followUpQuestions.length > 0 ? (
            <>
              <Button variant="primary" onClick={handleNext} disabled={validating} loading={validating}>
                Validate & Continue
              </Button>
              <Button onClick={handleSkipValidation}>
                Continue without validation
              </Button>
            </>
          ) : (
            <>
              <Button variant="primary" onClick={handleNext} disabled={!canProceed} loading={validating}>
                Validate & Continue
              </Button>
              {isLeavingBlocked() && (
                <Button onClick={handleSkipValidation} disabled={validating}>Continue without validation</Button>
              )}
            </>
          )}
        </SpaceBetween>
      </SpaceBetween>
      <JourneyBar phase="assessment" assessmentProgress={questions.length ? (currentIndex + 1) / questions.length : 0} />
    </ContentLayout>
  );
};

export default Assessment;
