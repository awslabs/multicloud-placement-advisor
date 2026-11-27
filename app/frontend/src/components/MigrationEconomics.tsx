import { useState } from 'react';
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
  compareMigrationCosts, MAX_COMPARISON_MONTHS, parseComparisonMonths, parseUsdCents,
  type MigrationAssumptions, type MigrationOption,
} from '../utils/migrationEconomics';

type Destination = { id: string; name: string };
type Field = keyof MigrationAssumptions;
type Inputs = Record<Field, string>;
type DestinationCosts = Pick<Inputs, 'moveMonthly' | 'migrationCost'>;
type Draft = {
  sharedCosts: Omit<Inputs, keyof DestinationCosts>;
  destinationId: string | null;
  costsByDestination: Map<string, DestinationCosts>;
};

const INITIAL_COSTS: DestinationCosts = { moveMonthly: '', migrationCost: '' };
const INITIAL_SHARED_COSTS: Draft['sharedCosts'] = {
  stayMonthly: '', stayMonthlyAfterExpiry: '',
  commitmentMonths: '0', commitmentMonthly: '0', reusableMonthly: '0', horizonMonths: '36',
};

// Illustrative amounts for the portable media scenario, whose source commitment expires after 14 months.
const EXAMPLE_SHARED_COSTS: Draft['sharedCosts'] = {
  stayMonthly: '8000', stayMonthlyAfterExpiry: '',
  commitmentMonths: '14', commitmentMonthly: '4000', reusableMonthly: '500', horizonMonths: '36',
};

const OPTION_NAMES: Record<MigrationOption['id'], string> = {
  stay: 'Stay',
  'move-now': 'Move now',
  'move-at-expiry': 'Move at expiry',
};

const wholeDollars = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
const usd = (cents: number) => {
  const fraction = cents % 100;
  const dollars = wholeDollars.format((cents - fraction) / 100);
  return fraction === 0 ? dollars : `${dollars}.${String(fraction).padStart(2, '0')}`;
};
const months = (count: number) => `${count} month${count === 1 ? '' : 's'}`;
const isDestinationField = (field: Field): field is keyof DestinationCosts =>
  field === 'moveMonthly' || field === 'migrationCost';

function parseField(field: Field, value: string) {
  if (field === 'commitmentMonths') return parseComparisonMonths(value, 0);
  if (field === 'horizonMonths') return parseComparisonMonths(value, 1);
  return parseUsdCents(value);
}

function parseAssumptions(inputs: Inputs, commitmentMonths: number | null): MigrationAssumptions | null {
  if (commitmentMonths === null) return null;
  const parsed = {} as MigrationAssumptions;
  for (const field of Object.keys(inputs) as Field[]) {
    if (commitmentMonths === 0 && (field === 'commitmentMonthly' || field === 'reusableMonthly')) {
      parsed[field] = 0;
      continue;
    }
    const raw = field === 'stayMonthlyAfterExpiry' && (commitmentMonths === 0 || inputs[field].trim() === '')
      ? inputs.stayMonthly
      : inputs[field];
    const value = parseField(field, raw);
    if (value === null) return null;
    parsed[field] = value;
  }
  if (parsed.commitmentMonths > 0 && parsed.commitmentMonthly > parsed.stayMonthly) return null;
  return parsed;
}

function breakEvenLabel(option: MigrationOption) {
  if (option.id === 'stay') return 'Baseline';
  if (option.matchesStay) return 'Matches staying throughout';
  if (option.breakEvenMonth === null) return 'No break-even within period';
  return `Break-even at month ${option.breakEvenMonth}`;
}

