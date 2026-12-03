/**
 * Review & Adjust page: the user reviews and changes the analysis's numbers before the final calculation.
 *
 * Reads the review-stage result (`analysisResults`), workload, answers and priorities from sessionStorage. It
 * has three sections: factor contributions, requirement links and scores, and per-provider gravity scores.
 * The tiles follow the edits as they are made (utils/reviewScores), and the edits are saved to sessionStorage
 * as `reviewEdits`. Accept and Continue sends the reviewed numbers to `postRecompute`, which runs the full
 * calculation without AI, stores the result as `analysisResults` and opens Results.
 */
import { configuredLabels } from '../utils/configLabels';
import { factorTileClass } from '../utils/factorHeat';
import { groupBySection, isDecisionQuestion, sectionsOf } from '../utils/questionSections';
import { useEffect, useMemo, useRef, useState } from 'react';
import { AnswerText, type AnswerSource } from '../components/AnswerText';
import { useNavigate } from 'react-router-dom';
import ContentLayout from '@cloudscape-design/components/content-layout';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Box from '@cloudscape-design/components/box';
import Button from '@cloudscape-design/components/button';
import Alert from '@cloudscape-design/components/alert';
import Spinner from '@cloudscape-design/components/spinner';
import Badge from '@cloudscape-design/components/badge';
import Table from '@cloudscape-design/components/table';
import type { AnalysisResponse } from '../types';
import type {
  DriverPriorities, FactorContributionWire, GravityScoreWire, RequirementAssessmentWire,
  ReviewEditsWire, StoredAnswer, WorkloadInfo,
} from '../types/contracts';
import { postRecompute, getQuestionSeverityTiers, type SeverityTier } from '../api/client';
import { questionResponsesFromStored, workloadContextToWire } from '../utils/adapters';
import { readSessionJson } from '../utils/session';
import { reviewedFactorScore, reviewedRequirement, reviewedRequirementsWire } from '../utils/reviewScores';
import { applySavedEdits, editsToWire, type FactorEdit, type ReqQEdit } from '../utils/reviewEdits';
import { linkAssessment } from '../utils/linkAssessment';
import { questionChipView } from '../utils/questionLens';
import { requirementLinkAssessment } from '../utils/requirementLinkAssessment';
import type { RequirementLinkAssessmentWire } from '../types/contracts';
import { factorChangeText, factorContributionRationale, linkAddedText, scoreChangeText } from '../utils/overrideLabels';
import InfoTip from '../components/InfoTip';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import Textarea from '@cloudscape-design/components/textarea';
import FormField from '@cloudscape-design/components/form-field';
import JourneyBar from '../components/JourneyBar';
import TierGrid from '../components/TierGrid';
import AcceptSectionButton from '../components/AcceptSectionButton';
import ProviderGravityReview, {
  gravityKey, seedGravityEdits, tierForGravityScore, type GravityEdit,
} from '../components/ProviderGravityReview';
import { useTheme } from '../ThemeContext';
import UnvalidatedReview from '../components/UnvalidatedReview';
import ReviewReturnGate from '../components/ReviewReturnGate';
import { ANALYSIS_RESULTS_KEY, REVIEW_RESULT_KEY, isReturnFromResults } from '../utils/reviewReturn';
import {
  acceptOpenUnvalidated, countOpenUnvalidated, isOpenUnvalidated, resolutionAfterEdit, isUnlinkedContribution, NOT_LINKED_SOURCE, ROC_UNVALIDATED_SOURCE, UNVALIDATED_MARK, UNVALIDATED_REVIEW_RATIONALE,
} from '../utils/unvalidated';
import { configuredBands, midpointForTier, tierForValue } from '../utils/tierBands';
import TierBandLabels from '../components/TierBandLabels';

/* ── Constants and helpers ── */

type Tier = 'Large' | 'Medium' | 'Small';

/** A number with an explicit plus sign when it is positive. */
const signed = (n: number): string => (n > 0 ? `+${n}` : `${n}`);

/* Review colour rule: green is positive, red is negative, grey is neutral or not linked. No amber.
   The strong shade starts at ``strongAt``, taken from the configured bands: for one value (a contribution,
   a requirement score, a gravity score) the start of its Large band; for a total (a factor's score, a
   question's total across factors) one full Large contribution, the top of the Large band. */
/** A factor tile shows the factor's total: the same scale as Results (utils/factorHeat). */
const tileClassFactor = (score: number, largeMax: number): string => factorTileClass(score, largeMax);
/** Tile colour for a requirement's difficulty: neutral at 0, negative below `strongAt`, strong negative from it. */
const tileClassDifficulty = (d: number, strongAt: number): string => {
  if (d <= 0) return 'heatmap-tile--neutral';
  return d >= strongAt ? 'heatmap-tile--strong-negative' : 'heatmap-tile--negative';
};
/** Chip colour for a signed score: neutral at 0; positive or negative, strong from `strongAt` in either direction. */
const chipClassScore = (score: number, strongAt: number): string => {
  if (score > 0) return score >= strongAt ? 'heatmap-chip--strong-positive' : 'heatmap-chip--positive';
  if (score < 0) return score <= -strongAt ? 'heatmap-chip--strong-negative' : 'heatmap-chip--negative';
  return 'heatmap-chip--neutral';
};
/** Chip colour for a requirement score: neutral at 0 or below, negative below `strongAt`, strong negative from it. */
const chipClassDifficulty = (d: number, strongAt: number): string => {
  if (d <= 0) return 'heatmap-chip--neutral';
  return d >= strongAt ? 'heatmap-chip--strong-negative' : 'heatmap-chip--negative';
};

/** sessionStorage key of the user's Review & Adjust edits. */
const REVIEW_EDITS_KEY = 'reviewEdits';

/**
 * The review screen itself, working from the review-stage result in sessionStorage. It seeds one edit for every
 * factor contribution, requirement link and gravity score, applies the user's saved overrides on top, and sends the
 * reviewed numbers to `postRecompute` on Accept and Continue.
 */
