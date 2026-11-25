/**
 * Tests for the failure and unvalidated-value UI, rendered into a real DOM node with React (no backend):
 * FailurePanel (a failed analysis or answer check: grouped causes, retry advice, Retry), UnvalidatedReview
 * (the note on a ROC-scored value, with no per-item accept), AcceptSectionButton (amber "Accept unvalidated
 * <section>" while any value is unvalidated, otherwise the normal Accept) and the helpers in utils/unvalidated.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import FailurePanel, { groupCauses } from './FailurePanel';
import UnvalidatedReview from './UnvalidatedReview';
import AcceptSectionButton from './AcceptSectionButton';
import type { AiFailure } from '../types/contracts';
import {
  acceptOpenUnvalidated, countOpenUnvalidated, isReworked, resolutionAfterEdit, UNVALIDATED_REVIEW_RATIONALE,
} from '../utils/unvalidated';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

let host: HTMLDivElement;
let root: Root;

beforeEach(() => {
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

const render = (node: React.ReactNode) => act(() => root.render(node));
const button = (text: string): HTMLButtonElement | undefined =>
  [...host.querySelectorAll('button')].find((b) => b.textContent?.trim() === text);

const FAILURE: AiFailure = {
  kind: 'content',
  summary: 'factor_tiering: checks failed',
  causes: [
    { stage: 'factor_tiering', code: 'checks_failed', kind: 'content', message: 'The AI response failed its evidence checks',
      items: ['Q1/F1', 'Q2/F1', 'Q3/F1', 'Q4/F1', 'Q5/F1', 'Q6/F1', 'Q7/F1', 'Q8/F1'] },
    { stage: 'provider_scoring', code: 'throttled', kind: 'transport', message: 'The AI service was busy (throttled) and did not respond' },
  ],
};

describe('FailurePanel', () => {
  it('lists each cause with its stage and items, the retry advice, and a Retry button', () => {
    const onRetry = vi.fn();
    render(<FailurePanel header="The analysis failed" failure={FAILURE} retryLabel="Retry analysis" onRetry={onRetry} />);
    const causes = [...host.querySelectorAll('[data-testid="failure-causes"] li')].map((li) => li.textContent);
    expect(causes[0]).toContain('Factor impacts:');
    expect(causes[0]).toContain('Q1/F1, Q2/F1, Q3/F1, Q4/F1, Q5/F1, Q6/F1 +2 more');
    expect(causes[1]).toContain('Gravity scores: The AI service was busy');
    expect(host.textContent).toContain('Retrying usually succeeds');
    act(() => button('Retry analysis')?.click());
    expect(onRetry).toHaveBeenCalledOnce();
  });

  it('merges the per-batch causes of one stage and code into one line', () => {
    const grouped = groupCauses([
      { stage: 'provider_scoring', code: 'invalid_request', kind: 'config', message: 'm', items: ['A/aws'] },
      { stage: 'factor_tiering', code: 'invalid_request', kind: 'config', message: 'm', items: ['A/F1'] },
      { stage: 'provider_scoring', code: 'invalid_request', kind: 'config', message: 'm', items: ['B/gcp', 'A/aws'] },
    ]);
    expect(grouped.map((c) => [c.stage, c.items])).toEqual([
      ['provider_scoring', ['A/aws', 'B/gcp']], ['factor_tiering', ['A/F1']],
    ]);
  });

  it('says retrying will not help for a configuration failure', () => {
    render(<FailurePanel header="x" failure={{ ...FAILURE, kind: 'config' }} retryLabel="Retry check" onRetry={() => {}} />);
    expect(host.textContent).toContain('retrying will not help');
  });
});

describe('UnvalidatedReview', () => {
  it('explains the value and offers no per-item accept', () => {
    render(<UnvalidatedReview thing="gravity score" resolution={undefined} />);
    expect(host.textContent).toContain('Not validated');
    expect(host.querySelectorAll('button')).toHaveLength(0);
  });

  it('shows how the value was resolved', () => {
    render(<UnvalidatedReview thing="gravity score" resolution="unvalidated" />);
    expect(host.textContent).toContain('Accepted unvalidated gravity score');
    act(() => root.render(<UnvalidatedReview thing="gravity score" resolution="override" />));
    expect(host.textContent).toContain('Your gravity score');
  });
});

describe('AcceptSectionButton', () => {
  const base = { accepted: false, section: 'factors', acceptedLabel: 'Factors accepted', disabled: false };

  it('is the amber "Accept unvalidated <section>" in the same place while any value is unvalidated', () => {
    const onAccept = vi.fn();
    render(<AcceptSectionButton {...base} openUnvalidated={2} onAccept={onAccept} />);
    expect(button('Accept factors')).toBeUndefined();
    const amber = button('Accept unvalidated factors');
    expect(amber?.closest('.accept-unvalidated')).not.toBeNull();
    act(() => amber?.click());
    expect(onAccept).toHaveBeenCalledTimes(1);
  });

  it('is the normal "Accept <section>" once none are unvalidated', () => {
    render(<AcceptSectionButton {...base} openUnvalidated={0} onAccept={() => {}} />);
    expect(button('Accept factors')?.closest('.accept-unvalidated')).toBeNull();
    expect(button('Accept unvalidated factors')).toBeUndefined();
  });

  it('shows the accepted label once accepted', () => {
    render(<AcceptSectionButton {...base} accepted openUnvalidated={0} onAccept={() => {}} />);
    expect(button('Factors accepted')).toBeDefined();
  });
});

describe('unvalidated helpers', () => {
  it('a value is reworked when its score OR its rationale changes', () => {
    expect(isReworked(true, UNVALIDATED_REVIEW_RATIONALE)).toBe(true);
    expect(isReworked(false, 'Only 8TB, refreshed weekly')).toBe(true);
    expect(isReworked(false, UNVALIDATED_REVIEW_RATIONALE)).toBe(false);
    expect(isReworked(false, '  ')).toBe(false);
  });

  it('an edit resolves an unvalidated value as the user\'s own, and an edit back re-opens it', () => {
    expect(resolutionAfterEdit(true, true, UNVALIDATED_REVIEW_RATIONALE)).toBe('override');
    expect(resolutionAfterEdit(true, false, 'mine')).toBe('override');
    expect(resolutionAfterEdit(true, false, UNVALIDATED_REVIEW_RATIONALE)).toBeUndefined();
    expect(resolutionAfterEdit(false, true, 'mine')).toBeUndefined();
  });

  it('accepting a section accepts every open value as it is, and only those', () => {
    type E = { unvalidated?: boolean; resolution?: 'unvalidated' | 'override'; rationale?: string; value?: number; linked?: boolean };
    const edits: Record<string, E> = {
      a: { unvalidated: true, rationale: UNVALIDATED_REVIEW_RATIONALE, value: 4 },
      b: { unvalidated: true, resolution: 'override' as const, value: 7 },
      c: { value: 5 },
      d: { unvalidated: true, linked: false },
    };
    const out = acceptOpenUnvalidated(edits, (e) => e.linked !== false);
    expect(out.a).toEqual({ unvalidated: true, rationale: UNVALIDATED_REVIEW_RATIONALE, value: 4, resolution: 'unvalidated' });
    expect(out.b.resolution).toBe('override');
    expect(out.c).toEqual({ value: 5 });
    expect(out.d).toEqual({ unvalidated: true, linked: false });
    expect(countOpenUnvalidated(out)).toBe(1); // d is outside the section (an unlinked requirement link), so it stays open
  });

  it('counts only unresolved unvalidated values', () => {
    expect(countOpenUnvalidated({
      a: { unvalidated: true }, b: { unvalidated: true, resolution: 'unvalidated' }, c: {}, d: { unvalidated: true, resolution: 'override' },
    })).toBe(1);
  });
});
