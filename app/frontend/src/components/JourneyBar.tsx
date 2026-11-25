/**
 * The journey bar fixed to the bottom of the viewport on pages/Assessment, pages/ReviewAdjust and
 * pages/Results. It shows the three top-level phases, Assessment, Review & Adjust and Analysis, as one
 * segment each: earlier phases are full, the current one fills by its progress, later ones are empty.
 *
 * Colours are set for dark and light mode from useTheme(), as FlowDiagram does, rather than from
 * --color-* CSS variables, which are not defined for this element and would fall back to light values.
 */
import type { FC } from 'react';
import { useTheme } from '../ThemeContext';

export type JourneyPhase = 'assessment' | 'review' | 'analysis';

interface JourneyBarProps {
  phase: JourneyPhase;
  /** 0..1 fill for the Assessment segment while on the assessment phase; omitted, the segment is full. */
  assessmentProgress?: number;
  /** 0..1 fill for the Review segment while on the review phase. */
  reviewProgress?: number;
  /** 0..1 fill for the Analysis segment while on the analysis phase. */
  analysisProgress?: number;
}

const PHASES: { key: JourneyPhase; label: string }[] = [
  { key: 'assessment', label: 'Assessment' },
  { key: 'review', label: 'Review & Adjust' },
  { key: 'analysis', label: 'Analysis' },
];

const BAR_HEIGHT = 64; // space reserved at the end of the page so content never hides behind the fixed bar

/** The fixed journey bar, with a spacer in the page flow of the same height. */
const JourneyBar: FC<JourneyBarProps> = ({ phase, assessmentProgress, reviewProgress, analysisProgress }) => {
  const { theme } = useTheme();
  const isDark = theme === 'dark';
  const activeIndex = PHASES.findIndex((p) => p.key === phase);

  const C = isDark
    ? { surface: '#161d26', border: '#2a3a4a', track: '#2a3a4a', fill: '#539fe5',
        active: '#539fe5', done: '#8d9bab', upcoming: '#5f6b7a' }
    : { surface: '#ffffff', border: '#e9ebed', track: '#e9ebed', fill: '#0972d3',
        active: '#0972d3', done: '#5f6b7a', upcoming: '#8d9bab' };

  return (
    <>
      {/* Spacer so the fixed bar never covers the end of the scrolling content. */}
      <div style={{ height: BAR_HEIGHT }} aria-hidden="true" />

      <div
        style={{
          position: 'fixed', left: 0, right: 0, bottom: 0,
          padding: '12px 24px',
          background: C.surface,
          zIndex: 1000,
        }}
      >
        {/* Segmented bar, one segment per phase. */}
        <div style={{ display: 'flex', gap: '4px', width: '100%', height: '12px', marginBottom: '6px' }}>
          {PHASES.map((p, i) => {
            const isComplete = i < activeIndex;
            const isCurrent = i === activeIndex;
            const fill = isComplete
              ? 100
              : isCurrent
                ? (p.key === 'assessment' && assessmentProgress !== undefined
                    ? Math.max(0, Math.min(100, assessmentProgress * 100))
                    : p.key === 'review' && reviewProgress !== undefined
                      ? Math.max(0, Math.min(100, reviewProgress * 100))
                      : p.key === 'analysis' && analysisProgress !== undefined
                        ? Math.max(0, Math.min(100, analysisProgress * 100))
                        : 100)
                : 0;
            return (
              <div key={p.key} style={{ flex: 1, height: '12px', background: C.track, borderRadius: '6px', overflow: 'hidden' }}>
                <div style={{ width: `${fill}%`, height: '100%', background: C.fill, borderRadius: '6px', transition: 'width 0.3s' }} />
              </div>
            );
          })}
        </div>

        {/* Phase labels. */}
        <div style={{ display: 'flex', gap: '4px', width: '100%' }}>
          {PHASES.map((p, i) => {
            const isCurrent = i === activeIndex;
            const isComplete = i < activeIndex;
            return (
              <div
                key={p.key}
                style={{
                  flex: 1, textAlign: 'center', fontSize: '15px',
                  fontFamily: "'Amazon Ember', 'Helvetica Neue', Roboto, Arial, sans-serif",
                  color: isCurrent ? C.active : isComplete ? C.done : C.upcoming,
                  fontWeight: isCurrent ? 700 : 500,
                }}
              >
                {p.label}
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

export default JourneyBar;

