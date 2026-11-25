/* The readiness breakdown's question map: a question with no factor to move shows an inactive "—" chip, and
   opening the breakdown never looks up tier bands for a factor the question does not have. */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';

import FlowDiagram from './FlowDiagram';
import { ThemeProvider } from '../ThemeContext';
import { MODEL_CONFIGURATION } from '../utils/__fixtures__/modelConfiguration';
import accepted from '../utils/__fixtures__/accepted-response.json';
import type { AnalysisResponse } from '../types';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

// An accepted result with one answered question that moves no factor (no linked or neutral factors).
const RESULT = {
  ...accepted,
  model_configuration: MODEL_CONFIGURATION,
  question_impacts: {
    WCQ001: { text: 'Compute dependencies?', short_label: 'Compute', answer: false, category: 'Workload Context',
      decision_type: '', linked_factors: [], neutral_factors: [], impact_rationales: {} },
  },
} as unknown as AnalysisResponse;

let host: HTMLDivElement;
let root: Root;
beforeEach(() => {
  sessionStorage.clear();
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
});

describe('question map', () => {
  it('shows a question that moves no factor as an inactive chip when the breakdown opens', () => {
    act(() => root.render(<MemoryRouter><ThemeProvider><FlowDiagram results={RESULT} /></ThemeProvider></MemoryRouter>));
    const tile = host.querySelector('[role="button"]') as HTMLElement;
    act(() => tile.click());
    const chip = Array.from(host.querySelectorAll('.heatmap-chip--inactive')).find((el) => el.textContent?.includes('Compute'));
    expect(chip).toBeDefined();
  });
});
