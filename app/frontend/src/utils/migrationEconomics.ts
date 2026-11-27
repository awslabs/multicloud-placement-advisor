/** The comparison uses whole months and integer cents for exact totals and ties. */
export const MAX_COMPARISON_MONTHS = 120;
const MAX_CENTS = Math.floor(Number.MAX_SAFE_INTEGER / (2 * MAX_COMPARISON_MONTHS + 1));

export function parseUsdCents(value: string): number | null {
  const match = /^\$?(?=\d|\.\d)(\d*|\d{1,3}(?:,\d{3})+)(?:\.(\d{0,2}))?$/.exec(value.trim());
  if (!match) return null;
  const cents = Number(match[1].replace(/,/g, '')) * 100 + Number((match[2] ?? '').padEnd(2, '0'));
  return cents <= MAX_CENTS ? cents : null;
}

export function parseComparisonMonths(value: string, minimum: number): number | null {
  const trimmed = value.trim();
  if (!/^\d+$/.test(trimmed)) return null;
  const months = Number(trimmed);
  return months >= minimum && months <= MAX_COMPARISON_MONTHS ? months : null;
}

export type MigrationAssumptions = {
  stayMonthly: number;
  stayMonthlyAfterExpiry: number;
  moveMonthly: number;
  migrationCost: number;
  commitmentMonthly: number;
  reusableMonthly: number;
  commitmentMonths: number;
  horizonMonths: number;
};

export type MigrationOption = {
  id: 'stay' | 'move-now' | 'move-at-expiry';
  sourceCost: number;
  destinationCost: number;
  strandedCost: number;
  migrationCost: number;
  total: number;
  /** First month at or after cutover at or below the stay total through the rest of the horizon. */
  breakEvenMonth: number | null;
  matchesStay: boolean;
};

export function compareMigrationCosts(assumptions: MigrationAssumptions) {
  const {
    stayMonthly, stayMonthlyAfterExpiry, moveMonthly, migrationCost,
    commitmentMonthly, reusableMonthly, commitmentMonths, horizonMonths,
  } = assumptions;
  const strandedMonthly = commitmentMonths > 0 ? Math.max(0, commitmentMonthly - reusableMonthly) : 0;

  function costToStay(months: number) {
    if (commitmentMonths === 0) return months * stayMonthly;
    return Math.min(months, commitmentMonths) * stayMonthly
      + Math.max(0, months - commitmentMonths) * stayMonthlyAfterExpiry;
  }

  function costThrough(month: number, waitMonths: number) {
    const movedMonths = Math.max(0, month - waitMonths);
    const strandedMonths = Math.max(0, Math.min(month, commitmentMonths) - waitMonths);
    const sourceCost = costToStay(month - movedMonths);
    const destinationCost = movedMonths * moveMonthly;
    const strandedCost = strandedMonths * strandedMonthly;
    const cutoverCost = movedMonths > 0 ? migrationCost : 0;
    return {
      sourceCost, destinationCost, strandedCost, migrationCost: cutoverCost,
      total: sourceCost + destinationCost + strandedCost + cutoverCost,
    };
  }

  function option(id: MigrationOption['id'], waitMonths: number | null): MigrationOption {
    const sourceMonths = waitMonths ?? horizonMonths;
    let breakEvenMonth: number | null = null;
    let matchesStay = true;
    for (let month = sourceMonths + 1; month <= horizonMonths; month += 1) {
      const difference = costThrough(month, sourceMonths).total - costToStay(month);
      if (difference !== 0) matchesStay = false;
      if (difference > 0) {
        breakEvenMonth = null;
      } else {
        breakEvenMonth ??= month;
      }
    }
    return { id, ...costThrough(horizonMonths, sourceMonths), breakEvenMonth, matchesStay };
  }

  const stay = option('stay', null);
  const options = [stay, option('move-now', 0)];
  if (commitmentMonths > 0 && commitmentMonths < horizonMonths) {
    options.push(option('move-at-expiry', commitmentMonths));
  }
  const lowestCost = Math.min(...options.map(row => row.total));
  return {
    options,
    lowestOptions: options.filter(row => row.total === lowestCost),
    savings: stay.total - lowestCost,
    strandedMonthly,
    strandedOutsideHorizon: strandedMonthly * Math.max(0, commitmentMonths - horizonMonths),
  };
}
