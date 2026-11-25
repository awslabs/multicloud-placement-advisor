/* Tests the factor link status and its sentence for each contribution source, for a question configured as neutral
   for the answer given, and for a question that is not mapped to the factor. */
import { describe, expect, it } from 'vitest';
import { linkAssessment } from './linkAssessment';

const base = { factorName: 'Multicloud Skills', questionId: 'WCQ009', answeredYes: true };

describe('linkAssessment (the link status shown above the tiers)', () => {
  it('a question the configuration does not map to the factor is not a candidate, added in Model Configuration', () => {
    const v = linkAssessment({ ...base, contribution: undefined });
    expect(v.status).toBe('not_a_candidate');
    expect(v.detail).toContain('not mapped to Multicloud Skills');
    expect(v.detail).toContain('Model Configuration → Questions → WCQ009 and add Multicloud Skills');
  });

  it('a question mapped to the factor but neutral for the answer given is Neutral, with where to set an impact', () => {
    const no = linkAssessment({ ...base, answeredYes: false, configuredNeutral: true, contribution: undefined });
    expect(no.status).toBe('neutral');
    expect(no.label).toBe('Neutral');
    expect(no.detail).toContain('configured as neutral for Multicloud Skills when answered No');
    expect(no.detail).toContain('Model Configuration → Questions → WCQ009, select Multicloud Skills and set an impact for No');
    const yes = linkAssessment({ ...base, configuredNeutral: true, contribution: undefined });
    expect(yes.detail).toContain('when answered Yes');
    expect(yes.detail).toContain('set an impact for Yes');
  });

  it("a candidate the analysis did not link shows the analysis' reason and how to link it", () => {
    const v = linkAssessment({ ...base, contribution: { source: 'not_linked', value: 0, aiRationale: 'No team-expertise facts are stated.' } });
    expect(v.status).toBe('not_linked');
    expect(v.detail).toContain('No team-expertise facts are stated.');
    expect(v.detail).toContain('Link it to choose a tier and write your own rationale');
  });

  it('a not-linked candidate with no stored reason still says it was judged not linked', () => {
    const v = linkAssessment({ ...base, contribution: { source: 'not_linked', value: 0 } });
    expect(v.detail).toContain('judged this answer not linked to Multicloud Skills');
  });

  it("a linked pair shows the analysis' reason for linking it, else says it linked it", () => {
    expect(linkAssessment({ ...base, contribution: { source: 'ai', value: 6, linkRationale: ' The service must move. ' } }))
      .toMatchObject({ status: 'linked', label: 'Linked', detail: 'The service must move.' });
    expect(linkAssessment({ ...base, contribution: { source: 'ai', value: 6 } }).detail).toBe('The analysis linked this answer to Multicloud Skills.');
  });

  it('values not judged by the analysis say where they come from', () => {
    expect(linkAssessment({ ...base, contribution: { source: 'tier_max_no', value: 10 } }).status).toBe('by_rule');
    expect(linkAssessment({ ...base, contribution: { source: 'roc_unvalidated', value: 4 } }).status).toBe('unvalidated');
    expect(linkAssessment({ ...base, contribution: { source: 'user', value: 5 } }).status).toBe('by_user');
  });
});
