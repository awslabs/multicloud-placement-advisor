/**
 * Provider ids and the duplicate check for a provider name typed with "Other" on Workload Context.
 *
 * Every provider is identified by its id, built from its name by providerIdFromName. checkProviderName compares
 * a typed name with the providers already offered (the configured list and any names added earlier):
 * - "duplicate": the name produces an id that is already in use. The name cannot be used.
 * - "similar": the name resembles one or more providers (same letters, a shared word, an acronym, a one-letter
 *   typo, or one name inside the other). The name can be used once the user confirms it is a different provider.
 * - "unique": no rule matches.
 * - "invalid": the name is too long or has no letters or digits. "empty": nothing is typed yet.
 */

/** A provider the typed name is compared with: its id and the name shown for it. */
export interface KnownProvider {
  id: string;
  name: string;
}

export type ProviderNameCheck =
  | { status: 'empty' }
  | { status: 'invalid'; message: string }
  | { status: 'duplicate'; id: string; owner: KnownProvider; message: string }
  | { status: 'similar'; id: string; matches: KnownProvider[]; message: string }
  | { status: 'unique'; id: string };

/** Longest provider name accepted (matches the backend's MAX_TARGET_PROVIDER_NAME_LENGTH). */
export const MAX_PROVIDER_NAME_LENGTH = 80;
/** Longest provider id accepted (matches the providers.json id rule). */
export const MAX_PROVIDER_ID_LENGTH = 64;
const PROVIDER_ID_PATTERN = /^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$/;

/** Words too common in provider names to suggest a match on their own (the shared-word rule skips them). */
export const COMMON_PROVIDER_WORDS: ReadonlySet<string> = new Set([
  'cloud', 'platform', 'services', 'compute', 'online', 'inc', 'ltd', 'the', 'and', 'of',
]);
/** Shortest word the shared-word rule compares ("on" in On-Premises matches nothing on its own). */
const MIN_SHARED_WORD_LENGTH = 3;
/** Shortest name the typo rule compares: below this, one letter apart is too likely to be chance. */
const MIN_TYPO_LENGTH = 5;
/** Shortest name the contains rule looks for inside another. */
const MIN_CONTAINED_LENGTH = 3;
/** Fewest letters an acronym has to have. */
const MIN_ACRONYM_LENGTH = 2;

/**
 * The provider id for a provider name: lower case, every run of characters other than letters and digits
 * replaced by one hyphen, hyphens trimmed from both ends. "Oracle Cloud" gives "oracle-cloud" and
 * "DigitalOcean" gives "digitalocean".
 *
 * @param name - The provider name, typed or configured.
 * @returns The id, or '' when the name has no letters or digits.
 */
export const providerIdFromName = (name: string): string =>
  name.trim().toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');

/** The name with everything except letters and digits removed, in lower case ("Digital Ocean" gives "digitalocean"). */
const lettersOf = (value: string): string => value.toLowerCase().replace(/[^a-z0-9]/g, '');

/** The words of a name, in lower case, split at every character other than a letter or digit. */
const wordsOf = (value: string): string[] => value.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);

/** The words of a name the shared-word rule compares: common words and very short words left out. */
const distinctiveWordsOf = (value: string): string[] =>
  wordsOf(value).filter(word => word.length >= MIN_SHARED_WORD_LENGTH && !COMMON_PROVIDER_WORDS.has(word));

/** The first letter of every word, when the name has two or more words; '' otherwise. */
const acronymOf = (value: string): string => {
  const words = wordsOf(value);
  return words.length >= 2 ? words.map(word => word[0]).join('') : '';
};

/**
 * Whether two strings are exactly one edit apart: one letter added, removed or changed, or two neighbouring
 * letters swapped.
 */
export const isOneEditApart = (a: string, b: string): boolean => {
  if (a === b || Math.abs(a.length - b.length) > 1) return false;
  if (a.length === b.length) {
    const diffs = [...a].flatMap((char, i) => (char === b[i] ? [] : [i]));
    if (diffs.length === 1) return true;
    return diffs.length === 2 && diffs[1] === diffs[0] + 1 && a[diffs[0]] === b[diffs[1]] && a[diffs[1]] === b[diffs[0]];
  }
  const [shorter, longer] = a.length < b.length ? [a, b] : [b, a];
  for (let i = 0; i < longer.length; i += 1) {
    if (longer.slice(0, i) + longer.slice(i + 1) === shorter) return true;
  }
  return false;
};

/** The forms of a known provider the rules compare: its name and its id, as letters only. */
const lettersForms = (provider: KnownProvider): string[] =>
  [...new Set([lettersOf(provider.name), lettersOf(provider.id)].filter(Boolean))];

