/**
 * Assessment progress on pages/Assessment: one cell per question, grouped by section (utils/questionSections),
 * with a summary line above.
 *
 * Each cell uses the heatmap chip classes (green = validated, amber = continued without validation,
 * grey = not answered; the current question is outlined), so per-question status is visible at a glance.
 * Hovering shows the question's id, short label and status; a click jumps to it. Status is also given by a
 * symbol and an aria-label, never by colour alone.
 */
import type { FC } from 'react';
import * as awsui from '@cloudscape-design/design-tokens';
import type { Question } from '../types';
import type { QuestionCompletion } from '../types/contracts';
import { completionOf } from '../utils/assessmentCompletion';
import { groupBySection, sectionKeyOf, sectionLabel } from '../utils/questionSections';

interface ProgressBarProps {
  questions: Question[];
  currentIndex: number;
  completion: Record<string, QuestionCompletion>;
  onSelect: (index: number) => void;
}

interface StatusStyle {
  chip: string;
  symbol: string;
  label: string;
}

/** Chip class, symbol and label for each completion state. */
const STATUS: Record<QuestionCompletion, StatusStyle> = {
  validated: { chip: 'heatmap-chip--positive', symbol: '✓', label: 'validated' },
  skipped: { chip: 'heatmap-chip--slight-negative', symbol: '!', label: 'continued without validation' },
  not_answered: { chip: 'heatmap-chip--inactive', symbol: '', label: 'not answered' },
};

/** Minimum cell width, so a category wraps to its own line rather than shrinking cells to slivers. */
const MIN_CELL_PX = 14;
const CELL_HEIGHT_PX = 22;

const labelOf = (q: Question): string => q.shortLabel ?? q.text ?? q.id;

/** Header line: where you are, and the totals per status with their swatches. */
const Summary: FC<{ questions: Question[]; currentIndex: number; completion: ProgressBarProps['completion'] }> = (
  { questions, currentIndex, completion },
) => {
  const current = questions[currentIndex];
  const category = current ? sectionLabel(sectionKeyOf(current)) : undefined;
  const counts = (Object.keys(STATUS) as QuestionCompletion[]).map((state) => ({
    state, count: questions.filter((q) => completionOf(completion, q.id) === state).length,
  }));
  return (
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', gap: 16, flexWrap: 'wrap',
      marginBottom: 6, fontSize: awsui.fontSizeBodyS, color: awsui.colorTextBodyDefault }}>
      <span>
        Question {currentIndex + 1} of {questions.length}
        {category && <> — <strong>{category}</strong></>}
        {current && <span style={{ color: awsui.colorTextBodySecondary }}>: {labelOf(current)}</span>}
      </span>
      <span style={{ display: 'flex', gap: 12, flexWrap: 'wrap', color: awsui.colorTextBodySecondary }}>
        {counts.map(({ state, count }) => (
          <span key={state}>
            <span className={`heatmap-chip ${STATUS[state].chip}`} aria-hidden="true"
              style={{ padding: '0 5px', marginRight: 4, cursor: 'default' }}>{STATUS[state].symbol || '\u00a0'}</span>
            {count} {STATUS[state].label}
          </span>
        ))}
      </span>
    </div>
  );
};

/** The question progress bar; `onSelect` receives the clicked question's index in `questions`. */
const ProgressBar: FC<ProgressBarProps> = ({ questions, currentIndex, completion, onSelect }) => {
  const sections = groupBySection(questions);

  return (
    <nav aria-label="Question progress" style={{ marginBottom: 8 }}>
      <Summary questions={questions} currentIndex={currentIndex} completion={completion} />
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '6px 10px', width: '100%' }}>
        {sections.map((section) => {
          const answered = section.items.filter((q) => completionOf(completion, q.id) !== 'not_answered').length;
          const isCurrentSection = !!questions[currentIndex] && sectionKeyOf(questions[currentIndex]) === section.key;
          return (
            <div key={section.key} style={{ flex: `${section.items.length} 1 ${section.items.length * MIN_CELL_PX}px`, minWidth: 0 }}>
              <div style={{ display: 'flex', gap: 2 }}>
                {section.items.map((q) => {
                  const index = questions.findIndex((x) => x.id === q.id);
                  const status = STATUS[completionOf(completion, q.id)];
                  const isCurrent = index === currentIndex;
                  const name = `${q.id} — ${labelOf(q)}: ${status.label}${isCurrent ? ' (current question)' : ''}`;
                  return (
                    <button
                      key={q.id}
                      type="button"
                      className={`heatmap-chip ${status.chip}${isCurrent ? ' heatmap-chip--selected' : ''}`}
                      onClick={() => onSelect(index)}
                      title={name}
                      aria-label={name}
                      aria-current={isCurrent ? 'step' : undefined}
                      style={{ flex: 1, minWidth: 0, height: CELL_HEIGHT_PX, padding: 0, fontSize: 11, lineHeight: `${CELL_HEIGHT_PX - 2}px`,
                        textAlign: 'center', overflow: 'hidden' }}
                    >
                      {status.symbol}
                    </button>
                  );
                })}
              </div>
              <div style={{ marginTop: 3, fontSize: awsui.fontSizeBodyS, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis',
                textAlign: 'center',
                color: isCurrentSection ? awsui.colorTextAccent : awsui.colorTextBodySecondary, fontWeight: isCurrentSection ? 600 : 400 }}>
                {section.label} {answered}/{section.items.length}
              </div>
            </div>
          );
        })}
      </div>
    </nav>
  );
};

export default ProgressBar;
