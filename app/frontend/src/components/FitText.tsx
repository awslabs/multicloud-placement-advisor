/**
 * A single line of text that shrinks its font to fit its container. Used for the Findings Summary tiles on
 * pages/Results.
 */
import { useLayoutEffect, useRef, useState, type CSSProperties, type FC, type ReactNode } from 'react';

interface FitTextProps {
  /** Largest font size in px (used whenever the text fits). */
  maxPx: number;
  /** Smallest font size in px; below this the text is clipped with an ellipsis rather than wrapping. */
  minPx: number;
  /** Extra style for the line (weight, colour). */
  style?: CSSProperties;
  children: ReactNode;
}

const STEP_PX = 1;

/**
 * One line of text that shrinks to fit its container instead of wrapping. It starts at `maxPx` and steps
 * down 1px at a time until the line fits or reaches `minPx`, re-measuring when the container is resized or
 * the content changes. Where layout cannot be measured (for example in tests) the text stays at `maxPx`.
 */
const FitText: FC<FitTextProps> = ({ maxPx, minPx, style, children }) => {
  const ref = useRef<HTMLDivElement>(null);
  const [size, setSize] = useState(maxPx);

  useLayoutEffect(() => {
    const element = ref.current;
    if (!element) return undefined;
    const fit = () => {
      let next = maxPx;
      element.style.fontSize = `${next}px`;
      while (element.scrollWidth > element.clientWidth && next > minPx) {
        next -= STEP_PX;
        element.style.fontSize = `${next}px`;
      }
      setSize(next);
    };
    fit();
    if (typeof ResizeObserver === 'undefined') return undefined;
    const observer = new ResizeObserver(fit);
    observer.observe(element);
    return () => observer.disconnect();
  }, [maxPx, minPx, children]);

  return (
    <div
      ref={ref}
      style={{ ...style, fontSize: `${size}px`, lineHeight: 1.25, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}
    >
      {children}
    </div>
  );
};

export default FitText;
