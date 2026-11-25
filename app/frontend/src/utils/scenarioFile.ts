/* Saving files from the browser: the scenario file built from the session (buildScenarioFromSession), browser
   downloads of a blob or JSON object, and the dated scenario filename. */

import type {
  DriverPriorities,
  QuestionCompletion,
  ReviewEditsWire,
  ScenarioFileWire,
  StoredAnswer,
  WorkloadInfo,
} from '../types/contracts';
import { questionResponsesFromStored, workloadContextToWire } from './adapters';
import { readSessionJson } from './session';

/**
 * Build the scenario file from the current session. Both "Save Scenario" on Results and "Save Scenario" on the
 * Assessment page use it, so a save is identical wherever it is triggered. It includes the user's Review & Adjust
 * overrides and the per-question completion map when present, so a partial assessment round-trips its progress.
 * Results also builds its downloaded report on it.
 */
export const buildScenarioFromSession = (): ScenarioFileWire => {
  // Workload Context saves both before any page that offers Save Scenario: nothing is made up without them.
  const workloadInfo = readSessionJson<WorkloadInfo>('workloadInfo');
  const priorities = readSessionJson<DriverPriorities>('driverPriorities');
  if (!workloadInfo || !priorities) throw new Error('This session has no workload to save.');
  const answers = readSessionJson<Record<string, StoredAnswer>>('answers') ?? {};
  const reviewEdits = readSessionJson<ReviewEditsWire>('reviewEdits');
  const questionCompletion = readSessionJson<Record<string, QuestionCompletion>>('questionCompletion');
  return {
    workload_context: workloadContextToWire(workloadInfo),
    question_responses: questionResponsesFromStored(answers),
    driver_priorities: priorities,
    ...(reviewEdits ? { review_edits: reviewEdits } : {}),
    ...(questionCompletion && Object.keys(questionCompletion).length > 0
      ? { question_completion: questionCompletion }
      : {}),
  };
};

/** Trigger a browser download of a file's bytes. */
export const downloadBlob = (blob: Blob, filename: string): void => {
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement('a');
  anchor.href = url;
  anchor.download = filename;
  document.body.appendChild(anchor);
  anchor.click();
  document.body.removeChild(anchor);
  URL.revokeObjectURL(url);
};

/** Trigger a browser download of a JSON object. */
export const downloadJson = (data: object, filename: string): void => {
  downloadBlob(new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' }), filename);
};

/** Build a dated scenario filename from the workload name. */
export const scenarioFilename = (workloadName: string): string => {
  const date = new Date().toISOString().split('T')[0];
  const name = workloadName.toLowerCase().replace(/\s+/g, '-') || 'unnamed';
  return `scenario-${name}-${date}.json`;
};
