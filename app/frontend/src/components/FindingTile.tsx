/**
 * One tile of the Findings Summary on pages/Results. The page owns which tile is open and renders the open
 * tile's detail below the row of tiles.
 */
import type { FC, ReactNode } from 'react';
import Box from '@cloudscape-design/components/box';

/** True when the click came from an InfoTip inside the tile; such a click must not toggle the tile. */
const isInfoTipClick = (e: React.MouseEvent): boolean =>
  !!(e.target as HTMLElement).closest?.('.infotip-wrapper');

interface FindingTileProps {
  /** Tile label, shown small above the value (may include an InfoTip). */
  label: ReactNode;
  /** Whether the tile's detail is open below the tiles. */
  isOpen: boolean;
  /** Toggle the detail; omit when the tile has no detail (it is then not clickable). */
  onToggle?: () => void;
  children: ReactNode;
}

/**
 * One Findings Summary tile, styled like the Provider Gravity cards. When it has a detail, a click (or
 * Enter/Space) toggles it; the tile shows a ▸/▾ marker and has a blue border while open.
 */
const FindingTile: FC<FindingTileProps> = ({ label, isOpen, onToggle, children }) => {
  const clickable = onToggle !== undefined;
  return (
    <div
      className="finding-tile"
      role={clickable ? 'button' : undefined}
      tabIndex={clickable ? 0 : undefined}
      aria-expanded={clickable ? isOpen : undefined}
      style={{
        position: 'relative', height: '100%', boxSizing: 'border-box', padding: '20px', paddingLeft: '24px',
        border: isOpen ? '2px solid #0972d3' : '2px solid var(--color-border-divider-default, #e9ebed)',
        borderRadius: '12px', cursor: clickable ? 'pointer' : 'default', transition: 'border-color 0.15s',
      }}
      onClick={(e) => { if (clickable && !isInfoTipClick(e)) onToggle(); }}
      onKeyDown={(e) => { if (clickable && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); onToggle(); } }}
    >
      {clickable && (
        <span style={{ position: 'absolute', top: 10, left: 12, fontSize: '20px', color: '#0972d3' }}>{isOpen ? '▾' : '▸'}</span>
      )}
      <Box variant="small" color="text-body-secondary">{label}</Box>
      {children}
    </div>
  );
};

export default FindingTile;
