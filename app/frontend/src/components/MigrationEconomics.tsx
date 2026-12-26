/**
 * "When does moving clouds pay off?" on pages/Results: a browser-side comparison of staying on the current
 * provider, moving now, or moving when a spend commitment expires, from USD estimates the user enters.
 *
 * Nothing here changes the assessment results or provider gravity, and no input is sent to the server or
 * saved in a scenario or report: the comparison lives in this component's state and resets when the page
 * is left. Costs are cumulative, undiscounted USD over whole months; see utils/migrationEconomics.
 */
import { useState, type FC } from 'react';
import Badge from '@cloudscape-design/components/badge';
import Box from '@cloudscape-design/components/box';
import Button from '@cloudscape-design/components/button';
import ColumnLayout from '@cloudscape-design/components/column-layout';
import ExpandableSection from '@cloudscape-design/components/expandable-section';
import FormField from '@cloudscape-design/components/form-field';
import Input from '@cloudscape-design/components/input';
import Select from '@cloudscape-design/components/select';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Table from '@cloudscape-design/components/table';
import { colorBorderDividerDefault, colorTextStatusInfo, colorTextStatusSuccess } from '@cloudscape-design/design-tokens';
import {
  compareMigrationCosts,
  MAX_COMPARISON_MONTHS,
  parseComparisonMonths,
  parseUsdCents,
  type MigrationAssumptions,
  type MigrationOption,
} from '../utils/migrationEconomics';

/** An alternative target provider the user can compare moving to. */
type Destination = { id: string; name: string };

type Field = keyof MigrationAssumptions;
type InputValues = Record<Field, string>;
type DestinationCosts = Pick<InputValues, 'moveMonthly' | 'migrationCost'>;

type Draft = {
  /** Inputs shared by every destination. */
  sharedCosts: Omit<InputValues, keyof DestinationCosts>;
  destinationId: string | null;
  /** Each destination's estimates, kept when the user switches between destinations. */
  costsByDestination: Map<string, DestinationCosts>;
};

const EMPTY_DESTINATION_COSTS: DestinationCosts = { moveMonthly: '', migrationCost: '' };
const INITIAL_SHARED_COSTS: Draft['sharedCosts'] = {
  stayMonthly: '',
  stayMonthlyAfterExpiry: '',
  commitmentMonths: '0',
  commitmentMonthly: '0',
  reusableMonthly: '0',
  horizonMonths: '36',
};

// Illustrative amounts for a portable media-transcoding workload: a savings plan with 14 months left,
// $4,000 a month of it used by this workload, and $500 a month other workloads can absorb.
const EXAMPLE_SHARED_COSTS: Draft['sharedCosts'] = {
  stayMonthly: '8000',
  stayMonthlyAfterExpiry: '',
  commitmentMonths: '14',
  commitmentMonthly: '4000',
  reusableMonthly: '500',
  horizonMonths: '36',
};
const EXAMPLE_DESTINATION_COSTS: DestinationCosts = { moveMonthly: '6000', migrationCost: '8000' };
const EXAMPLE_DESTINATION_ID = 'gcp';

const OPTION_NAMES: Record<MigrationOption['id'], string> = {
  stay: 'Stay',
  'move-now': 'Move now',
  'move-at-expiry': 'Move at expiry',
};

const wholeDollars = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });

/** Format integer cents as USD, showing cents only when they are not zero ("$8,000", "$12.50"). */
const formatUsd = (cents: number): string => {
  const remainder = cents % 100;
  const dollars = wholeDollars.format((cents - remainder) / 100);
  return remainder === 0 ? dollars : `${dollars}.${String(remainder).padStart(2, '0')}`;
};

const formatMonths = (count: number): string => `${count} month${count === 1 ? '' : 's'}`;

const isDestinationField = (field: Field): field is keyof DestinationCosts =>
  field === 'moveMonthly' || field === 'migrationCost';

function parseField(field: Field, value: string): number | null {
  if (field === 'commitmentMonths') return parseComparisonMonths(value, 0);
  if (field === 'horizonMonths') return parseComparisonMonths(value, 1);
  return parseUsdCents(value);
}

