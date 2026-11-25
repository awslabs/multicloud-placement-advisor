/**
 * Wording for the administrator changes the server removes when Configure Model opens (`pruneConfigOverrides`).
 */
import type { RemovedConfigChange } from '../api/client';

const OP_WORDS: Record<RemovedConfigChange['op'], string> = { set: 'changed', remove: 'removed', add: 'added' };

/** Describe a removed change in one line: the file and path, what it did, and when and by whom it was made. */
export const describeRemovedChange = (change: RemovedConfigChange): string => {
  const where = [change.document, ...change.path.map(p => (typeof p === 'string' ? p : p.id))].join(' › ');
  const what = OP_WORDS[change.op] ?? change.op;
  const added = change.op === 'add' && change.value && typeof change.value === 'object' && 'id' in change.value
    ? ` ${String((change.value as { id: unknown }).id)}` : '';
  const when = change.changed_at ? ` on ${change.changed_at.slice(0, 10)}` : '';
  const who = change.changed_by ? ` by ${change.changed_by}` : '';
  return `${where}: ${what}${added}${when}${who}`;
};