/** Rule 1: the typed name and a provider's name or id have the same letters and digits ("Digital Ocean" and "DigitalOcean"). */
const sameLetters = (typed: string, provider: KnownProvider): boolean =>
  lettersForms(provider).includes(lettersOf(typed));

/** Rule 2: the typed name shares a distinctive word with the provider's name or id ("Oracle Cloud" and "Oracle Linux"). */
const sharesWord = (typed: string, provider: KnownProvider): boolean => {
  const theirs = new Set([...distinctiveWordsOf(provider.name), ...distinctiveWordsOf(provider.id)]);
  return distinctiveWordsOf(typed).some(word => theirs.has(word));
};

/** Rule 3: the first letters of the typed name's words spell the provider's name or id ("Oracle Cloud Infrastructure" and
 *  "oci"), or the typed name spells the first letters of the provider's name. */
const matchesAcronym = (typed: string, provider: KnownProvider): boolean => {
  const typedAcronym = acronymOf(typed);
  if (typedAcronym.length >= MIN_ACRONYM_LENGTH && lettersForms(provider).includes(typedAcronym)) return true;
  const theirAcronym = acronymOf(provider.name);
  return theirAcronym.length >= MIN_ACRONYM_LENGTH && lettersOf(typed) === theirAcronym;
};

/** Rule 4: the typed name is one edit from the provider's name or id, for names of at least five letters. */
const isTypo = (typed: string, provider: KnownProvider): boolean => {
  const letters = lettersOf(typed);
  return letters.length >= MIN_TYPO_LENGTH && lettersForms(provider)
    .some(form => form.length >= MIN_TYPO_LENGTH && isOneEditApart(letters, form));
};

/** Rule 5: one name is inside the other, for names of at least three letters. */
const contains = (typed: string, provider: KnownProvider): boolean => {
  const letters = lettersOf(typed);
  return lettersForms(provider).some(form =>
    (form.length >= MIN_CONTAINED_LENGTH && letters.includes(form))
    || (letters.length >= MIN_CONTAINED_LENGTH && form.includes(letters)));
};

/** The five rules that make a typed name "similar" to a provider. One match is enough. */
const SIMILARITY_RULES = [sameLetters, sharesWord, matchesAcronym, isTypo, contains];

/** "A", "A or B", "A, B or C". */
const joinWithOr = (names: string[]): string =>
  names.length <= 1 ? names.join('') : `${names.slice(0, -1).join(', ')} or ${names[names.length - 1]}`;

/** The error shown for a name whose id is already used by `owner`. */
const duplicateMessage = (typed: string, id: string, owner: KnownProvider): string =>
  `“${typed}” can't be added. This name produces the provider ID “${id}”, which ${owner.name} already uses. `
  + 'Each provider\'s scores and results are kept by its ID, so two providers with the same ID would share them '
  + `and the report would mix them up. If you meant ${owner.name}, cancel and select it from the list. If this is a `
  + 'different provider, change the name so it produces a different ID, for example by adding the region or product name.';

/** The warning shown for a name that resembles the providers in `matches`. */
const similarMessage = (typed: string, matches: KnownProvider[]): string =>
  `“${typed}” may be a duplicate of ${joinWithOr(matches.map(m => m.name))}. `
  + `Cancel and select ${matches.length === 1 ? 'it' : 'one'} from the list, change the name, or confirm this is a different provider.`;

/**
 * Check a typed provider name against the providers already offered.
 *
 * @param typed - The name typed.
 * @param known - The configured providers and any typed providers added earlier.
 * @returns The outcome, with the message to show for "invalid", "duplicate" and "similar".
 */
export const checkProviderName = (typed: string, known: KnownProvider[]): ProviderNameCheck => {
  const name = typed.trim();
  if (!name) return { status: 'empty' };
  if (name.length > MAX_PROVIDER_NAME_LENGTH) {
    return { status: 'invalid', message: `Provider names must be ${MAX_PROVIDER_NAME_LENGTH} characters or fewer.` };
  }
  const id = providerIdFromName(name);
  if (!id || id.length > MAX_PROVIDER_ID_LENGTH || !PROVIDER_ID_PATTERN.test(id)) {
    return { status: 'invalid', message: 'Use a provider name containing letters or numbers.' };
  }
  const owner = known.find(provider => provider.id === id);
  if (owner) return { status: 'duplicate', id, owner, message: duplicateMessage(name, id, owner) };
  const matches = known.filter(provider => SIMILARITY_RULES.some(rule => rule(name, provider)));
  if (matches.length > 0) return { status: 'similar', id, matches, message: similarMessage(name, matches) };
  return { status: 'unique', id };
};