/** Parse every input into assumptions for the comparison, or null while any input is blank or invalid. */
function parseAssumptions(inputs: InputValues, commitmentMonths: number | null): MigrationAssumptions | null {
  if (commitmentMonths === null) return null;
  const parsed = {} as MigrationAssumptions;
  for (const field of Object.keys(inputs) as Field[]) {
    // Without an active commitment, its monthly amounts do not apply even if hidden inputs still hold text.
    if (commitmentMonths === 0 && (field === 'commitmentMonthly' || field === 'reusableMonthly')) {
      parsed[field] = 0;
      continue;
    }
    // A blank post-expiry stay cost uses the same monthly cost as before expiry.
    const raw = field === 'stayMonthlyAfterExpiry' && (commitmentMonths === 0 || inputs[field].trim() === '')
      ? inputs.stayMonthly
      : inputs[field];
    const value = parseField(field, raw);
    if (value === null) return null;
    parsed[field] = value;
  }
  // The workload's share of the commitment is part of its monthly stay cost, so it cannot exceed it.
  if (parsed.commitmentMonths > 0 && parsed.commitmentMonthly > parsed.stayMonthly) return null;
  return parsed;
}

function breakEvenLabel(option: MigrationOption): string {
  if (option.id === 'stay') return 'Baseline';
  if (option.matchesStay) return 'Matches staying throughout';
  if (option.breakEvenMonth === null) return 'No break-even within period';
  return `Break-even at month ${option.breakEvenMonth}`;
}

interface MigrationEconomicsProps {
  /** Display name of the provider the workload runs on today. */
  source: string;
  /** Alternative target providers to compare moving to (at least one). */
  destinations: [Destination, ...Destination[]];
}

