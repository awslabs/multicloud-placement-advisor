/**
 * Generate PDF Report: one click posts the saved report to the server, shows "Generating…" while it renders,
 * then saves the PDF; a failure shows the server's message. downloadAuditPdf and downloadBlob are mocked, so
 * no request is sent and no file is written.
 */
import { act } from 'react';
import { createRoot, type Root } from 'react-dom/client';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const downloadAuditPdf = vi.fn();
vi.mock('../api/client', async (importOriginal) => ({
  ...(await importOriginal<typeof import('../api/client')>()),
  downloadAuditPdf: (...args: unknown[]) => downloadAuditPdf(...args),
}));
const downloadBlob = vi.fn();
vi.mock('../utils/scenarioFile', async (importOriginal) => ({
  ...(await importOriginal<typeof import('../utils/scenarioFile')>()),
  downloadBlob: (...args: unknown[]) => downloadBlob(...args),
}));

import Results from './Results';
import { ThemeProvider } from '../ThemeContext';
import { MODEL_CONFIGURATION } from '../utils/__fixtures__/modelConfiguration';
import accepted from '../utils/__fixtures__/accepted-response.json';

(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

/** A real accepted result (utils/__fixtures__/accepted-response.json) with the configuration it carries. */
const RESULT = { ...accepted, model_configuration: MODEL_CONFIGURATION };
const WORKLOAD = { name: 'Payments Core', description: 'Card payments', currentProvider: 'aws',
  targetPlatforms: ['azure', 'gcp'], providerLabels: { aws: 'AWS', azure: 'Azure', gcp: 'GCP' }, operatingModel: 'single' };

let host: HTMLDivElement;
let root: Root;

const pdfButton = () => [...host.querySelectorAll('button')].find(b => /Generate PDF Report|Generating…/.test(b.textContent ?? ''));

beforeEach(() => {
  sessionStorage.clear();
  sessionStorage.setItem('analysisResults', JSON.stringify(RESULT));
  sessionStorage.setItem('workloadInfo', JSON.stringify(WORKLOAD));
  sessionStorage.setItem('driverPriorities', JSON.stringify({ DRV001: 3, DRV002: 3, DRV003: 3, DRV004: 3, DRV005: 3 }));
  sessionStorage.setItem('answers', JSON.stringify({}));
  downloadAuditPdf.mockReset();
  downloadBlob.mockReset();
  host = document.createElement('div');
  document.body.appendChild(host);
  root = createRoot(host);
  act(() => root.render(<MemoryRouter><ThemeProvider><Results /></ThemeProvider></MemoryRouter>));
});
afterEach(() => {
  act(() => root.unmount());
  host.remove();
  sessionStorage.clear();
});

describe('Generate PDF Report', () => {
  it('posts the saved report, shows Generating… while it renders, then saves the PDF', async () => {
    let finish: (blob: Blob) => void = () => undefined;
    downloadAuditPdf.mockReturnValue(new Promise<Blob>(resolve => { finish = resolve; }));
    await act(async () => pdfButton()!.click());
    expect(pdfButton()!.textContent).toContain('Generating…');
    const [report] = downloadAuditPdf.mock.calls[0] as [Record<string, unknown>];
    expect(report.report_version).toBe('1.0');
    expect(report.analysis_results).toMatchObject({ stage: 'accepted', overall_score: accepted.overall_score });
    expect((report.workload_context as { name: string }).name).toBe('Payments Core');
    const pdf = new Blob(['%PDF-1.7'], { type: 'application/pdf' });
    await act(async () => finish(pdf));
    expect(downloadBlob).toHaveBeenCalledTimes(1);
    const [blob, filename] = downloadBlob.mock.calls[0] as [Blob, string];
    expect(blob).toBe(pdf);
    expect(filename).toMatch(/^audit-report-payments-core-\d{4}-\d{2}-\d{2}\.pdf$/);
    expect(pdfButton()!.textContent).toContain('Generate PDF Report');
  });

  it("shows the server's message when the PDF cannot be generated", async () => {
    downloadAuditPdf.mockRejectedValue(new Error('The PDF renderer is not available'));
    await act(async () => pdfButton()!.click());
    expect(host.textContent).toContain('The PDF report could not be generated');
    expect(host.textContent).toContain('The PDF renderer is not available');
    expect(downloadBlob).not.toHaveBeenCalled();
  });
});
