/* Tests isUnlinkedContribution. */
import { describe, expect, it } from 'vitest';
import { isUnlinkedContribution, NOT_LINKED_SOURCE } from './unvalidated';

describe('isUnlinkedContribution', () => {
  it('is true only for a not-linked candidate the user has not linked', () => {
    expect(isUnlinkedContribution({ source: NOT_LINKED_SOURCE, value: 0 })).toBe(true);
    expect(isUnlinkedContribution({ source: NOT_LINKED_SOURCE, value: 4 })).toBe(false); // the user linked it
    expect(isUnlinkedContribution({ source: 'ai', value: 0 })).toBe(false);
    expect(isUnlinkedContribution(undefined)).toBe(false);
  });
});
