/** The requirement links table, shown in FlowDiagram's driver difficulty detail. */
import Box from '@cloudscape-design/components/box';
import RecordTable from './RecordTable';
import type { ReviewEditsWire } from '../types/contracts';
import { requirementLinkRows, type RequirementLinkRow } from '../utils/requirementLinks';

/**
 * Read-only table of a driver's requirement links, shown in the flow diagram on Results. The rows are built by
 * utils/requirementLinks from the accepted result and the saved review edits: each link's tier/score, its
 * source (AI, the user's, removed by the user, or not linked), its Link assessment, and the explanation lines. Renders nothing when there
 * are no rows.
 */
export default function RequirementLinksTable({ requirements, reviewEdits, questionLabel }: {
  requirements: Parameters<typeof requirementLinkRows>[0];
  reviewEdits: ReviewEditsWire | null | undefined;
  questionLabel: (questionId: string) => string;
}) {
  const rows = requirementLinkRows(requirements, reviewEdits);
  if (rows.length === 0) return null;
  return (
    <div>
      <Box variant="h4">Requirement Links</Box>
      <RecordTable<RequirementLinkRow>
        columns={[
          { id: 'requirement', header: 'Requirement', cell: (r) => r.requirementId },
          { id: 'question', header: 'Question', cell: (r) => <span title={r.questionId}>{questionLabel(r.questionId)}</span> },
          { id: 'value', header: 'Tier / Score', cell: (r) => r.value },
          { id: 'source', header: 'Source', cell: (r) => r.source },
          { id: 'link', header: 'Link', text: true, cell: (r) => r.link || '—' },
          { id: 'why', header: 'Explanation', text: true, cell: (r) => (r.lines.length ? r.lines.map((line, i) => <div key={i}>{line}</div>) : '—') },
        ]}
        items={rows}
      />
    </div>
  );
}
