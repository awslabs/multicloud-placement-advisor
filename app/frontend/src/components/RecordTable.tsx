/**
 * The headed table the app uses for any list of records with more than one value per item. Only long-text
 * columns (`text: true`, such as explanation, rationale or requirement text) wrap; every other column stays
 * on one line. Cloudscape's wrapLines is table-wide, so wrapping is on and each non-text cell is held on
 * one line here.
 */
import type { ReactNode } from 'react';
import Table from '@cloudscape-design/components/table';

/** One column of a RecordTable. */
export interface RecordColumn<T> {
  id: string;
  /** Column title; may include an InfoTip. Titles wrap onto more lines rather than widen the column. */
  header: ReactNode;
  cell: (item: T) => ReactNode;
  /** Long free text: the only kind of column that wraps. */
  text?: boolean;
  align?: 'left' | 'right';
  width?: number;
}

interface RecordTableProps<T> {
  columns: RecordColumn<T>[];
  items: T[];
  /** Rows to emphasise (e.g. a total) are rendered bold. */
  isTotal?: (item: T) => boolean;
  empty?: string;
  /** Text size in px for a wide table that must fit without scrolling: cells use it, and the column
   *  titles use it and wrap onto more lines. Omitted: cells are 13px and titles keep the default style. */
  fontSize?: number;
}

const DEFAULT_CELL_PX = 13;

/** A compact, embedded Cloudscape table of `items` with the given columns. */
function RecordTable<T>({ columns, items, isTotal, empty, fontSize }: RecordTableProps<T>) {
  return (
    <Table<T>
      variant="embedded"
      contentDensity="compact"
      wrapLines
      empty={empty ? <span style={{ fontSize: 13 }}>{empty}</span> : undefined}
      columnDefinitions={columns.map((c) => ({
        id: c.id,
        header: fontSize === undefined ? c.header
          : <span style={{ whiteSpace: 'normal', fontSize, display: 'block' }}>{c.header}</span>,
        width: c.width,
        cell: (item: T) => (
          <span style={{
            fontSize: fontSize ?? DEFAULT_CELL_PX,
            whiteSpace: c.text ? 'normal' : 'nowrap',
            display: 'block',
            textAlign: c.align ?? 'left',
            fontWeight: isTotal?.(item) ? 700 : undefined,
          }}>
            {c.cell(item)}
          </span>
        ),
      }))}
      items={items}
    />
  );
}

export default RecordTable;