function ReviewAdjustPage() {
  const navigate = useNavigate();
  const { theme } = useTheme();
  const isDark = theme === 'dark';

  const baseResult = useMemo(() => readSessionJson<AnalysisResponse>('analysisResults'), []);
  // Every tier/value conversion uses the bands this result was produced with (Configure Model).
  const bands = useMemo(() => configuredBands(baseResult?.model_configuration), [baseResult]);
  const labels = useMemo(() => configuredLabels(baseResult?.model_configuration), [baseResult]);
  /* The analysis's link judgement per "qid|requirement id" (linked or not, with its reason): the Link assessment. */
  const reqLinkAssessments = useMemo(() => {
    const map: Record<string, RequirementLinkAssessmentWire> = {};
    for (const r of ((baseResult?.requirement_assessments ?? []) as unknown as Array<Record<string, any>>)) { // eslint-disable-line @typescript-eslint/no-explicit-any
      for (const [qid, a] of Object.entries((r.link_assessments ?? {}) as Record<string, RequirementLinkAssessmentWire>)) {
        if (a && typeof a.linked === 'boolean') map[`${qid}|${r.requirement_id}`] = a;
      }
    }
    return map;
  }, [baseResult]);
  const workloadInfo = useMemo(() => readSessionJson<WorkloadInfo>('workloadInfo'), []);
  const answers = useMemo(() => readSessionJson<Record<string, StoredAnswer>>('answers'), []);
  const priorities = useMemo(() => readSessionJson<DriverPriorities>('driverPriorities'), []);

  const [current, setCurrent] = useState<AnalysisResponse | null>(baseResult);
  const [factorEdits, setFactorEdits] = useState<Record<string, FactorEdit>>({}); // key qid|fid
  const [factorLinkOpen, setFactorLinkOpen] = useState<Record<string, boolean>>({}); // unlinked pairs the user is linking
  const [reqEdits, setReqEdits] = useState<Record<string, ReqQEdit>>({});          // key qid|reqid
  const [gravityEdits, setGravityEdits] = useState<Record<string, GravityEdit>>({}); // key qid|provider
  const [openGravityQ, setOpenGravityQ] = useState<string | null>(null);
  const [selFactor, setSelFactor] = useState<string | null>(null);
  const [selReq, setSelReq] = useState<string | null>(null);
  const [openFactorQ, setOpenFactorQ] = useState<string | null>(null); // qid in factor map
  const [openReqQ, setOpenReqQ] = useState<string | null>(null);       // qid in requirement map

  // Per-question severity tier grid, fetched when a question is first opened and kept by question id.
  const [tierGrids, setTierGrids] = useState<Record<string, SeverityTier[]>>({});

  // Fetch the severity tier grid of every open question (factor map, requirement map and gravity), once per
  // question id. Several can be open at the same time, so each is fetched. This runs in an effect so state is
  // never set during render.
  useEffect(() => {
    const openIds = [openFactorQ, openReqQ, openGravityQ].filter((id): id is string => Boolean(id));
    const toFetch = openIds.filter((id) => !(id in tierGrids));
    if (toFetch.length === 0) return;
    for (const qid of toFetch) {
      setTierGrids((prev) => (qid in prev ? prev : { ...prev, [qid]: [] }));
      getQuestionSeverityTiers(qid)
        .then((tiers) => setTierGrids((prev) => ({ ...prev, [qid]: tiers })))
        .catch(() => { /* stays [], so no grid is shown */ });
    }
  }, [openFactorQ, openReqQ, openGravityQ, tierGrids]);
  const [recomputing, setRecomputing] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [acceptedFactors, setAcceptedFactors] = useState(false);
  const [acceptedReqs, setAcceptedReqs] = useState(false);
  const [acceptedGravity, setAcceptedGravity] = useState(false);
  const abortRef = useRef<AbortController | null>(null);

  /** The template rationale for a question's effect on a factor (`question_impacts`), or ''. */
  const rationaleFor = (qid: string, fid: string): string =>
    (baseResult as any)?.question_impacts?.[qid]?.impact_rationales?.[fid] ?? '';

  /** A question's text and the user's answer to it, for the detail panels. */
  const questionInfo = (qid: string): { text: string; answer: AnswerSource | null } => {
    const qi: any = (baseResult as any)?.question_impacts?.[qid];
    const stored = answers?.[qid];
    const answer: AnswerSource | null = qi ?? (stored
      ? { answer: stored.hasDependency, provider_answers: stored.providerAnswers, workload_answer: stored.workloadAnswer }
      : null);
    return { text: qi?.text ?? '', answer };
  };

  useEffect(() => {
    if (!baseResult) return;
    const qImpacts = (baseResult as any)?.question_impacts ?? {};
    // Fill a contribution's rationale box with the best text available, so what is sent is always what the box
    // shows: the user's own earlier rationale, else the template rationale (impact_rationales), else
    // "Question linked by user". The user can keep or change it; keeping it is a deliberate choice (shown as
    // "user set").
    const seedFactorRationale = (qid: string, fid: string, userRationale: unknown): string => {
      if (typeof userRationale === 'string' && userRationale.trim()) return userRationale;
      const template = qImpacts?.[qid]?.impact_rationales?.[fid];
      if (typeof template === 'string' && template.trim()) return template;
      return 'Question linked by user';
    };
    const fe: Record<string, FactorEdit> = {};
    for (const [fid, fa] of Object.entries(baseResult.factor_assessments || {})) {
      const cqs = (fa as any)?.contributing_questions;
      if (!Array.isArray(cqs)) continue;
      for (const cq of cqs) {
        const impact = Number(cq.impact ?? 0);
        const value = Math.abs(impact);
        const notLinked = cq.source === NOT_LINKED_SOURCE;
        const seededTier: Tier = notLinked ? 'Small' : ((cq.tier as Tier) || tierForValue(value, bands.factor(fid)));
        const unvalidated = cq.source === ROC_UNVALIDATED_SOURCE;
        const seededRationale = unvalidated ? UNVALIDATED_REVIEW_RATIONALE : seedFactorRationale(cq.question_id, fid, cq.rationale);
        fe[`${cq.question_id}|${fid}`] = {
          tier: seededTier, value, aiTier: seededTier, aiValue: value,
          sign: notLinked && typeof cq.sign === 'number' ? (cq.sign < 0 ? -1 : 1) : (impact < 0 ? -1 : 1), source: cq.source,
          rationale: seededRationale, aiRationale: seededRationale,
          ...(typeof cq.link_rationale === 'string' && cq.link_rationale.trim() ? { linkRationale: cq.link_rationale.trim() } : {}),
          roc: cq.magnitude_breakdown, ...(unvalidated ? { unvalidated } : {}),
        };
      }
    }
    const re: Record<string, ReqQEdit> = {};
    const missing: string[] = [];   // linked questions the result gives no tier or score for
    for (const r of (baseResult.requirement_assessments || []) as any[]) {
      const tiers = r.informing_question_tiers || {};
      const scores = r.informing_question_scores || {};
      const rats = r.informing_question_rationales || {};
      const quotes = r.informing_question_quotes || {};
      const conditions = r.informing_question_conditions || {};
      const unvalidatedQs = new Set<string>(Array.isArray(r.informing_question_unvalidated) ? r.informing_question_unvalidated : []);
      for (const q of (Array.isArray(r.informing_questions) ? r.informing_questions : [])) {
        const qid = typeof q === 'string' ? q : q.question_id;
        // The tier and score come only from the result; a missing one is an error, never a pick.
        const t = tiers[qid] as Tier | undefined;
        const sc = scores[qid];
        if (!t || typeof sc !== 'number') { missing.push(`${qid} → ${r.requirement_id}`); continue; }
        const aiRationale = (typeof rats[qid] === 'string' && rats[qid].trim()) ? rats[qid] : '';
        const unvalidated = unvalidatedQs.has(qid);
        const seededRationale = unvalidated ? UNVALIDATED_REVIEW_RATIONALE : aiRationale || 'Question linked by user';
        re[`${qid}|${r.requirement_id}`] = {
          tier: t, score: sc, aiTier: t, aiScore: sc, linked: true, rationale: seededRationale, aiLinked: true,
          aiRationale: unvalidated ? aiRationale : seededRationale,
          ...(typeof quotes[qid] === 'string' ? { aiQuote: quotes[qid] } : {}),
          ...(typeof conditions[qid] === 'string' ? { aiCondition: conditions[qid] } : {}),
          ...(unvalidated ? { unvalidated } : {}),
        };
      }
    }
    // Apply the user's saved overrides (from an uploaded scenario or an earlier visit in this session) on top of
    // the values seeded from the analysis, so the screen shows what the user set. Seeded values fill in anything
    // they did not change; the ROC breakdown is not saved, so it always comes from the seeded values.
    const ge = seedGravityEdits(baseResult);
    const saved = readSessionJson<ReviewEditsWire>(REVIEW_EDITS_KEY);
    // Saved overrides go on top of this analysis: the user's version wins, the AI fields stay as this analysis
    // said (utils/reviewEdits).
    const applied = applySavedEdits({ factorEdits: fe, reqEdits: re, gravityEdits: ge }, saved);
    setFactorEdits(applied.factorEdits);
    setReqEdits(applied.reqEdits);
    setGravityEdits(applied.gravityEdits);
    if (missing.length > 0) {
      setError(`The analysis result has no tier or score for ${missing.join(', ')}. Run the analysis again; `
        + 'these links are not shown until it does.');
    }
  }, [baseResult]);

  // Save the current overrides so a later download (from Results) and a return to this screen show exactly what
  // the user set.
  useEffect(() => {
    if (Object.keys(factorEdits).length === 0 && Object.keys(reqEdits).length === 0 && Object.keys(gravityEdits).length === 0) return;
    sessionStorage.setItem(REVIEW_EDITS_KEY, JSON.stringify(editsToWire(factorEdits, reqEdits, gravityEdits)));
  }, [factorEdits, reqEdits, gravityEdits]);

  const canReview = Boolean(baseResult && workloadInfo && answers && priorities);

  /* Every question in the result's question_impacts, with its label, category and decision type */
  const allQuestions = useMemo(() => {
    const qi: Record<string, any> = (current as any)?.question_impacts ?? (baseResult as any)?.question_impacts ?? {};
    // Type and section from config (category, and the decisionPointQuestions list as decision_type).
    return Object.entries(qi).map(([qid, q]) => ({ id: qid, label: q.short_label ?? qid, category: q.category as string | undefined,
      decision_type: q.decision_type as string | undefined }));
  }, [current, baseResult]);

  /* Questions linked to any factor (for the factor map's all-factors view) */
  const linkedToFactors = useMemo(() => {
    const s = new Set<string>(); Object.keys(factorEdits).forEach((k) => s.add(k.split('|')[0])); return s;
  }, [factorEdits]);
  /* Factors each question is mapped to but configured as neutral for the answer given (question_impacts.neutral_factors):
     shown as 0 on the neutral colour, not as "—" (not mapped). Only the configuration can change them. */
  const neutralFactors = useMemo(() => {
    const m: Record<string, string[]> = {};
    for (const [qid, q] of Object.entries(baseResult?.question_impacts ?? {})) m[qid] = q.neutral_factors;
    return m;
  }, [baseResult]);
  /** True when the configuration makes the answer neutral for the factor (shown as 0, not as unlinked) and the user has set nothing. */
  const isConfiguredNeutral = (qid: string, fid: string): boolean =>
    !factorEdits[`${qid}|${fid}`] && (neutralFactors[qid] ?? []).includes(fid);
  const linkedToReqs = useMemo(() => {
    const s = new Set<string>(); Object.entries(reqEdits).forEach(([k, v]) => { if (v.linked) s.add(k.split('|')[0]); }); return s;
  }, [reqEdits]);
  /* A linked requirement question whose score is still 0 is "Not Set": the user must choose a level before
     Requirements can be accepted. */
  const unsetReqLinks = useMemo(
    () => Object.values(reqEdits).filter((v) => v.linked && v.score <= 0).length,
    [reqEdits],
  );

  /** True when the question has an unvalidated factor value still to decide (the selected factor's, or any when none is selected). */
  const factorMarked = (qid: string): boolean => (selFactor
    ? isOpenUnvalidated(factorEdits[`${qid}|${selFactor}`])
    : Object.entries(factorEdits).some(([k, v]) => k.startsWith(`${qid}|`) && isOpenUnvalidated(v)));
  /** True when the question has an unvalidated requirement link still to decide (the selected requirement's, or any when none is selected). */
  const reqMarked = (qid: string): boolean => (selReq
    ? isOpenUnvalidated(reqEdits[`${qid}|${selReq}`])
    : Object.entries(reqEdits).some(([k, v]) => k.startsWith(`${qid}|`) && v.linked && isOpenUnvalidated(v)));
  const openUnvalidatedFactors = countOpenUnvalidated(factorEdits);
  const openUnvalidatedGravity = countOpenUnvalidated(gravityEdits);
  const openUnvalidatedReqs = countOpenUnvalidated(
    Object.fromEntries(Object.entries(reqEdits).filter(([, v]) => v.linked)),
  );
  // A value re-opened for review (changed after it was resolved) re-opens its section's acceptance.
  useEffect(() => { if (openUnvalidatedFactors > 0) setAcceptedFactors(false); }, [openUnvalidatedFactors]);
  useEffect(() => { if (openUnvalidatedReqs > 0) setAcceptedReqs(false); }, [openUnvalidatedReqs]);
  useEffect(() => { if (openUnvalidatedGravity > 0) setAcceptedGravity(false); }, [openUnvalidatedGravity]);

  /* Factor map chip colour: the sum across factors when no factor is selected, else the selected factor's value */
  /* A candidate the analysis judged not linked (and the user has not linked) shows as unlinked, not as a 0 score;
     clicking it opens the reason and lets the user link it, set the score and write their own rationale. */
  /* The all-factors chip (no factor selected) for a question that has factor entries: its total, or "not linked"
     (neutral colour) when every factor it is a candidate for was judged not linked (utils/questionLens). */
  /** The chip for a question when no factor is selected: its total across factors, or "not linked". */
  const allFactorsChip = (qid: string) => {
    const entries = Object.entries(factorEdits).filter(([k]) => k.startsWith(`${qid}|`));
    const total = entries.reduce((s, [, v]) => s + v.sign * v.value, 0);
    return questionChipView({ lensFactor: null, factorIds: entries.map(([k]) => k.split('|')[1]), lensImpact: 0, total,
      allNotLinked: entries.length > 0 && entries.every(([, v]) => isUnlinkedContribution(v)) });
  };
  /** The colour of a question's chip on the factor map. */
  const factorChipClass = (qid: string): string => {
    if (selFactor) {
      const e = factorEdits[`${qid}|${selFactor}`];
      // "—" (not a candidate) is faded; a candidate judged not linked keeps the neutral colour so it stands out.
      if (!e) return isConfiguredNeutral(qid, selFactor) ? chipClassScore(0, 1) : 'heatmap-chip--inactive';
      return isUnlinkedContribution(e) ? chipClassScore(0, 1) : chipClassScore(e.sign * e.value, bands.factor(selFactor).Large.min);
    }
    if (!linkedToFactors.has(qid)) return (neutralFactors[qid] ?? []).length ? chipClassScore(0, 1) : 'heatmap-chip--inactive';
    const fids = Object.keys(factorEdits).filter((k) => k.startsWith(`${qid}|`)).map((k) => k.split('|')[1]);
    // A question with no factor contributions has a total of 0: neutral, whatever the cut-off.
    if (!fids.length) return chipClassScore(0, 1);
    const fullLarge = Math.max(...fids.map((fid) => bands.factor(fid).Large.max));
    return chipClassScore(allFactorsChip(qid).score ?? 0, fullLarge);
  };
  /** The text of a question's chip on the factor map: the signed value, 0, "not linked" or a dash. */
  const factorChipLabel = (qid: string, label: string): string => {
    if (selFactor) {
      const e = factorEdits[`${qid}|${selFactor}`];
      if (!e) return isConfiguredNeutral(qid, selFactor) ? `${label} 0` : `${label} —`;
      return isUnlinkedContribution(e) ? `${label} not linked` : `${label} ${signed(e.sign * e.value)}`;
    }
    if (!linkedToFactors.has(qid)) return (neutralFactors[qid] ?? []).length ? `${label} 0` : `${label} —`;
    return `${label} ${allFactorsChip(qid).text}`;
  };

  /** The colour of a question's chip on the requirement map. Difficulty is a cost, so it is red. A link left at 0
   *  ("Not Set") has no impact yet and is not coloured. */
  const reqChipClass = (qid: string): string => {
    if (selReq) {
      const e = reqEdits[`${qid}|${selReq}`];
      return e && e.linked && e.score > 0 ? chipClassDifficulty(e.score, bands.requirement(selReq).Large.min) : 'heatmap-chip--inactive';
    }
    if (!linkedToReqs.has(qid)) return 'heatmap-chip--inactive';
    const linked = Object.keys(reqEdits).filter((k) => k.startsWith(`${qid}|`) && reqEdits[k].linked && reqEdits[k].score > 0);
    if (!linked.length) return 'heatmap-chip--inactive';
    // Strong when any linked requirement's score is in that requirement's own Large band.
    const strong = linked.some((k) => reqEdits[k].score >= bands.requirement(k.split('|')[1]).Large.min);
    return strong ? 'heatmap-chip--strong-negative' : 'heatmap-chip--negative';
  };
  /** The text of a question's chip on the requirement map: its tier and score, "Not Set", or "not linked". */
  const reqChipLabel = (qid: string, label: string): string => {
    if (selReq) { const e = reqEdits[`${qid}|${selReq}`]; return e && e.linked ? `${label} ${e.score > 0 ? `${e.tier} ${e.score}` : 'Not Set'}` : `${label} not linked`; }
    if (!linkedToReqs.has(qid)) return `${label} not linked`;
    return `${label}`;
  };

  /**
   * The Accept payload's factor contributions: every contribution the user changed, as a user override with the
   * text of its rationale box; every untouched AI-judged contribution as source "ai", because recompute makes no
   * AI calls and has no other source for it; and every untouched not-linked judgement as source "not_linked".
   * Untouched ROC and tier-maximum entries are left out, so the backend works them out from their own source,
   * ROC breakdown included.
   */
  const buildFactorContribs = (e: Record<string, FactorEdit>): FactorContributionWire[] =>
    Object.entries(e)
      .filter(([, v]) => v.value !== v.aiValue || v.tier !== v.aiTier || v.source === 'ai' || v.source === NOT_LINKED_SOURCE)
      .map(([key, v]) => {
        const [question_id, factor_id] = key.split('|');
        const changed = v.value !== v.aiValue || v.tier !== v.aiTier;
        return {
          question_id, factor_id, tier: v.tier, value: v.value,
          source: changed ? 'user' as const : (v.source === NOT_LINKED_SOURCE ? 'not_linked' as const : 'ai' as const),
          ...(v.rationale && v.rationale.trim() ? { rationale: v.rationale.trim() } : {}),
          ...(!changed && v.source === 'ai' && v.linkRationale ? { link_rationale: v.linkRationale } : {}),
        };
      });
  /** The Accept payload's requirements: every requirement in the analysis result, from the reviewed links
   *  (utils/reviewScores: the highest set score wins; a requirement with no set link is not activated, at 0). */
  const buildRequirements = (re: Record<string, ReqQEdit>): RequirementAssessmentWire[] =>
    reviewedRequirementsWire((baseResult?.requirement_assessments ?? []) as Array<Record<string, any>>, re);

  /** The Accept payload's gravity scores: every score the user changed (source "user") plus every untouched AI
   *  score from the analysis (source "ai"), because recompute makes no AI calls. Untouched ROC scores (from
   *  unvalidated answers) are left out, and the backend works them out again. */
  const buildGravityScores = (ge: Record<string, GravityEdit>): GravityScoreWire[] =>
    Object.entries(ge)
      .filter(([, v]) => v.score !== v.aiScore || v.aiSource === 'ai_provider_score')
      .map(([key, v]) => {
        const [question_id, provider] = key.split('|');
        const changed = v.score !== v.aiScore;
        return {
          question_id, provider, tier: v.tier, score: Math.round(v.score),
          source: changed ? 'user' as const : 'ai' as const,
          ...(v.rationale.trim() ? { rationale: v.rationale.trim() } : {}),
        };
      });

  /** Send the reviewed numbers to `postRecompute`, cancelling an earlier request still running. Returns the accepted
   *  result, which is also shown as `current`, or null when the page has nothing to review, the request was
   *  cancelled, or it failed (the page then shows an error and keeps the edits). */
  const recompute = async (
    fe: Record<string, FactorEdit>, re: Record<string, ReqQEdit>, ge: Record<string, GravityEdit> = gravityEdits,
  ) => {
    if (!workloadInfo || !answers || !priorities || !baseResult) return null;
    abortRef.current?.abort();
    const controller = new AbortController(); abortRef.current = controller;
    setRecomputing(true); setError(null);
    try {
      const result = await postRecompute({
        workload_context: workloadContextToWire(workloadInfo),
        question_responses: questionResponsesFromStored(answers),
        driver_priorities: priorities,
        factor_contributions: buildFactorContribs(fe),
        requirement_assessments: buildRequirements(re),
        gravity_scores: buildGravityScores(ge),
        run_record: baseResult.run_record,
      }, { signal: controller.signal });
      setCurrent(result); return result;
    } catch (err: any) {
      if (err?.name !== 'CanceledError' && err?.name !== 'AbortError') setError('Could not recompute scores. Your edits are kept; adjust again to retry.');
      return null;
    } finally { setRecomputing(false); }
  };

  /** Change a contribution's tier or value. The other follows: a tier sets the value to the middle of its band, a
   *  value sets the tier whose band holds it. */
  const changeFactorQ = (qid: string, fid: string, patch: { tier?: Tier; value?: number }) => {
    setFactorEdits((prev) => {
      const key = `${qid}|${fid}`; const ex = prev[key]; if (!ex) return prev;
      const next = { ...ex };
      if (patch.tier !== undefined) { next.tier = patch.tier; next.value = midpointForTier(patch.tier, bands.factor(fid)); }
      if (patch.value !== undefined) { next.value = patch.value; next.tier = tierForValue(patch.value, bands.factor(fid)); }
      next.resolution = resolutionAfterEdit(next.unvalidated, next.tier !== next.aiTier || next.value !== next.aiValue, next.rationale);
      return { ...prev, [key]: next };
    });
  };

  /** Set the user's free-text rationale for a (question, factor) contribution. It is saved with the edits and
   *  sent with the contribution whenever buildFactorContribs includes that contribution. */
  const changeFactorRationale = (qid: string, fid: string, rationale: string) => {
    setFactorEdits((prev) => {
      const key = `${qid}|${fid}`; const ex = prev[key]; if (!ex) return prev;
      const resolution = resolutionAfterEdit(ex.unvalidated, ex.tier !== ex.aiTier || ex.value !== ex.aiValue, rationale);
      return { ...prev, [key]: { ...ex, rationale, resolution } };
    });
  };
  /** Change a requirement link's tier, score or linked state. A tier sets the score to the middle of the
   *  requirement's band; a score sets the tier whose band holds it. */
  const changeReqQ = (qid: string, reqId: string, patch: { tier?: Tier; score?: number; linked?: boolean }) => {
    setReqEdits((prev) => {
      const key = `${qid}|${reqId}`; const ex = prev[key]; if (!ex) return prev;
      const next = { ...ex };
      if (patch.tier !== undefined) { next.tier = patch.tier; next.score = midpointForTier(patch.tier, bands.requirement(reqId)); }
      if (patch.score !== undefined) { next.score = patch.score; next.tier = tierForValue(patch.score, bands.requirement(reqId)); }
      if (patch.linked !== undefined) next.linked = patch.linked;
      next.resolution = resolutionAfterEdit(next.unvalidated, next.tier !== next.aiTier || next.score !== next.aiScore, next.rationale);
      return { ...prev, [key]: next };
    });
  };

  /** Set the user's free-text rationale for a (question, requirement) link. The rationale does not change
   *  scoring (a requirement's difficulty is its highest linked score); it is saved with the edits and goes into
   *  a saved scenario. */
  const changeReqRationale = (qid: string, reqId: string, rationale: string) => {
    setReqEdits((prev) => {
      const key = `${qid}|${reqId}`; const ex = prev[key]; if (!ex) return prev;
      const resolution = resolutionAfterEdit(ex.unvalidated, ex.tier !== ex.aiTier || ex.score !== ex.aiScore, rationale);
      return { ...prev, [key]: { ...ex, rationale, resolution } };
    });
  };

  /** Link an unlinked question to the selected requirement. The link starts at score 0 ("Not Set"), so the user
   *  must choose a level (1 to the requirement's Large maximum) before Requirements can be accepted. A link the
   *  AI did not make has aiLinked false, so it is recorded against the AI's original like any other change. */
  const linkReqQ = (qid: string, reqId: string) => {
    // A new link is Not Set (score 0) and needs a level, so the Requirements section's acceptance is cleared.
    setAcceptedReqs(false);
    setReqEdits((prev) => {
      const key = `${qid}|${reqId}`; const ex = prev[key];
      const next: ReqQEdit = ex
        ? { ...ex, linked: true, tier: 'Small', score: 0 }
        : { tier: 'Small', score: 0, aiTier: 'Small', aiScore: 0, linked: true, rationale: '', aiLinked: false };
      if (!next.aiLinked) {
        // The user linked a question the AI did not link; it is saved like any other override.
        console.info('[review] user linked question AI did not link (awaiting level)', { question_id: qid, requirement_id: reqId });
      }
      return { ...prev, [key]: next };
    });
  };

  /** Change a provider's gravity score on a question; the tier follows the score. */
  const changeGravityScore = (qid: string, provider: string, score: number) => {
    setGravityEdits((prev) => {
      const key = gravityKey(qid, provider); const ex = prev[key]; if (!ex) return prev;
      const resolution = resolutionAfterEdit(ex.unvalidated, score !== ex.aiScore, ex.rationale);
      return { ...prev, [key]: { ...ex, score, tier: tierForGravityScore(score, bands.gravity), resolution } };
    });
  };
  /** Set the user's free-text rationale for a (question, provider) gravity score. */
  const changeGravityRationale = (qid: string, provider: string, rationale: string) => {
    setGravityEdits((prev) => {
      const key = gravityKey(qid, provider); const ex = prev[key]; if (!ex) return prev;
      const resolution = resolutionAfterEdit(ex.unvalidated, ex.score !== ex.aiScore, rationale);
      return { ...prev, [key]: { ...ex, rationale, resolution } };
    });
  };

  /** Accept the factors section. Any ⚠ value still open is accepted as it is (keeps its ROC score and rationale). */
  const acceptFactors = () => { setFactorEdits((prev) => acceptOpenUnvalidated(prev)); setAcceptedFactors(true); };
  /** Accept the requirements section: the open ⚠ links, as `acceptFactors` does. */
  const acceptReqs = () => { setReqEdits((prev) => acceptOpenUnvalidated(prev, (v) => v.linked)); setAcceptedReqs(true); };
  /** Accept the gravity section: the open ⚠ scores, as `acceptFactors` does. */
  const acceptGravity = () => { setGravityEdits((prev) => acceptOpenUnvalidated(prev)); setAcceptedGravity(true); };

  /** Accept and Continue: the one full calculation, from the reviewed numbers. It keeps the review-stage result as
   *  `reviewResult`, stores the accepted result as `analysisResults` and opens Results. On failure the page stays
   *  here with the error: the stored result is review-stage (nothing is calculated yet), so it must never reach
   *  Results. */
  const acceptAndContinue = async () => {
    const result = await recompute(factorEdits, reqEdits);
    if (!result) return;
    // Keep the review-stage result this review was made on: a return from Results reopens it (utils/reviewReturn).
    if (baseResult?.stage === 'review') sessionStorage.setItem(REVIEW_RESULT_KEY, JSON.stringify(baseResult));
    sessionStorage.setItem('analysisResults', JSON.stringify(result));
    navigate('/results');
  };

  if (!canReview) {
    return (
      <ContentLayout header={<Header variant="h1">Review &amp; Adjust</Header>}>
        <Alert type="warning" header="No analysis to review">
          Start an assessment first. Once the analysis runs you can review and adjust the proposed scores here.
          <Box padding={{ top: 's' }}><Button onClick={() => navigate('/')}>Go to start</Button></Box>
        </Alert>
      </ContentLayout>
    );
  }

  const detailPanel: React.CSSProperties = { marginTop: 12, padding: 16, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}`, borderRadius: 8, background: isDark ? '#1a2332' : '#ffffff', color: isDark ? '#d1d5db' : '#0f1b2d' };
  /** The open or closed marker on a tile. */
  const caret = (open: boolean) => <span style={{ position: 'absolute', top: 6, left: 8, fontSize: 16, color: '#0972d3' }}>{open ? '▾' : '▸'}</span>;

  /** One factor or requirement tile: its id, title, number and badge, selectable with the keyboard. */
  const tile = (id: string, title: string, numberText: string, cls: string, selected: boolean, onClick: () => void, badge?: string, marked?: boolean) => (
    <div key={id} className={cls}
      style={{ padding: '12px 14px', borderRadius: 8, border: selected ? '2px solid #0972d3' : '1px solid', cursor: 'pointer', position: 'relative', paddingLeft: 20 }}
      role="button" tabIndex={0} aria-pressed={selected}
      onClick={onClick} onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onClick(); } }}>
      {caret(selected)}
      <div style={{ fontSize: 11, opacity: 0.8 }}>{id}</div>
      <div style={{ fontWeight: 700, fontSize: 14 }}>
        {marked && <span className="unvalidated-mark" title="Has unvalidated values to review" aria-label="Has unvalidated values to review">{UNVALIDATED_MARK} </span>}
        {title}
      </div>
      <div style={{ fontSize: 20, fontWeight: 700, marginTop: 4 }}>{numberText}{badge ? ' ' : ''}{badge && <Badge>{badge}</Badge>}</div>
    </div>
  );

  const factorIds = Object.keys(current?.factor_assessments ?? {});
  const reqs = (current?.requirement_assessments ?? []) as any[];

  /** Select a factor on the factor map, or deselect it when it is already selected. */
  const selectFactor = (fid: string) => { setSelFactor((p) => (p === fid ? null : fid)); setOpenFactorQ(null); };
  /** Select a requirement on the requirement map, or deselect it when it is already selected. */
  const selectReq = (rid: string) => { setSelReq((p) => (p === rid ? null : rid)); setOpenReqQ(null); };

  /** The detail panel of a question on the factor map: for the selected factor its link assessment, severity grid,
   *  rationale, calculation and the controls to change it; with none selected, every factor the question can affect. */
  const factorQuestionDetail = (qid: string) => {
    const info = questionInfo(qid);
    const common = (<><Box>{info.text}</Box><Box variant="small"><strong>Your response:</strong> <AnswerText source={info.answer} /></Box></>);
    if (!selFactor) {
      // No factor selected: every factor this question is a candidate for, with its Link assessment.
      const answeredYes = typeof (info.answer as AnswerSource | null)?.answer === 'boolean' ? (info.answer as AnswerSource).answer as boolean : null;
      const candidates = Object.entries(factorEdits).filter(([k]) => k.startsWith(`${qid}|`))
        .map(([k, v]) => ({ fid: k.split('|')[1], v }));
      const neutral = (neutralFactors[qid] ?? []).filter((fid) => isConfiguredNeutral(qid, fid));
      return (
        <div style={detailPanel}><SpaceBetween size="xs">
          <Box variant="h4">{qid}</Box>{common}
          {(candidates.length > 0 || neutral.length > 0) && (
            <div data-testid="factor-candidates">
              <Box variant="h5">Factors this question can affect</Box>
              {candidates.map(({ fid, v }) => {
                const name = labels.factor(fid);
                const view = linkAssessment({ contribution: { source: v.source, value: v.value, linkRationale: v.linkRationale, aiRationale: v.aiRationale },
                  factorName: name, questionId: qid, answeredYes });
                return (
                  <Box key={fid} variant="small">
                    <strong>{name}</strong> — {view.label}{isUnlinkedContribution(v) ? '' : ` (${signed(v.sign * v.value)})`}. {view.detail}
                  </Box>
                );
              })}
              {neutral.map((fid) => {
                const name = labels.factor(fid);
                const view = linkAssessment({ factorName: name, questionId: qid, answeredYes, configuredNeutral: true });
                return <Box key={fid} variant="small"><strong>{name}</strong> — {view.label}. {view.detail}</Box>;
              })}
            </div>
          )}
          <Box variant="small" color="text-body-secondary">Select a factor above to review and adjust this question's contribution to it.</Box>
        </SpaceBetween></div>
      );
    }
    const e = factorEdits[`${qid}|${selFactor}`];
    const fname = labels.factor(selFactor);
    const link = linkAssessment({ contribution: e ? { source: e.source, value: e.value, linkRationale: e.linkRationale, aiRationale: e.aiRationale } : undefined,
      factorName: fname, questionId: qid, configuredNeutral: isConfiguredNeutral(qid, selFactor),
      answeredYes: typeof (info.answer as AnswerSource | null)?.answer === 'boolean' ? (info.answer as AnswerSource).answer as boolean : null });
    const linkBlock = (
      <div>
        <Box variant="h5">Link assessment</Box>
        <Box variant="small"><strong>{link.label}.</strong> {link.detail}</Box>
      </div>
    );
    if (!e) return <div style={detailPanel}><SpaceBetween size="xs"><Box variant="h4">{qid} → {fname}</Box>{common}{linkBlock}</SpaceBetween></div>;
    const unlinked = isUnlinkedContribution(e);
    if (unlinked && !factorLinkOpen[`${qid}|${selFactor}`]) {
      return (
        <div style={detailPanel}><SpaceBetween size="xs">
          <Box variant="h4">{qid} → {fname}</Box>
          {common}
          {linkBlock}
          <TierGrid tiers={tierGrids[qid] ?? []} selected={undefined} />
          <Button variant="primary" onClick={() => setFactorLinkOpen((prev) => ({ ...prev, [`${qid}|${selFactor}`]: true }))}>Link</Button>
        </SpaceBetween></div>
      );
    }
    const overridden = e.tier !== e.aiTier || e.value !== e.aiValue;
    const isRoc = e.source === 'tier_max_no' || e.source === ROC_UNVALIDATED_SOURCE;
    return (
      <div style={detailPanel}><SpaceBetween size="xs">
        <Box variant="h4">{qid} → {fname}</Box>
        {common}
        {linkBlock}
        <TierGrid tiers={tierGrids[qid] ?? []} selected={(e.source === 'tier_max_no' || e.source === 'user' || isUnlinkedContribution(e)) ? undefined : e.aiTier} />
        {e.unvalidated && (
          <UnvalidatedReview thing="factor contribution" resolution={e.resolution} />
        )}
        {e.source === 'user'
          ? <Box variant="small"><strong>Rationale:</strong> You set this contribution in Review &amp; Adjust (a user override).</Box>
          : e.source === 'tier_max_no'
          ? <Box variant="small"><strong>Rationale:</strong> You answered No, so none of the harms this question probes are present. A No that moves this factor is credited with the factor's configured tier maximum{typeof e.roc?.tier_max === 'number' ? <>: <strong>{e.roc.tier_max}</strong> for {fname}</> : ''}.</Box>
          : e.unvalidated ? null
          : e.source === NOT_LINKED_SOURCE ? null
          : (factorContributionRationale(e.source, e.aiRationale, rationaleFor(qid, selFactor))
             && <Box variant="small"><strong>Rationale:</strong> {factorContributionRationale(e.source, e.aiRationale, rationaleFor(qid, selFactor))}</Box>)}
        {!unlinked && (
        <ExpandableSection headerText="How is this calculated?">
          <SpaceBetween size="m">
            {e.source === 'user' ? (
              <>
                <div>
                  <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>User Override</div>
                  <div style={{ fontSize: '13px', marginBottom: 8 }}>
                    You set this contribution manually in Review &amp; Adjust. A user override takes
                    precedence over the AI assessment and the ROC calculation, so it is the value used in
                    scoring. The underlying value before your change is shown below for reference.
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Your value</div>
                  <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                    contribution = {e.sign < 0 ? '−' : '+'}{e.value} ({e.tier})
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Underlying value before your change</div>
                  <div style={{ fontSize: '13px' }}>
                    {e.sign < 0 ? '−' : '+'}{e.aiValue} ({e.aiTier}).
                    {e.roc?.method === 'tier_maximum' ? ' This was the tier-maximum absence credit for a “No” answer.'
                      : e.roc ? ' This was the ROC value for an answer that was not validated.' : ''}
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Summed into the factor</div>
                  <div style={{ fontSize: '13px' }}>This contribution is summed with every other linked question to give the factor score.</div>
                </div>
              </>
            ) : e.source === 'tier_max_no' ? (
              <>
                <div>
                  <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>
                    Absence credit — tier maximum
                  </div>
                  <div style={{ fontSize: '13px', marginBottom: 8 }}>
                    You answered “No” to this constraint, so none of the harms it probes are
                    present, so the answer is credited with this factor's configured tier
                    maximum, the most this factor can contribute.
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Factor tier maximum</div>
                  <div style={{ fontSize: '13px' }}>
                    This factor's Large-band maximum is {typeof e.roc?.tier_max === 'number' ? e.roc.tier_max : e.value},
                    read from its tier bands in configuration.
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Applied with the question's sign</div>
                  <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                    contribution = {e.sign < 0 ? '−' : '+'}{typeof e.roc?.tier_max === 'number' ? e.roc.tier_max : e.value}
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Summed into the factor</div>
                  <div style={{ fontSize: '13px' }}>This contribution is summed with every other linked question to give the factor score.</div>
                </div>
              </>
            ) : isRoc && e.roc && typeof e.roc.raw === 'number' ? (
              <>
                <div>
                  <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>
                    ROC <InfoTip term="roc_method" /> and Bankers Rounding <InfoTip term="bankers_rounding" /> Method
                  </div>
                  <div style={{ fontSize: '13px', marginBottom: 8 }}>
                    This answer was not validated, so the AI does not size it. Instead we use the
                    Rank-Order-Centroid (ROC) method to produce a weighted average over the
                    authored example responses, giving a calculated, balanced view of this question's impact on the
                    factor. ROC ranks the severity tiers by how many examples each has and weights the
                    tier midpoints by that ranking:
                  </div>
                  <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                    <div>Rank tiers by example count (most examples first)</div>
                    <div>Magnitude = SUM(ROC weight × tier midpoint)</div>
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Examples detected in the knowledge file</div>
                  <div style={{ fontSize: '13px', marginBottom: 8 }}>
                    Detected {e.roc.counts.Small} Small, {e.roc.counts.Medium} Medium, and {e.roc.counts.Large} Large
                    examples, ranked by frequency: {e.roc.ranked.join(' > ')}.
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. ROC weights × tier midpoints</div>
                  <Table
                    variant="embedded"
                    columnDefinitions={[
                      { id: 'tier', header: 'Tier', cell: (t: any) => t.isTotal ? '' : t.tier },
                      { id: 'weight', header: 'ROC weight', cell: (t: any) => t.isTotal ? '' : t.weight.toFixed(3) },
                      { id: 'op', header: '', cell: (t: any) => t.isTotal ? '' : '×' },
                      { id: 'mid', header: 'Midpoint', cell: (t: any) => t.isTotal ? '' : String(t.midpoint) },
                      { id: 'eq', header: '', cell: (t: any) => t.isTotal ? '' : '=' },
                      { id: 'product', header: 'Product', cell: (t: any) => <strong>{t.product.toFixed(2)}</strong> },
                    ]}
                    items={[
                      ...e.roc.terms.map((t: any) => ({ ...t, isTotal: false })),
                      { tier: '', weight: 0, midpoint: 0, product: e.roc.raw, isTotal: true },
                    ]}
                  />
                  <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8, marginTop: 4 }}>
                    SUM(Product) = {e.roc.raw}
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>3. Bankers rounding to an integer</div>
                  <div style={{ fontSize: '13px', marginBottom: 8 }}>
                    Tiers use whole numbers, so the ROC magnitude is rounded to an integer using bankers' rounding
                    (round half to even): a value is rounded to the nearest whole number, and a value exactly halfway
                    between two integers goes to the nearest even one. Applied across every factor's summed credits this
                    avoids the upward drift that always-rounding-up would introduce.
                  </div>
                  <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>
                    <div>magnitude = {e.roc.raw}</div>
                    <div>nearest integers: {Math.floor(e.roc.raw)} and {Math.ceil(e.roc.raw)}</div>
                    <div>
                      {Math.abs(e.roc.raw - Math.round(e.roc.raw)) === 0.5
                        ? `exactly halfway → nearest even integer = ${e.roc.result}`
                        : `nearest = ${e.roc.result}`}
                    </div>
                    <div style={{ marginTop: 4, fontSize: '15px', fontWeight: 700 }}>{e.sign < 0 ? '−' : '+'}{e.roc.result}</div>
                  </div>
                </div>
              </>
            ) : (
              <>
                <div>
                  <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>AI Severity Assessment</div>
                  <div style={{ fontSize: '13px', marginBottom: 8 }}>
                    The AI judged this response against {fname}'s Large/Medium/Small ladder and placed it in the {e.aiTier} tier,
                    as a number in that band with the authored sign:
                  </div>
                  <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                    <div>Tier = {e.aiTier}</div>
                    <div>Contribution = {e.sign < 0 ? '−' : '+'}{e.aiValue} (a number in the {e.aiTier} band)</div>
                  </div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Number within the band, with sign</div>
                  <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8 }}>contribution = {e.sign < 0 ? '−' : '+'}{e.aiValue}</div>
                </div>
                <div>
                  <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Summed into the factor</div>
                  <div style={{ fontSize: '13px' }}>This contribution is summed with every other linked question to give the factor score.</div>
                </div>
              </>
            )}
          </SpaceBetween>
        </ExpandableSection>
        )}
        <div style={{ display: 'flex', gap: 24, alignItems: 'flex-start', flexWrap: 'wrap', marginTop: 4 }}>
          <div style={{ width: '25%', minWidth: 160 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 2 }}>
              <span style={{ fontSize: 13, fontWeight: 700 }}>Tier: {unlinked && e.value === 0 ? 'Not Set' : e.tier}</span>
              <span style={{ fontSize: 12, opacity: 0.7 }}>drag to adjust</span>
            </div>
            <input type="range" min={0} max={bands.factor(selFactor).Large.max} step={1} value={e.value}
              style={{ width: '100%' }}
              onChange={(ev) => changeFactorQ(qid, selFactor, { value: Number(ev.target.value) })} />
            <div style={{ textAlign: 'center', fontSize: 18, fontWeight: 700 }}>{e.value}</div>
            <TierBandLabels bands={bands.factor(selFactor)} />
          </div>
          {(overridden || e.unvalidated) && (
            <div style={{ flex: 1, minWidth: 240 }}>
              <FormField
                label="Your rationale"
                description="Explain why this contribution applies. Pre-filled with the existing rationale — keep it or change it. Saved with your assessment and shown on the analysis with a “user set” label."
              >
                <Textarea
                  value={e.rationale ?? ''}
                  onChange={({ detail }) => changeFactorRationale(qid, selFactor, detail.value)}
                  placeholder="e.g. No compute-layer lock-in, so portability enables provider switching for cost."
                  rows={3}
                />
              </FormField>
            </div>
          )}
        </div>
        {overridden && e.source !== 'user' && (
          <Box variant="small" color="text-status-info">
            <strong>You overrode this.</strong>{' '}{factorChangeText(e)}
          </Box>
        )}
      </SpaceBetween></div>
    );
  };

  /** The detail panel of a question on the requirement map. It needs a selected requirement: its link assessment,
   *  severity grid and the controls to link, unlink and change the link. */
  const reqQuestionDetail = (qid: string) => {
    const info = questionInfo(qid);
    const common = (<><Box>{info.text}</Box><Box variant="small"><strong>Your response:</strong> <AnswerText source={info.answer} /></Box></>);
    if (!selReq) return <div style={detailPanel}><SpaceBetween size="xs"><Box variant="h4">{qid}</Box>{common}<Box variant="small" color="text-body-secondary">Select a requirement above to review and adjust this question's contribution to it.</Box></SpaceBetween></div>;
    const e = reqEdits[`${qid}|${selReq}`];
    // Link assessment: why the analysis linked this answer to the requirement, or did not (same block as factors).
    const reqLink = requirementLinkAssessment({
      requirementId: selReq, assessment: reqLinkAssessments[`${qid}|${selReq}`],
      linked: Boolean(e?.linked), aiLinked: Boolean(e?.aiLinked), unvalidated: Boolean(e?.unvalidated),
      answeredYes: typeof (info.answer as AnswerSource | null)?.answer === 'boolean' ? (info.answer as AnswerSource).answer as boolean : null,
    });
    const reqLinkBlock = (
      <div data-testid="requirement-link-assessment">
        <Box variant="h5">Link assessment</Box>
        <Box variant="small"><strong>{reqLink.label}.</strong> {reqLink.detail}</Box>
      </div>
    );

    // Unlinked view: question detail, its Link assessment and a Link button. Covers both a question the
    // AI never linked (no edit entry) and one the user has unlinked.
    if (!e || !e.linked) {
      return (
        <div style={detailPanel}><SpaceBetween size="xs">
          <Box variant="h4">{qid} → {selReq}</Box>
          {common}
          {reqLinkBlock}
          <TierGrid tiers={tierGrids[qid] ?? []} selected={undefined} />
          <Button variant="primary" onClick={() => linkReqQ(qid, selReq)}>Link</Button>
        </SpaceBetween></div>
      );
    }

    // Linked view: "How is this calculated?", then the slider with an Unlink button to its right. The editable
    // rationale box appears once the user moves the tier or score off the AI's original (a new link starts at 0,
    // so it appears as soon as a level is set), or when the value is unvalidated.
    const reqChanged = e.score !== e.aiScore || e.tier !== e.aiTier;
    const showReqRationale = reqChanged || Boolean(e.unvalidated);
    return (
      <div style={detailPanel}><SpaceBetween size="xs">
        <Box variant="h4">{qid} → {selReq}</Box>
        {common}
        {reqLinkBlock}
        <TierGrid tiers={tierGrids[qid] ?? []} selected={e.aiTier} />
        {e.unvalidated && (
          <UnvalidatedReview thing="requirement" resolution={e.resolution} />
        )}
        {/* The AI or authored rationale, read-only, while the editable rationale box below is not shown. */}
        {e.rationale && !showReqRationale && <Box variant="small"><strong>Rationale:</strong> {e.rationale}</Box>}
        <ExpandableSection headerText="How is this calculated?">
          <SpaceBetween size="m">
            {e.unvalidated ? (
              <div>
                <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>ROC <InfoTip term="roc_method" /> (answer not validated)</div>
                <div style={{ fontSize: '13px' }}>
                  The answer was not validated, so the AI only decided that this question informs the requirement. The
                  tier {e.aiTier} and score {e.aiScore}/{bands.requirement(selReq ?? '').Large.max} were calculated by ROC from the question's authored tier
                  examples, on this requirement's own tier bands.
                </div>
                {e.aiRationale && <div style={{ fontSize: '13px', fontFamily: 'monospace', paddingLeft: 8, marginTop: 4 }}>{e.aiRationale}</div>}
              </div>
            ) : (
            <div>
              <div style={{ fontSize: '15px', fontWeight: 700, marginBottom: 4 }}>AI Severity Assessment</div>
              <div style={{ fontSize: '13px', marginBottom: 8 }}>
                The AI judged this question from its text and your answer as tier {e.aiTier}, score {e.aiScore}/{bands.requirement(selReq ?? '').Large.max}.
                A requirement's difficulty is the highest score among the questions linked to it:
              </div>
              <div style={{ fontSize: '13px', paddingLeft: 8 }}>
                <div>Difficulty = MAX(score of each linked question)</div>
              </div>
            </div>
            )}
            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>1. Tier &amp; score for this question</div>
              <div style={{ fontSize: '13px' }}>{e.unvalidated ? 'ROC set' : 'The AI judged'} this question as tier {e.aiTier}, score {e.aiScore}/{bands.requirement(selReq ?? '').Large.max}.</div>
            </div>
            <div>
              <div style={{ fontSize: '14px', fontWeight: 700, marginBottom: 4 }}>2. Requirement difficulty = highest score</div>
              <div style={{ fontSize: '13px' }}>Each informing question gets its own score; the requirement takes the highest number. Change this question's tier/score or unlink it to see the requirement update.</div>
            </div>
          </SpaceBetween>
        </ExpandableSection>
        <div style={{ display: 'flex', alignItems: 'flex-start', gap: 24, marginTop: 4, flexWrap: 'wrap' }}>
          <div style={{ width: '25%', minWidth: 160 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 2 }}>
              <span style={{ fontSize: 13, fontWeight: 700 }}>Tier: {e.score > 0 ? e.tier : 'Not Set'}</span>
              <span style={{ fontSize: 12, opacity: 0.7 }}>drag to adjust</span>
            </div>
            <input type="range" min={0} max={bands.requirement(selReq).Large.max} step={1} value={e.score}
              style={{ width: '100%' }}
              onChange={(ev) => changeReqQ(qid, selReq, { score: Number(ev.target.value) })} />
            <div style={{ textAlign: 'center', fontSize: 18, fontWeight: 700 }}>{e.score > 0 ? e.score : 'Not Set'}</div>
            <TierBandLabels bands={bands.requirement(selReq)} />
            <div style={{ marginTop: 8 }}>
              <Button variant="normal" onClick={() => changeReqQ(qid, selReq, { linked: false })}>Unlink</Button>
            </div>
          </div>
          {showReqRationale && (
            <div style={{ flex: 1, minWidth: 240 }}>
              <FormField
                label="Your rationale"
                description="Explain why this question informs the requirement. Pre-filled with the existing rationale — keep it or change it. Saved with your assessment."
              >
                <Textarea
                  value={e.rationale ?? ''}
                  onChange={({ detail }) => changeReqRationale(qid, selReq, detail.value)}
                  placeholder="e.g. This question establishes the data-residency constraint that drives the requirement."
                  rows={3}
                />
              </FormField>
            </div>
          )}
        </div>
        {e.score <= 0 && <Box variant="small" color="text-status-warning">Not Set — choose a level (1 to {bands.requirement(selReq ?? '').Large.max}) for this to count toward the requirement.</Box>}
        {e.score > 0 && !e.aiLinked && <Box variant="small" color="text-status-info">{linkAddedText(e.tier, e.score)}</Box>}
        {e.score > 0 && e.aiLinked && (e.tier !== e.aiTier || e.score !== e.aiScore) && <Box variant="small" color="text-status-info">{scoreChangeText(e)}</Box>}
      </SpaceBetween></div>
    );
  };

  /** A map of every question as a chip, grouped by section, with the detail panel of the open question. */
  const questionMap = (
    mode: 'factor' | 'req',
    chipClass: (qid: string) => string,
    chipLabel: (qid: string, label: string) => string,
    openQ: string | null,
    setOpenQ: (v: string | null) => void,
    detail: (qid: string) => React.ReactNode,
    marked: (qid: string) => boolean,
  ) => (
    <SpaceBetween size="m">
      {groupBySection(allQuestions).map(({ label, items: qs }) => {
        if (qs.length === 0) return null;
        return (
          <div key={`${mode}-${label}`}>
            <Box variant="h4" margin={{ bottom: 'xs' }}>{label}</Box>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
              {qs.map((q) => {
                const open = openQ === q.id;
                return (
                  <button key={q.id} type="button"
                    className={`heatmap-chip ${chipClass(q.id)}${open ? ' heatmap-chip--selected' : ''}`}
                    onClick={() => setOpenQ(open ? null : q.id)}
                    title={marked(q.id) ? `${q.id}: not validated - review needed` : q.id}>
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
      {openQ && detail(openQ)}
    </SpaceBetween>
  );

  return (
    <ContentLayout header={
      <Header variant="h1"
        description="Readiness: select a factor or requirement to focus its question map, then click a question to adjust its tier and score. Provider Gravity: select a provider, then a question, to adjust that provider's score. The tiles update as you edit; readiness, driver scores and provider gravity are calculated when you click Accept and Continue."
        actions={<SpaceBetween direction="horizontal" size="xs">{recomputing && <Spinner />}</SpaceBetween>}>
        Review &amp; Adjust <InfoTip term="review_adjust" />
      </Header>
    }>
      <SpaceBetween size="l">
        {error && <Alert type="error">{error}</Alert>}

        {/* ===== READINESS: factors and requirements ===== */}
        <ExpandableSection variant="container"
          headerText={`Readiness${acceptedFactors && acceptedReqs ? ' — accepted' : ''}`}
          headerDescription="Factors and requirements that set the multicloud readiness score.">
        <SpaceBetween size="l">
        {/* ===== FACTORS: tiles and their own question heatmap ===== */}
        <Container header={<Header variant="h2">Factors <InfoTip term="factors_overview" /></Header>}>
          <SpaceBetween size="m">
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 12 }}>
              {factorIds.map((fid) => {
                const score = reviewedFactorScore(fid, factorEdits);   // follows the edits
                const marked = Object.entries(factorEdits).some(([k, v]) => k.endsWith(`|${fid}`) && isOpenUnvalidated(v));
                return tile(fid, labels.factor(fid), signed(score), tileClassFactor(score, bands.factor(fid).Large.max), selFactor === fid, () => selectFactor(fid), undefined, marked);
              })}
            </div>
            <Box variant="h4">Question map {selFactor ? `— ${labels.factor(selFactor)}` : '— all factors'} <InfoTip term="factor_influences" /></Box>
            {questionMap('factor', factorChipClass, factorChipLabel, openFactorQ, setOpenFactorQ, factorQuestionDetail, factorMarked)}
            <Box textAlign="right">
              <SpaceBetween size="xxs">
                {openUnvalidatedFactors > 0 && (
                  <Box variant="small" color="text-status-warning">
                    {UNVALIDATED_MARK} {openUnvalidatedFactors} unvalidated contribution{openUnvalidatedFactors > 1 ? 's' : ''} to review before accepting.
                  </Box>
                )}
                <AcceptSectionButton accepted={acceptedFactors} openUnvalidated={openUnvalidatedFactors} section="factors" acceptedLabel="Factors accepted"
                  disabled={recomputing} onAccept={acceptFactors} />
              </SpaceBetween>
            </Box>
          </SpaceBetween>
        </Container>

        {/* ===== REQUIREMENTS: tiles and their own question heatmap ===== */}
        <Container header={<Header variant="h2">Requirements <InfoTip term="requirements" /></Header>}>
          <SpaceBetween size="m">
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 12 }}>
              {reqs.map((r) => {
                // Follows the edits: the highest linked score; grey at 0 when the requirement is not activated.
                const reviewed = reviewedRequirement(r.requirement_id, reqEdits);
                const title = r.requirement_text || r.requirement_id;
                const marked = Object.entries(reqEdits).some(([k, v]) => k.endsWith(`|${r.requirement_id}`) && v.linked && isOpenUnvalidated(v));
                return tile(r.requirement_id, title, `${reviewed.score}`, tileClassDifficulty(reviewed.score, bands.requirement(r.requirement_id).Large.min), selReq === r.requirement_id, () => selectReq(r.requirement_id), reviewed.tier || undefined, marked);
              })}
            </div>
            <Box variant="h4">Question map {selReq ? `— ${selReq}` : '— all requirements'} <InfoTip term="questions" /></Box>
            {questionMap('req', reqChipClass, reqChipLabel, openReqQ, setOpenReqQ, reqQuestionDetail, reqMarked)}
            <Box textAlign="right">
              <SpaceBetween size="xxs">
                {unsetReqLinks > 0 && (
                  <Box variant="small" color="text-status-warning">
                    {unsetReqLinks} linked question{unsetReqLinks > 1 ? 's are' : ' is'} Not Set — choose a level for each before accepting.
                  </Box>
                )}
                {openUnvalidatedReqs > 0 && (
                  <Box variant="small" color="text-status-warning">
                    {UNVALIDATED_MARK} {openUnvalidatedReqs} unvalidated requirement link{openUnvalidatedReqs > 1 ? 's' : ''} to review before accepting.
                  </Box>
                )}
                <AcceptSectionButton accepted={acceptedReqs} openUnvalidated={openUnvalidatedReqs} section="requirements" acceptedLabel="Requirements accepted"
                  disabled={recomputing || unsetReqLinks > 0} onAccept={acceptReqs} />
              </SpaceBetween>
            </Box>
          </SpaceBetween>
        </Container>

        </SpaceBetween>
        </ExpandableSection>

        {/* ===== PROVIDER GRAVITY: per-provider scores ===== */}
        <ExpandableSection variant="container"
          headerText={`Provider Gravity${acceptedGravity ? ' — accepted' : ''}`}
          headerDescription="How strongly each answer ties the workload to each provider. Select a provider, then a question, to review its score.">
          <SpaceBetween size="m">
            <ProviderGravityReview
              current={current}
              edits={gravityEdits}
              questions={allQuestions.filter(isDecisionQuestion)}
              categories={sectionsOf(allQuestions.filter(isDecisionQuestion))}
              questionInfo={questionInfo}
              providerAnswer={(qid, provider) => answers?.[qid]?.providerAnswers?.[provider] ?? ''}
              tierGrids={tierGrids}
              onOpenQuestion={setOpenGravityQ}
              onScore={changeGravityScore}
              onRationale={changeGravityRationale}
              bands={bands.gravity}
              panelStyle={detailPanel}
            />
            <Box textAlign="right">
              <SpaceBetween size="xxs">
                {openUnvalidatedGravity > 0 && (
                  <Box variant="small" color="text-status-warning">
                    {UNVALIDATED_MARK} {openUnvalidatedGravity} unvalidated gravity score{openUnvalidatedGravity > 1 ? 's' : ''} to review before accepting.
                  </Box>
                )}
                <AcceptSectionButton accepted={acceptedGravity} openUnvalidated={openUnvalidatedGravity} section="gravity" acceptedLabel="Gravity accepted"
                  disabled={recomputing} onAccept={acceptGravity} />
              </SpaceBetween>
            </Box>
          </SpaceBetween>
        </ExpandableSection>

        <Box textAlign="center">
          <SpaceBetween size="xs">
            {!(acceptedFactors && acceptedReqs && acceptedGravity) && (
              <Box variant="small" color="text-body-secondary">
                Accept factors, requirements and gravity above to continue.
              </Box>
            )}
            <Button variant="primary" onClick={acceptAndContinue} disabled={recomputing || !acceptedFactors || !acceptedReqs || !acceptedGravity}>
              Accept and Continue
            </Button>
          </SpaceBetween>
        </Box>
      </SpaceBetween>
      <JourneyBar phase="review" reviewProgress={((acceptedFactors ? 1 : 0) + (acceptedReqs ? 1 : 0) + (acceptedGravity ? 1 : 0)) / 3} />
    </ContentLayout>
  );
}

/**
 * Review & Adjust route. On a return from Results (the session holds an accepted result), ReviewReturnGate first
 * decides which result to open; the page itself always works from a review-stage result.
 */
export default function ReviewAdjust() {
  const [ready, setReady] = useState(() => !isReturnFromResults(readSessionJson<AnalysisResponse>(ANALYSIS_RESULTS_KEY)));
  if (!ready) return <ReviewReturnGate onReady={() => setReady(true)} />;
  return <ReviewAdjustPage />;
}
