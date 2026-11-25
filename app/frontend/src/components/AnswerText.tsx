/**
 * Renders a question's answer as text: "No", the workload answer, or one line per provider for a decision
 * answer. Used by Review & Adjust, Results, Upload Review and the flow diagram.
 */
import React from 'react';
import { displayProviderName } from '../utils/providerDisplay';

/** The answer fields a response (or a question_impacts entry) carries: the Yes/No in `answer` and, for a
 *  Yes, its text in `workload_answer` or in `provider_answers` (keyed by provider id), by question type. */
export interface AnswerSource {
  answer?: unknown;
  provider_answers?: Record<string, string>;
  workload_answer?: string;
}

interface AnswerTextProps {
  source: AnswerSource | null | undefined;
  /** Show only this provider's entry of a decision answer (e.g. the provider a gravity link scores). */
  provider?: string | null;
}

/** A response for display: "No", "—" when there is no answer, the workload text, "Yes" when a Yes has no
 *  text, or each provider's entry on its own line with the provider name as its label. Entries are never
 *  joined into one string. */
export const AnswerText: React.FC<AnswerTextProps> = ({ source, provider }) => {
  if (!source || source.answer !== true) {
    return <>{source?.answer === false ? 'No' : '—'}</>;
  }
  if (source.workload_answer) return <>{source.workload_answer}</>;
  const entries = Object.entries(source.provider_answers ?? {})
    .filter(([id]) => !provider || id === provider);
  if (entries.length === 0) return <>Yes</>;
  return (
    <>
      {entries.map(([id, text]) => (
        <span key={id} style={{ display: 'block' }}>
          <strong>{displayProviderName(id)}</strong> — {text}
        </span>
      ))}
    </>
  );
};
