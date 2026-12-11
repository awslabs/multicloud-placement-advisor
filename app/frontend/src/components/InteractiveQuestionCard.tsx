/**
 * The question card on pages/Assessment: the question, its context and examples, a Yes/No choice and, for a
 * Yes, the answer text. A decision-point question takes one text per selected provider; a workload question
 * takes a single text. The providers offered come from the workload saved in session storage by Workload
 * Context. Every change is reported to the page through `onAnswer`. With `disabled`, the answer cannot be changed.
 */
import { isDecisionQuestion } from '../utils/questionSections';
import React, { useState } from 'react';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import RadioGroup from '@cloudscape-design/components/radio-group';
import Textarea from '@cloudscape-design/components/textarea';
import FormField from '@cloudscape-design/components/form-field';
import Box from '@cloudscape-design/components/box';
import Badge from '@cloudscape-design/components/badge';
import Toggle from '@cloudscape-design/components/toggle';
import Alert from '@cloudscape-design/components/alert';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import type { Question } from '../types';
import type { WorkloadInfo } from '../types/contracts';
import {
  ANSWER_MAX_CHARS,
  normalizeCurrentProvider,
  normalizeTargetProviderId,
  normalizeTargetProviders,
  resolveProviderLabel,
} from '../utils/adapters';
import { readSessionJson } from '../utils/session';

/** What the card reports: the Yes/No in `hasDependency` and, for a Yes, its text: `providerAnswers`
 *  ({provider id: text}) for a decision question, `workloadAnswer` for a workload question. Provider
 *  texts are never joined into one string. */
export interface CardAnswer {
  hasDependency: boolean;
  providerAnswers?: Record<string, string>;
  workloadAnswer?: string;
}

/** "1,240 / 2,000 characters" — shown under every answer box. */
export const characterCount = (text: string): string =>
  `${text.length.toLocaleString('en-GB')} / ${ANSWER_MAX_CHARS.toLocaleString('en-GB')} characters`;

interface InteractiveQuestionCardProps {
  question: Question;
  answer: CardAnswer | null;
  onAnswer: (answer: CardAnswer) => void;
  /** Lock the Yes/No choice, the provider toggles and the answer text (the page sets it while a check or the
   *  analysis runs). */
  disabled?: boolean;
}

const CURRENT_SUFFIX = ' (current)';

/** Convert details keyed by shown provider name into {provider id: text}, dropping empty entries.
 *  `idByLabel` maps each shown name back to its provider id; a name without an entry is normalised to an
 *  id after removing the " (current)" suffix. */
export const toProviderAnswers = (
  providers: string[],
  details: Record<string, string>,
  idByLabel: Record<string, string> = {},
): Record<string, string> =>
  Object.fromEntries(providers
    .map(p => [idByLabel[p] ?? normalizeTargetProviderId(p.replace(CURRENT_SUFFIX, '')), (details[p] ?? '').trim()] as const)
    .filter(([id, text]) => id && text));

/**
 * The providers a decision question offers, as {label: id}: every target, plus the current provider
 * (labelled "(current)") on a question that influences migration complexity, when it is not a target.
 * Labels use the names the user typed for custom providers. A current provider of "none" is not offered.
 *
 * @param workloadInfo - The workload from Workload Context.
 * @param influencesMigrationComplexity - Whether the question's answers count towards migration complexity.
 * @returns Shown label -> provider id, in display order.
 */
export const offeredProviders = (
  workloadInfo: WorkloadInfo,
  influencesMigrationComplexity: boolean,
): Record<string, string> => {
  const targetIds = normalizeTargetProviders(workloadInfo.targetPlatforms);
  const offered: Record<string, string> = Object.fromEntries(
    targetIds.map(id => [resolveProviderLabel(id, workloadInfo.providerLabels), id]));
  const currentId = normalizeCurrentProvider(workloadInfo.currentProvider);
  if (influencesMigrationComplexity && currentId !== 'none' && !targetIds.includes(currentId)) {
    offered[`${resolveProviderLabel(currentId, workloadInfo.providerLabels)}${CURRENT_SUFFIX}`] = currentId;
  }
  return offered;
};

