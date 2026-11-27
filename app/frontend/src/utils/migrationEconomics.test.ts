import { describe, expect, it } from 'vitest';
import { compareMigrationCosts, parseComparisonMonths, parseUsdCents, type MigrationAssumptions } from './migrationEconomics';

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

describe('migration cost comparison', () => {
  it('counts only the newly unused commitment and charges cutover once', () => {
    const { options, lowestOptions, savings, strandedMonthly } = compareMigrationCosts(portableMedia);
    const [stay, now, expiry] = options;
    expect(stay.total).toBe(28_800_000);
    expect(now).toMatchObject({
      total: 27_300_000, strandedCost: 4_900_000, migrationCost: 800_000, breakEvenMonth: 29,
    });
    expect(expiry).toMatchObject({
      total: 25_200_000, sourceCost: 11_200_000, destinationCost: 13_200_000,
      strandedCost: 0, migrationCost: 800_000, breakEvenMonth: 18,
    });
    expect(lowestOptions).toEqual([expiry]);
    expect(savings).toBe(3_600_000);
    expect(strandedMonthly).toBe(350_000);
  });

  it('moves now when enough of the commitment can be absorbed elsewhere', () => {
    const { lowestOptions, savings } = compareMigrationCosts({ ...portableMedia, reusableMonthly: 350_000 });
    expect(lowestOptions).toMatchObject([{ id: 'move-now', breakEvenMonth: 6, total: 23_100_000 }]);
    expect(savings).toBe(5_700_000);
  });

  it('never credits excess replacement spend and treats an expired commitment as zero', () => {
    const absorbed = compareMigrationCosts({ ...portableMedia, reusableMonthly: 500_000 });
    const expired = compareMigrationCosts({
      ...portableMedia, commitmentMonths: 0, stayMonthlyAfterExpiry: 1_000_000,
    });
    expect(absorbed.strandedMonthly).toBe(0);
    expect(expired.strandedMonthly).toBe(0);
    expect(expired.options.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(expired.options[0].total).toBe(28_800_000);
    expect(expired.lowestOptions).toEqual([expired.options[1]]);
    expect(expired.options[1].breakEvenMonth).toBe(4);
  });

  it.each([
    [12, 4_200_000, 700_000],
    [14, 4_900_000, 0],
  ])('excludes cutover and separates unused commitment outside month %i', (horizonMonths, inside, outside) => {
    const { options, lowestOptions, strandedOutsideHorizon } = compareMigrationCosts({ ...portableMedia, horizonMonths });
    expect(options[1].breakEvenMonth).toBeNull();
    expect(options[1].strandedCost).toBe(inside);
    expect(strandedOutsideHorizon).toBe(outside);
    expect(options.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(lowestOptions).toEqual([options[0]]);
  });

  it('handles changes in source cost after expiry and ignores temporary break-even', () => {
    const { options, lowestOptions } = compareMigrationCosts({
      ...portableMedia, stayMonthlyAfterExpiry: 400_000, migrationCost: 0, reusableMonthly: 400_000,
    });
    expect(options[0].total).toBe(20_000_000);
    expect(options[1].total).toBe(21_600_000);
    expect(options[1].breakEvenMonth).toBeNull();
    expect(lowestOptions).toEqual([options[0]]);
  });

  it('preserves exact cent ties and avoids inventing savings', () => {
    const { lowestOptions, savings } = compareMigrationCosts({
      stayMonthly: 10, stayMonthlyAfterExpiry: 10, moveMonthly: 9, migrationCost: 3,
      commitmentMonthly: 0, reusableMonthly: 0, commitmentMonths: 0, horizonMonths: 3,
    });
    expect(lowestOptions.map(option => option.total)).toEqual([30, 30]);
    expect(lowestOptions[1].breakEvenMonth).toBe(3);
    expect(lowestOptions[1].matchesStay).toBe(false);
    expect(savings).toBe(0);
  });

  it('recognizes when staying and moving always cost the same', () => {
    const { lowestOptions } = compareMigrationCosts({
      ...portableMedia, moveMonthly: portableMedia.stayMonthly, commitmentMonths: 0, migrationCost: 0,
    });
    expect(lowestOptions.map(option => option.id)).toEqual(['stay', 'move-now']);
    expect(lowestOptions[1].matchesStay).toBe(true);
  });
});

describe('migration cost inputs', () => {
  it('parses finite nonnegative money to cents without silent rounding', () => {
    expect(parseUsdCents(' 100.01 ')).toBe(10_001);
    expect(parseUsdCents('.3')).toBe(30);
    expect(parseUsdCents('0')).toBe(0);
    expect(parseUsdCents('$8,000.09')).toBe(800_009);
    expect(parseUsdCents('123,456,789')).toBe(12_345_678_900);
    for (const value of ['', '-1', '1.001', '1e3', 'Infinity', '999999999999999999', '10,00', '1234,567', '$']) {
      expect(parseUsdCents(value)).toBeNull();
    }
  });

  it('requires whole months within the supported range', () => {
    expect(parseComparisonMonths('0', 0)).toBe(0);
    expect(parseComparisonMonths('0', 1)).toBeNull();
    expect(parseComparisonMonths('120', 1)).toBe(120);
    expect(parseComparisonMonths('121', 1)).toBeNull();
    expect(parseComparisonMonths('1.5', 1)).toBeNull();
  });
});
