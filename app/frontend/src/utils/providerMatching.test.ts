/**
 * providerMatching: the provider id rule and the duplicate check for a typed ("Other") provider name, run against
 * the shipped provider list.
 */
import { describe, expect, it } from 'vitest';
import { checkProviderName, isOneEditApart, providerIdFromName, type KnownProvider } from './providerMatching';

const LISTED: KnownProvider[] = [
  { id: 'aws', name: 'AWS' },
  { id: 'azure', name: 'Azure' },
  { id: 'gcp', name: 'GCP' },
  { id: 'cloudflare', name: 'Cloudflare' },
  { id: 'coreweave', name: 'CoreWeave' },
  { id: 'crusoe', name: 'Crusoe' },
  { id: 'digitalocean', name: 'DigitalOcean' },
  { id: 'hetzner', name: 'Hetzner' },
  { id: 'on-premises', name: 'On-Premises' },
  { id: 'none', name: 'Not Deployed' },
];

const matchedNames = (typed: string, known = LISTED): string[] => {
  const result = checkProviderName(typed, known);
  return result.status === 'similar' ? result.matches.map(m => m.name) : [];
};

describe('providerIdFromName', () => {
  it.each([
    ['DigitalOcean', 'digitalocean'],
    ['CoreWeave', 'coreweave'],
    ['On-Premises', 'on-premises'],
    ['Oracle Cloud', 'oracle-cloud'],
    ['  Oracle   Cloud Infrastructure ', 'oracle-cloud-infrastructure'],
    ['IBM_Cloud (EU)', 'ibm-cloud-eu'],
    ['---', ''],
  ])('%s gives %s', (name, id) => {
    expect(providerIdFromName(name)).toBe(id);
  });
});

describe('checkProviderName: duplicate id', () => {
  it.each(['digitalocean', 'DigitalOcean', 'Hetzner', ' AWS ', 'on premises', 'ON_PREMISES', 'None'])(
    '%s is refused', typed => {
      expect(checkProviderName(typed, LISTED).status).toBe('duplicate');
    },
  );

  it('names the typed text, the id, the provider that owns it and the two ways out', () => {
    const result = checkProviderName('hetzner', LISTED);
    expect(result.status).toBe('duplicate');
    if (result.status !== 'duplicate') return;
    expect(result.owner).toEqual({ id: 'hetzner', name: 'Hetzner' });
    expect(result.message).toContain('“hetzner” can\'t be added');
    expect(result.message).toContain('provider ID “hetzner”, which Hetzner already uses');
    expect(result.message).toContain('two providers with the same ID would share them');
    expect(result.message).toContain('select it from the list');
    expect(result.message).toContain('change the name so it produces a different ID');
  });

  it('refuses a name already added earlier', () => {
    const known = [...LISTED, { id: 'oracle-cloud', name: 'Oracle Cloud' }];
    expect(checkProviderName('oracle cloud', known).status).toBe('duplicate');
  });
});

describe('checkProviderName: similar names', () => {
  it.each([
    // same letters
    ['Digital Ocean', ['DigitalOcean']],
    ['Core-Weave', ['CoreWeave']],
    ['OnPremises', ['On-Premises']],
    // shared word, common words skipped
    ['Hetzner Online', ['Hetzner']],
    ['Azure Stack', ['Azure']],
    // acronym (every word counts), and the reverse
    ['Amazon Web Services', ['AWS']],
    ['Google Cloud Platform', ['GCP']],
    ['OP', ['On-Premises']],
    // one letter apart
    ['Cloudfare', ['Cloudflare']],
    ['Hetzer', ['Hetzner']],
    ['Digtalocean', ['DigitalOcean']],
    ['Crsuoe', ['Crusoe']],
    // one name inside the other
    ['AzureStack', ['Azure']],
    ['AWSGovCloud', ['AWS']],
  ])('%s may be a duplicate of %j', (typed, expected) => {
    expect(matchedNames(typed)).toEqual(expected);
  });

  it('names every provider that matches', () => {
    const result = checkProviderName('Azure Hetzner', LISTED);
    expect(result.status).toBe('similar');
    if (result.status !== 'similar') return;
    expect(result.message).toBe(
      '“Azure Hetzner” may be a duplicate of Azure or Hetzner. '
      + 'Cancel and select one from the list, change the name, or confirm this is a different provider.',
    );
  });

  it('gives the id the name produces', () => {
    const result = checkProviderName('Digital Ocean', LISTED);
    expect(result.status === 'similar' && result.id).toBe('digital-ocean');
  });
});

describe('checkProviderName: unique names', () => {
  it.each(['Oracle Cloud', 'Oracle Cloud Infrastructure', 'IBM Cloud', 'OVHcloud', 'Scaleway', 'Linode', 'Vultr'])(
    '%s matches nothing', typed => {
      expect(checkProviderName(typed, LISTED)).toEqual({ status: 'unique', id: providerIdFromName(typed) });
    },
  );

  it('ignores common words on their own', () => {
    expect(checkProviderName('Platform Services', [{ id: 'acme-platform', name: 'Acme Platform' }]).status)
      .toBe('unique');
  });
});

describe('checkProviderName: unusable names', () => {
  it('is empty when nothing is typed', () => {
    expect(checkProviderName('   ', LISTED)).toEqual({ status: 'empty' });
  });

  it('refuses a name with no letters or digits', () => {
    expect(checkProviderName('***', LISTED).status).toBe('invalid');
  });

  it('refuses a name over 80 characters', () => {
    expect(checkProviderName('x'.repeat(81), LISTED).status).toBe('invalid');
  });
});

describe('isOneEditApart', () => {
  it.each([
    ['hetzner', 'hetzer', true],
    ['cloudflare', 'cloudfare', true],
    ['crusoe', 'crsuoe', true],
    ['crusoe', 'crusoa', true],
    ['crusoe', 'crusoe', false],
    ['crusoe', 'cruse', true],
    ['crusoe', 'cruxoa', false],
  ])('%s / %s: %s', (a, b, expected) => {
    expect(isOneEditApart(a as string, b as string)).toBe(expected);
  });
});
