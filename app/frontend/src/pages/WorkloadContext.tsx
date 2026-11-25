/**
 * Workload context page: the first step of an interactive assessment.
 *
 * The user names and describes the workload, picks the current provider and two or more target providers
 * (from the providers.json entries flagged for each list, or typed in with "Other"), and sets a priority for each driver (drivers.json). On
 * Continue the page stores `workloadInfo` and `driverPriorities` in sessionStorage and opens the Assessment page.
 * Opening this page clears any earlier assessment from the session.
 */
import { midPriority, priorityRangeOf } from '../utils/priorityScale';
import { useState, useEffect, type FC } from 'react';
import { useNavigate } from 'react-router-dom';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import SpaceBetween from '@cloudscape-design/components/space-between';
import FormField from '@cloudscape-design/components/form-field';
import Input from '@cloudscape-design/components/input';
import Textarea from '@cloudscape-design/components/textarea';
import Button from '@cloudscape-design/components/button';
import Box from '@cloudscape-design/components/box';
import Alert from '@cloudscape-design/components/alert';
import ContentLayout from '@cloudscape-design/components/content-layout';
import Spinner from '@cloudscape-design/components/spinner';
import Select from '@cloudscape-design/components/select';
import Multiselect from '@cloudscape-design/components/multiselect';
import TokenGroup from '@cloudscape-design/components/token-group';
import PrioritySlider from '../components/PrioritySlider';
import { getDrivers, getProviders } from '../api/client';
import type { Driver } from '../types';
import type { ProviderEntry } from '../types/contracts';
import {
  normalizeTargetProviderId,
  validateCustomTargetProvider,
} from '../utils/adapters';
import { clearAssessmentSession } from '../utils/session';

