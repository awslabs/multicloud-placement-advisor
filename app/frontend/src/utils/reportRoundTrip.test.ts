/**
 * Tests that saving a report and uploading it again restores everything: a report holds the accepted result
 * (factors, requirements with the AI's evidence, gravity) and every override with the AI's original beside it.
 * Uploading it must return exactly what was saved, and saving the uploaded copy again must lose nothing.
 * The accepted result fixture is a real backend Accept output.
 */
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { reportFromWire, scenarioFromWire } from './adapters';
import { buildScenarioFromSession } from './scenarioFile';
import { editsToWire, type FactorEdit, type ReqQEdit } from './reviewEdits';
import type { GravityEdit } from '../components/ProviderGravityReview';
import accepted from './__fixtures__/accepted-response.json';
import { MODEL_CONFIGURATION } from './__fixtures__/modelConfiguration';

const factor: FactorEdit = { tier: 'Large', value: 8, aiTier: 'Medium', aiValue: 5, sign: -1, source: 'user', rationale: 'my factor reason', aiRationale: 'AI factor reason' };
const changedLink: ReqQEdit = { tier: 'Small', score: 2, aiTier: 'Large', aiScore: 8, linked: true, aiLinked: true, rationale: 'my link reason',
  aiRationale: 'AI link reason', aiQuote: 'the user words', aiCondition: 'the criterion' };
const removedLink: ReqQEdit = { ...changedLink, tier: 'Large', score: 8, linked: false, rationale: 'AI link reason' };
const addedLink: ReqQEdit = { tier: 'Medium', score: 5, aiTier: 'Small', aiScore: 0, linked: true, aiLinked: false, rationale: 'added by me' };
const pull: GravityEdit = { tier: 'Large', score: 9, aiTier: 'Medium', aiScore: 5, rationale: 'my pull', aiRationale: 'AI pull', inverted: false };

const reviewEdits = editsToWire(
  { 'WCQ001|F005': factor },
  { 'WCQ001|REQ011': changedLink, 'WCQ002|REQ011': removedLink, 'WCQ003|REQ001': addedLink },
  { 'DPQ_G001|aws': pull },
);

/** The report shape Results' "Download report" writes (Results.tsx buildReport). */
const saveReport = () => ({ report_version: '1.0', exported_at: '2026-10-28T12:00:00.000Z', ...buildScenarioFromSession(), analysis_results: accepted,
  model_configuration: MODEL_CONFIGURATION });
const throughFile = (data: object): unknown => JSON.parse(JSON.stringify(data));

beforeEach(() => {
  sessionStorage.clear();
  sessionStorage.setItem('workloadInfo', JSON.stringify({ name: 'w', description: 'd', currentProvider: 'aws', targetPlatforms: ['azure', 'gcp'], providerLabels: { aws: 'AWS', azure: 'Azure', gcp: 'GCP' } }));
  sessionStorage.setItem('driverPriorities', JSON.stringify({ DRV001: 3, DRV002: 3, DRV003: 3, DRV004: 3, DRV005: 3 }));
  sessionStorage.setItem('answers', JSON.stringify({}));
  sessionStorage.setItem('reviewEdits', JSON.stringify(reviewEdits));
});
afterEach(() => sessionStorage.clear());

