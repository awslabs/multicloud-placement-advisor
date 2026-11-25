/**
 * Tests that the InfoTip popover is drawn at the top of the page (a portal), not inside the label it sits
 * in, so a label styled with opacity does not fade the popover. Renders into a real DOM node; no backend.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import InfoTip from './InfoTip';
import { ThemeProvider } from '../ThemeContext';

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

describe('InfoTip', () => {
  it('opens its popover outside a faded label', () => {
    act(() => root.render(
      <ThemeProvider>
        <div data-testid="label" style={{ opacity: 0.7 }}>Firm Lead Threshold <InfoTip>Explanation text</InfoTip></div>
      </ThemeProvider>,
    ));
    const label = host.querySelector('[data-testid="label"]') as HTMLElement;
    const trigger = label.querySelector('[data-infotip="true"]') as HTMLElement;
    act(() => trigger.click());
    const shown = [...document.body.querySelectorAll('div')].find(d => d.textContent === 'Explanation text');
    expect(shown).toBeDefined();
    expect(label.contains(shown!)).toBe(false);
  });
});
