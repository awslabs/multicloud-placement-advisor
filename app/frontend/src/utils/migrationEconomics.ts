/**
 * Browser-side cost comparison for staying on the current provider, moving now, or moving when a spend
 * commitment expires, on pages/Results.
 *
 * Amounts are integer USD cents and durations are whole months, so totals, break-even months and ties are
 * exact. Nothing here reads the assessment result or is sent to the server: the comparison uses only the
 * amounts the user types, and they are kept out of saved scenarios and reports.
 */

/** Longest comparison period, in months, that the form accepts. */
export const MAX_COMPARISON_MONTHS = 120;

/**
 * Largest single monthly amount, in cents, that keeps every total exact (within Number.MAX_SAFE_INTEGER):
 * a comparison can add two 120-month sides (source and destination, or destination and unused commitment)
 * and one one-time migration cost.
 */
const MAX_CENTS = Math.floor(Number.MAX_SAFE_INTEGER / (2 * MAX_COMPARISON_MONTHS + 1));

/**
 * Parse a nonnegative USD amount to integer cents, or null when the text is not one.
 *
 * Accepts an optional leading "$", comma-grouped thousands, and up to two decimal places. Rejects negative
 * amounts, exponents, misplaced grouping, and amounts too large to add up exactly.
 */
export function parseUsdCents(value: string): number | null {
  const match = /^\$?(?=\d|\.\d)(\d*|\d{1,3}(?:,\d{3})+)(?:\.(\d{0,2}))?$/.exec(value.trim());
  if (!match) return null;
  const dollars = Number(match[1].replace(/,/g, ''));
  const cents = dollars * 100 + Number((match[2] ?? '').padEnd(2, '0'));
  return Number.isSafeInteger(cents) && cents <= MAX_CENTS ? cents : null;
}

/**
 * Parse a whole number of months within `minimum`..MAX_COMPARISON_MONTHS, or null when the text is not one.
 */
export function parseComparisonMonths(value: string, minimum: number): number | null {
  const text = value.trim();
  if (!/^\d+$/.test(text)) return null;
  const months = Number(text);
  return months >= minimum && months <= MAX_COMPARISON_MONTHS ? months : null;
}

/** The user's cost assumptions for one comparison (amounts in USD cents, durations in months). */
export type MigrationAssumptions = {
  /** Monthly cost to stay on the current provider, including the workload's share of an active commitment. */
  stayMonthly: number;
  /** Monthly cost to stay once the commitment expires (same as `stayMonthly` when the user leaves it blank). */
  stayMonthlyAfterExpiry: number;
  /** Monthly cost after moving to the destination, including recurring cross-cloud charges. */
  moveMonthly: number;
  /** One-time cost of the move, charged once at cutover. */
  migrationCost: number;
  /** Monthly commitment used by this workload, which moving frees. */
  commitmentMonthly: number;
  /** Monthly part of the freed commitment that other workloads can absorb. */
  reusableMonthly: number;
  /** Months until the commitment expires (0 when there is none). */
  commitmentMonths: number;
  /** Months to compare (at least 1). */
  horizonMonths: number;
};

/** One timing option compared: staying, moving now, or moving when the commitment expires. */
export type MigrationOption = {
  id: 'stay' | 'move-now' | 'move-at-expiry';
  /** Cost on the current provider through the comparison period. */
  sourceCost: number;
  /** Cost on the destination through the comparison period. */
  destinationCost: number;
  /** Additional unused commitment while the commitment is still active. */
  strandedCost: number;
  /** One-time migration cost, once at cutover (0 before cutover and for staying). */
  migrationCost: number;
  /** Sum of the four cost parts. */
  total: number;
  /**
   * First month at or after cutover whose cumulative cost is at most staying's and stays at most staying's
   * through the rest of the comparison period; null when there is no such month.
   */
  breakEvenMonth: number | null;
  /** True when cumulative cost equals staying's every month from cutover through the comparison period. */
  matchesStay: boolean;
};

