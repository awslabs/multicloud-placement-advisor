/**
 * Workload context page: the first step of an interactive assessment.
 *
 * The user names and describes the workload, picks the current provider and two or more target providers
 * (from the providers.json entries flagged for each list, or typed in with "Other"), and sets a priority for each driver (drivers.json). On
 * Continue the page stores `workloadInfo` and `driverPriorities` in sessionStorage and opens the Assessment page.
 * Opening this page clears any earlier assessment from the session.
 *
 * A name typed with "Other" is checked as the user types (after a short pause) against the providers already
 * offered (utils/providerMatching): a name that produces an id already in use shows an error and cannot be used;
 * a name that resembles a provider shows a warning and can be used once the user confirms it.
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
import { checkProviderName, providerIdFromName, type KnownProvider, type ProviderNameCheck } from '../utils/providerMatching';
import { useDebouncedValue } from '../utils/useDebouncedValue';
import { clearAssessmentSession } from '../utils/session';

/** How long the typed name has to stay unchanged before its check is shown. */
const CHECK_DELAY_MS = 500;

/** The error to show under a typed name: unusable or duplicate names only. */
const errorOf = (check: ProviderNameCheck): string | undefined =>
  check.status === 'invalid' || check.status === 'duplicate' ? check.message : undefined;

