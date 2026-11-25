/**
 * Tests for ProgressBar, rendered into a real DOM node with React: one cell per question with the heatmap
 * class for its status; status also given by symbol and aria-label (not colour alone); the current cell
 * outlined and aria-current; a click jumps to the question; per-section answered counts and status totals.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import ProgressBar from './ProgressBar';
import type { Question } from '../types';
import type { QuestionCompletion } from '../types/contracts';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

// Each question carries its configured category and, for a decision-point question, its group (the
// decisionPointQuestions list it sits in), which decide its section.
const q = (id: string, shortLabel: string, group?: string): Question => ({
  id, text: `${shortLabel}?`, shortLabel,
  category: group ? 'decision_point' : 'workload_context', ...(group ? { group } : {}),
} as Question);
const QUESTIONS = [q('WCQ001', 'GPU tie'), q('WCQ002', 'Licensing'), q('DPQ_G001', 'Data volume', 'gravity'),
  q('DPQ_O001', 'Skills', 'organizational')];
const COMPLETION: Record<string, QuestionCompletion> = { WCQ001: 'validated', WCQ002: 'skipped' };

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

const render = (currentIndex: number, onSelect = vi.fn()) => {
  act(() => root.render(
    <ProgressBar questions={QUESTIONS} currentIndex={currentIndex} completion={COMPLETION} onSelect={onSelect} />,
  ));
  return { cells: Array.from(host.querySelectorAll<HTMLButtonElement>('button')), onSelect };
};

describe('ProgressBar', () => {
  it('renders one cell per question with the heatmap class, symbol and label for its status', () => {
    const { cells } = render(2);
    expect(cells).toHaveLength(4);
    expect(cells[0].className).toContain('heatmap-chip--positive');
    expect(cells[0].textContent).toBe('✓');
    expect(cells[0].getAttribute('aria-label')).toBe('WCQ001 — GPU tie: validated');
    expect(cells[1].className).toContain('heatmap-chip--slight-negative');
    expect(cells[1].textContent).toBe('!');
    expect(cells[3].className).toContain('heatmap-chip--inactive');
    expect(cells[3].getAttribute('aria-label')).toBe('DPQ_O001 — Skills: not answered');
  });

  it('outlines the current question and marks it aria-current', () => {
    const { cells } = render(2);
    expect(cells[2].className).toContain('heatmap-chip--selected');
    expect(cells[2].getAttribute('aria-current')).toBe('step');
    expect(cells.filter((c) => c.className.includes('heatmap-chip--selected'))).toHaveLength(1);
  });

  it('jumps to a question when its cell is clicked', () => {
    const { cells, onSelect } = render(0);
    act(() => cells[3].click());
    expect(onSelect).toHaveBeenCalledWith(3);
  });

  it('shows where you are, per-category answered counts and the status totals', () => {
    render(2);
    const text = host.textContent ?? '';
    expect(text).toContain('Question 3 of 4 — Gravity: Data volume');
    expect(text).toContain('Workload Context 2/2');
    expect(text).toContain('Gravity 0/1');
    expect(text).toContain('1 validated');
    expect(text).toContain('1 continued without validation');
    expect(text).toContain('2 not answered');
  });
});