describe('report save -> upload', () => {
  it("keeps the analysis' link reasons (why linked, why not linked): the report is a read-only copy of the outcome", () => {
    const withLinks = JSON.parse(JSON.stringify(accepted));
    withLinks.factor_assessments.F003 = { ...(withLinks.factor_assessments.F003 ?? { score: 0 }), contributing_questions: [
      { question_id: 'DPQ_D002', impact: -9, source: 'ai', tier: 'Large', rationale: 'sizing', link_rationale: 'No tested exit plan.' },
      { question_id: 'DPQ_D001', impact: 0, source: 'not_linked', tier: 'None', rationale: 'No process facts are stated.' }] };
    const report = { ...saveReport(), analysis_results: withLinks };
    const cqs = (reportFromWire(throughFile(report)).analysis_results.factor_assessments as Record<string, any>).F003.contributing_questions;
    expect(cqs[0]).toMatchObject({ source: 'ai', link_rationale: 'No tested exit plan.' });
    expect(cqs[1]).toMatchObject({ source: 'not_linked', rationale: 'No process facts are stated.' });
  });

  it('restores every override with the AI original beside it', () => {
    const uploaded = reportFromWire(throughFile(saveReport()));
    expect(uploaded.review_edits).toEqual(reviewEdits);
    const [removed] = (uploaded.review_edits?.requirement_edits ?? []).filter((r) => !r.linked);
    expect(removed).toMatchObject({ ai_linked: true, ai_quote: 'the user words', ai_condition: 'the criterion', ai_rationale: 'AI link reason' });
    expect(uploaded.review_edits?.factor_edits[0]).toMatchObject({ value: 8, ai_value: 5, rationale: 'my factor reason', ai_rationale: 'AI factor reason' });
    expect(uploaded.review_edits?.gravity_edits?.[0]).toMatchObject({ score: 9, ai_score: 5, rationale: 'my pull', ai_rationale: 'AI pull' });
  });

  it('restores the accepted result, including the AI\'s requirement evidence', () => {
    const uploaded = reportFromWire(throughFile(saveReport()));
    expect(uploaded.analysis_results.stage).toBe('accepted');
    expect(uploaded.analysis_results.overall_score).toBe(accepted.overall_score);
    const req = (uploaded.analysis_results.requirement_assessments ?? [])
      .find((r) => r.requirement_id === 'REQ011') as unknown as Record<string, unknown>;
    expect(req.informing_question_quotes).toEqual({ WCQ001: "the user's quoted words" });
    expect(req.informing_question_conditions).toEqual({ WCQ001: 'the criterion met' });
    expect(uploaded.analysis_results.factor_assessments).toEqual(accepted.factor_assessments);
  });

  it('keeps the read-only copy of the configuration, and gives it back to the result', () => {
    const uploaded = reportFromWire(throughFile(saveReport()));
    expect(uploaded.model_configuration).toEqual(MODEL_CONFIGURATION);
    expect(uploaded.analysis_results.model_configuration).toEqual(MODEL_CONFIGURATION);
  });

  it('rejects a report without its configuration', () => {
    const { model_configuration: _omitted, ...report } = saveReport(); // eslint-disable-line @typescript-eslint/no-unused-vars
    expect(() => reportFromWire(throughFile(report))).toThrow('model_configuration is not a full configuration snapshot.');
  });

  it('save -> upload -> save again loses nothing', () => {
    const first = reportFromWire(throughFile(saveReport()));
    sessionStorage.setItem('reviewEdits', JSON.stringify(first.review_edits));
    const second = reportFromWire(throughFile(saveReport()));
    expect(second.review_edits).toEqual(first.review_edits);
  });
});

describe('scenario save -> upload', () => {
  it('keeps every override field', () => {
    expect(scenarioFromWire(throughFile(buildScenarioFromSession())).review_edits).toEqual(reviewEdits);
  });

  it('a scenario with no review_edits opens as a fresh analysis', () => {
    sessionStorage.removeItem('reviewEdits');
    expect(scenarioFromWire(throughFile(buildScenarioFromSession())).review_edits).toBeUndefined();
  });
});

describe('run record in a saved report', () => {
  it('keeps when, which model and which app version produced the analysis', () => {
    const runRecord = { analysis_at: '2026-11-14T10:00:00Z', bedrock_model_id: 'us.anthropic.claude-sonnet-4-6', app_version: 'abc1234' };
    const report = { ...saveReport(), analysis_results: { ...accepted, run_record: runRecord } };
    const uploaded = reportFromWire(throughFile(report));
    expect(uploaded.analysis_results.run_record).toEqual(runRecord);
  });

  it('rejects a run record that is not an object', () => {
    const report = { ...saveReport(), analysis_results: { ...accepted, run_record: 'yesterday' } };
    expect(() => reportFromWire(throughFile(report))).toThrow(/run_record/);
  });
});