/** The question card. `answer` seeds the card's state when the question changes. */
export const InteractiveQuestionCard: React.FC<InteractiveQuestionCardProps> = ({
  question,
  answer,
  onAnswer,
  disabled = false,
}) => {
  const [hasDependency, setHasDependency] = useState<boolean | null>(answer?.hasDependency ?? null);
  const [showNotes, setShowNotes] = useState(answer?.hasDependency === true);
  const [selectedProviders, setSelectedProviders] = useState<string[]>([]);
  const [providerDetails, setProviderDetails] = useState<Record<string, string>>({});
  const [showCurrentProviderInfo, setShowCurrentProviderInfo] = useState(false);
  // The providers offered come only from the workload (Workload Context); empty until it is read.
  const [availableProviders, setAvailableProviders] = useState<string[]>([]);
  const [providerIdByLabel, setProviderIdByLabel] = useState<Record<string, string>>({});

  React.useEffect(() => {
    const workloadInfo = readSessionJson<WorkloadInfo>('workloadInfo');
    const offered = workloadInfo
      ? offeredProviders(workloadInfo,
        Boolean((question as Question & { influencesMigrationComplexity?: boolean }).influencesMigrationComplexity))
      : {};
    setProviderIdByLabel(offered);
    setAvailableProviders(Object.keys(offered));
  }, [question]);

  React.useEffect(() => {
    setHasDependency(answer?.hasDependency ?? null);
    setShowNotes(answer?.hasDependency === true);
    setSelectedProviders([]);
    setProviderDetails({});
    if (answer?.providerAnswers && Object.keys(answer.providerAnswers).length > 0 && isDecisionQuestion(question)) {
      const workloadInfo = readSessionJson<WorkloadInfo>('workloadInfo');
      const offered = workloadInfo
        ? offeredProviders(workloadInfo,
          Boolean((question as Question & { influencesMigrationComplexity?: boolean }).influencesMigrationComplexity))
        : {};
      // Shown label for each answered id: the offered label (with "(current)") when there is one.
      const labelById = Object.fromEntries(Object.entries(offered).map(([label, id]) => [id, label]));
      const labelFor = (id: string) => labelById[id] ?? resolveProviderLabel(id, workloadInfo?.providerLabels);
      const providers = Object.keys(answer.providerAnswers).map(labelFor);
      const details = Object.fromEntries(
        Object.entries(answer.providerAnswers).map(([id, text]) => [labelFor(id), text]),
      );
      setSelectedProviders(providers);
      setProviderDetails(details);
      return;
    }
    if (answer?.workloadAnswer && !isDecisionQuestion(question)) {
      setProviderDetails({ GENERAL: answer.workloadAnswer });
    }
  }, [question.id]);

  /** Set the answer to Yes or No and report it. A No clears the selected providers and their details. */
  const handleYesNo = (value: string) => {
    const isYes = value === 'yes';
    setHasDependency(isYes);
    setShowNotes(isYes);
    if (!isYes) {
      setSelectedProviders([]);
      setProviderDetails({});
      onAnswer({ hasDependency: false });
    } else {
      onAnswer({ hasDependency: true });
    }
  };

  /** Select or clear a provider's details box. Clearing a provider removes its details and reports the answer;
   *  selecting one only opens its box. */
  const handleProviderToggle = (provider: string, checked: boolean) => {
    const newProviders = checked
      ? [...selectedProviders, provider]
      : selectedProviders.filter(p => p !== provider);
    setSelectedProviders(newProviders);
    if (!checked) {
      const newDetails = { ...providerDetails };
      delete newDetails[provider];
      setProviderDetails(newDetails);
      updateAnswer(newProviders, newDetails);
    }
  };

  /** Keep a provider's details (cut at the answer length limit) and report the answer. */
  const handleProviderDetailsChange = (provider: string, value: string) => {
    const newDetails = { ...providerDetails, [provider]: value.slice(0, ANSWER_MAX_CHARS) };
    setProviderDetails(newDetails);
    updateAnswer(selectedProviders, newDetails);
  };

  /** Report a Yes with `providerAnswers` built from the selected providers and their details (`toProviderAnswers`). */
  const updateAnswer = (providers: string[], details: Record<string, string>) => {
    onAnswer({ hasDependency: true, providerAnswers: toProviderAnswers(providers, details, providerIdByLabel) });
  };

  return (
    <div style={{ minHeight: '420px' }}>
    <Container
      header={
        <Header variant="h2" description={
          // The header renders its description inside a <p>, which may hold only inline elements, so a span lays these out.
          <span style={{ display: 'inline-flex', flexWrap: 'wrap', gap: 4 }}>
            <Badge color="blue">{question.id}</Badge>
            {question.shortLabel && <Box variant="small">{question.shortLabel}</Box>}
            {question.category && <Box variant="small" color="text-body-secondary">• {question.category}</Box>}
          </span>
        }>
          {question.text}
        </Header>
      }
    >
      <SpaceBetween size="m">
        {/* Context */}
        {question.context && (
          <Alert type="info">{question.context}</Alert>
        )}

        {/* Examples */}
        {question.examples && question.examples.length > 0 && (
          <ExpandableSection headerText="Examples" variant="footer">
            <ul style={{ margin: 0, paddingLeft: '20px' }}>
              {question.examples.map((example, i) => (
                <li key={i}><Box variant="small">{example}</Box></li>
              ))}
            </ul>
          </ExpandableSection>
        )}

        {/* Yes/No */}
        <SpaceBetween size="s">
          <Box variant="awsui-key-label">Does this apply to your workload?</Box>
          <SpaceBetween size="m" direction="horizontal" alignItems="center">
            <RadioGroup
              onChange={({ detail }) => handleYesNo(detail.value)}
              value={hasDependency === null ? null : hasDependency ? 'yes' : 'no'}
              items={[
                { value: 'yes', label: 'Yes', disabled },
                { value: 'no', label: 'No', disabled },
              ]}
            />

            {/* Provider toggles for a decision-point question; the current provider, when offered, comes last with an ⓘ note. */}
            {showNotes && isDecisionQuestion(question) && (
              <SpaceBetween size="xs" direction="horizontal">
                <Box variant="small" color="text-body-secondary">Applies to:</Box>
                {availableProviders.filter(p => !p.includes('(current)')).map(provider => (
                  <Toggle
                    key={provider}
                    checked={selectedProviders.includes(provider)}
                    disabled={disabled}
                    onChange={({ detail }) => handleProviderToggle(provider, detail.checked)}
                  >
                    {provider}
                  </Toggle>
                ))}
                {availableProviders.filter(p => p.includes('(current)')).map(provider => (
                  <span key={provider} style={{ display: 'inline-flex', alignItems: 'center', gap: '4px' }}>
                    <Toggle
                      checked={selectedProviders.includes(provider)}
                      disabled={disabled}
                      onChange={({ detail }) => handleProviderToggle(provider, detail.checked)}
                    >
                      {provider}
                    </Toggle>
                    <span
                      style={{ cursor: 'pointer', color: '#f59e0b', fontSize: '14px' }}
                      title="Why is this here?"
                      onClick={() => setShowCurrentProviderInfo(!showCurrentProviderInfo)}
                    >ⓘ</span>
                  </span>
                ))}
              </SpaceBetween>
            )}
          </SpaceBetween>

          {showCurrentProviderInfo && (
            <Alert type="warning" dismissible onDismiss={() => setShowCurrentProviderInfo(false)}>
              Your current provider has been added as it is not a target. Responses will be used to calculate migration complexity, not placement.
            </Alert>
          )}
        </SpaceBetween>

        {/* One text box per selected provider. */}
        {showNotes && isDecisionQuestion(question) && selectedProviders.length > 0 && (
          <SpaceBetween size="s">
            <Box variant="awsui-key-label">Provide details for each selected provider:</Box>
            {selectedProviders.map(provider => (
              <FormField
                key={`${question.id}-${provider}`}
                label={provider}
                constraintText={characterCount(providerDetails[provider] || '')}
                stretch
              >
                <Textarea
                  value={providerDetails[provider] || ''}
                  disabled={disabled}
                  onChange={({ detail }) => handleProviderDetailsChange(provider, detail.value)}
                  rows={5}
                  placeholder={`Details for ${provider}...`}
                  ariaLabel={`Details for ${provider}`}
                />
              </FormField>
            ))}
          </SpaceBetween>
        )}

        {/* A single text box for a workload question. */}
        {showNotes && !isDecisionQuestion(question) && (
          <FormField label="Please provide details:" constraintText={characterCount(providerDetails['GENERAL'] || '')}>
            <Textarea
              value={providerDetails['GENERAL'] || ''}
              disabled={disabled}
              onChange={({ detail }) => {
                const text = detail.value.slice(0, ANSWER_MAX_CHARS);
                setProviderDetails({ GENERAL: text });
                onAnswer({ hasDependency: true, workloadAnswer: text });
              }}
              rows={4}
              placeholder="Enter your answer here..."
            />
          </FormField>
        )}
      </SpaceBetween>
    </Container>
    </div>
  );
};