/** Render the workload context form and save it to the session on Continue. */
export const WorkloadContext: FC = () => {
  const navigate = useNavigate();
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');
  const [providers, setProviders] = useState<ProviderEntry[]>([]);
  const [currentProviderId, setCurrentProviderId] = useState('');
  const [currentOtherName, setCurrentOtherName] = useState('');
  const [isCurrentOther, setIsCurrentOther] = useState(false);
  const [targetProviderIds, setTargetProviderIds] = useState<string[]>([]);
  // Custom ("Other") targets: the user can add more than one, each with the name they typed.
  const [customTargets, setCustomTargets] = useState<{ id: string; label: string }[]>([]);
  const [customInput, setCustomInput] = useState('');
  const [drivers, setDrivers] = useState<Driver[]>([]);
  const [priorities, setPriorities] = useState<Map<string, number>>(new Map());
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);

  useEffect(() => {
    clearAssessmentSession();
    void loadData();
  }, []);

  const loadData = async () => {
    setLoading(true);
    setLoadError(null);
    try {
      const [driversData, providersData] = await Promise.all([
        getDrivers(),
        getProviders(),
      ]);
      setDrivers(driversData);
      setProviders(providersData);
      const initialPriorities = new Map<string, number>();
      driversData.forEach(driver => { initialPriorities.set(driver.id, midPriority(driver.priorityRange)); });
      setPriorities(initialPriorities);
    } catch (err) {
      console.error('Failed to load data:', err);
      setDrivers([]);
      setProviders([]);
      setPriorities(new Map());
      setLoadError('The providers and strategic priorities could not be loaded. Check the service connection and try again.');
    } finally {
      setLoading(false);
    }
  };

  const handlePriorityChange = (driverId: string, priority: number) => {
    const newPriorities = new Map(priorities);
    newPriorities.set(driverId, priority);
    setPriorities(newPriorities);
  };

  /* ---- Current provider logic ---- */

  const selectCurrentProvider = (id: string) => {
    if (id === 'other') {
      setIsCurrentOther(true);
      setCurrentProviderId('');
    } else {
      setIsCurrentOther(false);
      setCurrentOtherName('');
      setCurrentProviderId(id);
    }
  };

  // providers.json fills both choices: the current-provider list shows the providers with isCurrent, the target
  // list those with isTarget. "Other" adds a provider that is not in the file: one for the current provider, any
  // number of targets. A typed name may not repeat any listed provider, whichever lists it is in.
  const configuredName = (id: string) => providers.find(p => p.id === id)?.name;
  const knownProviderIds = providers.map(p => p.id);
  const currentProviderOptions = providers.filter(p => p.isCurrent);
  const targetProviderOptions = providers.filter(p => p.isTarget);

  // A typed current provider gets an id like a typed target, so the same provider named as a target matches it.
  const currentOtherError = isCurrentOther && currentOtherName.trim()
    ? validateCustomTargetProvider(currentOtherName, knownProviderIds)
    : null;

  const resolvedCurrentProvider = isCurrentOther
    ? normalizeTargetProviderId(currentOtherName)
    : currentProviderId;

  const hasCurrentProvider = isCurrentOther
    ? currentOtherName.trim().length > 0 && !currentOtherError
    : currentProviderId.length > 0;

  /* ---- Target provider logic ---- */

  const TARGET_LIMIT = 6; // form limit, below the backend's limit of 10 (MAX_TARGET_PROVIDERS): every target
                          // adds analysis work and a column to the per-provider question and results views.

  // All targets: the listed selections plus the custom ("Other") ids, without duplicates.
  const customTargetIds = customTargets.map(c => c.id);
  const effectiveTargetPlatforms = [...new Set([...targetProviderIds, ...customTargetIds])];

  // The name of every selected provider, carried to the question/results screens, the PDF and saved scenarios:
  // the configured name of a listed provider, the typed name of an "Other" one.
  const providerLabels: Record<string, string> = {
    ...Object.fromEntries(targetProviderIds.map(id => [id, configuredName(id) ?? id])),
    ...Object.fromEntries(customTargets.map(c => [c.id, c.label])),
    ...(isCurrentOther
      ? (hasCurrentProvider ? { [resolvedCurrentProvider]: currentOtherName.trim() } : {})
      : (currentProviderId ? { [currentProviderId]: configuredName(currentProviderId) ?? currentProviderId } : {})),
  };

  const atTargetLimit = effectiveTargetPlatforms.length >= TARGET_LIMIT;

  // Validate the pending custom-name input (empty input shows no error).
  const customInputError = customInput.trim()
    ? validateCustomTargetProvider(customInput, [...knownProviderIds, ...customTargetIds])
    : null;

  const addCustomTarget = () => {
    const name = customInput.trim();
    if (!name || customInputError || atTargetLimit) return;
    const id = normalizeTargetProviderId(name);
    if (customTargetIds.includes(id)) return; // already added (the validator also rejects it)
    setCustomTargets(prev => [...prev, { id, label: name }]);
    setCustomInput('');
  };

  const removeCustomTarget = (id: string) =>
    setCustomTargets(prev => prev.filter(c => c.id !== id));

  /* ---- Form state ---- */

  const handleContinue = () => {
    if (!canContinue) return;
    const workloadInfo = {
      name,
      description,
      currentProvider: resolvedCurrentProvider,
      targetPlatforms: effectiveTargetPlatforms,
      providerLabels,
      operatingModel: 'distributed' as const,
    };
    sessionStorage.setItem('workloadInfo', JSON.stringify(workloadInfo));
    const prioritiesObj: Record<string, number> = {};
    priorities.forEach((priority, driverId) => { prioritiesObj[driverId] = priority; });
    sessionStorage.setItem('driverPriorities', JSON.stringify(prioritiesObj));
    navigate('/assessment');
  };

  const canContinue = Boolean(
    name.trim()
    && description.trim()
    && hasCurrentProvider
    && effectiveTargetPlatforms.length >= 2
    && effectiveTargetPlatforms.length <= TARGET_LIMIT
    && drivers.length > 0
    && priorities.size === drivers.length,
  );

  if (loading) {
    return (
      <Box textAlign="center" padding={{ top: 'xxxl' }}>
        <Spinner size="large" />
        <Box variant="p" margin={{ top: 's' }}>Loading...</Box>
      </Box>
    );
  }

  if (loadError) {
    return (
      <Box padding={{ top: 'l' }}>
        <Alert
          type="error"
          header="Unable to load configuration"
          action={<Button onClick={() => void loadData()}>Retry</Button>}
        >
          {loadError}
        </Alert>
      </Box>
    );
  }

  const priorityScale = priorityRangeOf(drivers);

  return (
    <ContentLayout
      header={
        <Header variant="h1" description="Tell us about your workload and set your strategic priorities.">
          Workload Context
        </Header>
      }
    >
      <SpaceBetween size="l">
        <Container header={<Header variant="h2">Workload Information</Header>}>
          <SpaceBetween size="m">
            <FormField label="Workload Name" constraintText="Required">
              <Input
                value={name}
                onChange={({ detail }) => setName(detail.value)}
                placeholder="e.g., Customer Portal"
              />
            </FormField>

            <FormField label="Description" constraintText="Required">
              <Textarea
                value={description}
                onChange={({ detail }) => setDescription(detail.value)}
                placeholder="Brief description of the workload..."
                rows={3}
              />
            </FormField>
          </SpaceBetween>
        </Container>

        <Container header={<Header variant="h2" description="Where does this workload run today?">Current Provider</Header>}>
          <SpaceBetween size="s">
            <FormField>
              <Select
                selectedOption={
                  isCurrentOther
                    ? { value: 'other', label: 'Other' }
                    : currentProviderId
                      ? { value: currentProviderId, label: configuredName(currentProviderId) || currentProviderId }
                      : null
                }
                onChange={({ detail }) => selectCurrentProvider(detail.selectedOption.value || '')}
                options={[
                  ...currentProviderOptions.map(p => ({ value: p.id, label: p.name })),
                  { value: 'other', label: 'Other' },
                ]}
                placeholder="Select current provider"
              />
            </FormField>

            {isCurrentOther && (
              <FormField
                label="Other provider name"
                constraintText="Required when Other is selected"
                errorText={currentOtherError || undefined}
              >
                <Input
                  value={currentOtherName}
                  invalid={Boolean(currentOtherError)}
                  onChange={({ detail }) => setCurrentOtherName(detail.value)}
                  placeholder="e.g., Oracle Cloud Infrastructure"
                />
              </FormField>
            )}

            {!hasCurrentProvider && (
              <Box variant="small" color="text-status-inactive">
                Select where the workload currently runs.
              </Box>
            )}
          </SpaceBetween>
        </Container>

        <Container header={<Header variant="h2" description="Which providers should be evaluated? Select at least two (listed and other providers combined).">Target Providers</Header>}>
          <SpaceBetween size="s">
            <FormField label="Listed providers">
              <Multiselect
                selectedOptions={targetProviderIds.map(id => ({
                  value: id,
                  label: configuredName(id) || id,
                }))}
                onChange={({ detail }) => {
                  setTargetProviderIds(detail.selectedOptions.map(o => o.value || ''));
                }}
                options={targetProviderOptions.map(p => ({ value: p.id, label: p.name }))}
                placeholder="Select target providers"
                tokenLimit={5}
              />
            </FormField>

            <FormField
              label="Other providers"
              description="Add a provider not in the list (e.g. Oracle Cloud Infrastructure). The name you enter is shown throughout the assessment and results."
              constraintText="80 characters maximum"
              errorText={customInputError || undefined}
            >
              <SpaceBetween size="xs" direction="horizontal">
                <Input
                  value={customInput}
                  invalid={Boolean(customInputError)}
                  disabled={atTargetLimit}
                  onChange={({ detail }) => setCustomInput(detail.value)}
                  onKeyDown={({ detail }) => { if (detail.key === 'Enter') addCustomTarget(); }}
                  placeholder="e.g., Oracle Cloud Infrastructure"
                />
                <Button
                  onClick={addCustomTarget}
                  disabled={!customInput.trim() || Boolean(customInputError) || atTargetLimit}
                >
                  Add
                </Button>
              </SpaceBetween>
            </FormField>

            {customTargets.length > 0 && (
              <TokenGroup
                items={customTargets.map(c => ({ label: c.label, dismissLabel: `Remove ${c.label}` }))}
                onDismiss={({ detail }) => removeCustomTarget(customTargets[detail.itemIndex].id)}
              />
            )}

            {atTargetLimit && (
              <Box variant="small" color="text-status-inactive">
                Maximum of {TARGET_LIMIT} target providers. Remove one to add another.
              </Box>
            )}

            {effectiveTargetPlatforms.length < 2 ? (
              <Alert type="warning" header="Select at least two target providers">
                Every assessment requires at least two distinct targets. Listed and other providers both count toward this.
              </Alert>
            ) : (
              <Alert type="info" header="Provider comparison enabled">
                {effectiveTargetPlatforms.length} target providers will be scored. How solid the leading provider's lead is, and how gravity is spread, are calculated from the gravity evidence across these selected targets.
              </Alert>
            )}
          </SpaceBetween>
        </Container>

        <Container
          header={
            <Header variant="h2" description={`Rate the importance of each driver from ${priorityScale.min} (low) to ${priorityScale.max} (high). This helps us focus on gathering the most relevant details.`}>
              Strategic Priorities
            </Header>
          }
        >
          <SpaceBetween size="xs">
            {drivers.map(driver => (
              <PrioritySlider
                key={driver.id}
                driver={driver}
                priority={priorities.get(driver.id) || midPriority(driver.priorityRange)}
                onPriorityChange={(priority) => handlePriorityChange(driver.id, priority)}
              />
            ))}
          </SpaceBetween>
        </Container>

        <Box float="right">
          <Button variant="primary" onClick={handleContinue} disabled={!canContinue}>
            Start Assessment
          </Button>
        </Box>
      </SpaceBetween>
    </ContentLayout>
  );
};
