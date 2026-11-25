/**
 * A question's type and section come from the questions configuration, never from its id:
 * - type: its `category` (`workload_context` or `decision_point`), which config validation keeps in step with
 *   the list it sits in (`workloadContextQuestions` or a `decisionPointQuestions` list);
 * - section: "workload" for a workload question, else the `decisionPointQuestions` list it sits in (its
 *   `group`, added when the questions are loaded; a result's question_impacts carry it as `decision_type`).
 * Sections are listed in configured order. Code that has only a question id reads the index remembered when
 * the questions were loaded (rememberQuestionIndex).
 */

/** The section key of the workload (Workload Context) questions. */
export const WORKLOAD_SECTION = 'workload';
const DECISION_CATEGORY = 'decision_point';
const INDEX_KEY = 'questionIndex';

/** A question section: its key and display label. */
export interface QuestionSection { key: string; label: string }

/** What a question carries for its type and section (a config question, or a result's question_impacts entry). */
export interface SectionedQuestion {
  id: string;
  category?: string;
  /** The decisionPointQuestions list (config question). */
  group?: string;
  /** The same, as a result's question_impacts carries it. */
  decision_type?: string;
}

/** True for a decision (provider) question: its configured category. */
export const isDecisionQuestion = (q: Pick<SectionedQuestion, 'category'>): boolean => q.category === DECISION_CATEGORY;

/** The section key of a question: "workload", or the decisionPointQuestions list it sits in. */
export const sectionKeyOf = (q: SectionedQuestion): string =>
  isDecisionQuestion(q) ? (q.group || q.decision_type || '') : WORKLOAD_SECTION;

/** A section's label: "Workload Context", else the list name in title case ("organizational" -> "Organizational"). */
export const sectionLabel = (key: string): string =>
  key === WORKLOAD_SECTION ? 'Workload Context' : key ? key.charAt(0).toUpperCase() + key.slice(1) : 'Other';

/** The sections of a question list, in the order their first question appears (the configured order). */
export const sectionsOf = (questions: SectionedQuestion[]): QuestionSection[] => {
  const keys: string[] = [];
  for (const q of questions) {
    const key = sectionKeyOf(q);
    if (!keys.includes(key)) keys.push(key);
  }
  return keys.map((key) => ({ key, label: sectionLabel(key) }));
};

/** The questions of each section, in section order (empty sections are left out). */
export const groupBySection = <T extends SectionedQuestion>(questions: T[]): Array<QuestionSection & { items: T[] }> =>
  sectionsOf(questions).map((s) => ({ ...s, items: questions.filter((q) => sectionKeyOf(q) === s.key) }));

/** The questions.json document flattened, each decision question stamped with its list (`group`). */
export const flattenQuestionsDoc = <T extends Record<string, unknown>>(doc: {
  workloadContextQuestions?: unknown; decisionPointQuestions?: unknown;
} | null | undefined): T[] => {
  if (!doc) return [];
  const flat: T[] = [...(Array.isArray(doc.workloadContextQuestions) ? doc.workloadContextQuestions as T[] : [])];
  const groups = (doc.decisionPointQuestions ?? {}) as Record<string, unknown>;
  for (const [group, items] of Object.entries(groups)) {
    if (Array.isArray(items)) flat.push(...(items as T[]).map((q) => ({ ...q, group })));
  }
  return flat;
};

/* ---- id-only lookups: the index remembered when the questions were loaded ---- */

interface QuestionIndex { decision: string[]; section: Record<string, string>; order: string[] }

/** Remember each question's type and section (sessionStorage), for code that has only an id. */
export const rememberQuestionIndex = (questions: SectionedQuestion[]): void => {
  const index: QuestionIndex = {
    decision: questions.filter(isDecisionQuestion).map((q) => q.id),
    section: Object.fromEntries(questions.map((q) => [q.id, sectionKeyOf(q)])),
    order: sectionsOf(questions).map((s) => s.key),
  };
  sessionStorage.setItem(INDEX_KEY, JSON.stringify(index));
};

const rememberedIndex = (): QuestionIndex | null => {
  try {
    const raw = sessionStorage.getItem(INDEX_KEY);
    return raw ? (JSON.parse(raw) as QuestionIndex) : null;
  } catch {
    return null;
  }
};

/**
 * Whether a question id is a decision question, from the remembered index. Without one (the questions were
 * never loaded in this session), the answer's own shape says: per-provider text is a decision answer.
 */
export const isDecisionId = (questionId: string, answerShape?: { providerAnswers?: Record<string, string> | null }): boolean => {
  const index = rememberedIndex();
  if (index && index.section[questionId] !== undefined) return index.decision.includes(questionId);
  return Boolean(answerShape?.providerAnswers && Object.keys(answerShape.providerAnswers).length > 0);
};

/** The section key of a question id from the remembered index ("" when unknown). */
export const sectionKeyOfId = (questionId: string): string => rememberedIndex()?.section[questionId] ?? '';

/** The remembered sections in configured order (empty when the questions were never loaded). */
export const rememberedSections = (): QuestionSection[] =>
  (rememberedIndex()?.order ?? []).map((key) => ({ key, label: sectionLabel(key) }));
