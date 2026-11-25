/* Provider display names for the current assessment, read from the session's Workload Context. */

import type { WorkloadInfo } from '../types/contracts';
import { resolveProviderLabel } from './adapters';
import { readSessionJson } from './session';

/**
 * Display name for a provider id in the current assessment: the name the user typed for a custom
 * target or custom current provider (Workload Context, kept in workloadInfo.providerLabels), else
 * the built-in name.
 *
 * @param provider - Provider id (e.g. "aws", "my-cloud", "other").
 * @returns The name to show.
 */
export const displayProviderName = (provider: string): string =>
  resolveProviderLabel(provider, readSessionJson<WorkloadInfo>('workloadInfo')?.providerLabels);
