import { describe, expect, it } from 'vitest';
import { activatedRequirements } from './requirements';

describe('activatedRequirements', () => {
  it('drops the not-activated requirements an accepted result lists', () => {
    const rows = [{ requirement_id: 'REQ001', applicable: true }, { requirement_id: 'REQ002', applicable: false }];
    expect(activatedRequirements(rows).map((r) => r.requirement_id)).toEqual(['REQ001']);
  });

  it('is empty for a result with no requirement rows', () => {
    expect(activatedRequirements(undefined)).toEqual([]);
  });
});
