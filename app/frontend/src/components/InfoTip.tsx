/**
 * The ⓘ icon that opens an explanation popover beside a label. The text comes from the explanations loaded
 * by ExplanationsProvider (data/explanations.json, looked up by `term`) or from the children.
 */
import Popover from '@cloudscape-design/components/popover';
import Icon from '@cloudscape-design/components/icon';
import { useExplanations } from './ExplanationsProvider';
import { useTheme } from '../ThemeContext';

interface InfoTipProps {
  /** Key of the explanation in explanations.json. When set, `children` is ignored. */
  term?: string;
  /** Inline content, used when no `term` is given. */
  children?: React.ReactNode;
}

const URL_PATTERN = /(https?:\/\/[^\s]+)/g;

/**
 * Render explanation text with any URLs turned into links that open in a new tab.
 *
 * @param text - Explanation text, possibly containing "Learn more: <url>".
 * @returns The text as React nodes with anchors in place of URLs.
 */
const linkify = (text: string): React.ReactNode[] =>
  text.split(URL_PATTERN).map((part, index) =>
    index % 2 === 1
      ? <a key={index} href={part} target="_blank" rel="noopener noreferrer">{part}</a>
      : part);

/**
 * An info icon whose popover shows an explanation. Renders nothing when there is no content (an unknown
 * `term`, explanations not loaded, or no children).
 */
export default function InfoTip({ term, children }: InfoTipProps) {
  const explanations = useExplanations();
  const { theme } = useTheme();
  const isDark = theme === 'dark';
  const content = term ? (explanations[term] ? linkify(explanations[term]) : null) : children;
  if (!content) return null;

  return (
    <span className="infotip-wrapper" style={{ display: 'inline' }}>
    <Popover
      dismissButton={false}
      // Drawn at the top of the page, not inside the label: a label styled with opacity (Config, Results)
      // would otherwise fade the popover too. Not inside a Modal, where Cloudscape does not support it.
      renderWithPortal
      position="top"
      size="medium"
      triggerType="custom"
      fixedWidth={false}
      content={
        <div style={{
          background: isDark ? '#1a2332' : '#ffffff',
          color: isDark ? '#d1d5db' : '#0f1b2d',
          margin: -16,
          padding: 16,
          borderRadius: 8,
          boxShadow: isDark ? '0 4px 20px rgba(0,0,0,0.4)' : '0 4px 20px rgba(0,0,0,0.15)',
        }}>
          <div style={{ fontSize: '13px', lineHeight: '1.5' }}>{content}</div>
        </div>
      }
    >
      <span
        style={{ cursor: 'pointer', marginLeft: '4px', verticalAlign: 'middle', position: 'relative', zIndex: 10 }}
        data-infotip="true"
      >
        <Icon name="status-info" size="small" variant="link" />
      </span>
    </Popover>
    </span>
  );
}