export default function MigrationEconomics({
  source, destinations,
}: {
  source: string;
  destinations: [Destination, ...Destination[]];
}) {
  const [draft, setDraft] = useState<Draft>(() => ({
    sharedCosts: INITIAL_SHARED_COSTS,
    destinationId: destinations.length === 1 ? destinations[0].id : null,
    costsByDestination: new Map(),
  }));
  const [editing, setEditing] = useState(true);
  const [beforeExample, setBeforeExample] = useState<Draft | null>(null);
  const destination = destinations.find(item => item.id === draft.destinationId);
  const inputs = {
    ...draft.sharedCosts,
    ...((destination && draft.costsByDestination.get(destination.id)) ?? INITIAL_COSTS),
  };

  const commitmentMonths = parseComparisonMonths(inputs.commitmentMonths, 0);
  const hasCommitment = commitmentMonths !== null && commitmentMonths > 0;
  const assumptions = destination ? parseAssumptions(inputs, commitmentMonths) : null;
  const comparison = assumptions && compareMigrationCosts(assumptions);
  const highestTotal = comparison ? Math.max(...comparison.options.map(option => option.total)) : 0;
  const selectedDestination = destination ? { label: destination.name, value: destination.id } : null;

  const toggleExample = () => {
    if (beforeExample) {
      setDraft(beforeExample);
      setEditing(true);
      setBeforeExample(null);
      return;
    }
    const exampleDestination = destinations.find(item => item.id === 'gcp') ?? destination ?? destinations[0];
    setBeforeExample(draft);
    setDraft({
      sharedCosts: EXAMPLE_SHARED_COSTS,
      destinationId: exampleDestination.id,
      costsByDestination: new Map([[exampleDestination.id, { moveMonthly: '6000', migrationCost: '8000' }]]),
    });
    setEditing(false);
  };

  const updateInput = (field: Field, value: string) => {
    if (!isDestinationField(field)) {
      setDraft(previous => ({ ...previous, sharedCosts: { ...previous.sharedCosts, [field]: value } }));
    } else if (destination) {
      setDraft(previous => {
        const costsByDestination = new Map(previous.costsByDestination);
        const costs = costsByDestination.get(destination.id) ?? INITIAL_COSTS;
        costsByDestination.set(destination.id, { ...costs, [field]: value });
        return { ...previous, costsByDestination };
      });
    }
  };

  const input = (field: Field, label: string, description?: string) => {
    const value = inputs[field];
    const monthField = field === 'commitmentMonths' || field === 'horizonMonths';
    const minimum = field === 'commitmentMonths' ? 0 : 1;
    const amount = parseField(field, value);
    const stayCost = parseUsdCents(inputs.stayMonthly);
    const exceedsStayCost = field === 'commitmentMonthly' && hasCommitment
      && amount !== null && stayCost !== null && amount > stayCost;
    let errorText: string | undefined;
    if (exceedsStayCost) {
      errorText = 'The commitment used by this workload must fit within the monthly cost to stay.';
    } else if (value.trim() !== '' && amount === null) {
      errorText = monthField
        ? `Enter a whole number from ${minimum} to ${MAX_COMPARISON_MONTHS}.`
        : 'Enter a nonnegative USD amount with up to two decimal places.';
    }
    return (
      <FormField
        label={label}
        description={description}
        errorText={errorText}
      >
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
          {beforeExample && <Box variant="small">Example mode. Edit the portable media assumptions to try different outcomes.</Box>}
        </SpaceBetween>
        <div aria-live="polite" aria-atomic="true">
          {comparison && assumptions && destination ? (
            <>
              <Box variant="h3">{source} → {destination.name} over {months(assumptions.horizonMonths)}</Box>
              <Box fontSize="heading-m" fontWeight="bold">
                {comparison.lowestOptions.length === 1
                  ? `${OPTION_NAMES[comparison.lowestOptions[0].id]} costs least`
                  : `${comparison.lowestOptions.map(option => OPTION_NAMES[option.id]).join(' / ')} tie for lowest cost`}
              </Box>
              {comparison.savings > 0 && (
                <Box color="text-status-success">{usd(comparison.savings)} less than staying</Box>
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
                      {lowest && <Badge color="green">{comparison.lowestOptions.length === 1 ? 'Lowest cost' : 'Tied for lowest'}</Badge>}
                    </SpaceBetween>
                    <Box fontSize="display-l" fontWeight="bold">{usd(option.total)}</Box>
                    <div aria-hidden="true" style={{ background: colorBorderDividerDefault, borderRadius: 4, overflow: 'hidden' }}>
                      <div style={{
                        background: lowest ? colorTextStatusSuccess : colorTextStatusInfo,
                        height: 6,
                        width: `${highestTotal === 0 ? 0 : option.total / highestTotal * 100}%`,
                      }} />
                    </div>
                    <Box variant="small">{breakEvenLabel(option)}</Box>
                  </SpaceBetween>
                );
              })}
            </ColumnLayout>
            {hasCommitment && (
              <Box variant="small">
                Moving now leaves {usd(comparison.strandedMonthly)} per month in additional unused commitment
                through month {assumptions.commitmentMonths}.
                {assumptions.commitmentMonths >= assumptions.horizonMonths && (
                  <> Moving at expiry would start in month {assumptions.commitmentMonths + 1}, outside the comparison period.</>
                )}
                {comparison.strandedOutsideHorizon > 0 && (
                  <> The move-now total excludes {usd(comparison.strandedOutsideHorizon)} due after that period.</>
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
                {input('stayMonthly', 'Monthly cost to stay', hasCommitment ? 'Include the workload’s current share of the commitment.' : undefined)}
                {input('moveMonthly', 'Monthly cost after moving', 'Include recurring costs such as cross-cloud traffic.')}
                {input('migrationCost', 'One-time migration cost', 'Include cutover, data transfer and any period of dual operation.')}
              </SpaceBetween>
              <SpaceBetween size="m">
                {input('horizonMonths', 'Months to compare')}
                {input('commitmentMonths', 'Months until commitment expiry', 'Enter 0 if there is no active commitment.')}
                {hasCommitment && (
                  <>
                    {input('stayMonthlyAfterExpiry', 'Monthly cost to stay after expiry', 'Optional. Leave blank to use the same monthly cost.')}
                    {input('commitmentMonthly', 'Monthly commitment used by this workload', 'Enter only the portion of future payments this workload would otherwise use.')}
                    {input('reusableMonthly', 'Monthly commitment other workloads can absorb', 'Count existing or planned spend that would use the commitment freed by the move.')}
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
                  { id: 'source', header: 'Operation before move', cell: item => usd(item.sourceCost) },
                  { id: 'destination', header: 'Operation after move', cell: item => usd(item.destinationCost) },
                  { id: 'commitment', header: 'Extra unused commitment', cell: item => usd(item.strandedCost) },
                  { id: 'cutover', header: 'Migration', cell: item => usd(item.migrationCost) },
                  { id: 'total', header: 'Total', cell: item => usd(item.total) },
                ]}
              />
            </SpaceBetween>
          </ExpandableSection>
        )}
      </SpaceBetween>
    </ExpandableSection>
  );
}
