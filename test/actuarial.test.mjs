import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { calculatePremium, parseLifeTable } from "../src/actuarial.ts";

const table = parseLifeTable(readFileSync(new URL("../lifetable.txt", import.meta.url), "utf8"));
const defaults = { startAge: 50, endAge: 117, interestPercent: 4, sumInsured: 1000 };

function assertClose(actual, expected) {
  assert.ok(Math.abs(actual - expected) < 1e-10, `Expected ${expected}, got ${actual}`);
}

test("reads the final AM92 survivor column, including the terminal age", () => {
  assert.equal(table.minAge, 17);
  assert.equal(table.maxAge, 117);
  assert.equal(table.survivors.length, 101);
  assert.equal(table.survivors[0], 10_000);
  assert.equal(table.survivors[1], 9_994);
  assert.equal(table.survivors.at(-2), 0.0002);
  assert.equal(table.survivors.at(-1), 0);
  assert.throws(() => parseLifeTable("17 1 000.000 0 17\n19 0 000.000 0 19"), /row 2/);
});

for (const [startAge, endAge, interestPercent, assurance, annuity] of [
  // Expected values from the original Python calculator.
  [50, 117, 4, 0.32907015690155483, 17.444175920559562],
  [50, 60, 4, 0.0342306306263133, 0.24737835650806997],
  [17, 18, 0, 0.0006, 0.0006],
  [116, 117, 20, 0.8333333333333334, 1],
  [45, 80, 3.75, 0.18575925270875482, 7.661419599962128],
]) {
  test(`matches the legacy EPVs at ages ${startAge}–${endAge} and ${interestPercent}% interest`, () => {
    const result = calculatePremium(table, { ...defaults, startAge, endAge, interestPercent, sumInsured: 50_000 });
    assertClose(result.assuranceEpv, assurance);
    assertClose(result.annuityEpv, annuity);
    assertClose(result.annualPremium, assurance * 50_000 / annuity);
  });
}

test("rejects invalid or incomplete inputs before calculating", () => {
  for (const [edit, message] of [
    [{ endAge: 50 }, /end age higher/],
    [{ endAge: 49 }, /end age higher/],
    [{ startAge: 16 }, /whole ages/],
    [{ endAge: 118 }, /whole ages/],
    [{ startAge: 50.5 }, /whole ages/],
    [{ startAge: NaN }, /whole ages/],
    [{ interestPercent: 20.1 }, /interest rate/],
    [{ interestPercent: -1 }, /interest rate/],
    [{ sumInsured: 999 }, /sum insured/],
    [{ sumInsured: Infinity }, /sum insured/],
  ]) {
    assert.throws(() => calculatePremium(table, { ...defaults, ...edit }), message);
  }
});