const MigrationEconomics: FC<MigrationEconomicsProps> = ({ source, destinations }) => {
  const [draft, setDraft] = useState<Draft>(() => ({
    sharedCosts: INITIAL_SHARED_COSTS,
    destinationId: destinations.length === 1 ? destinations[0].id : null,
    costsByDestination: new Map(),
  }));
  const [editing, setEditing] = useState(true);
  // The draft to return to while the example is loaded; null when the user's own inputs are shown.
  const [beforeExample, setBeforeExample] = useState<Draft | null>(null);

  const destination = destinations.find(item => item.id === draft.destinationId);
  const inputs: InputValues = {
    ...draft.sharedCosts,
    ...((destination && draft.costsByDestination.get(destination.id)) ?? EMPTY_DESTINATION_COSTS),
  };

  const commitmentMonths = parseComparisonMonths(inputs.commitmentMonths, 0);
  const hasCommitment = commitmentMonths !== null && commitmentMonths > 0;
  const assumptions = destination ? parseAssumptions(inputs, commitmentMonths) : null;
  const comparison = assumptions ? compareMigrationCosts(assumptions) : null;
  const highestTotal = comparison ? Math.max(...comparison.options.map(option => option.total)) : 0;
  const selectedDestination = destination ? { label: destination.name, value: destination.id } : null;

  /** Load the illustrative example (or restore the inputs it replaced), closing the assumptions while it shows. */
  const toggleExample = () => {
    if (beforeExample) {
      setDraft(beforeExample);
      setBeforeExample(null);
      setEditing(true);
      return;
    }
    const exampleDestination =
      destinations.find(item => item.id === EXAMPLE_DESTINATION_ID) ?? destination ?? destinations[0];
    setBeforeExample(draft);
    setDraft({
      sharedCosts: EXAMPLE_SHARED_COSTS,
      destinationId: exampleDestination.id,
      costsByDestination: new Map([[exampleDestination.id, EXAMPLE_DESTINATION_COSTS]]),
    });
    setEditing(false);
  };

  const updateInput = (field: Field, value: string) => {
    if (!isDestinationField(field)) {
      setDraft(previous => ({ ...previous, sharedCosts: { ...previous.sharedCosts, [field]: value } }));
      return;
    }
    if (!destination) return;
    setDraft(previous => {
      const costsByDestination = new Map(previous.costsByDestination);
      costsByDestination.set(destination.id, {
        ...(costsByDestination.get(destination.id) ?? EMPTY_DESTINATION_COSTS),
        [field]: value,
      });
      return { ...previous, costsByDestination };
    });
  };

  const renderInput = (field: Field, label: string, description?: string) => {
    const value = inputs[field];
    const monthField = field === 'commitmentMonths' || field === 'horizonMonths';
    const minimum = field === 'commitmentMonths' ? 0 : 1;
    const parsed = parseField(field, value);
    const stayCost = parseUsdCents(inputs.stayMonthly);
    const exceedsStayCost = field === 'commitmentMonthly' && hasCommitment
      && parsed !== null && stayCost !== null && parsed > stayCost;
    let errorText: string | undefined;
    if (exceedsStayCost) {
      errorText = 'The commitment used by this workload must fit within the monthly cost to stay.';
    } else if (value.trim() !== '' && parsed === null) {
      errorText = monthField
        ? `Enter a whole number from ${minimum} to ${MAX_COMPARISON_MONTHS}.`
        : 'Enter a nonnegative USD amount with up to two decimal places.';
    }
    return (
      <FormField label={label} description={description} errorText={errorText}>
        <Input
          value={value}
          disabled={isDestinationField(field) && !destination}
          ariaRequired={field !== 'stayMonthlyAfterExpiry'}
          inputMode={monthField ? 'numeric' : 'decimal'}
          onChange={({ detail }) => updateInput(field, detail.value)}
        />
      </FormField>
    );
  };

  return (
    <ExpandableSection
      variant="container"
      headerText="When does moving clouds pay off?"
      headerDescription="Compare the cost of staying, moving now, or waiting for your commitment to expire."
    >
      <SpaceBetween size="l">
        <SpaceBetween size="xs" direction="horizontal">
          <Button onClick={toggleExample}>{beforeExample ? 'Restore my inputs' : 'Load example'}</Button>
          {beforeExample && (
            <Box variant="small">Example mode. Edit the portable media assumptions to try different outcomes.</Box>
          )}
        </SpaceBetween>

        <div aria-live="polite" aria-atomic="true">
          {comparison && assumptions && destination ? (
            <>
              <Box variant="h3">{source} → {destination.name} over {formatMonths(assumptions.horizonMonths)}</Box>
              <Box fontSize="heading-m" fontWeight="bold">
                {comparison.lowestOptions.length === 1
                  ? `${OPTION_NAMES[comparison.lowestOptions[0].id]} costs least`
                  : `${comparison.lowestOptions.map(option => OPTION_NAMES[option.id]).join(' / ')} tie for lowest cost`}
              </Box>
              {comparison.savings > 0 && (
                <Box color="text-status-success">{formatUsd(comparison.savings)} less than staying</Box>
              )}
            </>
          ) : (
            <Box variant="small">
              {destination
                ? 'Complete the cost assumptions to see the comparison. Enter 0 for a one-time cost that does not apply.'
                : 'Choose a destination and enter its costs to see the comparison.'}
            </Box>
          )}
        </div>

        {comparison && assumptions && (
          <SpaceBetween size="m">
            <ColumnLayout columns={comparison.options.length === 3 ? 3 : 2} variant="text-grid">
              {comparison.options.map(option => {
                const lowest = comparison.lowestOptions.includes(option);
                return (
                  <SpaceBetween key={option.id} size="xs">
                    <SpaceBetween size="xs" direction="horizontal">
                      <Box fontWeight="bold">{OPTION_NAMES[option.id]}</Box>
                      {lowest && (
                        <Badge color="green">
                          {comparison.lowestOptions.length === 1 ? 'Lowest cost' : 'Tied for lowest'}
                        </Badge>
                      )}
                    </SpaceBetween>
                    <Box fontSize="display-l" fontWeight="bold">{formatUsd(option.total)}</Box>
                    <div aria-hidden="true" style={{ background: colorBorderDividerDefault, borderRadius: 4, overflow: 'hidden' }}>
                      <div style={{
                        background: lowest ? colorTextStatusSuccess : colorTextStatusInfo,
                        height: 6,
                        width: `${highestTotal === 0 ? 0 : (option.total / highestTotal) * 100}%`,
                      }} />
                    </div>
                    <Box variant="small">{breakEvenLabel(option)}</Box>
                  </SpaceBetween>
                );
              })}
            </ColumnLayout>

            {hasCommitment && (
              <Box variant="small">
                Moving now leaves {formatUsd(comparison.strandedMonthly)} per month in additional unused commitment
                through month {assumptions.commitmentMonths}.
                {assumptions.commitmentMonths >= assumptions.horizonMonths && (
                  <> Moving at expiry would start in month {assumptions.commitmentMonths + 1}, outside the comparison period.</>
                )}
                {comparison.strandedOutsideHorizon > 0 && (
                  <> The move-now total excludes {formatUsd(comparison.strandedOutsideHorizon)} due after that period.</>
                )}
              </Box>
            )}
          </SpaceBetween>
        )}

        <ExpandableSection
          headerText="Cost assumptions"
          headingTagOverride="h3"
          expanded={editing}
          onChange={({ detail }) => setEditing(detail.expanded)}
        >
          <SpaceBetween size="m">
            <Box variant="small">
              Enter future costs in USD. Enter 0 for costs or months that do not apply. Inputs stay on this page.
            </Box>
            <ColumnLayout columns={2}>
              <SpaceBetween size="m">
                <FormField label="Destination">
                  <Select
                    selectedOption={selectedDestination}
                    placeholder="Choose a destination"
                    options={destinations.map(item => ({ label: item.name, value: item.id }))}
                    onChange={({ detail }) => {
                      const destinationId = detail.selectedOption.value ?? null;
                      setDraft(previous => ({ ...previous, destinationId }));
                    }}
                  />
                </FormField>
                {renderInput(
                  'stayMonthly',
                  'Monthly cost to stay',
                  hasCommitment ? 'Include the workload’s current share of the commitment.' : undefined,
                )}
                {renderInput('moveMonthly', 'Monthly cost after moving', 'Include recurring costs such as cross-cloud traffic.')}
                {renderInput('migrationCost', 'One-time migration cost', 'Include cutover, data transfer and any period of dual operation.')}
              </SpaceBetween>
              <SpaceBetween size="m">
                {renderInput('horizonMonths', 'Months to compare')}
                {renderInput('commitmentMonths', 'Months until commitment expiry', 'Enter 0 if there is no active commitment.')}
                {hasCommitment && (
                  <>
                    {renderInput(
                      'stayMonthlyAfterExpiry',
                      'Monthly cost to stay after expiry',
                      'Optional. Leave blank to use the same monthly cost.',
                    )}
                    {renderInput(
                      'commitmentMonthly',
                      'Monthly commitment used by this workload',
                      'Enter only the portion of future payments this workload would otherwise use.',
                    )}
                    {renderInput(
                      'reusableMonthly',
                      'Monthly commitment other workloads can absorb',
                      'Count existing or planned spend that would use the commitment freed by the move.',
                    )}
                  </>
                )}
              </SpaceBetween>
            </ColumnLayout>
          </SpaceBetween>
        </ExpandableSection>

        {comparison && assumptions && (
          <ExpandableSection headerText="How costs are calculated" headingTagOverride="h3">
            <SpaceBetween size="s">
              <Box variant="p">
                Totals use undiscounted USD and exclude payments already made. Monthly costs are constant within
                each phase. Moving now starts in month 1. Moving at expiry starts in the month after expiry.
                Migration costs are charged at cutover. Break-even is the first month at or after cutover when
                moving costs at most as much as staying through the rest of the comparison period.
              </Box>
              <Table
                variant="embedded"
                ariaLabels={{ tableLabel: 'Cumulative cost breakdown in USD' }}
                items={comparison.options}
                columnDefinitions={[
                  { id: 'option', header: 'Option', cell: item => OPTION_NAMES[item.id], isRowHeader: true },
                  { id: 'source', header: 'Operation before move', cell: item => formatUsd(item.sourceCost) },
                  { id: 'destination', header: 'Operation after move', cell: item => formatUsd(item.destinationCost) },
                  { id: 'commitment', header: 'Extra unused commitment', cell: item => formatUsd(item.strandedCost) },
                  { id: 'cutover', header: 'Migration', cell: item => formatUsd(item.migrationCost) },
                  { id: 'total', header: 'Total', cell: item => formatUsd(item.total) },
                ]}
              />
            </SpaceBetween>
          </ExpandableSection>
        )}
      </SpaceBetween>
    </ExpandableSection>
  );
};

export default MigrationEconomics;
