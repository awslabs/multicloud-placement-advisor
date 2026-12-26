/**
 * Results page: the accepted analysis, shown as multicloud readiness, provider gravity and the Findings Summary.
 *
 * Reads the accepted result (`analysisResults`) and the workload, answers and review edits from sessionStorage.
 * The page builds one view per provider from `provider_gravity`, with its drivers and the questions behind each
 * driver's gravity. From here the user can save the scenario, download the full report (JSON), generate the audit
 * PDF on the server, view the configuration the report was scored with, and open the analysis chat.
 */
import { configuredLabels, type ConfiguredLabels } from '../utils/configLabels';
import { configuredBands } from '../utils/tierBands';
import { resultPriorityRange } from '../utils/priorityScale';
import { groupBySection } from '../utils/questionSections';
import { Fragment, useEffect, useMemo, useState, type FC } from 'react';
import { useNavigate } from 'react-router-dom';
import type { AnalysisResponse, DriverRiskSource, ProviderRanking } from '../types';
import { parseRiskSources, riskExplanation, risksForDriver } from '../utils/driverRisks';
import type { StoredAnswer, WorkloadInfo, ReviewEditsWire } from '../types/contracts';
import { resolveProviderLabel, getExportedAnalysisMetadata, isModelConfigSnapshot, normalizeCurrentProvider } from '../utils/adapters';
import { buildScenarioFromSession, downloadBlob, downloadJson, scenarioFilename } from '../utils/scenarioFile';
import { downloadAuditPdf, failureFromError } from '../api/client';
import { gravityOverrideLines } from '../utils/overrideLabels';
import { READINESS_STATUS_COLOUR, readinessBand } from '../utils/readiness';
import { readSessionJson } from '../utils/session';
import { displayProviderName } from '../utils/providerDisplay';
import { gravityStrengthIndex, GRAVITY_STRENGTH_MAX } from '../utils/gravityStrength';
import FlowDiagram from '../components/FlowDiagram';
import JourneyBar from '../components/JourneyBar';
import ChatDrawer from '../components/ChatDrawer';
import InfoTip from '../components/InfoTip';
import LeadSolidity from '../components/LeadSolidity';
import FindingTile from '../components/FindingTile';
import FitText from '../components/FitText';
import ReadinessPoints from '../components/ReadinessPoints';
import GravitySpreadView from '../components/GravitySpreadView';
import MigrationEconomics from '../components/MigrationEconomics';
import RecordTable from '../components/RecordTable';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Button from '@cloudscape-design/components/button';
import Box from '@cloudscape-design/components/box';
import Alert from '@cloudscape-design/components/alert';
import Modal from '@cloudscape-design/components/modal';
import ContentLayout from '@cloudscape-design/components/content-layout';
import Spinner from '@cloudscape-design/components/spinner';
import Container from '@cloudscape-design/components/container';
import ColumnLayout from '@cloudscape-design/components/column-layout';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import Table from '@cloudscape-design/components/table';
import Badge from '@cloudscape-design/components/badge';
import Icon from '@cloudscape-design/components/icon';
import StatusIndicator from '@cloudscape-design/components/status-indicator';
import { useTheme } from '../ThemeContext';
import { AnswerText, type AnswerSource } from '../components/AnswerText';
import { driverGravityTileClass, gravityChipClass, resultGravityScale } from '../utils/gravityHeat';

/* ── Local types ── */

type UnknownRecord = Record<string, unknown>;

type GravitySourceView = {
  questionId: string;
  label: string;
  questionText: string;
  answerSource: AnswerSource | null;
  /** The provider whose answer entry this link scores (the receiving provider differs on an inverted question). */
  scoredProvider: string | null;
  category: string;
  /** The decisionPointQuestions list the question sits in (config); "" for a workload question. */
  decisionType: string;
  rationale: string;
  gravity: number | null;
  priority: number | null;
  formula: string;
  driverGravities: Array<{ driverId: string; driverName: string; gravity: number | null }>;
  /** The accepted score for this provider (on the configured gravity scale), its tier, where it came from and its rationale. */
  score: number | null;
  scoreTier: string | null;
  scoreSource: string | null;
  scoreRationale: string | null;
};

type GravityDriverView = {
  id: string;
  name: string;
  score: number | null;
  sources: GravitySourceView[];
};

type ProviderView = {
  id: string;
  name: string;
  ranking?: ProviderRanking;
  gravity: number | null;
  gravityDetailsAvailable: boolean;
  drivers: GravityDriverView[];
  /** 0-100 gravity strength index (display only). */
  strength: number | null;
  sourceCount: number | null;
  isCurrent: boolean;
  isTarget: boolean;
  strengths: string[];
  considerations: string[];
  /** Driver risks, each naming its question (utils/driverRisks). */
  riskSources: DriverRiskSource[];
};

/* ── Constants ── */

/** The ⓘ explanation term for a question section (explanations.json), by section key; others have none. */
const SECTION_INFOTIP_TERMS: Record<string, string> = {
  workload: 'workload_context',
  gravity: 'data_gravity',
  differentiation: 'differentiation',
  commercial: 'commercial',
  organizational: 'organisational',
};

/* ── Helpers ── */

/** Whether the value is a plain object (not null, not an array). */
const isRecord = (value: unknown): value is UnknownRecord =>
  typeof value === 'object' && value !== null && !Array.isArray(value);

/** Whether the click started on an InfoTip, so the card or row under it does not also toggle. */
const isInfoTipClick = (e: React.MouseEvent): boolean =>
  !!(e.target as HTMLElement).closest?.('.infotip-wrapper');

/** The value when it is a finite number, else null. */
const finiteNumber = (value: unknown): number | null =>
  typeof value === 'number' && Number.isFinite(value) ? value : null;

/** The trimmed value when it is a string with text, else null. */
const nonEmptyString = (value: unknown): string | null =>
  typeof value === 'string' && value.trim() ? value.trim() : null;

/** The strings in the value when it is an array, else an empty list. */
const stringArray = (value: unknown): string[] =>
  Array.isArray(value) ? value.filter((item): item is string => typeof item === 'string') : [];

/** The key two spellings of one provider id share: trimmed and lower case. */
const providerKey = (provider: string): string => provider.trim().toLowerCase();

/** A number with one decimal and an explicit plus sign when positive; "N/A" for null. */
const formatSigned = (value: number | null): string => {
  if (value === null) return 'N/A';
  return `${value > 0 ? '+' : ''}${value.toFixed(1)}`;
};

/** A number with one decimal; "N/A" for null. */
const formatUnsigned = (value: number | null): string => {
  if (value === null) return 'N/A';
  return value.toFixed(1);
};

/** A driver's label: its configured short label (else name) from the result's configuration, else the name
    the result reports, else the id. */
const displayDriverName = (labels: ConfiguredLabels, driverId: string, reportedName?: string | null): string => {
  const configured = labels.driver(driverId);
  return configured !== driverId ? configured : (reportedName || driverId);
};

/* ── Component ── */

/** The four Findings Summary tiles (one open at a time). */
type FindingTileId = 'provider' | 'lead' | 'readiness' | 'complexity';
/** Tile text: values and status lines shrink to fit rather than wrap (four tiles share a row). */
const TILE_VALUE_PX = 34;
const TILE_VALUE_MIN_PX = 16;
const TILE_LINE_PX = 13;
const TILE_LINE_MIN_PX = 10;
/** Colour status per migration complexity band (as readiness colours its band). */
const COMPLEXITY_STATUS: Record<string, 'success' | 'warning' | 'error'> = { low: 'success', medium: 'warning', high: 'error' };