/** The comparison of the feasible options and the commitment left unused if the workload moves now. */
export type MigrationComparison = {
  options: MigrationOption[];
  /** The option or options with the lowest total (exact cent ties are kept). */
  lowestOptions: MigrationOption[];
  /** How much less the lowest-cost option costs than staying (0 when staying is among the lowest). */
  savings: number;
  /** Monthly commitment left unused after moving now: max(0, commitmentMonthly - reusableMonthly), else 0. */
  strandedMonthly: number;
  /** Unused commitment for moving now that falls due after the comparison period. */
  strandedOutsideHorizon: number;
};

/**
 * Compare staying, moving now, and (when the commitment expires inside the period) moving at expiry.
 *
 * The caller passes values from the form parsers: nonnegative integer cents, whole months, and
 * `horizonMonths` at least 1. Migration cost is charged once at cutover. Moving at expiry is offered only
 * when a commitment is active and expires before the comparison period ends.
 */
export function compareMigrationCosts(assumptions: MigrationAssumptions): MigrationComparison {
  const {
    stayMonthly, stayMonthlyAfterExpiry, moveMonthly, migrationCost,
    commitmentMonthly, reusableMonthly, commitmentMonths, horizonMonths,
  } = assumptions;

  const hasCommitment = commitmentMonths > 0;
  const strandedMonthly = hasCommitment ? Math.max(0, commitmentMonthly - reusableMonthly) : 0;

  /** Cumulative cost of staying through `months` months: at the pre-expiry rate, then at the post-expiry rate. */
  const costToStay = (months: number): number => {
    if (!hasCommitment) return months * stayMonthly;
    const beforeExpiry = Math.min(months, commitmentMonths);
    const afterExpiry = Math.max(0, months - commitmentMonths);
    return beforeExpiry * stayMonthly + afterExpiry * stayMonthlyAfterExpiry;
  };

  /** Cumulative cost breakdown when the move happens after `waitMonths` months, through `month`. */
  const costThrough = (month: number, waitMonths: number) => {
    const monthsMoved = Math.max(0, month - waitMonths);
    const sourceCost = costToStay(month - monthsMoved);
    const destinationCost = monthsMoved * moveMonthly;
    const strandedMonths = Math.max(0, Math.min(month, commitmentMonths) - waitMonths);
    const strandedCost = strandedMonths * strandedMonthly;
    const cutoverCost = monthsMoved > 0 ? migrationCost : 0;
    return {
      sourceCost,
      destinationCost,
      strandedCost,
      migrationCost: cutoverCost,
      total: sourceCost + destinationCost + strandedCost + cutoverCost,
    };
  };

  /**
   * Build one option: `waitMonths` is the month the move happens after, or null to stay throughout.
   * Break-even is evaluated from the first month after cutover through the end of the period; a month
   * above staying clears an earlier candidate, so a temporary dip does not count as break-even.
   */
  const option = (id: MigrationOption['id'], waitMonths: number | null): MigrationOption => {
    const sourceMonths = waitMonths ?? horizonMonths;
    let breakEvenMonth: number | null = null;
    let matchesStay = true;
    for (let month = sourceMonths + 1; month <= horizonMonths; month += 1) {
      const difference = costThrough(month, sourceMonths).total - costToStay(month);
      if (difference !== 0) matchesStay = false;
      if (difference > 0) breakEvenMonth = null;
      else breakEvenMonth ??= month;
    }
    return { id, ...costThrough(horizonMonths, sourceMonths), breakEvenMonth, matchesStay };
  };

  const options: MigrationOption[] = [option('stay', null), option('move-now', 0)];
  if (hasCommitment && commitmentMonths < horizonMonths) {
    options.push(option('move-at-expiry', commitmentMonths));
  }

  const lowestCost = Math.min(...options.map(row => row.total));
  return {
    options,
    lowestOptions: options.filter(row => row.total === lowestCost),
    savings: options[0].total - lowestCost,
    strandedMonthly,
    strandedOutsideHorizon: strandedMonthly * Math.max(0, commitmentMonths - horizonMonths),
  };
}
