export type LifeTable = {
  minAge: number;
  maxAge: number;
  survivors: readonly number[];
};

export type PremiumInputs = {
  startAge: number;
  endAge: number;
  interestPercent: number;
  sumInsured: number;
};

export const limits = {
  minInterestPercent: 0,
  maxInterestPercent: 20,
  minSumInsured: 1_000,
};

export function parseLifeTable(source: string): LifeTable {
  const survivors: number[] = [];
  let minAge = 0;
  for (const [index, row] of source.trim().split(/\r?\n/).entries()) {
    const columns = row.trim().split(/\s+/);
    const age = Number(columns[0]);
    // The final l_x value is split across three columns, before the repeated age.
    const count = Number(columns.slice(-4, -1).join(""));
    if (index === 0) minAge = age;
    if (
      columns.length < 5 ||
      !Number.isInteger(age) ||
      age !== minAge + index ||
      age !== Number(columns.at(-1)) ||
      !Number.isFinite(count) ||
      count < 0 ||
      count > (survivors.at(-1) ?? Infinity)
    ) {
      throw new Error(`Invalid life table row ${index + 1}.`);
    }
    survivors.push(count);
  }
  if (survivors.length < 2) throw new Error("The life table must cover at least two ages.");
  return { minAge, maxAge: minAge + survivors.length - 1, survivors };
}

export function calculatePremium(table: LifeTable, inputs: PremiumInputs) {
  const { startAge, endAge, interestPercent, sumInsured } = inputs;
  if (
    !Number.isInteger(startAge) ||
    !Number.isInteger(endAge) ||
    startAge < table.minAge ||
    endAge > table.maxAge ||
    endAge <= startAge
  ) {
    throw new Error(
      `Enter whole ages from ${table.minAge} to ${table.maxAge}, with the end age higher than the starting age.`,
    );
  }
  if (
    !Number.isFinite(interestPercent) ||
    interestPercent < limits.minInterestPercent ||
    interestPercent > limits.maxInterestPercent
  ) {
    throw new Error(`Enter an interest rate from ${limits.minInterestPercent}% to ${limits.maxInterestPercent}%.`);
  }
  if (!Number.isFinite(sumInsured) || sumInsured < limits.minSumInsured) {
    throw new Error("Enter a sum insured of at least 1,000.");
  }

  const start = startAge - table.minAge;
  const end = endAge - table.minAge;
  const radix = table.survivors[start];
  if (radix <= 0) throw new Error("The life table has no survivors at the starting age.");

  const discount = 1 / (1 + interestPercent / 100);
  let assuranceEpv = 0;
  let annuityEpv = 0;
  let paymentsToDate = 0;
  for (let age = start; age < end; age++) {
    const deathProbability = (table.survivors[age] - table.survivors[age + 1]) / radix;
    assuranceEpv += deathProbability * discount ** (age - start + 1);
    // Match the Python calculator: the annuity counts deaths within the term.
    paymentsToDate += discount ** (age - start);
    annuityEpv += deathProbability * paymentsToDate;
  }
  if (annuityEpv === 0) throw new Error("No deaths occur in this term in the life table.");
  return { assuranceEpv, annuityEpv, annualPremium: (assuranceEpv / annuityEpv) * sumInsured };
}
