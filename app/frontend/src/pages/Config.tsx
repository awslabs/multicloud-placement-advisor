/**
 * Config page: view and edit the scoring model's configuration (factors, drivers, questions, requirements,
 * synergies and the scoring parameters in model_config.json).
 *
 * At `/config` it loads the live documents from `/api/v1/config/{name}`. Edits stay in component state until
 * the page-level Save, which writes each changed document with `putConfigDocument`; Cancel restores the
 * last-saved copy. On opening it also asks the server to delete the saved changes that no longer apply to the
 * deployed configuration (`pruneConfigOverrides`) and lists any it removed. At `/config/report` (`readonly`) it
 * shows, read-only, the configuration snapshot of the report on Results (`reportModelConfig` in sessionStorage).
 */
import { useState, useEffect, useMemo, type FC } from 'react';
import { getConfigDocument, pruneConfigOverrides, putConfigDocument, resetConfigOverrides, type ConfigDocumentName, type RemovedConfigChange } from '../api/client';
import { describeRemovedChange } from '../utils/configChanges';
import { isModelConfigSnapshot } from '../utils/adapters';
import { readSessionJson } from '../utils/session';
import { setUnsavedGuard } from '../utils/unsavedGuard';
import { weightAxisLabels } from '../utils/factorEffect';
import type { FactorWeight } from '../utils/driverWeights';
import { flattenQuestionsDoc, groupBySection } from '../utils/questionSections';
import { factorLinks, IMPACT_OPTIONS, impactSymbol, NEW_LINK, NO_IMPACT_OPTIONS, removeFactorImpact, setFactorImpact, type ImpactWord } from '../utils/questionImpact';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Box from '@cloudscape-design/components/box';
import Button from '@cloudscape-design/components/button';
import Modal from '@cloudscape-design/components/modal';
import FormField from '@cloudscape-design/components/form-field';
import Textarea from '@cloudscape-design/components/textarea';
import ContentLayout from '@cloudscape-design/components/content-layout';
import Spinner from '@cloudscape-design/components/spinner';
import Alert from '@cloudscape-design/components/alert';
import Link from '@cloudscape-design/components/link';
import Grid from '@cloudscape-design/components/grid';
import Flashbar from '@cloudscape-design/components/flashbar';
import SegmentedControl from '@cloudscape-design/components/segmented-control';
import InfoTip from '../components/InfoTip';
import { useTheme } from '../ThemeContext';
import { difficultyInfluenceLabel, reductionAtDifficulty10 } from '../utils/difficultyInfluence';
import { priorityRangeOf } from '../utils/priorityScale';

/* ── Types ── */

interface Factor { id: string; name: string; description: string; positiveImpactDescription: string; negativeImpactDescription: string; }
/** The factors that feed a driver are the keys of factorWeights; each holds its weight and the reason for it. */
interface Driver { id: string; name: string; description: string; factorWeights: Record<string, FactorWeight>; }
interface Requirement { id: string; text: string; category: string; affectedDrivers: string[]; difficultyLevel: number; justification: string; }

/* ── Helpers ── */

/** Whether the click started on an InfoTip, so the element under it does not also act. */
const isInfoTipClick = (e: React.MouseEvent): boolean =>
  !!(e.target as HTMLElement).closest?.('.infotip-wrapper');

/** The message to show for a failed request: the server's `detail` text, else the error's message, else a fixed sentence. */
const getErrorMessage = (error: unknown): string => {
  if (typeof error === 'object' && error !== null && 'response' in error) {
    const response = (error as { response?: { data?: { detail?: unknown } } }).response;
    const detail = response?.data?.detail;
    if (typeof detail === 'string' && detail.trim()) return detail;
  }
  return error instanceof Error && error.message ? error.message : 'The service returned an unknown error.';
};

/** JSON string with keys sorted at every level, so two documents compare equal whatever their key order. */
const stableStringify = (value: unknown): string => {
  const seen = (v: unknown): unknown => {
    if (Array.isArray(v)) return v.map(seen);
    if (v && typeof v === 'object') {
      return Object.keys(v as Record<string, unknown>)
        .sort()
        .reduce((acc, k) => { acc[k] = seen((v as Record<string, unknown>)[k]); return acc; }, {} as Record<string, unknown>);
    }
    return v;
  };
  return JSON.stringify(seen(value));
};

/* ── Arrow between sections ── */

/** An arrow with a line of text, linking one section of the page to the one it explains. */
const SectionArrow: FC<{ text: string; isDark: boolean; direction?: 'up' | 'down' }> = ({ text, isDark, direction = 'up' }) => (
  <div style={{ textAlign: 'center', padding: '8px 0' }}>
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" style={{ display: 'block', margin: '0 auto' }}>
      <path d={direction === 'down' ? "M12 20L5 10h14L12 20z" : "M12 4L5 14h14L12 4z"} fill="#0972d3" />
    </svg>
    <div style={{ fontSize: '13px', color: isDark ? '#8d9bab' : '#5f6b7a', marginTop: 4 }}>{text}</div>
  </div>
);

/* ── Tier-band editor ── */

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type AnyRecord = any;

type Bands = { Small: { min: number; max: number }; Medium: { min: number; max: number }; Large: { min: number; max: number } };

/** Build contiguous Small/Medium/Large bands over 1..max from two boundaries.
 *  smallMax is where Small ends, medMax is where Medium ends, max is Large.max. */
const bandsFromBoundaries = (smallMax: number, medMax: number, max: number): Bands => ({
  Small: { min: 1, max: smallMax },
  Medium: { min: smallMax + 1, max: medMax },
  Large: { min: medMax + 1, max },
});

/**
 * Tier-band editor: a 1 to `max` bar split into Small, Medium and Large at two boundaries, with the tier
 * numbers. When not read-only, the two boundaries (and, for factors, the maximum) are sliders; moving one
 * redraws the bar and calls onChange with the new bands. For a requirement the maximum is shown but not
 * editable here; saveRequirementBands keeps the requirement's difficultyLevel equal to Large.max.
 */
const TierBandBar: FC<{
  bands: Bands;
  max: number;              // Large.max (10 for factors; difficultyLevel for requirements)
  maxEditable: boolean;     // true for factors (max can be 2–10); false for requirements
  readOnly: boolean;
  isDark: boolean;
  onChange: (bands: Bands, max: number) => void;
}> = ({ bands, max, maxEditable, readOnly, isDark, onChange }) => {
  const smallMax = bands.Small.max;
  const medMax = bands.Medium.max;

  const COLORS = isDark
    ? { S: '#065f46', M: '#8d6605', L: '#9f1239', text: '#d1d5db', track: '#2a3a4a' }
    : { S: '#bbf7d0', M: '#fde68a', L: '#fecaca', text: '#0f1b2d', track: '#e9ebed' };

  /** The width of the segment from `lo` to `hi` as a percentage of the bar. */
  const seg = (lo: number, hi: number) => `${((hi - lo + 1) / max) * 100}%`;

  /** Report new boundaries after keeping them in order: 1 <= Small.max < Medium.max < max <= 10. */
  const commit = (nextSmallMax: number, nextMedMax: number, nextMax: number) => {
    // Clamp to keep 1 <= smallMax < medMax < max <= 10.
    const m = Math.max(2, Math.min(10, nextMax));
    const med = Math.max(2, Math.min(m - 1, nextMedMax));
    const sm = Math.max(1, Math.min(med - 1, nextSmallMax));
    onChange(bandsFromBoundaries(sm, med, m), m);
  };

  return (
    <div style={{ marginTop: 8 }}>
      {/* Visual band bar */}
      <div style={{ display: 'flex', width: '100%', height: 26, borderRadius: 6, overflow: 'hidden', border: `1px solid ${COLORS.track}` }}>
        <div style={{ width: seg(1, smallMax), background: COLORS.S, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 11, fontWeight: 700, color: COLORS.text }}>
          S 1–{smallMax}
        </div>
        <div style={{ width: seg(smallMax + 1, medMax), background: COLORS.M, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 11, fontWeight: 700, color: COLORS.text }}>
          M {smallMax + 1}–{medMax}
        </div>
        <div style={{ width: seg(medMax + 1, max), background: COLORS.L, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 11, fontWeight: 700, color: COLORS.text }}>
          L {medMax + 1}–{max}
        </div>
      </div>
      {!readOnly && (
        <div style={{ marginTop: 10, display: 'flex', flexDirection: 'column', gap: 8 }}>
          <label style={{ fontSize: 12, color: COLORS.text }}>
            Small / Medium boundary: <strong>{smallMax}</strong>
            <input type="range" min={1} max={medMax - 1} step={1} value={smallMax}
              onChange={(e) => commit(parseInt(e.target.value, 10), medMax, max)}
              style={{ width: '100%' }} />
          </label>
          <label style={{ fontSize: 12, color: COLORS.text }}>
            Medium / Large boundary: <strong>{medMax}</strong>
            <input type="range" min={smallMax + 1} max={max - 1} step={1} value={medMax}
              onChange={(e) => commit(smallMax, parseInt(e.target.value, 10), max)}
              style={{ width: '100%' }} />
          </label>
          {maxEditable && (
            <label style={{ fontSize: 12, color: COLORS.text }}>
              Scale maximum (Large upper): <strong>{max}</strong>
              <input type="range" min={3} max={10} step={1} value={max}
                onChange={(e) => commit(smallMax, medMax, parseInt(e.target.value, 10))}
                style={{ width: '100%' }} />
            </label>
          )}
        </div>
      )}
    </div>
  );
};

/* ── Config page ── */

