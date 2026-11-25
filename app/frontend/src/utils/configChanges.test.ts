/**
 * Tests for the one-line wording of a saved change the server removed on opening Configure Model.
 */
import { describe, expect, it } from 'vitest';
import { describeRemovedChange } from './configChanges';

describe('describeRemovedChange', () => {
  it('names the file, the path with item ids, what it did, when and by whom', () => {
    expect(describeRemovedChange({
      document: 'drivers.json', path: ['drivers', { id: 'DRV009' }, 'description'], op: 'set',
      value: 'x', changed_at: '2026-11-20T10:00:00Z', changed_by: 'admin',
    })).toBe('drivers.json › drivers › DRV009 › description: changed on 2026-11-20 by admin');
  });

  it('names the item an add added, and leaves out a missing date and author', () => {
    expect(describeRemovedChange({ document: 'factors.json', path: ['factors'], op: 'add', value: { id: 'F099' } }))
      .toBe('factors.json › factors: added F099');
  });
});
