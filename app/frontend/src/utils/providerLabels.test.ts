/**
 * Tests that the provider names typed in Workload Context are kept end to end: the scenario and request wire
 * carries a name for every selected provider as provider_labels, and the question card shows those names but
 * answers under each provider's id. A current provider of "none" is never offered.
 */
import { describe, expect, it } from 'vitest';
import { providerLabelsFor, resolveProviderLabel, workloadContextFromWire, workloadContextToWire } from './adapters';
import { offeredProviders, toProviderAnswers } from '../components/InteractiveQuestionCard';
import type { WorkloadInfo } from '../types/contracts';

const LABELS = { aws: 'AWS', 'my-cloud': 'My Cloud', 'oracle-cloud': 'Oracle Cloud' };
const workload: WorkloadInfo = {
  name: 'w', description: 'd', currentProvider: 'oracle-cloud', targetPlatforms: ['aws', 'my-cloud'],
  providerLabels: LABELS, operatingModel: 'distributed',
};

describe('provider labels on the wire', () => {
  it('round-trips every provider name through a scenario file', () => {
    const wire = workloadContextToWire(workload);
    expect(wire.provider_labels).toEqual(LABELS);
    const back = workloadContextFromWire(JSON.parse(JSON.stringify(wire)), { strictTargets: true });
    expect(back.providerLabels).toEqual(LABELS);
    expect(resolveProviderLabel('oracle-cloud', back.providerLabels)).toBe('Oracle Cloud');
  });

  it('refuses a workload with a selected provider that has no name', () => {
    expect(() => workloadContextToWire({ ...workload, providerLabels: { aws: 'AWS', 'my-cloud': 'My Cloud' } }))
      .toThrow('provider_labels has no name for: oracle-cloud.');
    const wire = { ...workloadContextToWire(workload), provider_labels: { aws: 'AWS' } };
    expect(() => workloadContextFromWire(wire, { strictTargets: true }))
      .toThrow('provider_labels has no name for: my-cloud, oracle-cloud.');
  });

  it('drops names for providers not in the workload', () => {
    expect(providerLabelsFor({ gcp: 'Google', 'my-cloud': ' My Cloud ' }, ['aws', 'my-cloud'], 'azure'))
      .toEqual({ 'my-cloud': 'My Cloud' });
  });

  it('keeps a name for every selected provider, the current provider included', () => {
    expect(providerLabelsFor({ aws: 'Amazon Web Services', 'on-premises': 'On-Premises', gcp: 'Google' },
      ['aws', 'azure'], 'on-premises'))
      .toEqual({ aws: 'Amazon Web Services', 'on-premises': 'On-Premises' });
  });
});

describe('question card providers', () => {
  it('offers the typed current provider by its name and answers under its id', () => {
    const offered = offeredProviders(workload, true);
    expect(Object.keys(offered)).toEqual(['AWS', 'My Cloud', 'Oracle Cloud (current)']);
    const answers = toProviderAnswers(['Oracle Cloud (current)', 'My Cloud'],
      { 'Oracle Cloud (current)': 'three-year commitment', 'My Cloud': 'some text' }, offered);
    expect(answers).toEqual({ 'oracle-cloud': 'three-year commitment', 'my-cloud': 'some text' });
  });

  it('offers the current provider only on a leaving-cost question and never when there is none', () => {
    expect(Object.keys(offeredProviders(workload, false))).toEqual(['AWS', 'My Cloud']);
    expect(Object.keys(offeredProviders({ ...workload, currentProvider: 'none' }, true))).toEqual(['AWS', 'My Cloud']);
  });
});
