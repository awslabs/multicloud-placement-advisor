import { describe, expect, it } from 'vitest';
import {
  compareMigrationCosts,
  MAX_COMPARISON_MONTHS,
  parseComparisonMonths,
  parseUsdCents,
  type MigrationAssumptions,
} from './migrationEconomics';

/**
 * A portable media workload on AWS with 14 months left on a savings plan: $8,000 a month to stay (of
 * which $4,000 is the plan), $6,000 a month and $8,000 one-time to move to GCP, and $500 a month of the
 * freed plan absorbed by other workloads.
 */
const portableMedia: MigrationAssumptions = {
  stayMonthly: 800_000,
  stayMonthlyAfterExpiry: 800_000,
  moveMonthly: 600_000,
  migrationCost: 800_000,
  commitmentMonthly: 400_000,
  reusableMonthly: 50_000,
  commitmentMonths: 14,
  horizonMonths: 36,
};

describe('compareMigrationCosts', () => {
  it('compares staying, moving now and moving at expiry, charging cutover once and only new unused commitment', () => {
    const { options, lowestOptions, savings, strandedMonthly, strandedOutsideHorizon } =
      compareMigrationCosts(portableMedia);
    expect(options.map(option => option.id)).toEqual(['stay', 'move-now', 'move-at-expiry']);

    const [stay, now, expiry] = options;
    expect(stay).toMatchObject({
      total: 28_800_000, sourceCost: 28_800_000, destinationCost: 0, strandedCost: 0, migrationCost: 0,
      breakEvenMonth: null, matchesStay: true,
    });
    expect(now).toMatchObject({
      total: 27_300_000, sourceCost: 0, destinationCost: 21_600_000, strandedCost: 4_900_000,
      migrationCost: 800_000, breakEvenMonth: 29, matchesStay: false,
    });
    expect(expiry).toMatchObject({
      total: 25_200_000, sourceCost: 11_200_000, destinationCost: 13_200_000, strandedCost: 0,
      migrationCost: 800_000, breakEvenMonth: 18, matchesStay: false,
    });
    expect(lowestOptions.map(option => option.id)).toEqual(['move-at-expiry']);
    expect(savings).toBe(3_600_000);
    expect(strandedMonthly).toBe(350_000);
    expect(strandedOutsideHorizon).toBe(0);
  });

  it('moves now when other workloads can absorb more of the freed commitment', () => {
    const { options, lowestOptions, savings, strandedMonthly } =
      compareMigrationCosts({ ...portableMedia, reusableMonthly: 350_000 });
    expect(strandedMonthly).toBe(50_000);
    expect(options[1]).toMatchObject({ total: 23_100_000, strandedCost: 700_000, breakEvenMonth: 6 });
    expect(options[1].matchesStay).toBe(false);
    expect(lowestOptions.map(option => option.id)).toEqual(['move-now']);
    expect(savings).toBe(5_700_000);
  });

  it('never credits reusable spend beyond the commitment the workload uses', () => {
    const { options, lowestOptions, strandedMonthly } =
      compareMigrationCosts({ ...portableMedia, reusableMonthly: 500_000 });
    expect(strandedMonthly).toBe(0);
    expect(options[1]).toMatchObject({ total: 22_400_000, strandedCost: 0, breakEvenMonth: 4 });
    expect(lowestOptions.map(option => option.id)).toEqual(['move-now']);
  });

  it('offers only staying and moving now when there is no active commitment', () => {
    const { options, lowestOptions, savings, strandedMonthly, strandedOutsideHorizon } = compareMigrationCosts({
      ...portableMedia,
      stayMonthlyAfterExpiry: 1_000_000, // ignored without a commitment
      commitmentMonths: 0,
    });
    expect(options.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(options[0].total).toBe(28_800_000);
    expect(options[1]).toMatchObject({ total: 22_400_000, breakEvenMonth: 4, strandedCost: 0, migrationCost: 800_000 });
    expect(lowestOptions.map(option => option.id)).toEqual(['move-now']);
    expect(savings).toBe(6_400_000);
    expect(strandedMonthly).toBe(0);
    expect(strandedOutsideHorizon).toBe(0);
  });

  it.each([
    { horizon: 12, inside: 4_200_000, outside: 700_000 },
    { horizon: 14, inside: 4_900_000, outside: 0 },
  ])('omits moving at expiry and separates commitment due after a $horizon-month comparison', ({ horizon, inside, outside }) => {
    const { options, lowestOptions, strandedOutsideHorizon, savings } =
      compareMigrationCosts({ ...portableMedia, horizonMonths: horizon });
    expect(options.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(options[0].total).toBe(horizon * 800_000);
    expect(options[1]).toMatchObject({ breakEvenMonth: null, strandedCost: inside });
    expect(strandedOutsideHorizon).toBe(outside);
    expect(lowestOptions.map(option => option.id)).toEqual(['stay']);
    expect(savings).toBe(0);
  });

  it('offers moving at expiry only when expiry leaves moving months inside the comparison', () => {
    const atHorizon = compareMigrationCosts({ ...portableMedia, horizonMonths: 14 });
    expect(atHorizon.options.map(option => option.id)).toEqual(['stay', 'move-now']);

    const beforeHorizon = compareMigrationCosts({ ...portableMedia, horizonMonths: 15 });
    expect(beforeHorizon.options.map(option => option.id)).toEqual(['stay', 'move-now', 'move-at-expiry']);
    expect(beforeHorizon.options[2]).toMatchObject({
      total: 12_600_000, sourceCost: 11_200_000, destinationCost: 600_000, strandedCost: 0,
      migrationCost: 800_000, breakEvenMonth: null,
    });
    expect(beforeHorizon.lowestOptions.map(option => option.id)).toEqual(['stay']);
  });

  it('does not count a break-even the move later loses when staying becomes cheaper after expiry', () => {
    const { options, lowestOptions, savings } = compareMigrationCosts({
      ...portableMedia, stayMonthlyAfterExpiry: 400_000, migrationCost: 0, reusableMonthly: 400_000,
    });
    const [stay, now, expiry] = options;
    expect(stay.total).toBe(20_000_000);
    expect(now.total).toBe(21_600_000);
    expect(now.breakEvenMonth).toBeNull();
    expect(now.matchesStay).toBe(false);
    expect(expiry.total).toBe(24_400_000);
    expect(lowestOptions.map(option => option.id)).toEqual(['stay']);
    expect(savings).toBe(0);
  });

  it('keeps cent-exact ties and reports the first month at or below staying as break-even', () => {
    const { options, lowestOptions, savings } = compareMigrationCosts({
      stayMonthly: 10, stayMonthlyAfterExpiry: 10, moveMonthly: 9, migrationCost: 3,
      commitmentMonthly: 0, reusableMonthly: 0, commitmentMonths: 0, horizonMonths: 3,
    });
    expect(options.map(option => option.total)).toEqual([30, 30]);
    expect(options[1]).toMatchObject({ breakEvenMonth: 3, matchesStay: false });
    expect(lowestOptions.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(savings).toBe(0);
  });

  it('recognizes options whose cumulative cost matches staying every month, with or without a commitment', () => {
    const noCommitment = compareMigrationCosts({
      ...portableMedia, moveMonthly: 800_000, migrationCost: 0, commitmentMonths: 0,
    });
    expect(noCommitment.options.map(option => option.total)).toEqual([28_800_000, 28_800_000]);
    expect(noCommitment.lowestOptions.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(noCommitment.options[1]).toMatchObject({ matchesStay: true, breakEvenMonth: 1 });
    expect(noCommitment.savings).toBe(0);

    const absorbed = compareMigrationCosts({
      ...portableMedia, moveMonthly: 800_000, migrationCost: 0, reusableMonthly: 400_000,
    });
    expect(absorbed.options.map(option => option.total)).toEqual([28_800_000, 28_800_000, 28_800_000]);
    expect(absorbed.lowestOptions.map(option => option.id)).toEqual(['stay', 'move-now', 'move-at-expiry']);
    expect(absorbed.options.slice(1).map(option => option.matchesStay)).toEqual([true, true]);
    expect(absorbed.savings).toBe(0);
  });

  it('handles zero costs and a one-month comparison', () => {
    const { options, lowestOptions, savings } = compareMigrationCosts({
      stayMonthly: 0, stayMonthlyAfterExpiry: 0, moveMonthly: 0, migrationCost: 0,
      commitmentMonthly: 0, reusableMonthly: 0, commitmentMonths: 0, horizonMonths: 1,
    });
    expect(options.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(options.map(option => option.total)).toEqual([0, 0]);
    expect(options[1]).toMatchObject({ breakEvenMonth: 1, matchesStay: true });
    expect(lowestOptions).toHaveLength(2);
    expect(savings).toBe(0);
  });

  it('reports no break-even when moving never costs as little as staying', () => {
    const { options, lowestOptions } = compareMigrationCosts({
      ...portableMedia, moveMonthly: 900_000, commitmentMonths: 0, migrationCost: 100_000,
    });
    expect(options.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(options[1]).toMatchObject({ total: 32_500_000, breakEvenMonth: null, matchesStay: false });
    expect(lowestOptions.map(option => option.id)).toEqual(['stay']);
  });

  it('reports break-even in month 1 when moving is immediately cheaper', () => {
    const { options, lowestOptions, savings } = compareMigrationCosts({
      ...portableMedia, moveMonthly: 500_000, migrationCost: 0, commitmentMonths: 0,
    });
    expect(options[1]).toMatchObject({ total: 18_000_000, breakEvenMonth: 1, matchesStay: false });
    expect(lowestOptions.map(option => option.id)).toEqual(['move-now']);
    expect(savings).toBe(10_800_000);
  });
});

describe('migration cost inputs', () => {
  it('parses nonnegative USD amounts to exact cents', () => {
    expect(parseUsdCents(' 100.01 ')).toBe(10_001);
    expect(parseUsdCents('.3')).toBe(30);
    expect(parseUsdCents('0')).toBe(0);
    expect(parseUsdCents('5.')).toBe(500);
    expect(parseUsdCents('0.05')).toBe(5);
    expect(parseUsdCents('1,234')).toBe(123_400);
    expect(parseUsdCents('$8,000.09')).toBe(800_009);
    expect(parseUsdCents('123,456,789')).toBe(12_345_678_900);
  });

  it('rejects blank, negative, malformed and oversized USD amounts', () => {
    for (const value of [
      '', ' ', '-1', '-0.01', '+1', '1.001', '12.345', '1e3', 'Infinity', 'NaN', '999999999999999999',
      '10,00', '1234,567', '1,23', '1,234.567', '1 000', '$', '.', '5$', '$ 5', 'abc', '0x10',
    ]) {
      expect(parseUsdCents(value), JSON.stringify(value)).toBeNull();
    }
  });

  it('requires whole months within the supported range', () => {
    expect(parseComparisonMonths('0', 0)).toBe(0);
    expect(parseComparisonMonths('0', 1)).toBeNull();
    expect(parseComparisonMonths('1', 1)).toBe(1);
    expect(parseComparisonMonths(' 36 ', 1)).toBe(36);
    expect(parseComparisonMonths(String(MAX_COMPARISON_MONTHS), 1)).toBe(MAX_COMPARISON_MONTHS);
    expect(parseComparisonMonths(String(MAX_COMPARISON_MONTHS + 1), 1)).toBeNull();
    for (const value of ['', ' ', '-1', '1.5', '1e2', 'abc', '1 month', '999999999999999999999']) {
      expect(parseComparisonMonths(value, 0), JSON.stringify(value)).toBeNull();
    }
  });
});