/** Render the workload context form and save it to the session on Continue. */
export const WorkloadContext: FC = () => {
  const navigate = useNavigate();
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');
  const [providers, setProviders] = useState<ProviderEntry[]>([]);
  const [currentProviderId, setCurrentProviderId] = useState('');
  const [currentOtherName, setCurrentOtherName] = useState('');
  const [isCurrentOther, setIsCurrentOther] = useState(false);
  // The typed current provider the user confirmed is a different provider from the ones it resembles.
  const [confirmedCurrentName, setConfirmedCurrentName] = useState('');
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

  /** Load the drivers and the providers, and set every driver's priority to the middle of its range. A failed
   *  load shows the error with a Retry button. */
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

  /** Set one driver's priority. */
  const handlePriorityChange = (driverId: string, priority: number) => {
    const newPriorities = new Map(priorities);
    newPriorities.set(driverId, priority);
    setPriorities(newPriorities);
  };

  /* ---- Current provider logic ---- */

  /** Choose the current provider from the list. "other" shows the name box; any other id selects that provider. */
  const selectCurrentProvider = (id: string) => {
    setConfirmedCurrentName('');
    if (id === 'other') {
      setIsCurrentOther(true);
      setCurrentProviderId('');
    } else {
      setIsCurrentOther(false);
      setCurrentOtherName('');
      setCurrentProviderId(id);
    }
  };

  /** Close the "Other" name box for the current provider and clear the choice. */
  const cancelCurrentOther = () => {
    setIsCurrentOther(false);
    setCurrentOtherName('');
    setConfirmedCurrentName('');
    setCurrentProviderId('');
  };

  // providers.json fills both choices: the current-provider list shows the providers with isCurrent, the target
  // list those with isTarget. "Other" adds a provider that is not in the file: one for the current provider, any
  // number of targets. A typed name is checked against every listed provider, whichever lists it is in.
  /** The name providers.json gives a provider id, or undefined when the id is not listed. */
  const configuredName = (id: string) => providers.find(p => p.id === id)?.name;
  const listedProviders: KnownProvider[] = providers.map(p => ({ id: p.id, name: p.name }));
  const currentProviderOptions = providers.filter(p => p.isCurrent);
  const targetProviderOptions = providers.filter(p => p.isTarget);

  // A typed current provider gets an id like a typed target, so the same provider named as a target matches it.
  // The shown check follows the typing after a pause; whether the name can be used is decided on the live name.
  const [checkedCurrentName, flushCurrentName] = useDebouncedValue(currentOtherName, CHECK_DELAY_MS);
  const shownCurrentCheck = checkProviderName(checkedCurrentName, listedProviders);
  const liveCurrentCheck = checkProviderName(currentOtherName, listedProviders);
  const isCurrentConfirmed = confirmedCurrentName !== '' && confirmedCurrentName === currentOtherName.trim();
  const currentOtherError = isCurrentOther ? errorOf(shownCurrentCheck) : undefined;
  const currentOtherWarning = isCurrentOther && shownCurrentCheck.status === 'similar' && !isCurrentConfirmed
    ? shownCurrentCheck.message
    : undefined;

  /** Accept the typed current provider as different from the providers it resembles. When the shown check lags
   *  the typing, the first click only brings the check up to date. */
  const confirmCurrentOther = () => {
    if (checkedCurrentName !== currentOtherName) {
      flushCurrentName();
      return;
    }
    setConfirmedCurrentName(currentOtherName.trim());
  };

  const resolvedCurrentProvider = isCurrentOther
    ? providerIdFromName(currentOtherName)
    : currentProviderId;

  const hasCurrentProvider = isCurrentOther
    ? liveCurrentCheck.status === 'unique' || (liveCurrentCheck.status === 'similar' && isCurrentConfirmed)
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

  // Check the pending custom name against the listed providers and the names already added (empty shows nothing).
  const knownForTargets: KnownProvider[] = [
    ...listedProviders,
    ...customTargets.map(c => ({ id: c.id, name: c.label })),
  ];
  const [checkedCustomInput, flushCustomInput] = useDebouncedValue(customInput, CHECK_DELAY_MS);
  const shownCustomCheck = checkProviderName(checkedCustomInput, knownForTargets);
  const customInputError = errorOf(shownCustomCheck);
  const customInputWarning = shownCustomCheck.status === 'similar' ? shownCustomCheck.message : undefined;

  // Add (or, with `confirmed`, Confirm) the typed name. The check runs on the live name at once: a duplicate or
  // unusable name is never added, and a similar one only when the user confirmed the warning shown for it.
  /** Add the typed name to the target providers. A duplicate or unusable name is never added; a similar name is
   *  added only when `confirmed` is true and the warning shown is for the name as typed. Nothing is added at the
   *  target limit. */
  const addCustomTarget = (confirmed: boolean) => {
    const isShownCheckCurrent = checkedCustomInput === customInput;
    flushCustomInput();
    const check = checkProviderName(customInput, knownForTargets);
    if (atTargetLimit) return;
    const canAdd = check.status === 'unique' || (check.status === 'similar' && confirmed && isShownCheckCurrent);
    if (!canAdd) return;
    setCustomTargets(prev => [...prev, { id: check.id, label: customInput.trim() }]);
    setCustomInput('');
  };

  /** Remove a typed target provider by its id. */
  const removeCustomTarget = (id: string) =>
    setCustomTargets(prev => prev.filter(c => c.id !== id));

  /* ---- Form state ---- */

  /** Save the workload context (`workloadInfo`) and the driver priorities (`driverPriorities`) to sessionStorage
   *  and open the Assessment page. Does nothing until every required field is valid. */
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
                errorText={currentOtherError}
                warningText={currentOtherWarning}
              >
                <SpaceBetween size="xs" direction="horizontal">
                  <Input
                    value={currentOtherName}
                    invalid={Boolean(currentOtherError)}
                    warning={Boolean(currentOtherWarning)}
                    onChange={({ detail }) => { setCurrentOtherName(detail.value); setConfirmedCurrentName(''); }}
                    placeholder="e.g., Oracle Cloud Infrastructure"
                  />
                  {currentOtherWarning && <Button onClick={confirmCurrentOther}>Confirm</Button>}
                  {(currentOtherError || currentOtherWarning) && <Button onClick={cancelCurrentOther}>Cancel</Button>}
                </SpaceBetween>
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
              errorText={customInputError}
              warningText={customInputWarning}
            >
              <SpaceBetween size="xs" direction="horizontal">
                <Input
                  value={customInput}
                  invalid={Boolean(customInputError)}
                  warning={Boolean(customInputWarning)}
                  disabled={atTargetLimit}
                  onChange={({ detail }) => setCustomInput(detail.value)}
                  onKeyDown={({ detail }) => { if (detail.key === 'Enter') addCustomTarget(false); }}
                  placeholder="e.g., Oracle Cloud Infrastructure"
                />
                {customInputWarning && (
                  <Button onClick={() => addCustomTarget(true)} disabled={atTargetLimit}>Confirm</Button>
                )}
                {!customInputError && !customInputWarning && (
                  <Button onClick={() => addCustomTarget(false)} disabled={!customInput.trim() || atTargetLimit}>
                    Add
                  </Button>
                )}
                <Button onClick={() => setCustomInput('')} disabled={!customInput}>Cancel</Button>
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