/** Render the Results page from the accepted result in sessionStorage. */
const Results: FC = () => {
  const navigate = useNavigate();
  // Inline colours below depend on the theme, so the page re-renders when it changes.
  const { theme } = useTheme();
  const isDark = theme === 'dark';

  const [results, setResults] = useState<AnalysisResponse | null>(null);
  const labels = useMemo(() => configuredLabels(results?.model_configuration), [results]);
  const [chatOpen, setChatOpen] = useState(false);
  const [pdfBusy, setPdfBusy] = useState(false);
  const [pdfError, setPdfError] = useState<string | null>(null);
  const [selectedProvider, setSelectedProvider] = useState<string | null>(null);
  const [selectedQuestion, setSelectedQuestion] = useState<string | null>(null);
  const [selectedDriver, setSelectedDriver] = useState<string | null>(null);
  const [showGravityDetail, setShowGravityDetail] = useState<string | null>(null);
  // Journey bar steps, each set once and never cleared so the bar never goes back:
  // (1) expand the readiness tile, (2) expand a gravity tile, (3) show the Findings Summary.
  const [seenReadiness, setSeenReadiness] = useState(false);
  const [seenGravity, setSeenGravity] = useState(false);
  const [seenFindings, setSeenFindings] = useState(false);
  // The Findings Summary is shown on request ("Get a Summary of Findings"), then its tiles open one at a time.
  const [showFindings, setShowFindings] = useState(false);
  // The open Findings Summary tile (one at a time, like the provider gravity cards).
  const [openFinding, setOpenFinding] = useState<FindingTileId | null>(null);
  /** Open a Findings Summary tile's detail, or close it when it is the open one. Opening one counts as seeing the findings. */
  const toggleFinding = (tile: FindingTileId) => {
    setSeenFindings(true);
    setOpenFinding(prev => (prev === tile ? null : tile));
  };
  // Set by Home when an uploaded report was built on an incomplete assessment: the user must acknowledge it.
  const [reportIncompleteAck, setReportIncompleteAck] = useState<{ answered: number; total: number } | null>(
    () => readSessionJson<{ answered: number; total: number }>('reportIncompleteAck'),
  );
  const analysisProgress =
    ((seenReadiness ? 1 : 0) + (seenGravity ? 1 : 0) + (seenFindings ? 1 : 0)) / 3;

  /* ── Load the result from the session ── */

  useEffect(() => {
    const storedResults = readSessionJson<AnalysisResponse>('analysisResults');
    if (storedResults) {
      setResults(storedResults);
      if (isModelConfigSnapshot(storedResults.model_configuration)) {
        sessionStorage.setItem('reportModelConfig', JSON.stringify(storedResults.model_configuration));
      }
    } else {
      navigate('/');
    }
  }, [navigate]);

  /* ── Scenario and report files (the scenario is built as on Assessment, by utils/scenarioFile) ── */

  const getScenarioData = buildScenarioFromSession;

  /** Download the scenario file: the answers, the workload and the review edits, for a later upload. */
  const handleSaveScenario = () => {
    const scenario = getScenarioData();
    downloadJson(scenario, scenarioFilename(scenario.workload_context.name));
  };

  /** The saved report: the scenario, the accepted result and the configuration snapshot it was scored with. */
  const buildReport = (current: AnalysisResponse) => {
    const scenario = getScenarioData();
    // The snapshot is saved once, at the top of the report, as the report's read-only copy of its configuration.
    const { model_configuration: modelConfiguration, ...exportedResults } = current;
    const analysisMetadata = getExportedAnalysisMetadata(current);
    return {
      report_version: '1.0',
      exported_at: new Date().toISOString(),
      ...scenario,
      analysis_results: exportedResults,
      ...(analysisMetadata ? { analysis_metadata: analysisMetadata } : {}),
      model_configuration: modelConfiguration,
    };
  };

  /** The name of a downloaded file: `<prefix>-<workload name>-<date>.<extension>`. */
  const reportFilename = (workloadName: string, extension: string, prefix: string) => {
    const date = new Date().toISOString().split('T')[0];
    const name = workloadName.toLowerCase().replace(/\s+/g, '-') || 'unnamed';
    return `${prefix}-${name}-${date}.${extension}`;
  };

  /** Download the full report (JSON): the scenario, the accepted result and its configuration snapshot. */
  const handleDownloadReport = () => {
    if (!results) return;
    const report = buildReport(results);
    downloadJson(report, reportFilename(report.workload_context.name, 'json', 'report'));
  };

  /** Send the report to the server and download the audit PDF it renders. A failure shows the cause above the page. */
  const handleGeneratePdf = async () => {
    if (!results || pdfBusy) return;
    setPdfBusy(true);
    setPdfError(null);
    try {
      const report = buildReport(results);
      const pdf = await downloadAuditPdf(report);
      downloadBlob(pdf, reportFilename(report.workload_context.name, 'pdf', 'audit-report'));
    } catch (error) {
      setPdfError(failureFromError(error).summary);
    } finally {
      setPdfBusy(false);
    }
  };

  /* ── loading state ── */

  if (!results) {
    return (
      <Box textAlign="center" padding={{ top: 'xxxl' }}>
        <Spinner size="large" />
        <Box variant="p" margin={{ top: 's' }}>Loading results...</Box>
      </Box>
    );
  }

  /* ── derived data ── */

  /** The top of the configured gravity scale (gravity.tier_bands Large max). */
  const gravityTop = configuredBands(results.model_configuration).gravity.Large.max;
  /** The configured gravity.scale: the gravity colour cut-offs move with it (utils/gravityHeat). */
  const gravityScale = resultGravityScale(results);

  const rawRankings = results.provider_gravity?.provider_rankings;
  const providerRankings = (Array.isArray(rawRankings) ? rawRankings : []).filter(
    (ranking): ranking is ProviderRanking => isRecord(ranking) && nonEmptyString(ranking.provider) !== null,
  );

  const workloadInfo = readSessionJson<WorkloadInfo>('workloadInfo');
  const sessionAnswers = readSessionJson<Record<string, StoredAnswer>>('answers');
  const currentProvider = nonEmptyString(workloadInfo?.currentProvider) || 'unknown';
  const currentProviderKey = providerKey(currentProvider);
  const targetPlatforms = Array.isArray(workloadInfo?.targetPlatforms)
    ? workloadInfo.targetPlatforms.filter((p): p is string => nonEmptyString(p) !== null)
    : [];
  const targetProviderKeys = new Set(targetPlatforms.map(providerKey));
  const answerCount = sessionAnswers
    ? Object.keys(sessionAnswers).length
    : Object.keys(isRecord(results.question_impacts) ? results.question_impacts : {}).length;

  const scoreBand = readinessBand(results.readiness);
  const savedReviewEdits = readSessionJson<ReviewEditsWire>('reviewEdits');
  /** The saved override for a (question, provider) gravity score, to show it the way Review does. */
  const gravityEditFor = (questionId: string, provider: string) =>
    savedReviewEdits?.gravity_edits?.find((e) => e.question_id === questionId && e.provider === provider);
  /** The label of a gravity score's source: You, AI, or ROC accepted by the user. */
  const scoreSourceLabel = (source: string | null): string =>
    (source === 'user' ? 'You' : source === 'ai_provider_score' ? 'AI' : source === 'roc_unvalidated' ? 'ROC (accepted by you)' : source ?? '—');

  /* ── build ordered provider list ── */

  const orderedProviders: string[] = [];
  const seenProviders = new Set<string>();
  /** Add a provider id to the ordered list once (a repeat or an unknown id is skipped). */
  const addProvider = (provider: unknown) => {
    const id = nonEmptyString(provider);
    if (!id || providerKey(id) === 'unknown' || seenProviders.has(providerKey(id))) return;
    seenProviders.add(providerKey(id));
    orderedProviders.push(id);
  };
  targetPlatforms.forEach(addProvider);
  providerRankings.forEach(ranking => addProvider(ranking.provider));
  const currentProviderIndex = orderedProviders.findIndex(p => providerKey(p) === currentProviderKey);
  if (currentProviderIndex > 0) {
    const [current] = orderedProviders.splice(currentProviderIndex, 1);
    orderedProviders.unshift(current);
  }

  const rankingByProvider = new Map<string, ProviderRanking>();
  providerRankings.forEach(ranking => {
    const key = providerKey(ranking.provider);
    if (!rankingByProvider.has(key)) rankingByProvider.set(key, ranking);
  });

  /* ── build gravity driver views per provider ── */

  /** One provider's gravity by driver, with each driver's sources: the question, its answer, the score and where the score came from. */
  const getGravityDrivers = (ranking?: ProviderRanking): { available: boolean; drivers: GravityDriverView[] } => {
    if (!ranking || !isRecord(ranking.gravity_details)) return { available: false, drivers: [] };
    const drivers = Object.entries(ranking.gravity_details).flatMap(([driverId, rawDriver]) => {
      if (!isRecord(rawDriver)) return [];
      const sources: GravitySourceView[] = Array.isArray(rawDriver.sources)
        ? rawDriver.sources.flatMap(rawSource => {
          if (!isRecord(rawSource)) return [];
          const questionId = nonEmptyString(rawSource.question_id) || 'N/A';
          // The question's entry in question_impacts gives its text and the user's answer.
          const questionImpact = isRecord(results.question_impacts)
            ? (isRecord(results.question_impacts[questionId]) ? results.question_impacts[questionId] as UnknownRecord : null)
            : null;
          return [{
            questionId,
            label: nonEmptyString(rawSource.short_label) || questionId,
            questionText: nonEmptyString(questionImpact?.text) || questionId,
            answerSource: questionImpact as AnswerSource | null,
            scoredProvider: nonEmptyString(rawSource.scored_provider),
            category: nonEmptyString(questionImpact?.category) || '',
            // The decisionPointQuestions list the question sits in (config), for its section.
            decisionType: nonEmptyString(questionImpact?.decision_type) || '',
            rationale: nonEmptyString(rawSource.rationale) || 'Not available',
            gravity: finiteNumber(rawSource.weighted_gravity),
            priority: finiteNumber(rawSource.priority),
            formula: nonEmptyString(rawSource.formula) || '',
            driverGravities: [{ driverId, driverName: displayDriverName(labels, driverId, nonEmptyString(rawDriver.driver_name)), gravity: finiteNumber(rawSource.weighted_gravity) }],
            score: finiteNumber(rawSource.score),
            scoreTier: nonEmptyString(rawSource.tier),
            scoreSource: nonEmptyString(rawSource.score_source),
            scoreRationale: nonEmptyString(rawSource.score_rationale),
          }];
        })
        : [];
      return [{
        id: driverId,
        name: displayDriverName(labels, driverId, nonEmptyString(rawDriver.driver_name)),
        score: finiteNumber(rawDriver.score),
        sources,
      }];
    });
    return { available: true, drivers };
  };

  const gravityMaxPossible = finiteNumber(results.provider_gravity?.gravity_max_possible);
  const providerViews: ProviderView[] = orderedProviders.map(id => {
    const key = providerKey(id);
    const ranking = rankingByProvider.get(key);
    const gravityDetails = getGravityDrivers(ranking);
    return {
      id,
      name: resolveProviderLabel(id, workloadInfo?.providerLabels),
      ranking,
      gravity: finiteNumber(ranking?.gravity_score),
      strength: gravityStrengthIndex(finiteNumber(ranking?.gravity_score), gravityMaxPossible),
      gravityDetailsAvailable: gravityDetails.available,
      drivers: gravityDetails.drivers,
      sourceCount: gravityDetails.available
        ? gravityDetails.drivers.reduce((total, d) => total + d.sources.length, 0)
        : null,
      isCurrent: key === currentProviderKey,
      isTarget: targetProviderKeys.has(key),
      strengths: stringArray(ranking?.strengths),
      considerations: stringArray(ranking?.considerations),
      riskSources: parseRiskSources(ranking?.risk_sources),
    };
  });

  /* ── selected provider view ── */

  const selectedProviderView = selectedProvider
    ? providerViews.find(p => providerKey(p.id) === providerKey(selectedProvider)) ?? null
    : null;

  /** The name shown for a provider id, honouring a custom ("Other") name the user typed on Workload Context. */
  const providerLabel = (value: string | null | undefined): string =>
    value ? resolveProviderLabel(value, workloadInfo?.providerLabels) : '';
  // The cost comparison applies to a workload deployed on a provider, moving to another target provider.
  const migrationSource = normalizeCurrentProvider(currentProvider);
  const [firstMigrationDestination, ...otherMigrationDestinations] = providerViews.filter(provider =>
    provider.isTarget && normalizeCurrentProvider(provider.id) !== migrationSource,
  );

  /* ── gravity sources grouped by question for selected provider ── */

  /** The selected provider's questions that create gravity, one entry for each question with its gravity summed across drivers, grouped by section. */
  const getGroupedQuestionSources = (pv: ProviderView) => {
    // Collect the sources of every driver, one entry per question, adding up its gravity across drivers.
    const questionMap = new Map<string, GravitySourceView & { totalGravity: number; driverGravities: Array<{ driverId: string; driverName: string; gravity: number | null }> }>();
    for (const driver of pv.drivers) {
      for (const source of driver.sources) {
        const existing = questionMap.get(source.questionId);
        if (existing) {
          existing.totalGravity += source.gravity ?? 0;
          existing.driverGravities.push({ driverId: driver.id, driverName: driver.name, gravity: source.gravity });
        } else {
          questionMap.set(source.questionId, {
            ...source,
            totalGravity: source.gravity ?? 0,
            driverGravities: [{ driverId: driver.id, driverName: driver.name, gravity: source.gravity }],
          });
        }
      }
    }
    // Group by section, from config: the question's category and its decisionPointQuestions list.
    const sectioned = [...questionMap.values()].map((source) => ({
      ...source, id: source.questionId, decision_type: source.decisionType,
    }));
    return groupBySection(sectioned).map((section) => ({
      group: section.label, key: section.key, sources: section.items,
    }));
  };

  /* ── findings summary ── */

  const highestGravityProvider = nonEmptyString(results.provider_gravity?.highest_gravity_provider);
  const tiedProviders = stringArray(results.provider_gravity?.equivalent_candidates);
  const leadRobustness = isRecord(results.provider_gravity?.lead_robustness) ? results.provider_gravity.lead_robustness : null;
  const gravitySpread = isRecord(results.provider_gravity?.gravity_spread) ? results.provider_gravity.gravity_spread : null;
  // Benefits and risks are shown for the leading provider, or for each provider tied on top.
  const findingsKeys = (highestGravityProvider ? [highestGravityProvider] : tiedProviders).map(providerKey);
  const leaderGravity = highestGravityProvider && leadRobustness
    ? finiteNumber(leadRobustness.totals[highestGravityProvider]) : null;
  // The lead is coloured from the firm-lead threshold, as readiness is from its band.
  const leadStatus: 'success' | 'warning' = leadRobustness?.firm ? 'success' : 'warning';
  const findingsProviders = findingsKeys
    .map(key => providerViews.find(pv => providerKey(pv.id) === key))
    .filter((pv): pv is ProviderView => pv !== undefined);

  /* ── migration complexity ── */

  const migrationComplexity = nonEmptyString(results.provider_gravity?.migration_complexity);
  const migrationDetails = isRecord(results.provider_gravity?.migration_complexity_details)
    ? results.provider_gravity.migration_complexity_details
    : null;

  /* ── driver priorities from results ── */

  const driverPriorities = isRecord(results.driver_priorities) ? results.driver_priorities : {};

  /* ── render ── */

  return (
    <>
      {reportIncompleteAck && (
        <Modal
          visible
          header="Incomplete assessment"
          onDismiss={() => { /* Cannot be dismissed: the user must press the button. */ }}
          footer={
            <Box float="right">
              <Button variant="primary" onClick={() => { sessionStorage.removeItem('reportIncompleteAck'); setReportIncompleteAck(null); }}>
                I understand — show the report
              </Button>
            </Box>
          }
        >
          This report is based on an assessment where not all questions were answered
          ({reportIncompleteAck.answered} of {reportIncompleteAck.total} answered). Unanswered
          questions were treated as “No”. Interpret the results with that in mind.
        </Modal>
      )}
    <ContentLayout
      header={
        <Header
          variant="h1"
          actions={
            <SpaceBetween size="xs" direction="horizontal">
              <Button onClick={handleSaveScenario} iconName="download">Save Scenario</Button>
              <Button variant="primary" onClick={handleDownloadReport} iconName="copy">Download Full Report</Button>
              <Button onClick={handleGeneratePdf} loading={pdfBusy} iconName="file">{pdfBusy ? 'Generating…' : 'Generate PDF Report'}</Button>
              <Button onClick={() => navigate('/config/report')} iconName="settings">View Report Config</Button>
              <Button onClick={() => setChatOpen(o => !o)} iconName="contact">{chatOpen ? 'Close Chat' : 'Ask About This Report'}</Button>
            </SpaceBetween>
          }
          description={
            // The header renders its description inside a <p>, which may hold only inline elements, so a span lays these out.
            <span style={{ display: 'inline-flex', flexWrap: 'wrap', gap: 8 }}>
              <Badge color="blue">{displayProviderName(currentProvider)}</Badge>
              <span>{answerCount} {answerCount === 1 ? 'answer' : 'answers'} assessed</span>
            </span>
          }
        >
          Workload Placement Analysis
        </Header>
      }
    >
      <SpaceBetween size="l">
        {pdfError && <Alert type="error" header="The PDF report could not be generated" dismissible onDismiss={() => setPdfError(null)}>{pdfError}</Alert>}

        {/* ── 1. Flow Diagram ── */}
        <Container
          header={
            <Header variant="h2" description="How ready is this workload for multicloud? Based on your responses, independent of any provider.">
              Multicloud Readiness <InfoTip term="multicloud_readiness" />
            </Header>
          }
        >
          <FlowDiagram results={results} onExpandReadiness={() => setSeenReadiness(true)} />
        </Container>

        {/* ── 2. Provider Gravity Analysis ── */}
        <Container
          header={
            <Header
              variant="h2"
              description="Click a provider to see how your responses create gravity toward or away from each provider."
            >
              Provider Gravity Analysis <InfoTip term="provider_gravity_analysis" />
            </Header>
          }
        >
          <SpaceBetween size="l">
            {providerViews.length > 0 ? (
              <>
                <ColumnLayout columns={3}>
                  {providerViews.map(pv => {
                    const isSelected = selectedProvider !== null && providerKey(pv.id) === providerKey(selectedProvider);
                    const gravityColour = 'inherit';
                    return (
                      <div
                        key={providerKey(pv.id)}
                        className="provider-gravity-card"
                        role="button"
                        tabIndex={0}
                        aria-pressed={isSelected}
                        style={{
                          position: 'relative',
                          padding: '20px',
                          paddingLeft: '24px',
                          border: isSelected ? '2px solid #0972d3' : '2px solid var(--color-border-divider-default, #e9ebed)',
                          borderRadius: '12px',
                          cursor: 'pointer',
                          transition: 'border-color 0.15s',
                        }}
                        onClick={(e) => { if (!isInfoTipClick(e)) { if (!isSelected) setSeenGravity(true); setSelectedProvider(isSelected ? null : pv.id); } }}
                        onKeyDown={e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (!isSelected) setSeenGravity(true); setSelectedProvider(isSelected ? null : pv.id); } }}
                      >
                        <span style={{ position: 'absolute', top: 10, left: 12, fontSize: '20px', color: '#0972d3' }}>{isSelected ? '▾' : '▸'}</span>
                        <SpaceBetween size="xs">
                          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                            <Box variant="h3">{pv.name}</Box>
                            {pv.isCurrent && <Badge color="blue">Current</Badge>}
                          </div>
                          <Box fontSize="display-l" fontWeight="bold">
                            {pv.strength !== null ? (
                              <>
                                <span style={{ color: gravityColour }}>{pv.strength.toFixed(1)}</span>
                                <span style={{ fontSize: '16px', fontWeight: 400, opacity: 0.7 }}> / {GRAVITY_STRENGTH_MAX}</span> <InfoTip term="gravity_strength_index" />
                              </>
                            ) : (
                              <><span style={{ color: gravityColour }}>{formatUnsigned(pv.gravity)}</span> <InfoTip term="gravity_score" /></>
                            )}
                          </Box>
                          {pv.strength !== null && (
                            <Box variant="small">{formatUnsigned(pv.gravity)} gravity points <InfoTip term="gravity_score" /></Box>
                          )}
                          {pv.considerations.length > 0 ? (
                            <Box color="text-status-warning">
                              <span style={{ marginRight: '6px' }}><Icon name="status-warning" variant="error" /></span>
                              {pv.considerations.length} consideration{pv.considerations.length === 1 ? '' : 's'}
                            </Box>
                          ) : (
                            <Box variant="small">&nbsp;</Box>
                          )}
                        </SpaceBetween>
                      </div>
                    );
                  })}
                </ColumnLayout>

                {/* ── How is gravity calculated? ── */}
                <ExpandableSection headerText="How is this calculated?">
                  <SpaceBetween size="m">
                    <div>
                      <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Weighted Additive Method <InfoTip term="weighted_additive_method" /></div>
                      <div style={{ fontSize: '13px', marginBottom: 8 }}>
                        We use the Weighted Additive Method (also called the weighted sum model) to measure the pull your answers create toward each provider. The method works by scoring each answer, weighting each score by the priority of the drivers its question affects, and adding the weighted scores up per provider. For each answer, the AI scores how strongly it ties the workload to each provider you named, from 1 to {gravityTop} within the question's severity tiers:
                      </div>
                      <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                        <div>weight = Priority ÷ SUM(All Priorities)</div>
                        <div>gravity = score × weight × scale <em style={{ opacity: 0.7 }}>(concentration risk sends it to the other providers)</em></div>
                        <div>Provider Total = SUM(gravity points for that provider)</div>
                      </div>
                    </div>

                    <div>
                      <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Provider Totals</div>
                      <div style={{ fontSize: '13px', marginBottom: 8 }}>Each provider's gravity is the sum of all gravity points from your answers.</div>
                      <Table
                        variant="embedded"
                        columnDefinitions={[
                          { id: 'provider', header: 'Provider', cell: (item) => item.name },
                          { id: 'gravity', header: 'Gravity Score', cell: (item) => formatUnsigned(item.gravity) },
                          { id: 'strength', header: 'Strength (0 to 100)', cell: (item) => (item.strength === null ? 'N/A' : item.strength.toFixed(1)) },
                          { id: 'sources', header: 'Sources', cell: (item) => `${item.sourceCount ?? 0} answer${(item.sourceCount ?? 0) === 1 ? '' : 's'}` },
                        ]}
                        items={providerViews}
                      />
                    </div>

                    <div>
                      <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Breakdown by Driver</div>
                      <div style={{ fontSize: '13px', marginBottom: 8 }}>Gravity points are grouped by the driver they affect. Click a provider above to see the full source detail.</div>
                      {providerViews.filter(pv => pv.gravity !== null && pv.gravity > 0).map(pv => (
                        <div key={pv.id} style={{ marginBottom: 12 }}>
                          <div style={{ fontSize: '13px', fontWeight: 700, marginBottom: 4 }}>{pv.name} ({formatUnsigned(pv.gravity)})</div>
                          <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                            {pv.drivers.filter(d => d.score !== null && d.score !== 0).map(d => (
                              <div key={d.id}>{d.name}: {formatUnsigned(d.score)} ({d.sources.length} source{d.sources.length === 1 ? '' : 's'})</div>
                            ))}
                          </div>
                        </div>
                      ))}
                    </div>

                    {gravityMaxPossible !== null && gravityMaxPossible > 0 && (
                      <div>
                        <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>
                          3. Strength Index: Min-Max Normalisation <InfoTip term="min_max_normalisation" />
                        </div>
                        <div style={{ fontSize: '13px', marginBottom: 8 }}>
                          Gravity totals grow with every answer that names a provider, so a long assessment produces large
                          numbers. To make them easy to read we rescale each total onto 0 to 100 using min-max normalisation.
                          The minimum is 0 (no pull). The maximum is the total a provider would reach if every gravity
                          question you answered scored 10 for it. Every provider is divided by the same maximum, so the
                          ranking never changes. How solid the lead is and how gravity is spread use the raw gravity points.
                        </div>
                        <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                          <div>Maximum possible = SUM(10 × weight × scale) over the answered gravity questions = {gravityMaxPossible.toFixed(1)}</div>
                          <div>Strength = (Provider Total − 0) ÷ (Maximum possible − 0) × 100</div>
                        </div>
                        <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8, marginTop: 8 }}>
                          {providerViews.filter(pv => pv.strength !== null).map(pv => (
                            <div key={pv.id}>{pv.name}: {formatUnsigned(pv.gravity)} ÷ {gravityMaxPossible.toFixed(1)} × 100 = {(pv.strength as number).toFixed(1)}</div>
                          ))}
                        </div>
                      </div>
                    )}
                  </SpaceBetween>
                </ExpandableSection>

              </>
            ) : (
              <Box color="text-body-secondary">No provider ranking data is available.</Box>
            )}
          </SpaceBetween>
        </Container>

        {/* ── Provider detail, in separate Containers ── */}
        {selectedProviderView && (
          <>
            {/* 1. Benefits & Risks (summary view) */}
            {(selectedProviderView.strengths.length > 0 || selectedProviderView.considerations.length > 0) && (
              <Container header={<Header variant="h3">Benefits &amp; Risks — {selectedProviderView.name}</Header>}>
                <ColumnLayout columns={2}>
                  <Box>
                    <Box variant="h4">Benefits <InfoTip term="benefits" /></Box>
                    {selectedProviderView.strengths.length > 0 ? (
                      <ul>
                        {selectedProviderView.strengths.map((s, i) => <li key={i}><span style={{ color: '#037f0c' }}>✓</span> {s}</li>)}
                      </ul>
                    ) : (
                      <Box color="text-body-secondary">No specific benefits recorded.</Box>
                    )}
                  </Box>
                  <Box>
                    <Box variant="h4">Risks &amp; Considerations <InfoTip term="risks" /></Box>
                    {selectedProviderView.considerations.length > 0 ? (
                      <ul>
                        {selectedProviderView.considerations.map((c, i) => <li key={i}><span style={{ marginRight: '6px' }}><Icon name="status-warning" variant="error" /></span> {c}</li>)}
                      </ul>
                    ) : (
                      <Box color="text-body-secondary">No specific risks recorded.</Box>
                    )}
                  </Box>
                </ColumnLayout>
              </Container>
            )}

            {/* Arrow: benefits → drivers */}
            <div style={{ textAlign: 'center', padding: '4px 0' }}>
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" style={{ display: 'block', margin: '0 auto' }}>
                <path d="M12 4L5 14h14L12 4z" fill="#0972d3" />
              </svg>
              <div style={{ fontSize: '13px', color: isDark ? '#8d9bab' : '#5f6b7a', marginTop: 4 }}>These benefits and risks are driven by the gravity analysis below</div>
            </div>

            {/* 2. Driver Gravity */}
            <Container header={<Header variant="h3">Driver Gravity — {selectedProviderView.name} <InfoTip term="driver_gravity" /></Header>}>
                      <ColumnLayout columns={5}>
                          {labels.driverIds.map(driverId => {
                            const driverView = selectedProviderView.drivers.find(d => d.id === driverId);
                            const gravityScore = driverView?.score ?? (selectedProviderView.gravityDetailsAvailable ? 0 : null);
                            const tileClass = driverGravityTileClass(gravityScore, gravityScale);
                            const priority = finiteNumber(driverPriorities[driverId]);
                            const isExpanded = selectedDriver === driverId;
                            const driverName = labels.driver(driverId);
                            const hasRisk = risksForDriver(selectedProviderView.riskSources, driverId).length > 0
                              || selectedProviderView.considerations.some(c => c.toLowerCase().startsWith(driverName.toLowerCase() + ':'));
                            return (
                              <div
                                key={driverId}
                                className={`heatmap-tile ${tileClass}${isExpanded ? ' heatmap-tile--selected' : ''}`}
                                role="button"
                                tabIndex={0}
                                onClick={(e) => { if (!isInfoTipClick(e)) setSelectedDriver(isExpanded ? null : driverId); }}
                                onKeyDown={e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setSelectedDriver(isExpanded ? null : driverId); } }}
                                style={{ position: 'relative', paddingLeft: '20px', paddingRight: hasRisk ? '24px' : undefined }}
                              >
                                <span style={{ position: 'absolute', top: 6, left: 8, fontSize: '16px', color: '#0972d3' }}>{isExpanded ? '▾' : '▸'}</span>
                                {hasRisk && <span style={{ position: "absolute", top: 6, right: 6 }}><Icon name="status-warning" variant="error" /></span>}
                                <div style={{ fontSize: '12px', fontWeight: 600, whiteSpace: 'nowrap' }}>{driverName}</div>
                                <div style={{ fontSize: '12px' }}>{'★'.repeat(priority ?? 0)}{'☆'.repeat(Math.max(0, resultPriorityRange(results).max - (priority ?? 0)))}</div>
                                <div style={{ fontSize: '20px', fontWeight: 700 }}>{formatUnsigned(gravityScore)}</div>
                              </div>
                            );
                          })}
                        </ColumnLayout>
                        {/* Expanded driver detail */}
                        {selectedDriver && (() => {
                          const driverView = selectedProviderView.drivers.find(d => d.id === selectedDriver);
                          const emptyDriverView = { id: selectedDriver, name: labels.driver(selectedDriver), score: 0, sources: [] as any[] };
                          const effectiveDriverView = driverView ?? emptyDriverView;
                          const metricCard: React.CSSProperties = { padding: 8, borderRadius: 8, background: isDark ? '#111827' : '#f3f4f6', color: isDark ? '#d1d5db' : '#0f1b2d' };
                          const detailPanel: React.CSSProperties = { marginTop: 16, padding: 16, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}`, borderRadius: 8, background: isDark ? '#1a2332' : '#ffffff', color: isDark ? '#d1d5db' : '#0f1b2d' };
                          return (
                            <div style={detailPanel}>
                              <SpaceBetween size="m">
                                <ColumnLayout columns={2}>
                                  <div style={metricCard}>
                                    <div style={{ fontSize: '12px', opacity: 0.7 }}>Priority <InfoTip term="driver_priority" /></div>
                                    <div style={{ fontSize: '20px', fontWeight: 700 }}>{finiteNumber(driverPriorities[selectedDriver]) ?? 0}/{resultPriorityRange(results).max}</div>
                                  </div>
                                  <div
                                    style={{ ...metricCard, cursor: 'pointer' }}
                                    onClick={(e) => { e.stopPropagation(); setShowGravityDetail(showGravityDetail === selectedDriver ? null : selectedDriver); }}
                                    role="button"
                                    tabIndex={0}
                                    onKeyDown={e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setShowGravityDetail(showGravityDetail === selectedDriver ? null : selectedDriver); } }}
                                  >
                                    <div style={{ fontSize: '12px', opacity: 0.7 }}>Gravity <InfoTip term="gravity_score" /> {showGravityDetail === selectedDriver ? '▾' : '▸'}</div>
                                    <div style={{ fontSize: '20px', fontWeight: 700 }}>{formatUnsigned(effectiveDriverView.score)}</div>
                                  </div>
                                </ColumnLayout>

                                {showGravityDetail === selectedDriver && (
                                  <SpaceBetween size="m">
                                    <div>
                                      <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Gravity Calculation <InfoTip term="gravity_score" /></div>
                                      <div style={{ fontSize: '13px', marginBottom: 8 }}>Each gravity source is the provider's score for that answer multiplied by the driver's priority weight.</div>
                                      <RecordTable
                                        empty="No gravity sources for this driver."
                                        columns={[
                                          { id: 'question', header: 'Question', cell: (src: GravitySourceView) => <span title={src.questionId}>{src.label}</span> },
                                          { id: 'gravity', header: 'Gravity', align: 'right', cell: (src: GravitySourceView) => formatSigned(src.gravity) },
                                          { id: 'calc', header: 'Calculation', text: true, cell: (src: GravitySourceView) => <span style={{ fontFamily: 'monospace' }}>{src.formula || formatSigned(src.gravity)}</span> },
                                        ]}
                                        items={effectiveDriverView.sources}
                                      />
                                    </div>
                                  </SpaceBetween>
                                )}

                                {risksForDriver(selectedProviderView.riskSources, selectedDriver).length > 0 && (
                                  <div>
                                    <Box variant="awsui-key-label">Risks</Box>
                                    <RecordTable
                                      columns={[
                                        { id: 'question', header: 'Question', cell: (r: DriverRiskSource) => <span title={r.question_id}>{r.short_label || r.question_id}</span> },
                                        { id: 'provider', header: 'Provider', cell: (r: DriverRiskSource) => resolveProviderLabel(r.provider, workloadInfo?.providerLabels) },
                                        { id: 'gravity', header: 'Gravity', align: 'right', cell: (r: DriverRiskSource) => formatSigned(r.gravity) },
                                        { id: 'why', header: 'Explanation', text: true, cell: (r: DriverRiskSource) =>
                                          riskExplanation(r, selectedProviderView.name, (id) => resolveProviderLabel(id, workloadInfo?.providerLabels)) },
                                      ]}
                                      items={risksForDriver(selectedProviderView.riskSources, selectedDriver)}
                                    />
                                  </div>
                                )}

                                <div>
                                  <Box variant="awsui-key-label">Sources</Box>
                                  <RecordTable
                                    empty="No sources for this driver."
                                    columns={[
                                      { id: 'question', header: 'Question', cell: (src: GravitySourceView) => <span title={src.questionId}>{src.label}</span> },
                                      { id: 'gravity', header: 'Gravity', align: 'right', cell: (src: GravitySourceView) => formatSigned(src.gravity) },
                                      { id: 'source', header: 'Source', cell: (src: GravitySourceView) => scoreSourceLabel(src.scoreSource) },
                                      { id: 'why', header: 'Explanation', text: true, cell: (src: GravitySourceView) => (src.rationale && src.rationale !== 'Not available' ? src.rationale : '—') },
                                    ]}
                                    items={effectiveDriverView.sources}
                                  />
                                </div>
                              </SpaceBetween>
                            </div>
                          );
                        })()}
                    </Container>

                    {/* Arrow: drivers → questions */}
                    <div style={{ textAlign: 'center', padding: '4px 0' }}>
                      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" style={{ display: 'block', margin: '0 auto' }}>
                        <path d="M12 4L5 14h14L12 4z" fill="#0972d3" />
                      </svg>
                      <div style={{ fontSize: '13px', color: isDark ? '#8d9bab' : '#5f6b7a', marginTop: 4 }}>Your answers create the gravity points above</div>
                    </div>

                    {/* 3. Questions creating gravity */}
                    <Container header={<Header variant="h3">Questions Creating Gravity — {selectedProviderView.name} <InfoTip term="questions_creating_gravity" /></Header>}>
                      <SpaceBetween size="m">
                          {getGroupedQuestionSources(selectedProviderView).map(({ group, key, sources }) => (
                            <div key={key}>
                              <Box variant="awsui-key-label" margin={{ bottom: 'xs' }}>{group}
                                {SECTION_INFOTIP_TERMS[key] && (
                                  <> <InfoTip term={SECTION_INFOTIP_TERMS[key]} /></>
                                )}
                              </Box>
                              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '6px' }}>
                                {sources.map(source => {
                                  const chipClass = gravityChipClass(source.totalGravity, gravityScale);
                                  const isExpanded = selectedQuestion === source.questionId;
                                  return (
                                    <Fragment key={source.questionId}>
                                      <button
                                        type="button"
                                        className={`heatmap-chip ${chipClass}${isExpanded ? ' heatmap-chip--selected' : ''}`}
                                        onClick={() => setSelectedQuestion(isExpanded ? null : source.questionId)}
                                        title={`${source.label}: ${formatSigned(source.totalGravity)}`}
                                      >
                                        {selectedQuestion === source.questionId ? '▾ ' : '▸ '}{source.label} {formatSigned(source.totalGravity)}
                                      </button>
                                    </Fragment>
                                  );
                                })}
                              </div>
                              {sources.filter(s => selectedQuestion === s.questionId).map(source => (
                                <div key={`detail-${source.questionId}`} style={{ marginTop: 8, padding: 16, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}`, borderRadius: 8, background: isDark ? '#1a2332' : '#ffffff', color: isDark ? '#d1d5db' : '#0f1b2d' }}>
                                  <Box variant="awsui-key-label"><span title={source.questionId}>{source.label}</span></Box>
                                  <Box variant="p" margin={{ top: 'xxs' }}><strong>Question:</strong> {source.questionText}</Box>
                                  <Box variant="p" margin={{ top: 'xxs' }}><strong>Answer:</strong> <AnswerText source={source.answerSource} provider={source.scoredProvider} /></Box>
                                  {source.score !== null && (
                                    <Box variant="p" margin={{ top: 'xxs' }}>
                                      <strong>Score:</strong> {source.scoreTier ?? 'no tier'}/{source.score} ({scoreSourceLabel(source.scoreSource)})
                                      {source.scoreRationale && <div>{source.scoreRationale}</div>}
                                      {gravityOverrideLines(gravityEditFor(source.questionId, source.scoredProvider ?? selectedProviderView.id)).map((line, i) => (
                                        <div key={i}>{line}</div>
                                      ))}
                                    </Box>
                                  )}
                                  <Box variant="awsui-key-label" margin={{ top: 'xs' }}>Gravity Impact by Driver <InfoTip term="gravity_impact" /></Box>
                                  <RecordTable
                                    columns={[
                                      { id: 'driver', header: 'Driver', cell: (dg: { driverId: string; driverName: string; gravity: number | null }) => dg.driverName },
                                      { id: 'gravity', header: 'Gravity', align: 'right', cell: (dg: { driverId: string; driverName: string; gravity: number | null }) => formatSigned(dg.gravity) },
                                    ]}
                                    items={source.driverGravities}
                                  />
                                </div>
                              ))}
                            </div>
                          ))}
                          {getGroupedQuestionSources(selectedProviderView).length === 0 && (
                            <Box color="text-body-secondary">No gravity sources recorded for this provider.</Box>
                          )}
                        </SpaceBetween>
                    </Container>
                  </>
                )}

        {/* ── 3. Findings Summary (shown on request, like the Provider Gravity detail) ── */}
        {!showFindings ? (
          <Container>
            <Box textAlign="center" padding={{ vertical: 'l' }}>
              <SpaceBetween size="s" alignItems="center">
                <Box variant="h3">See the Findings Summary</Box>
                <Box variant="p" color="text-body-secondary">
                  The key findings from your answers and priorities: the provider with the most gravity, how solid its lead is,
                  readiness, and migration complexity.
                </Box>
                <Button variant="primary" onClick={() => { setSeenFindings(true); setShowFindings(true); }}>
                  Get a Summary of Findings
                </Button>
              </SpaceBetween>
            </Box>
          </Container>
        ) : (
        <SpaceBetween size="l">
          <Alert type="warning" header="Important Notice">
            These findings are generated from the information you provided and should be validated by your technical and business teams. It is your responsibility to verify all details, assess risks, and make the final decision.
          </Alert>

          <Container header={
            <Header variant="h2" description="Click a tile to see the detail and how each finding is calculated."
              actions={<Button iconName="close" variant="icon" ariaLabel="Hide the findings" onClick={() => { setShowFindings(false); setOpenFinding(null); }} />}>
              Findings Summary <InfoTip term="findings_summary" />
            </Header>
          }>
            <ColumnLayout columns={4}>
              <FindingTile
                label={<>Highest Gravity Provider <InfoTip term="highest_gravity_provider" /></>}
                isOpen={openFinding === 'provider'}
                onToggle={findingsProviders.length > 0 ? () => toggleFinding('provider') : undefined}
              >
                <FitText maxPx={TILE_VALUE_PX} minPx={TILE_VALUE_MIN_PX} style={{ fontWeight: 700, color: highestGravityProvider || tiedProviders.length > 1 ? '#0972d3' : undefined }}>
                  {highestGravityProvider ? providerLabel(highestGravityProvider)
                    : tiedProviders.length > 1 ? [...tiedProviders].sort().map(providerLabel).join(' and ') : 'None'}
                </FitText>
                <FitText maxPx={TILE_LINE_PX} minPx={TILE_LINE_MIN_PX} style={{ opacity: 0.75 }}>
                  {highestGravityProvider
                    ? `Most gravity from your answers${leaderGravity !== null ? `: ${leaderGravity.toFixed(1)} points` : ''}`
                    : tiedProviders.length > 1 ? 'Tied on gravity: see the benefits and risks of each' : 'No provider gravity from your answers'}
                </FitText>
              </FindingTile>

              <FindingTile
                label={<>Gravity Lead <InfoTip term="lead_solidity" /></>}
                isOpen={openFinding === 'lead'}
                onToggle={leadRobustness && leadRobustness.leaders.length > 0 ? () => toggleFinding('lead') : undefined}
              >
                {leadRobustness && leadRobustness.leader_share !== null ? (
                  <>
                    <FitText maxPx={TILE_VALUE_PX} minPx={TILE_VALUE_MIN_PX} style={{ fontWeight: 700 }}>
                      <span style={{ color: READINESS_STATUS_COLOUR[leadStatus] }}>{(leadRobustness.leader_share * 100).toFixed(1)}%</span>
                      <span style={{ fontSize: '0.4em', fontWeight: 400, opacity: 0.7 }}> of draws</span> <InfoTip term="rank_acceptability" />
                    </FitText>
                    <div style={{ position: 'relative', width: '100%', maxWidth: '200px', height: '8px', background: 'var(--color-border-divider-default, #e9ebed)', borderRadius: '4px', marginTop: '6px', marginBottom: '6px' }}>
                      <div style={{ height: '100%', width: `${leadRobustness.leader_share * 100}%`, background: READINESS_STATUS_COLOUR[leadStatus], borderRadius: '4px' }} />
                      <div style={{ position: 'absolute', left: `${leadRobustness.threshold * 100}%`, top: '-3px', height: '14px', width: '2px', background: '#0972d3' }} />
                    </div>
                    <FitText maxPx={TILE_LINE_PX} minPx={TILE_LINE_MIN_PX}>
                      <StatusIndicator type={leadStatus}>
                        {leadRobustness.firm
                          ? `Firm lead (threshold ${(leadRobustness.threshold * 100).toFixed(0)}%)`
                          : `Lead not firm (threshold ${(leadRobustness.threshold * 100).toFixed(0)}%)${leadRobustness.runner_up ? `: ${providerLabel(leadRobustness.runner_up)} close behind` : ''}`}
                      </StatusIndicator>
                    </FitText>
                  </>
                ) : leadRobustness && leadRobustness.leaders.length > 1 ? (
                  <>
                    <FitText maxPx={TILE_VALUE_PX} minPx={TILE_VALUE_MIN_PX} style={{ fontWeight: 700, color: READINESS_STATUS_COLOUR.error }}>Tied</FitText>
                    <FitText maxPx={TILE_LINE_PX} minPx={TILE_LINE_MIN_PX}>
                      <StatusIndicator type="error">
                        {leadRobustness.tie?.reason === 'lean' && leadRobustness.tie.lean
                          ? `Leans ${providerLabel(leadRobustness.tie.lean)} (${((leadRobustness.acceptability.find(r => r.provider === leadRobustness.tie?.lean)?.share ?? 0) * 100).toFixed(1)}% of draws)`
                          : 'Neither is ahead'}
                      </StatusIndicator>
                    </FitText>
                  </>
                ) : (
                  <>
                    <FitText maxPx={TILE_VALUE_PX} minPx={TILE_VALUE_MIN_PX} style={{ fontWeight: 700 }}>—</FitText>
                    <FitText maxPx={TILE_LINE_PX} minPx={TILE_LINE_MIN_PX} style={{ opacity: 0.75 }}>No provider gravity, so no lead</FitText>
                  </>
                )}
              </FindingTile>

              <FindingTile
                label={<>Multicloud Readiness <InfoTip term="multicloud_readiness" /></>}
                isOpen={openFinding === 'readiness'}
                onToggle={results.driver_details ? () => toggleFinding('readiness') : undefined}
              >
                {results.overall_score != null && (
                  <>
                    <FitText maxPx={TILE_VALUE_PX} minPx={TILE_VALUE_MIN_PX} style={{ fontWeight: 700, color: scoreBand ? READINESS_STATUS_COLOUR[scoreBand.status] : undefined }}>
                      {scoreBand ? scoreBand.category : results.overall_score.toFixed(1)}
                    </FitText>
                    <FitText maxPx={TILE_LINE_PX} minPx={TILE_LINE_MIN_PX} style={{ opacity: 0.75 }}>
                      {results.overall_score.toFixed(1)} / 100
                    </FitText>
                  </>
                )}
              </FindingTile>

              <FindingTile
                label={<>Migration Complexity <InfoTip term="migration_complexity" /></>}
                isOpen={openFinding === 'complexity'}
                onToggle={migrationComplexity ? () => toggleFinding('complexity') : undefined}
              >
                {migrationComplexity ? (
                  <>
                    <FitText maxPx={TILE_VALUE_PX} minPx={TILE_VALUE_MIN_PX} style={{ fontWeight: 700, color: READINESS_STATUS_COLOUR[COMPLEXITY_STATUS[migrationComplexity] ?? 'warning'], textTransform: 'capitalize' }}>
                      {migrationComplexity}
                    </FitText>
                    <FitText maxPx={TILE_LINE_PX} minPx={TILE_LINE_MIN_PX} style={{ opacity: 0.75 }}>
                      {migrationDetails ? `${migrationDetails.score} / 100 · moving off ${providerLabel(currentProvider)}` : `Moving off ${providerLabel(currentProvider)}`}
                    </FitText>
                  </>
                ) : (
                  <>
                    <FitText maxPx={TILE_VALUE_PX} minPx={TILE_VALUE_MIN_PX} style={{ fontWeight: 700 }}>Not applicable</FitText>
                    <FitText maxPx={TILE_LINE_PX} minPx={TILE_LINE_MIN_PX} style={{ opacity: 0.75 }}>No current provider to move off</FitText>
                  </>
                )}
              </FindingTile>
            </ColumnLayout>
          </Container>

          {/* Highest Gravity Provider detail: benefits and risks (each tied provider side by side), then the spread */}
          {openFinding === 'provider' && findingsProviders.map(pv => (
            <Container key={pv.id} header={<Header variant="h3">Benefits &amp; Risks — {pv.name}</Header>}>
              <ColumnLayout columns={2}>
                <Box>
                  <Box variant="h4">Benefits <InfoTip term="benefits" /></Box>
                  {pv.strengths.length > 0 ? (
                    <ul>{pv.strengths.map((b, i) => <li key={i}><span style={{ color: '#037f0c' }}>✓</span> {b}</li>)}</ul>
                  ) : <Box color="text-body-secondary">No specific benefits recorded.</Box>}
                </Box>
                <Box>
                  <Box variant="h4">Risks <InfoTip term="risks" /></Box>
                  {pv.considerations.length > 0 ? (
                    <ul>{pv.considerations.map((r, i) => <li key={i}><span style={{ color: '#d97706' }}>⚠</span> {r}</li>)}</ul>
                  ) : <Box color="text-body-secondary">No specific risks recorded.</Box>}
                </Box>
              </ColumnLayout>
            </Container>
          ))}
          {openFinding === 'provider' && gravitySpread && gravitySpread.shares.length > 0 && (
            <GravitySpreadView spread={gravitySpread} providerLabel={providerLabel} />
          )}

          {/* Gravity Lead detail */}
          {openFinding === 'lead' && leadRobustness && (
            <LeadSolidity lead={leadRobustness} providerLabel={providerLabel} />
          )}

          {/* Multicloud Readiness detail: readiness considerations */}
          {openFinding === 'readiness' && <ReadinessPoints results={results} />}

          {/* Migration Complexity detail */}
          {openFinding === 'complexity' && migrationComplexity && (
            <Container header={<Header variant="h3">Migration Complexity: {migrationComplexity} <InfoTip term="migration_complexity" /></Header>}>
              <SpaceBetween size="s">
                <Box variant="small" color="text-body-secondary">
                  Migration complexity combines how far the workload is from ready with its ties to the current provider (the leaving cost).
                </Box>
                {migrationDetails && (
                  <>
                    <Table
                      columnDefinitions={[
                        { id: 'metric', header: 'Metric', cell: (e: { metric: string; tip?: string }) => e.tip ? <>{e.metric} <InfoTip term={e.tip} /></> : e.metric },
                        { id: 'value', header: 'Value', cell: (e: { value: string | number }) => String(e.value) },
                        { id: 'calc', header: 'Calculation', cell: (e: { calc: string }) => e.calc },
                        { id: 'result', header: 'Result', cell: (e: { result: string | number }) => String(e.result) },
                      ]}
                      items={[
                        {
                          metric: 'Multicloud Readiness',
                          tip: 'alignment_score',
                          value: migrationDetails.alignment_score,
                          calc: `(100 - ${migrationDetails.alignment_score}) × ${migrationDetails.portability_weight}`,
                          result: migrationDetails.alignment_contribution,
                        },
                        {
                          metric: 'Leaving cost',
                          tip: 'leaving_cost',
                          value: migrationDetails.normalized_gravity,
                          calc: `${migrationDetails.normalized_gravity} × ${migrationDetails.gravity_weight}`,
                          result: migrationDetails.gravity_contribution,
                        },
                        {
                          metric: 'Total',
                          tip: undefined,
                          value: '',
                          calc: '',
                          result: migrationDetails.score,
                        },
                      ]}
                      variant="embedded"
                    />

                    {/* Band badges: the band limits come from the result (migration_complexity_details.bands). */}
                    <SpaceBetween size="xxs" direction="horizontal">
                      {(['low', 'medium', 'high'] as const).map(band => (
                        <Badge key={band} color={migrationComplexity === band ? 'blue' : 'grey'}>
                          {band}: {migrationDetails.bands?.[band] ?? ''}
                        </Badge>
                      ))}
                    </SpaceBetween>

                    {/* ── How is migration complexity calculated? ── */}
                    <ExpandableSection headerText="How is migration complexity calculated?">
                      <SpaceBetween size="m">
                        <div>
                          <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>
                            Weighted Additive Method <InfoTip term="weighted_additive_method" />
                          </div>
                          <div style={{ fontSize: '13px', marginBottom: 8 }}>
                            We use the Weighted Additive Method to calculate migration complexity by adding two weighted parts: how far the
                            workload is from ready (100 minus its readiness score) and its leaving cost. The weights come from configuration and
                            sum to 1.
                          </div>
                        </div>
                        <div>
                          <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Readiness Gap</div>
                          <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                            <div>(100 − {migrationDetails.alignment_score}) × {migrationDetails.portability_weight} = {migrationDetails.alignment_contribution}</div>
                          </div>
                        </div>
                        <div>
                          <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Leaving Cost</div>
                          <div style={{ fontSize: '13px', marginBottom: 8 }}>See "How are leaving costs calculated?" below.</div>
                          <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                            <div>{migrationDetails.normalized_gravity} × {migrationDetails.gravity_weight} = {migrationDetails.gravity_contribution}</div>
                          </div>
                        </div>
                        <div>
                          <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Total and Band</div>
                          <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                            <div>{migrationDetails.alignment_contribution} + {migrationDetails.gravity_contribution} = {migrationDetails.score}</div>
                          </div>
                          <div style={{ fontSize: '13px', marginTop: 4 }}>
                            {migrationDetails.score} falls in the <strong>{migrationComplexity}</strong> band (low {migrationDetails.bands?.low}, medium {migrationDetails.bands?.medium}, high {migrationDetails.bands?.high}).
                          </div>
                        </div>
                      </SpaceBetween>
                    </ExpandableSection>
                    {/* ── How are leaving costs calculated? ── */}
                    {(() => {
                      const sources = [...(migrationDetails.leaving_cost_sources ?? [])].sort((a, b) =>
                        (a.short_label || a.question_id).localeCompare(b.short_label || b.question_id) || a.driver.localeCompare(b.driver));
                      const maxima = migrationDetails.leaving_cost_maximum ?? [];
                      const totalPriority = migrationDetails.total_priority;
                      const scale = migrationDetails.gravity_scale;
                      const topScore = maxima[0]?.top_score ?? 10;
                      return (
                        <ExpandableSection headerText="How are leaving costs calculated?">
                          <SpaceBetween size="m">
                            <div>
                              <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>Min-Max Normalisation <InfoTip term="leaving_cost_normalisation" /></div>
                              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                                We use min-max normalisation to calculate leaving cost by rescaling the gravity your answers give your current
                                provider ({providerLabel(currentProvider)}) onto 0 to 100, against the most the leaving-cost questions could add.
                                Leaving cost <InfoTip term="leaving_cost" /> measures what it would cost to move off {providerLabel(currentProvider)}:
                                commitments paid twice, licences, data and integrations to move, compliance evidence, skills, accelerators,
                                governance and foundation.
                              </div>
                            </div>

                            <div>
                              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Ties to {providerLabel(currentProvider)}</div>
                              {sources.length === 0 ? (
                                <div style={{ fontSize: '13px', marginBottom: 8 }}>
                                  None of your answers tie the workload to {providerLabel(currentProvider)} on a leaving-cost question, so there is nothing to add.
                                </div>
                              ) : (
                                <>
                                  <div style={{ fontSize: '13px', marginBottom: 8 }}>
                                    Each answer adds gravity to every driver its question affects, weighted by that driver's priority:
                                    score × (driver priority ÷ total priority{totalPriority != null ? ` ${totalPriority}` : ''}) × scale{scale != null ? ` ${scale}` : ''}.
                                  </div>
                                  <Table
                                    variant="embedded"
                                    columnDefinitions={[
                                      { id: 'question', header: 'Question', cell: (item) => item.short_label || item.question_id },
                                      { id: 'driver', header: 'Driver', cell: (item) => displayDriverName(labels, item.driver, item.driver_name) },
                                      { id: 'score', header: 'Score', cell: (item) => item.score != null ? `${item.score}${item.tier ? ` (${item.tier})` : ''}` : '—' },
                                      { id: 'weight', header: 'Weight', cell: (item) => item.priority != null && totalPriority != null ? `${item.priority} ÷ ${totalPriority}` : '—' },
                                      { id: 'gravity', header: 'Gravity', cell: (item) => item.score != null && item.priority != null && totalPriority != null && scale != null
                                        ? `${item.score} × ${item.priority}/${totalPriority} × ${scale} = ${item.gravity.toFixed(1)}` : item.gravity.toFixed(1) },
                                    ]}
                                    items={sources}
                                  />
                                </>
                              )}
                            </div>

                            <div>
                              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Current-Provider Total</div>
                              <div style={{ fontSize: '13px', marginBottom: 8 }}>Add up every tie:</div>
                              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                                <div>{sources.length ? sources.map(src => src.gravity.toFixed(1)).join(' + ') : '0'} = {Number(migrationDetails.current_gravity).toFixed(1)}</div>
                              </div>
                              {sources.length > 1 && (
                                <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 4 }}>Each tie is shown to one decimal; the total uses the unrounded values.</div>
                              )}
                            </div>

                            <div>
                              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Maximum Possible</div>
                              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                                The most the leaving-cost questions could add: every one answered for {providerLabel(currentProvider)} at the top score ({topScore}),
                                on every driver it affects. It depends only on the questions and your priorities, not on your answers, so one strong tie stays modest
                                and the value rises as ties accumulate.
                              </div>
                              {maxima.length > 0 && (
                                <Table
                                  variant="embedded"
                                  columnDefinitions={[
                                    { id: 'question', header: 'Question', cell: (item) => item.short_label || item.question_id },
                                    { id: 'drivers', header: 'Drivers', cell: (item) => item.drivers.map(d => displayDriverName(labels, d)).join(', ') },
                                    { id: 'priority', header: 'Priority sum', cell: (item) => String(item.priority_sum) },
                                    { id: 'max', header: 'Maximum', cell: (item) => totalPriority != null && scale != null
                                      ? `${item.top_score} × ${item.priority_sum}/${totalPriority} × ${scale} = ${item.maximum.toFixed(1)}` : item.maximum.toFixed(1) },
                                  ]}
                                  items={maxima}
                                />
                              )}
                              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8, marginTop: 4 }}>
                                <div>Maximum possible = {migrationDetails.max_leaving_cost ?? 'N/A'}</div>
                              </div>
                            </div>

                            <div>
                              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>4. Rescale onto 0 to 100</div>
                              <div style={{ fontSize: '13px', marginBottom: 8 }}>Rescale the total onto 0 to 100 against that maximum (the minimum is 0):</div>
                              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                                <div>Leaving cost = (Current-provider total − 0) ÷ (Maximum possible − 0) × 100</div>
                                <div>({Number(migrationDetails.current_gravity).toFixed(1)} − 0) ÷ ({migrationDetails.max_leaving_cost != null ? Number(migrationDetails.max_leaving_cost).toFixed(1) : 'N/A'} − 0) × 100 = {migrationDetails.normalized_gravity}</div>
                              </div>
                            </div>

                            <div>
                              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>5. Weight in Migration Complexity <InfoTip term="migration_complexity_config" /></div>
                              <div style={{ fontSize: '13px', marginBottom: 8 }}>Leaving cost carries {migrationDetails.gravity_weight} of the migration complexity score:</div>
                              <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                                <div>{migrationDetails.normalized_gravity} × {migrationDetails.gravity_weight} = {migrationDetails.gravity_contribution}</div>
                              </div>
                            </div>
                          </SpaceBetween>
                        </ExpandableSection>
                      );
                    })()}


                  </>
                )}
              </SpaceBetween>
            </Container>
          )}
        </SpaceBetween>
        )}

        {migrationSource && migrationSource !== 'none' && migrationSource !== 'unknown' && firstMigrationDestination && (
          <MigrationEconomics
            source={providerLabel(currentProvider)}
            destinations={[firstMigrationDestination, ...otherMigrationDestinations]}
          />
        )}
        <ChatDrawer results={results} isOpen={chatOpen} onClose={() => setChatOpen(false)} />
      </SpaceBetween>
      <JourneyBar phase="analysis" analysisProgress={analysisProgress} />
    </ContentLayout>
    </>
  );
};

export default Results;