/** Render the configuration editor, or with `readonly` the report's configuration snapshot. */
const Config: FC<{ readonly?: boolean }> = ({ readonly: isReadonly = false }) => {
  const { theme } = useTheme();
  const isDark = theme === 'dark';

  /* ---- state ---- */
  const [factors, setFactors] = useState<Factor[]>([]);
  const [factorsRaw, setFactorsRaw] = useState<AnyRecord>(null);
  const [drivers, setDrivers] = useState<Driver[]>([]);
  const [requirements, setRequirements] = useState<Requirement[]>([]);
  const [questionsData, setQuestionsData] = useState<AnyRecord>(null);
  const [driversRaw, setDriversRaw] = useState<AnyRecord>(null);
  const [requirementsRaw, setRequirementsRaw] = useState<AnyRecord>(null);
  const [modelConfig, setModelConfig] = useState<AnyRecord>(null);
  const [synergiesData, setSynergiesData] = useState<AnyRecord>(null);
  const [loading, setLoading] = useState(true);
  const [saveMsg, setSaveMsg] = useState('');
  const [saving, setSaving] = useState(false);
  const [loadError, setLoadError] = useState<string | null>(null);
  /** The administrator changes the server removed on open because they no longer apply. */
  const [removedChanges, setRemovedChanges] = useState<RemovedConfigChange[]>([]);
  /** Reset to the deployed configuration: the confirmation is open, the reset is running, and how many saved
   * changes the last reset removed (null before any reset). */
  const [confirmReset, setConfirmReset] = useState(false);
  const [resetting, setResetting] = useState(false);
  const [resetRemoved, setResetRemoved] = useState<number | null>(null);
  /** The last-saved copy of every editable document, used to find unsaved changes and by Cancel. */
  const [baseline, setBaseline] = useState<Record<string, AnyRecord>>({});

  const [driverPopup, setDriverPopup] = useState<{ factorId: string; driverId: string } | null>(null);
  const [questionPopup, setQuestionPopup] = useState<{ factorId: string; questionId: string } | null>(null);
  const [editWeight, setEditWeight] = useState(0);
  const [editRationale, setEditRationale] = useState('');
  const [editYes, setEditYes] = useState<ImpactWord>(NEW_LINK.yes.impact);
  const [editNo, setEditNo] = useState<ImpactWord>(NEW_LINK.no.impact);

  const [expandedDriver, setExpandedDriver] = useState<string | null>(null);
  const [expandedFactor, setExpandedFactor] = useState<string | null>(null);
  const [expandedQuestion, setExpandedQuestion] = useState<string | null>(null);
  const [expandedRequirement, setExpandedRequirement] = useState<string | null>(null);
  const [expandedSynergy, setExpandedSynergy] = useState<string | null>(null);

  /* ---- section visibility toggles (all collapsed by default) ---- */
  const [showScoringParams, setShowScoringParams] = useState(false);
  const [showDrivers, setShowDrivers] = useState(false);
  const [showSynergies, setShowSynergies] = useState(false);
  const [showRequirements, setShowRequirements] = useState(false);
  const [showFactors, setShowFactors] = useState(false);
  const [showQuestions, setShowQuestions] = useState(false);

  /* ---- styles ---- */
  const detailPanel: React.CSSProperties = { marginTop: 16, padding: 16, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}`, borderRadius: 8, background: isDark ? '#1a2332' : '#ffffff', color: isDark ? '#d1d5db' : '#0f1b2d' };
  const metricCard: React.CSSProperties = { padding: 8, borderRadius: 8, background: isDark ? '#111827' : '#f3f4f6', color: isDark ? '#d1d5db' : '#0f1b2d' };
  const chevronStyle: React.CSSProperties = { position: 'absolute', top: 6, left: 8, fontSize: '16px', color: '#0972d3' };

  /* ---- data loading ---- */
  useEffect(() => { loadData(); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { if (!isReadonly) removeChangesThatNoLongerApply(); }, []); // eslint-disable-line react-hooks/exhaustive-deps

  /** Ask the server to delete the saved changes that no longer apply to the deployed configuration, and keep the
   * list to show. The server decides who may: for anyone else, or in a local run, nothing is shown. */
  const removeChangesThatNoLongerApply = async () => {
    try {
      setRemovedChanges((await pruneConfigOverrides()) ?? []);
    } catch (error) {
      console.error('Failed to check the saved configuration changes', error);
    }
  };

  /** Load the page's documents: the live ones from the API (and keep a copy as the last-saved baseline), or, in
   *  `readonly`, the report's configuration snapshot from the session. A failure shows the error in place of the page. */
  const loadData = async () => {
    setLoading(true);
    setLoadError(null);
    try {
      if (isReadonly) {
        const importedSnapshot = readSessionJson<unknown>('reportModelConfig');
        const config = isModelConfigSnapshot(importedSnapshot) ? importedSnapshot : null;
        if (!config) {
          setLoadError('No valid configuration snapshot is available for this analysis report. Live configuration was not loaded because it may differ from the configuration used for the result.');
          return;
        }
        setFactors((config.factors.factors as Factor[] | undefined) || []);
        setFactorsRaw(config.factors);
        const snapshotDrivers = config.drivers;
        setDrivers((snapshotDrivers.drivers as Driver[] | undefined) || []);
        setDriversRaw(snapshotDrivers);
        setQuestionsData(config.questions);
        setRequirements((config.requirements.requirements as Requirement[] | undefined) || []);
        setRequirementsRaw(config.requirements);
        setModelConfig(config.model_config);
        setSynergiesData(config.synergies ?? null);
        return;
      }
      const [factorsRes, driversRes, questionsRes, reqRes, modelRes, synRes] = await Promise.all([
        getConfigDocument<AnyRecord>('factors'),
        getConfigDocument<AnyRecord>('drivers'),
        getConfigDocument<AnyRecord>('questions'),
        getConfigDocument<AnyRecord>('requirements'),
        getConfigDocument<AnyRecord>('model'),
        getConfigDocument<AnyRecord>('synergies'),
      ]);
      setFactors(factorsRes.data.factors || []);
      setFactorsRaw(factorsRes.data);
      const liveDrivers = driversRes.data;
      setDrivers((liveDrivers.drivers as Driver[] | undefined) || []);
      setDriversRaw(liveDrivers);
      setQuestionsData(questionsRes.data);
      setRequirements(reqRes.data.requirements || []);
      setRequirementsRaw(reqRes.data);
      setModelConfig(modelRes.data);
      setSynergiesData(synRes.data);
      setBaseline(JSON.parse(JSON.stringify({
        factors: factorsRes.data,
        drivers: liveDrivers,
        questions: questionsRes.data,
        requirements: reqRes.data,
        model: modelRes.data,
        synergies: synRes.data,
      })));
    } catch (error) {
      console.error('Failed to load config', error);
      setLoadError(`Configuration could not be loaded: ${getErrorMessage(error)}`);
    } finally {
      setLoading(false);
    }
  };

  /** Remove every saved change on the server, then reload the page's documents (unsaved edits are discarded). */
  const resetToDefault = async () => {
    setResetting(true);
    try {
      const removed = await resetConfigOverrides();
      setRemovedChanges([]);
      await loadData();
      setResetRemoved(removed);
    } catch (error) {
      flashError(error);
    } finally {
      setResetting(false);
      setConfirmReset(false);
    }
  };

  /* ---- save helpers ---- */
  /** Show a message for five seconds. */
  const flash = (msg: string) => { setSaveMsg(msg); setTimeout(() => setSaveMsg(''), 5000); };
  /** Show a failed request's message as an error. */
  const flashError = (error: unknown) => flash(`Error: ${getErrorMessage(error)}`);

  /* ---- Page-level Save and Cancel (the configuration has a single writer; edits are written on Save) ---- */

  /** The current working value of each editable document, keyed by its API document name. */
  const currentDocs: Record<ConfigDocumentName, AnyRecord> = {
    factors: factorsRaw,
    drivers: driversRaw,
    questions: questionsData,
    requirements: requirementsRaw,
    model: modelConfig,
    synergies: synergiesData,
  };

  /** Deep equality of two JSON configuration documents, ignoring key order. */
  const sameDoc = (a: AnyRecord, b: AnyRecord): boolean => stableStringify(a) === stableStringify(b);

  /** The documents whose working value differs from the last-saved baseline. */
  const dirtyDocuments = (): ConfigDocumentName[] => {
    if (isReadonly) return [];
    const names: ConfigDocumentName[] = ['factors', 'drivers', 'questions', 'requirements', 'model', 'synergies'];
    return names.filter((name) => name in baseline && !sameDoc(currentDocs[name], baseline[name]));
  };

  const isDirty = dirtyDocuments().length > 0;

  /** Save every changed document with `putConfigDocument`, one at a time. A document's baseline is updated as soon as
   *  its save succeeds, so a later failure leaves Cancel restoring the right copies. The server validates the whole
   *  configuration; a failure shows its message. */
  const saveAll = async () => {
    const dirty = dirtyDocuments();
    if (dirty.length === 0) return;
    setSaving(true);
    try {
      for (const name of dirty) {
        await putConfigDocument(name, currentDocs[name]);
        // Update the saved copy of each document as soon as its PUT succeeds, so that if a later PUT fails,
        // Cancel does not restore an out-of-date copy of a document that was saved.
        const saved = JSON.parse(JSON.stringify(currentDocs[name]));
        setBaseline((prev) => ({ ...prev, [name]: saved }));
      }
      flash('Saved');
    } catch (error) {
      flashError(error);
    } finally {
      setSaving(false);
    }
  };

  /** Restore every working document from its last-saved copy and close any open edit popup. No request is sent. */
  const cancelAll = () => {
    if (!isDirty) return;
    // Restore every working document from its last-saved copy (no request is sent).
    const restore = (v: AnyRecord) => JSON.parse(JSON.stringify(v));
    if (baseline.factors) { const r = restore(baseline.factors); setFactorsRaw(r); setFactors(r.factors || []); }
    if (baseline.drivers) { const r = restore(baseline.drivers); setDriversRaw(r); setDrivers(r.drivers || []); }
    if (baseline.questions) { setQuestionsData(restore(baseline.questions)); }
    if (baseline.requirements) { const r = restore(baseline.requirements); setRequirementsRaw(r); setRequirements(r.requirements || []); }
    if (baseline.model) { setModelConfig(restore(baseline.model)); }
    if (baseline.synergies !== undefined) { setSynergiesData(baseline.synergies ? restore(baseline.synergies) : null); }
    // Close any open edit popup so its pending values are discarded.
    setDriverPopup(null);
    setQuestionPopup(null);
  };

  /* Warn before leaving the page with unsaved edits. beforeunload covers a reload, closing the tab and links
     that load a new document; the unsaved-changes guard (utils/unsavedGuard) covers navigation inside the app
     from the top navigation. */
  useEffect(() => {
    if (!isDirty) { setUnsavedGuard(null); return; }
    setUnsavedGuard('You have unsaved configuration changes. Leave without saving?');
    const onBeforeUnload = (e: BeforeUnloadEvent) => { e.preventDefault(); e.returnValue = ''; };
    window.addEventListener('beforeunload', onBeforeUnload);
    return () => { window.removeEventListener('beforeunload', onBeforeUnload); setUnsavedGuard(null); };
  }, [isDirty]);

  /* ---- derived data ---- */
  /** A driver's name, or its id when it is not in the list. */
  const getDriverName = (id: string) => drivers.find(d => d.id === id)?.name || id;
  /** A factor's name, or its id when it is not in the list. */
  const getFactorName = (id: string) => factors.find(f => f.id === id)?.name || id;

  // Each decision question carries the list it sits in (its group); sections come from config.
  /** Every question, workload and decision point, in one list. */
  const getAllQuestions = (): AnyRecord[] => flattenQuestionsDoc<AnyRecord>(questionsData);

  const allQuestions = useMemo(() => getAllQuestions(), [questionsData]); // eslint-disable-line react-hooks/exhaustive-deps

  const questionsByCategory = useMemo(() => {
    return groupBySection(allQuestions as Array<AnyRecord & { id: string }>).map((section) => ({
      label: section.label,
      questions: section.items.filter((q: AnyRecord) => {
        const hasImpacts = Object.keys(factorLinks(q)).length > 0;
        const hasGravity = !!q.providerGravity;
        return hasImpacts || hasGravity;
      }),
    }));
  }, [allQuestions]);

  /* ---- synergies derived data ---- */
  const synergiesRules: AnyRecord[] = synergiesData?.synergies ?? [];

  /* ---- save handlers ---- */
  /** Keep the edited synergies in the working copy; the page-level Save writes them. */
  const saveSynergies = async (updated: AnyRecord) => {
    // A local edit; the page-level Save writes it.
    setSynergiesData(updated);
  };

  /** Set the open popup's weight and rationale for a driver and factor in the working copy. */
  const saveDriverWeight = () => {
    if (!driverPopup || !driversRaw) return;
    const updated = JSON.parse(JSON.stringify(driversRaw));
    const di = updated.drivers.findIndex((d: AnyRecord) => d.id === driverPopup.driverId);
    if (di >= 0) {
      updated.drivers[di].factorWeights[driverPopup.factorId] = { weight: editWeight, rationale: editRationale.trim() };
    }
    setDriversRaw(updated);
    setDrivers(updated.drivers);
    setDriverPopup(null);
  };

  /** Remove a factor's weight from a driver in the working copy. */
  const removeDriverFactor = (factorId: string, driverId: string) => {
    const updated = JSON.parse(JSON.stringify(driversRaw));
    const di = updated.drivers.findIndex((dr: AnyRecord) => dr.id === driverId);
    if (di >= 0) {
      delete updated.drivers[di].factorWeights[factorId];
    }
    setDrivers(updated.drivers);
    setDriversRaw(updated);
  };

  /** Set the open popup's Yes and No impacts of a question on a factor in the working copy. */
  const saveQuestionImpact = () => {
    if (!questionPopup || !questionsData) return;
    const updated = JSON.parse(JSON.stringify(questionsData));
    const updateInList = (list: AnyRecord[]): boolean => {
      const q = list.find((x: AnyRecord) => x.id === questionPopup.questionId);
      if (!q) return false;
      setFactorImpact(q, questionPopup.factorId, { yes: editYes, no: editNo });
      return true;
    };
    let found = updateInList(updated.workloadContextQuestions || []);
    if (!found) { for (const cat of Object.values(updated.decisionPointQuestions || {}) as AnyRecord[]) { if (Array.isArray(cat) && updateInList(cat)) { found = true; break; } } }
    setQuestionsData(updated);
    setQuestionPopup(null);
  };

  /** Remove a question's link to a factor in the working copy. */
  const removeQuestionFactor = (questionId: string, factorId: string) => {
    const updated = JSON.parse(JSON.stringify(questionsData));
    const findAndUpdate = (items: AnyRecord[]) => {
      for (const item of items) {
        if (item.id === questionId) {
          removeFactorImpact(item, factorId);
          return true;
        }
      }
      return false;
    };
    for (const val of Object.values(updated)) {
      if (Array.isArray(val) && findAndUpdate(val)) break;
      if (typeof val === 'object' && val !== null) {
        for (const subval of Object.values(val as Record<string, unknown>)) {
          if (Array.isArray(subval) && findAndUpdate(subval)) break;
        }
      }
    }
    setQuestionsData(updated);
  };

  /** Set a factor's tier bands in the working copy. */
  const saveFactorBands = (factorId: string, bands: Bands) => {
    if (!factorsRaw) return;
    const updated = JSON.parse(JSON.stringify(factorsRaw));
    const fi = updated.factors.findIndex((f: AnyRecord) => f.id === factorId);
    if (fi >= 0) updated.factors[fi].tierBands = bands;
    setFactorsRaw(updated);
    setFactors(updated.factors);
  };

  /** Set a requirement's tier bands in the working copy; its difficulty level follows the Large maximum. */
  const saveRequirementBands = (reqId: string, bands: Bands) => {
    if (!requirementsRaw) return;
    const updated = JSON.parse(JSON.stringify(requirementsRaw));
    const ri = updated.requirements.findIndex((r: AnyRecord) => r.id === reqId);
    // A requirement's Large.max equals its difficultyLevel, so both are updated together.
    if (ri >= 0) {
      updated.requirements[ri].tierBands = bands;
      updated.requirements[ri].difficultyLevel = bands.Large.max;
    }
    setRequirementsRaw(updated);
    setRequirements(updated.requirements);
  };

  /* ---- loading state ---- */
  if (loading) {
    return <Box textAlign="center" padding={{ top: 'xxxl' }}><Spinner size="large" /><Box variant="p" margin={{ top: 's' }}>Loading configuration...</Box></Box>;
  }

  /* ---- scoring parameter values (the Scoring Parameters tiles show once the configuration has loaded) ---- */
  const currentDivisor: number = modelConfig?.driver_assessment?.difficulty_divisor;
  const currentExponent: number = modelConfig?.driver_assessment?.priority_exponent;
  const divisorLabel = difficultyInfluenceLabel(currentDivisor);
  const reductionAt10 = reductionAtDifficulty10(currentDivisor);
  const exponentLabel = currentExponent >= 2 ? 'High' : currentExponent >= 1 ? 'Moderate' : 'Low';
  // How far apart the top and bottom priority weigh: (max ÷ min) ^ exponent on the configured priority scale.
  const priorityScale = modelConfig ? priorityRangeOf(drivers) : null;
  const priorityWeightRatio = priorityScale ? (priorityScale.max / priorityScale.min) ** currentExponent : null;
  const compoundingSteps = [0, 0.25, 0.5, 0.75, 1.0];
  const compoundingLabels = ['None', 'Low', 'Medium', 'High', 'Full'];
  const currentCompoundingK = modelConfig?.driver_assessment?.compounding_difficulty_k ?? 0;
  /** The position of the compounding step nearest to `k`. */
  const compoundingIndex = (k: number) => {
    const i = compoundingSteps.indexOf(k);
    return i >= 0 ? i : compoundingSteps.reduce((best, v, idx) => Math.abs(v - k) < Math.abs(compoundingSteps[best] - k) ? idx : best, 0);
  };
  const compoundingLabel = compoundingLabels[compoundingIndex(currentCompoundingK)];

  /* ---- readiness bands (data/model_config.json → readiness) ---- */
  const readinessBands: { min: number; category: string; status: string }[] =
    modelConfig?.readiness?.bands ?? [];
  /** Update one readiness band's lower bound, clamped strictly between its neighbours so the bands stay ordered
   *  and contiguous. The bottom band (min 0) is fixed and not editable. */
  const setBandMin = (index: number, value: number) => {
    if (!modelConfig?.readiness?.bands) return;
    const bands = modelConfig.readiness.bands.map((b: AnyRecord) => ({ ...b }));
    const upper = index > 0 ? bands[index - 1].min - 1 : 100;        // must stay below the band above
    const lower = index < bands.length - 1 ? bands[index + 1].min + 1 : 1; // and above the band below
    bands[index].min = Math.max(lower, Math.min(upper, value));
    setModelConfig({ ...modelConfig, readiness: { ...modelConfig.readiness, bands } });
  };
  /* ---- migration complexity bands (data/model_config.json → migration_complexity.bands) ---- */
  // Two boundaries on the 0–100 complexity score: low is 0–low, medium is over low to medium, high is over
  // medium. Shown highest band first, one slider per boundary, each held strictly between its neighbours
  // so the bands stay ordered and contiguous (the bottom band starts at 0 and is fixed), as for readiness.
  const complexityLow: number = modelConfig?.migration_complexity?.bands?.low;
  const complexityMedium: number = modelConfig?.migration_complexity?.bands?.medium;
  /** Update one migration complexity boundary (`low` or `medium`), clamped strictly between its neighbours. */
  const setComplexityBand = (band: 'low' | 'medium', value: number) => {
    const low = band === 'low' ? Math.max(1, Math.min(complexityMedium - 1, value)) : complexityLow;
    const medium = band === 'medium' ? Math.max(complexityLow + 1, Math.min(99, value)) : complexityMedium;
    setModelConfig({ ...modelConfig, migration_complexity: { ...modelConfig?.migration_complexity, bands: { low, medium } } });
  };
  const complexityBands: { key: 'medium' | 'low' | null; category: string; range: string; value: number; min: number; max: number }[] = [
    { key: 'medium', category: 'High', range: `over ${complexityMedium}–100`, value: complexityMedium, min: complexityLow + 1, max: 99 },
    { key: 'low', category: 'Medium', range: `over ${complexityLow}–${complexityMedium}`, value: complexityLow, min: 1, max: complexityMedium - 1 },
    { key: null, category: 'Low', range: `0–${complexityLow}`, value: 0, min: 0, max: 0 },
  ];

  /* ---- firm-lead threshold (data/model_config.json → gravity.firm_lead_threshold, 0-1) ---- */
  const currentFirmLead: number = modelConfig?.gravity?.firm_lead_threshold;
  /** Set the share of draws a lead needs to count as firm (0 to 1). */
  const setFirmLead = (value: number) =>
    setModelConfig({ ...modelConfig, gravity: { ...modelConfig?.gravity, firm_lead_threshold: value } });


  /* ---- Render ---- */

  return (
    <ContentLayout
      header={
        <Header variant="h1"
          description={isReadonly ? 'Read-only snapshot from exported report.' : 'Configure how the scoring model evaluates workloads and provider gravity.'}
          actions={isReadonly ? <Link href="/results">← Back to Results</Link> : (
            <SpaceBetween size="xs" direction="horizontal" alignItems="center">
              <Link href="/">← Back to Home</Link>
              <Button onClick={() => setConfirmReset(true)} iconName="undo" disabled={loading || resetting}>Reset to Default Configuration</Button>
            </SpaceBetween>
          )}
        >
          {isReadonly ? 'Report Configuration Snapshot' : 'Model Configuration'}
        </Header>
      }
    >
      <SpaceBetween size="l">
        {loadError && <Alert type="error" header="Configuration unavailable">{loadError}</Alert>}
        {confirmReset && (
          <Modal
            visible
            header="Reset to default configuration?"
            onDismiss={() => { if (!resetting) setConfirmReset(false); }}
            footer={
              <Box float="right">
                <SpaceBetween size="xs" direction="horizontal">
                  <Button variant="link" onClick={() => setConfirmReset(false)} disabled={resetting}>Cancel</Button>
                  <Button variant="primary" onClick={resetToDefault} loading={resetting}>Reset</Button>
                </SpaceBetween>
              </Box>
            }
          >
            This will reset all non-default configuration. Every change saved on this page is removed, for everyone,
            and the configuration goes back to the deployed defaults. Any unsaved changes on this page are discarded.
          </Modal>
        )}
        {resetRemoved !== null && (
          <Alert type="success" dismissible onDismiss={() => setResetRemoved(null)} header="Configuration reset">
            The configuration is back to the deployed defaults ({resetRemoved} saved {resetRemoved === 1 ? 'change' : 'changes'} removed).
          </Alert>
        )}
        {removedChanges.length > 0 && (
          <Alert type="info" dismissible onDismiss={() => setRemovedChanges([])} header="Saved changes removed">
            These saved changes no longer apply to the deployed configuration, so they have been removed:
            <ul>
              {removedChanges.map((change, i) => (
                <li key={i}>{describeRemovedChange(change)}</li>
              ))}
            </ul>
          </Alert>
        )}
        {saveMsg && (
          <Flashbar items={[{ type: saveMsg === 'Saved' ? 'success' : 'error', content: saveMsg === 'Saved' ? 'Configuration saved successfully.' : saveMsg, dismissible: true, onDismiss: () => setSaveMsg(''), id: 'save-flash' }]} />
        )}

        {!isReadonly && isDirty && (
          <div
            role="region"
            aria-label="Unsaved configuration changes"
            style={{
              position: 'sticky', top: 0, zIndex: 100,
              display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 16,
              padding: '10px 16px', borderRadius: 8,
              background: isDark ? '#1a2332' : '#fff7e6',
              border: `1px solid ${isDark ? '#5c4a1a' : '#f0d58c'}`,
              color: isDark ? '#f2d98d' : '#6b5700',
              boxShadow: isDark ? '0 2px 8px rgba(0,0,0,0.4)' : '0 2px 8px rgba(0,0,0,0.08)',
            }}
          >
            <span style={{ fontSize: 14, fontWeight: 600 }}>
              You have unsaved configuration changes{(() => { const n = dirtyDocuments().length; return n > 1 ? ` across ${n} sections` : ''; })()}.
            </span>
            <SpaceBetween size="xs" direction="horizontal">
              <Button onClick={cancelAll} disabled={saving}>Cancel</Button>
              <Button variant="primary" loading={saving} onClick={saveAll}>Save changes</Button>
            </SpaceBetween>
          </div>
        )}

        {/* ── Scoring Parameters (collapsible) ── */}
        <Container
          header={
            <Header variant="h2" description="Global parameters that control how driver scores are calculated.">
              <span style={{ cursor: 'pointer' }} onClick={() => setShowScoringParams(p => !p)}>
                <span style={{ color: '#0972d3', marginRight: 8 }}>{showScoringParams ? '▾' : '▸'}</span>
                Scoring Parameters <InfoTip term="scoring_parameters" />
              </span>
            </Header>
          }
        >
          {showScoringParams && modelConfig && (
            <Grid gridDefinition={[{ colspan: 6 }, { colspan: 3 }, { colspan: 3 }]}>
              {/* LEFT: the five single-slider tiles, two per row (three rows): Difficulty | Priority,
                  Compounding | Migration Complexity weights, Firm Lead. */}
              <Grid
                gridDefinition={[
                  { colspan: 6 }, { colspan: 6 },
                  { colspan: 6 }, { colspan: 6 },
                  { colspan: 6 },
                ]}
              >
                {/* Difficulty Influence */}
                <div style={{ ...metricCard, padding: 16 }}>
                  <div style={{ fontSize: '12px', opacity: 0.7 }}>Difficulty Influence <InfoTip term="hyperbolic_penalty" /></div>
                  <div style={{ fontSize: '24px', fontWeight: 700, marginTop: 4 }}>{divisorLabel}</div>
                  <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 2 }}>Divisor: {currentDivisor} · At difficulty 10: −{reductionAt10}%</div>
                  {!isReadonly && (
                    <div style={{ marginTop: 12 }}>
                      <input type="range" min="10" max="20" step="5"
                        value={currentDivisor}
                        onChange={(e) => setModelConfig({ ...modelConfig, driver_assessment: { ...modelConfig?.driver_assessment, difficulty_divisor: parseInt(e.target.value) } })}
                        style={{ width: '100%' }}
                      />
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', opacity: 0.7 }}>
                        <span>High</span><span>Moderate</span><span>Low</span>
                      </div>
                    </div>
                  )}
                </div>
                {/* Priority Influence */}
                <div style={{ ...metricCard, padding: 16 }}>
                  <div style={{ fontSize: '12px', opacity: 0.7 }}>Priority Influence <InfoTip term="driver_priority" /></div>
                  <div style={{ fontSize: '24px', fontWeight: 700, marginTop: 4 }}>{exponentLabel}</div>
                  <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 2 }}>Exponent: {currentExponent}{priorityScale && priorityWeightRatio !== null && <> · Ratio p{priorityScale.max}:p{priorityScale.min} ≈ {Number(priorityWeightRatio.toFixed(1))}:1</>}</div>
                  {!isReadonly && (
                    <div style={{ marginTop: 12 }}>
                      <input type="range" min="1" max="3" step="1"
                        aria-label="Priority influence"
                        value={[0.5, 1, 2].indexOf(currentExponent) + 1 || 2}
                        onChange={(e) => setModelConfig({ ...modelConfig, driver_assessment: { ...modelConfig?.driver_assessment, priority_exponent: [0.5, 1, 2][parseInt(e.target.value) - 1] } })}
                        style={{ width: '100%' }}
                      />
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', opacity: 0.7 }}>
                        <span>Low</span><span>Moderate</span><span>High</span>
                      </div>
                    </div>
                  )}
                </div>
                {/* Compounding Difficulty */}
                <div style={{ ...metricCard, padding: 16 }}>
                  <div style={{ fontSize: '12px', opacity: 0.7 }}>Compounding Difficulty <InfoTip term="compounding_difficulty" /></div>
                  <div style={{ fontSize: '24px', fontWeight: 700, marginTop: 4 }}>{compoundingLabel}</div>
                  <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 2 }}>
                    k: {currentCompoundingK} · {currentCompoundingK <= 0 ? 'Hardest requirement only' : currentCompoundingK >= 1 ? 'All requirements at full weight' : 'Each extra requirement adds less'}
                  </div>
                  {!isReadonly && (
                    <div style={{ marginTop: 12 }}>
                      <input type="range" min="0" max="4" step="1"
                        aria-label="Compounding difficulty"
                        value={compoundingIndex(currentCompoundingK)}
                        onChange={(e) => setModelConfig({ ...modelConfig, driver_assessment: { ...modelConfig?.driver_assessment, compounding_difficulty_k: compoundingSteps[parseInt(e.target.value)] } })}
                        style={{ width: '100%' }}
                      />
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', opacity: 0.7 }}>
                        <span>None</span><span>Low</span><span>Medium</span><span>High</span><span>Full</span>
                      </div>
                    </div>
                  )}
                </div>
                {/* Migration Complexity Weights */}
                <div style={{ ...metricCard, padding: 16 }}>
                  <div style={{ fontSize: '12px', opacity: 0.7 }}>Migration Complexity <InfoTip term="migration_complexity_config" /></div>
                  <div style={{ marginTop: 8 }}>
                    <div style={{ fontSize: '12px', opacity: 0.7, marginBottom: 2 }}>Portability weight: {modelConfig.migration_complexity.portability_weight.toFixed(2)}</div>
                    {!isReadonly ? (
                      <input type="range" min="0" max="1" step="0.05"
                        value={modelConfig.migration_complexity.portability_weight}
                        onChange={(e) => {
                          const pw = parseFloat(e.target.value);
                          const gw = Math.round((1 - pw) * 100) / 100;
                          setModelConfig({ ...modelConfig, migration_complexity: { ...modelConfig?.migration_complexity, portability_weight: pw, gravity_weight: gw } });
                        }}
                        style={{ width: '100%' }}
                      />
                    ) : null}
                    <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 6, marginBottom: 2 }}>Gravity weight: {modelConfig.migration_complexity.gravity_weight.toFixed(2)}</div>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', opacity: 0.5 }}>
                      <span>Gravity-heavy</span><span>Portability-heavy</span>
                    </div>
                  </div>
                </div>
                {/* Firm Lead Threshold */}
                <div style={{ ...metricCard, padding: 16 }}>
                  <div style={{ fontSize: '12px', opacity: 0.7 }}>Firm Lead Threshold <InfoTip term="firm_lead_threshold" /></div>
                  <div style={{ fontSize: '24px', fontWeight: 700, marginTop: 4 }}>{Math.round(currentFirmLead * 100)}%</div>
                  <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 2 }}>Rank acceptability a lead needs to be firm</div>
                  {!isReadonly ? (
                    <div style={{ marginTop: 12 }}>
                      <input type="range" min="50" max="100" step="1"
                        aria-label="Firm lead threshold"
                        value={Math.round(currentFirmLead * 100)}
                        onChange={(e) => setFirmLead(parseInt(e.target.value) / 100)}
                        style={{ width: '100%' }}
                      />
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', opacity: 0.7 }}>
                        <span>50%</span><span>75%</span><span>100%</span>
                      </div>
                    </div>
                  ) : null}
                </div>
              </Grid>

              {/* RIGHT 1: Migration Complexity Bands tile (works the same way as Workload Readiness Bands) */}
              <div style={{ ...metricCard, padding: 16 }}>
                <div style={{ fontSize: '12px', opacity: 0.7 }}>Migration Complexity Bands <InfoTip term="migration_complexity_bands" /></div>
                <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 2 }}>The 0–100 score thresholds for each migration complexity band.</div>

                {/* One slider per band boundary (the bottom band starts at 0 and is fixed) */}
                <div style={{ marginTop: 12 }}>
                  {complexityBands.map((b) => (
                    <div key={b.category} style={{ marginBottom: 10 }}>
                      <div style={{ fontSize: '12px', fontWeight: 600 }}>
                        {b.category}
                      </div>
                      <div style={{ fontSize: '11px', opacity: 0.6, marginBottom: 2 }}>{b.range}</div>
                      {!isReadonly && b.key ? (
                        <input type="range" min={b.min} max={b.max} step="1"
                          aria-label={`${b.category} migration complexity lower bound`}
                          value={b.value}
                          onChange={(e) => setComplexityBand(b.key as 'low' | 'medium', parseInt(e.target.value))}
                          style={{ width: '100%' }}
                        />
                      ) : null}
                    </div>
                  ))}
                </div>
              </div>

              {/* RIGHT 2: Workload Readiness Bands tile (band thresholds) */}
              <div style={{ ...metricCard, padding: 16 }}>
                <div style={{ fontSize: '12px', opacity: 0.7 }}>Workload Readiness Bands <InfoTip term="multicloud_readiness" /></div>
                <div style={{ fontSize: '12px', opacity: 0.7, marginTop: 2 }}>The 0–100 score thresholds for each readiness band.</div>

                {/* One slider per band lower-bound (bottom band min=0 is fixed) */}
                <div style={{ marginTop: 12 }}>
                  {readinessBands.map((b, i) => {
                    const isBottom = i === readinessBands.length - 1;
                    const upper = i === 0 ? 100 : readinessBands[i - 1].min;
                    const lower = isBottom ? 0 : readinessBands[i + 1].min;
                    return (
                      <div key={b.category} style={{ marginBottom: 10 }}>
                        <div style={{ fontSize: '12px', fontWeight: 600 }}>
                          {b.category}
                        </div>
                        <div style={{ fontSize: '11px', opacity: 0.6, marginBottom: 2 }}>
                          {isBottom ? `${lower}–${upper - 1}` : `${b.min}–${i === 0 ? 100 : upper - 1}`} (min {isBottom ? 0 : b.min})
                        </div>
                        {!isReadonly && !isBottom ? (
                          <input type="range" min={lower + 1} max={upper - 1} step="1"
                            aria-label={`${b.category} lower bound`}
                            value={b.min}
                            onChange={(e) => setBandMin(i, parseInt(e.target.value))}
                            style={{ width: '100%' }}
                          />
                        ) : null}
                      </div>
                    );
                  })}
                </div>
              </div>
            </Grid>
          )}
        </Container>

        <SectionArrow text="Changing these parameters controls how scores and gravity are calculated" isDark={isDark} direction="down" />

        {/* ── Drivers (collapsible) ── */}
        <Container
          header={
            <Header variant="h2" description="Strategic dimensions scored 0–100. Click a driver to view and edit factor weights.">
              <span style={{ cursor: 'pointer' }} onClick={() => setShowDrivers(p => !p)}>
                <span style={{ color: '#0972d3', marginRight: 8 }}>{showDrivers ? '▾' : '▸'}</span>
                Drivers <InfoTip term="driver_readiness" />
              </span>
            </Header>
          }
        >
          {showDrivers && (
            <SpaceBetween size="m">
              <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap' }}>
                {drivers.map(d => {
                  const isExpanded = expandedDriver === d.id;
                  return (
                    <div key={d.id} style={{ flex: '1 1 160px', minWidth: 160 }}>
                      <div
                        className="heatmap-tile"
                        style={{ padding: '12px 16px', borderRadius: 8, cursor: 'pointer', position: 'relative', paddingLeft: 24, border: isExpanded ? '2px solid #0972d3' : '1px solid var(--color-border-divider-default, #e9ebed)' }}
                        onClick={(e) => { if (!isInfoTipClick(e)) setExpandedDriver(isExpanded ? null : d.id); }}
                        role="button"
                        tabIndex={0}
                        onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setExpandedDriver(isExpanded ? null : d.id); } }}
                        aria-expanded={isExpanded}
                      >
                        <span style={chevronStyle}>{isExpanded ? '▾' : '▸'}</span>
                        <div style={{ fontSize: '11px', opacity: 0.8 }}>{d.id}</div>
                        <div style={{ fontWeight: 700, fontSize: '14px' }}>{d.name} <InfoTip term={`driver_${d.id}`} /></div>
                        <div style={{ fontSize: '12px', opacity: 0.8, marginTop: 4 }}>{d.description.length > 60 ? d.description.slice(0, 60) + '…' : d.description}</div>
                      </div>
                    </div>
                  );
                })}
              </div>
              {expandedDriver && (() => {
                const d = drivers.find(dr => dr.id === expandedDriver);
                if (!d) return null;
                return (
                  <div style={detailPanel}>
                    <SpaceBetween size="s">
                      <Box variant="h4">{d.name} — Factor Weights <InfoTip term="factor_weights" /></Box>
                      <Box variant="small" color="text-body-secondary">{d.description}</Box>
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
                        {Object.entries(d.factorWeights).map(([fId, { weight, rationale }]) => (
                          <span key={fId}
                            style={{ display: 'inline-flex', alignItems: 'center', gap: 4, ...metricCard, padding: '6px 12px', fontSize: '13px', fontWeight: 500, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}` }}
                          >
                            <span
                              onClick={() => { if (isReadonly) return; setEditWeight(weight); setEditRationale(rationale); setDriverPopup({ factorId: fId, driverId: d.id }); }}
                              title={rationale || undefined}
                              style={{ cursor: isReadonly ? 'default' : 'pointer' }}
                            >
                              {getFactorName(fId)}: <strong>{weight > 0 ? '+' : ''}{weight}</strong>
                            </span>
                            {!isReadonly && (
                              <span
                                onClick={(e) => { e.stopPropagation(); removeDriverFactor(fId, d.id); }}
                                style={{ color: '#d91515', cursor: 'pointer', fontSize: '14px', fontWeight: 700 }}
                              >−</span>
                            )}
                          </span>
                        ))}
                        {/* Unused factors, available to add */}
                        {factors.filter(f => !d.factorWeights.hasOwnProperty(f.id)).map(f => (
                          <span key={f.id}
                            onClick={() => { if (isReadonly) return; setEditWeight(0); setEditRationale(''); setDriverPopup({ factorId: f.id, driverId: d.id }); }}
                            style={{ ...metricCard, padding: '6px 12px', cursor: isReadonly ? 'default' : 'pointer', fontSize: '13px', opacity: 0.5, border: '1px dashed var(--color-border-divider-default, #e9ebed)' }}
                          >
                            {f.name} <span style={{ color: '#0972d3', fontWeight: 700 }}>+</span>
                          </span>
                        ))}
                      </div>
                    </SpaceBetween>
                  </div>
                );
              })()}
            </SpaceBetween>
          )}
        </Container>

        {/* ── Two-column layout: Synergies and Factors (left), Requirements (right) ── */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24 }}>
          <SectionArrow text="Changing synergy rules affects the bonus points drivers receive when factor combinations are strong" isDark={isDark} />
          <SectionArrow text="Changing base difficulty sets how much each requirement can lower driver readiness; it does not change provider gravity" isDark={isDark} />
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24, alignItems: 'start' }}>
          {/* Left column */}
          <div>
            <SpaceBetween size="m">
            <Container
              header={
                <Header variant="h2" description="Bonus points added to driver scores when factor conditions are met.">
                  <span style={{ cursor: 'pointer' }} onClick={() => setShowSynergies(p => !p)}>
                    <span style={{ color: '#0972d3', marginRight: 8 }}>{showSynergies ? '▾' : '▸'}</span>
                    Synergies <InfoTip term="synergy_bonus" />
                  </span>
                </Header>
              }
            >
              {showSynergies && (
                <SpaceBetween size="s">
                  {synergiesRules.length > 0 ? (
                    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(1, 1fr)', gap: 12 }}>
                      {synergiesRules.map((rule: AnyRecord) => {
                        const ruleId = rule.id || rule.name || `syn-${synergiesRules.indexOf(rule)}`;
                        const isExpanded = expandedSynergy === ruleId;
                        return (
                          <div key={ruleId} style={{ position: 'relative' }}>
                            <div
                              className="heatmap-tile"
                              style={{ padding: '12px 16px', borderRadius: 8, cursor: 'pointer', position: 'relative', paddingLeft: 24, border: isExpanded ? '2px solid #0972d3' : '1px solid var(--color-border-divider-default, #e9ebed)' }}
                              onClick={() => setExpandedSynergy(isExpanded ? null : ruleId)}
                              role="button"
                              tabIndex={0}
                              onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setExpandedSynergy(isExpanded ? null : ruleId); } }}
                              aria-expanded={isExpanded}
                            >
                              <span style={chevronStyle}>{isExpanded ? '▾' : '▸'}</span>
                              {rule.id && <div style={{ fontSize: '11px', opacity: 0.8 }}>{rule.id}</div>}
                              <div style={{ fontWeight: 700, fontSize: '14px' }}>{rule.name || `Synergy ${synergiesRules.indexOf(rule) + 1}`}</div>
                              {rule.description && <div style={{ fontSize: '12px', opacity: 0.8, marginTop: 4 }}>{rule.description.length > 80 ? rule.description.slice(0, 80) + '…' : rule.description}</div>}
                            </div>
                            {isExpanded && (
                              <div style={{ ...detailPanel, marginTop: 8 }}>
                                <SpaceBetween size="s">
                                  {rule.description && <Box variant="small">{rule.description}</Box>}
                                  {rule.bonus !== undefined && (
                                    <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
                                      <span style={{ fontSize: '13px', fontWeight: 600 }}>Bonus: +{rule.bonus}</span>
                                      {!isReadonly && (
                                        <input type="range" min={0} max={30} step={0.5} value={rule.bonus}
                                          style={{ width: 120 }}
                                          onChange={async (e) => {
                                            const updated = JSON.parse(JSON.stringify(synergiesData));
                                            const idx = synergiesRules.indexOf(rule);
                                            if (idx >= 0) updated.synergies[idx].bonus = parseFloat(e.target.value);
                                            await saveSynergies(updated);
                                          }}
                                        />
                                      )}
                                    </div>
                                  )}
                                  {rule.conditions && Array.isArray(rule.conditions) && (
                                    <div>
                                      <Box variant="small" color="text-body-secondary">Conditions (all must be met):</Box>
                                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6, marginTop: 4 }}>
                                        {rule.conditions.map((c: AnyRecord, ci: number) => (
                                          <div key={ci} style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                                            <span style={{ ...metricCard, padding: '4px 10px', fontSize: '12px', border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}` }}>
                                              {getFactorName(c.factorId || c.factor_id || '')} {c.operator || '>'}
                                            </span>
                                            {!isReadonly ? (
                                              <input type="number" value={c.threshold ?? 0} style={{ width: 50, padding: '2px 4px', fontSize: '12px', borderRadius: 4, border: '1px solid #e9ebed' }}
                                                onChange={async (e) => {
                                                  const updated = JSON.parse(JSON.stringify(synergiesData));
                                                  const idx = synergiesRules.indexOf(rule);
                                                  if (idx >= 0) updated.synergies[idx].conditions[ci].threshold = parseFloat(e.target.value) || 0;
                                                  await saveSynergies(updated);
                                                }}
                                              />
                                            ) : (
                                              <span style={{ fontSize: '12px' }}>{c.threshold ?? ''}</span>
                                            )}
                                          </div>
                                        ))}
                                      </div>
                                    </div>
                                  )}
                                  {rule.affectedDrivers && (
                                    <div>
                                      <Box variant="small" color="text-body-secondary">Affected drivers:</Box>
                                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6, marginTop: 4 }}>
                                        {(rule.affectedDrivers as string[]).map((dId: string) => (
                                          <span key={dId} style={{ display: 'inline-flex', alignItems: 'center', gap: 4, ...metricCard, padding: '4px 10px', fontSize: '12px', border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}` }}>
                                            {getDriverName(dId)}
                                            {/* A synergy must keep at least one driver, so the last one has no remove control. */}
                                            {!isReadonly && (rule.affectedDrivers as string[]).length > 1 && <span onClick={async () => {
                                              const updated = JSON.parse(JSON.stringify(synergiesData));
                                              const idx = synergiesRules.indexOf(rule);
                                              if (idx >= 0) updated.synergies[idx].affectedDrivers = updated.synergies[idx].affectedDrivers.filter((d: string) => d !== dId);
                                              await saveSynergies(updated);
                                            }} title="Remove this driver" style={{ color: '#d91515', cursor: 'pointer', fontWeight: 700 }}>−</span>}
                                          </span>
                                        ))}
                                        {!isReadonly && drivers.filter(d => !(rule.affectedDrivers as string[]).includes(d.id)).map(d => (
                                          <span key={d.id} onClick={async () => {
                                            const updated = JSON.parse(JSON.stringify(synergiesData));
                                            const idx = synergiesRules.indexOf(rule);
                                            if (idx >= 0) updated.synergies[idx].affectedDrivers.push(d.id);
                                            await saveSynergies(updated);
                                          }} style={{ ...metricCard, padding: '4px 10px', fontSize: '12px', opacity: 0.5, border: '1px dashed var(--color-border-divider-default, #e9ebed)', cursor: 'pointer' }}>
                                            {d.name} <span style={{ color: '#0972d3', fontWeight: 700 }}>+</span>
                                          </span>
                                        ))}
                                      </div>
                                    </div>
                                  )}
                                  {rule.rationale && (
                                    <Box variant="small" color="text-body-secondary"><strong>Rationale:</strong> {rule.rationale}</Box>
                                  )}
                                </SpaceBetween>
                              </div>
                            )}
                          </div>
                        );
                      })}
                    </div>
                  ) : (
                    <Box color="text-body-secondary" padding="m">
                      No synergy rules configured.
                    </Box>
                  )}
                </SpaceBetween>
              )}
            </Container>

            <SectionArrow text="Changing factor thresholds in synergy rules determines when bonuses activate" isDark={isDark} />

            <Container
              header={
                <Header variant="h2" description="Measurable workload characteristics that feed into drivers. Shaped by question answers.">
                  <span style={{ cursor: 'pointer' }} onClick={() => setShowFactors(p => !p)}>
                    <span style={{ color: '#0972d3', marginRight: 8 }}>{showFactors ? '▾' : '▸'}</span>
                    Factors <InfoTip term="factors_overview" />
                  </span>
                </Header>
              }
            >
              {showFactors && (
                <SpaceBetween size="m">
                  <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 12 }}>
                    {factors.map(f => {
                      const isExpanded = expandedFactor === f.id;
                      return (
                        <div key={f.id} style={{ gridColumn: isExpanded ? '1 / -1' : undefined }}>
                          <div
                            className="heatmap-tile"
                            style={{ padding: '12px 14px', borderRadius: 8, cursor: 'pointer', position: 'relative', paddingLeft: 24, border: isExpanded ? '2px solid #0972d3' : '1px solid var(--color-border-divider-default, #e9ebed)' }}
                            onClick={(e) => { if (!isInfoTipClick(e)) setExpandedFactor(isExpanded ? null : f.id); }}
                            role="button"
                            tabIndex={0}
                            onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setExpandedFactor(isExpanded ? null : f.id); } }}
                          >
                            <span style={chevronStyle}>{isExpanded ? '▾' : '▸'}</span>
                            <div style={{ fontSize: '11px', opacity: 0.8 }}>{f.id}</div>
                            <div style={{ fontWeight: 700, fontSize: '14px' }}>{f.name} <InfoTip term={`factor_${f.id}`} /></div>
                          </div>
                          {isExpanded && (
                            <div style={{ ...detailPanel, marginTop: 8 }}>
                              <SpaceBetween size="xs">
                                <Box variant="small">{f.description}</Box>
                                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16 }}>
                                  <div><Box variant="small" color="text-status-success"><strong>When positive:</strong></Box><Box variant="small">{f.positiveImpactDescription}</Box></div>
                                  <div><Box variant="small" color="text-status-error"><strong>When negative:</strong></Box><Box variant="small">{f.negativeImpactDescription}</Box></div>
                                </div>
                                <Box variant="small" color="text-body-secondary">Affects drivers: {drivers.filter(d => (d.factorWeights[f.id]?.weight ?? 0) !== 0).map(d => getDriverName(d.id)).join(', ') || 'none'}</Box>
                                <div>
                                  <Box variant="small" color="text-body-secondary"><strong>Tier bands</strong> (where Small/Medium/Large sit on the 1–10 scale)</Box>
                                  {(() => {
                                    const raw = (factorsRaw?.factors ?? []).find((x: AnyRecord) => x.id === f.id);
                                    const bands: Bands = raw.tierBands;
                                    return (
                                      <TierBandBar
                                        bands={bands}
                                        max={bands.Large.max}
                                        maxEditable={true}
                                        readOnly={isReadonly}
                                        isDark={isDark}
                                        onChange={(b) => saveFactorBands(f.id, b)}
                                      />
                                    );
                                  })()}
                                </div>
                              </SpaceBetween>
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                </SpaceBetween>
              )}
            </Container>
            </SpaceBetween>
          </div>

          {/* Right column */}
          <div>
            <Container
              header={
                <Header variant="h2" description="Technical challenges the AI identifies. Base difficulty anchors scoring. Higher difficulty lowers readiness scores; it does not change provider gravity.">
                  <span style={{ cursor: 'pointer' }} onClick={() => setShowRequirements(p => !p)}>
                    <span style={{ color: '#0972d3', marginRight: 8 }}>{showRequirements ? '▾' : '▸'}</span>
                    Requirements <InfoTip term="requirements" />
                  </span>
                </Header>
              }
            >
              {showRequirements && (
                <SpaceBetween size="s">
                  <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 12 }}>
                    {requirements.map(req => {
                      const isExpanded = expandedRequirement === req.id;
                      return (
                        <div key={req.id} style={{ position: 'relative', gridColumn: isExpanded ? '1 / -1' : undefined }}>
                          <div
                            className="heatmap-tile"
                            style={{ padding: '12px 16px', borderRadius: 8, cursor: 'pointer', position: 'relative', paddingLeft: 24, border: isExpanded ? '2px solid #0972d3' : '1px solid var(--color-border-divider-default, #e9ebed)', textAlign: 'center' }}
                            onClick={(e) => { if (!isInfoTipClick(e)) setExpandedRequirement(isExpanded ? null : req.id); }}
                            role="button"
                            tabIndex={0}
                            onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setExpandedRequirement(isExpanded ? null : req.id); } }}
                          >
                            <span style={chevronStyle}>{isExpanded ? '▾' : '▸'}</span>
                            <div style={{ fontSize: '11px', opacity: 0.8 }}>{req.id}</div>
                            <div style={{ fontWeight: 600, fontSize: '13px', marginTop: 2 }}>{req.text}</div>
                          </div>
                          {isExpanded && (
                            <div style={{ ...detailPanel, position: 'relative', zIndex: 10, marginTop: 8 }}>
                              <div style={{ display: 'flex', gap: 24 }}>
                                <div style={{ flex: 1 }}>
                                  <Box variant="small" color="text-body-secondary" margin={{ top: 'xxs' }}>{req.justification}</Box>
                                  <div style={{ marginTop: 4 }}>
                                    <Box variant="small" color="text-body-secondary">Affected drivers:</Box>
                                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6, marginTop: 4 }}>
                                      {req.affectedDrivers.map((dId: string) => (
                                        <span key={dId} style={{ display: 'inline-flex', alignItems: 'center', gap: 4, ...metricCard, padding: '4px 10px', fontSize: '12px', border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}` }}>
                                          {getDriverName(dId)}
                                          {!isReadonly && <span onClick={() => {
                                            const updated = JSON.parse(JSON.stringify(requirementsRaw));
                                            const ri = updated.requirements.findIndex((r: AnyRecord) => r.id === req.id);
                                            if (ri >= 0) updated.requirements[ri].affectedDrivers = updated.requirements[ri].affectedDrivers.filter((d: string) => d !== dId);
                                            setRequirements(updated.requirements);
                                            setRequirementsRaw(updated);
                                          }} style={{ color: '#d91515', cursor: 'pointer', fontWeight: 700 }}>−</span>}
                                        </span>
                                      ))}
                                      {!isReadonly && drivers.filter(d => !req.affectedDrivers.includes(d.id)).map(d => (
                                        <span key={d.id} onClick={() => {
                                          const updated = JSON.parse(JSON.stringify(requirementsRaw));
                                          const ri = updated.requirements.findIndex((r: AnyRecord) => r.id === req.id);
                                          if (ri >= 0) updated.requirements[ri].affectedDrivers.push(d.id);
                                          setRequirements(updated.requirements);
                                          setRequirementsRaw(updated);
                                        }} style={{ ...metricCard, padding: '4px 10px', fontSize: '12px', opacity: 0.5, border: '1px dashed var(--color-border-divider-default, #e9ebed)', cursor: 'pointer' }}>
                                          {d.name} <span style={{ color: '#0972d3', fontWeight: 700 }}>+</span>
                                        </span>
                                      ))}
                                    </div>
                                    <Box variant="small" color="text-body-secondary" margin={{ top: 'xxs' }}>Category: {req.category}</Box>
                                  </div>
                                </div>
                                <div style={{ minWidth: 220, flex: '0 0 260px' }}>
                                  <div style={{ fontSize: '12px', opacity: 0.7, marginBottom: 2 }}>
                                    Difficulty &amp; tier bands <span style={{ opacity: 0.7 }}>(Large upper = base difficulty {req.difficultyLevel}/10)</span>
                                  </div>
                                  {(() => {
                                    const raw = (requirementsRaw?.requirements ?? []).find((x: AnyRecord) => x.id === req.id);
                                    const bands: Bands = raw.tierBands;
                                    return (
                                      <TierBandBar
                                        bands={bands}
                                        max={bands.Large.max}
                                        maxEditable={true}
                                        readOnly={isReadonly}
                                        isDark={isDark}
                                        onChange={(b) => saveRequirementBands(req.id, b)}
                                      />
                                    );
                                  })()}
                                </div>
                              </div>
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                </SpaceBetween>
              )}
            </Container>
          </div>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24 }}>
          <SectionArrow text="Changing question impacts determines if and how much each answer influences factor scores" isDark={isDark} />
          <SectionArrow text="Changing questions affects what the AI evaluates when identifying requirements and rating their difficulty" isDark={isDark} />
        </div>


        {/* ── Questions (collapsible, full width) ── */}
        <Container
          header={
            <Header variant="h2" description="Each answer shifts factor scores and may create provider gravity. Click to view details or edit impacts.">
              <span style={{ cursor: 'pointer' }} onClick={() => setShowQuestions(p => !p)}>
                <span style={{ color: '#0972d3', marginRight: 8 }}>{showQuestions ? '▾' : '▸'}</span>
                Questions <InfoTip term="questions" />
              </span>
            </Header>
          }
        >
          {showQuestions && (
            <SpaceBetween size="m">
              {questionsByCategory.map(({ label, questions }) => questions.length > 0 && (
                <div key={label}>
                  <Box variant="h4" margin={{ bottom: 'xs' }}>{label} <span style={{ fontWeight: 'normal', fontSize: '13px', opacity: 0.7 }}>({questions.length})</span></Box>
                  <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
                    {questions.map((q: AnyRecord) => {
                      const isExpanded = expandedQuestion === q.id;
                      return (
                        <button key={q.id} type="button"
                          className={`heatmap-chip heatmap-chip--neutral${isExpanded ? ' heatmap-chip--selected' : ''}`}
                          onClick={() => setExpandedQuestion(isExpanded ? null : q.id)}
                          title={q.text}
                        >
                          {isExpanded ? '▾ ' : '▸ '}{q.shortLabel || q.id}
                        </button>
                      );
                    })}
                  </div>
                  {/* Expanded question detail */}
                  {questions.map((q: AnyRecord) => expandedQuestion === q.id ? (
                    <div key={`${q.id}-detail`} style={detailPanel}>
                      <SpaceBetween size="xs">
                        <Box variant="h4">{q.id}: {q.shortLabel || ''}</Box>
                        <Box>{q.text}</Box>
                        {/* Factor impacts */}
                        {(() => {
                          const links = factorLinks(q);
                          const factorIds = Object.keys(links);
                          const unusedFactors = factors.filter(f => !(f.id in links));
                          return (factorIds.length > 0 || (!isReadonly && unusedFactors.length > 0)) && (
                            <div>
                              <Box variant="small" color="text-body-secondary">Factor impacts {!isReadonly && '(click to edit)'}:</Box>
                              <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6, marginTop: 4 }}>
                                {factorIds.map((fId: string) => {
                                  const yesVal = links[fId].yes.impact;
                                  const noVal = links[fId].no.impact;
                                  return (
                                    <span key={fId}
                                      style={{ display: 'inline-flex', alignItems: 'center', gap: 4, ...metricCard, padding: '4px 8px', fontSize: '12px', fontWeight: 500, border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}` }}
                                    >
                                      <span
                                        onClick={() => { if (isReadonly) return; setEditYes(yesVal); setEditNo(noVal); setQuestionPopup({ factorId: fId, questionId: q.id }); }}
                                        style={{ cursor: isReadonly ? 'default' : 'pointer' }}
                                      >
                                        <span title={`Yes: ${yesVal} · No: ${noVal}`}>{getFactorName(fId)}: Yes {impactSymbol(yesVal)} / No {impactSymbol(noVal)}</span>
                                      </span>
                                      {!isReadonly && (
                                        <span
                                          onClick={(e) => { e.stopPropagation(); removeQuestionFactor(q.id, fId); }}
                                          style={{ color: '#d91515', cursor: 'pointer', fontSize: '14px', fontWeight: 700 }}
                                        >−</span>
                                      )}
                                    </span>
                                  );
                                })}
                                {/* Unused factors, available to add */}
                                {!isReadonly && unusedFactors.map(f => (
                                  <span key={f.id}
                                    onClick={() => { setEditYes(NEW_LINK.yes.impact); setEditNo(NEW_LINK.no.impact); setQuestionPopup({ factorId: f.id, questionId: q.id }); }}
                                    style={{ ...metricCard, padding: '4px 10px', cursor: 'pointer', fontSize: '12px', opacity: 0.5, border: '1px dashed var(--color-border-divider-default, #e9ebed)' }}
                                  >
                                    {f.name} <span style={{ color: '#0972d3', fontWeight: 700 }}>+</span>
                                  </span>
                                ))}
                              </div>
                            </div>
                          );
                        })()}
                        {/* Gravity Config */}
                        {q.providerGravity && (
                          <div style={{ marginTop: 12 }}>
                            <Box variant="small" color="text-body-secondary">Gravity Configuration:</Box>
                            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8, marginTop: 4, alignItems: 'center' }}>
                              {/* Inverted toggle */}
                              <span style={{ ...metricCard, padding: '4px 10px', fontSize: '12px', cursor: isReadonly ? 'default' : 'pointer',
                                background: q.providerGravity.inverted ? (isDark ? '#7f1d1d' : '#fee2e2') : (isDark ? '#14532d' : '#dcfce7'),
                                color: q.providerGravity.inverted ? (isDark ? '#fca5a5' : '#991b1b') : (isDark ? '#86efac' : '#166534'),
                              }}
                                onClick={() => {
                                  if (isReadonly) return;
                                  const updated = JSON.parse(JSON.stringify(questionsData));
                                  const findQ = (items: AnyRecord[]) => items.find((item: AnyRecord) => item.id === q.id);
                                  let found: AnyRecord = null;
                                  for (const val of Object.values(updated)) {
                                    if (Array.isArray(val)) { found = findQ(val); if (found) break; }
                                    if (typeof val === 'object' && val !== null) {
                                      for (const subval of Object.values(val as Record<string, unknown>)) {
                                        if (Array.isArray(subval)) { found = findQ(subval); if (found) break; }
                                      }
                                      if (found) break;
                                    }
                                  }
                                  if (found?.providerGravity) {
                                    found.providerGravity.inverted = !found.providerGravity.inverted;
                                    setQuestionsData(updated);
                                  }
                                }}
                              >
                                {q.providerGravity.inverted ? 'Inverted (concentration risk)' : 'Normal gravity'}
                              </span>

                              {/* Affected drivers for gravity */}
                              <Box variant="small" color="text-body-secondary" margin={{ left: 's' }}>Gravity drivers:</Box>
                              {Object.entries(q.providerGravity.affected_drivers || {}).map(([dId, _rationale]: [string, AnyRecord]) => (
                                <span key={dId} style={{ display: 'inline-flex', alignItems: 'center', gap: 4, ...metricCard, padding: '4px 10px', fontSize: '12px', border: `1px solid ${isDark ? '#2a3a4a' : '#e9ebed'}` }}>
                                  {getDriverName(dId)}
                                  {!isReadonly && <span onClick={() => {
                                    const updated = JSON.parse(JSON.stringify(questionsData));
                                    const findQ = (items: AnyRecord[]) => items.find((item: AnyRecord) => item.id === q.id);
                                    let found: AnyRecord = null;
                                    for (const val of Object.values(updated)) {
                                      if (Array.isArray(val)) { found = findQ(val); if (found) break; }
                                      if (typeof val === 'object' && val !== null) {
                                        for (const subval of Object.values(val as Record<string, unknown>)) {
                                          if (Array.isArray(subval)) { found = findQ(subval); if (found) break; }
                                        }
                                        if (found) break;
                                      }
                                    }
                                    if (found?.providerGravity?.affected_drivers) {
                                      delete found.providerGravity.affected_drivers[dId];
                                      setQuestionsData(updated);
                                    }
                                  }} style={{ color: '#d91515', cursor: 'pointer', fontWeight: 700 }}>−</span>}
                                </span>
                              ))}
                              {/* Add unused drivers */}
                              {!isReadonly && drivers.filter(d => !q.providerGravity?.affected_drivers?.hasOwnProperty(d.id)).map(d => (
                                <span key={d.id} onClick={() => {
                                  const updated = JSON.parse(JSON.stringify(questionsData));
                                  const findQ = (items: AnyRecord[]) => items.find((item: AnyRecord) => item.id === q.id);
                                  let found: AnyRecord = null;
                                  for (const val of Object.values(updated)) {
                                    if (Array.isArray(val)) { found = findQ(val); if (found) break; }
                                    if (typeof val === 'object' && val !== null) {
                                      for (const subval of Object.values(val as Record<string, unknown>)) {
                                        if (Array.isArray(subval)) { found = findQ(subval); if (found) break; }
                                      }
                                      if (found) break;
                                    }
                                  }
                                  if (found?.providerGravity) {
                                    if (!found.providerGravity.affected_drivers) found.providerGravity.affected_drivers = {};
                                    found.providerGravity.affected_drivers[d.id] = 'Configurable gravity rationale';
                                    setQuestionsData(updated);
                                  }
                                }} style={{ ...metricCard, padding: '4px 10px', fontSize: '12px', opacity: 0.5, border: '1px dashed var(--color-border-divider-default, #e9ebed)', cursor: 'pointer' }}>
                                  {d.name} <span style={{ color: '#0972d3', fontWeight: 700 }}>+</span>
                                </span>
                              ))}
                            </div>
                          </div>
                        )}
                      </SpaceBetween>
                    </div>
                  ) : null)}
                </div>
              ))}
            </SpaceBetween>
          )}
        </Container>

      </SpaceBetween>

      {/* ── Modals ── */}

      {/* Driver Weight Modal */}
      {!isReadonly && driverPopup && (() => {
        const driver = drivers.find(d => d.id === driverPopup.driverId);
        const factor = factors.find(f => f.id === driverPopup.factorId);
        // The axis end labels come from the pair's stored weight, so they do not change while dragging; a new
        // pair (no weight yet) reads as 0 and gets the + layout (utils/factorEffect weightAxisLabels).
        const axis = weightAxisLabels(driver?.factorWeights?.[driverPopup.factorId]?.weight ?? 0);
        return (
          <Modal visible onDismiss={() => setDriverPopup(null)} header={`${factor?.name} → ${driver?.name}`}
            footer={<SpaceBetween size="xs" direction="horizontal"><Button onClick={() => setDriverPopup(null)}>Cancel</Button><Button variant="primary" loading={saving} onClick={saveDriverWeight}>Save</Button></SpaceBetween>}>
            <SpaceBetween size="m">
              <Alert type="info">This weight controls how much <strong>{factor?.name}</strong> affects the <strong>{driver?.name}</strong> readiness score.</Alert>
              <FormField label={`Weight: ${editWeight.toFixed(2)}`}>
                <input type="range" min="-1" max="1" step="0.05" value={editWeight} onChange={e => setEditWeight(parseFloat(e.target.value))} style={{ width: '100%' }} />
                <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '4px' }}>
                  <Box variant="small">-1.0 ({axis.minus})</Box><Box variant="small" textAlign="center">0</Box><Box variant="small" textAlign="right">+1.0 ({axis.plus})</Box>
                </div>
              </FormField>
              <FormField label="Rationale" description="Why this factor carries this weight in the driver.">
                <Textarea value={editRationale} onChange={({ detail }) => setEditRationale(detail.value)} rows={3} />
              </FormField>
            </SpaceBetween>
          </Modal>
        );
      })()}

      {/* Question Impact Modal */}
      {!isReadonly && questionPopup && (() => {
        const question = allQuestions.find((q: AnyRecord) => q.id === questionPopup.questionId);
        const factor = factors.find(f => f.id === questionPopup.factorId);
        return (
          <Modal visible onDismiss={() => setQuestionPopup(null)} header={`${questionPopup.questionId} → ${factor?.name}`}
            footer={<SpaceBetween size="xs" direction="horizontal"><Button onClick={() => setQuestionPopup(null)}>Cancel</Button><Button variant="primary" loading={saving} onClick={saveQuestionImpact}>Save</Button></SpaceBetween>}>
            <SpaceBetween size="m">
              <Alert type="info">Sets whether each answer increases, decreases or leaves the <strong>{factor?.name}</strong> score. The size of the change comes from the analysis and Review &amp; Adjust.</Alert>
              <Box variant="small">{question?.text}</Box>
              <FormField label={<>Impact when <strong style={{ color: '#037f0c' }}>Yes</strong></>}
                description={question ? factorLinks(question)[questionPopup.factorId]?.yes.rationale : undefined}>
                <SegmentedControl selectedId={editYes} options={IMPACT_OPTIONS} label="Impact when Yes"
                  onChange={({ detail }) => setEditYes(detail.selectedId as ImpactWord)} />
              </FormField>
              <FormField label={<>Impact when <strong style={{ color: '#b91c1c' }}>No</strong></>}
                description={question ? factorLinks(question)[questionPopup.factorId]?.no.rationale : undefined}
                constraintText="A No can increase a factor or leave it unchanged. Decrease is not available: a No has no size to decrease by.">
                <SegmentedControl selectedId={editNo} options={NO_IMPACT_OPTIONS} label="Impact when No"
                  onChange={({ detail }) => setEditNo(detail.selectedId as ImpactWord)} />
              </FormField>
            </SpaceBetween>
          </Modal>
        );
      })()}

    </ContentLayout>
  );
};

export default Config;
