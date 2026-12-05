import mortalityData from "../lifetable.txt?raw";
import jointFormula from "../image.png";
import { calculatePremium, limits, parseLifeTable } from "./actuarial";
import "./style.css";

const table = parseLifeTable(mortalityData);
const decimal = new Intl.NumberFormat("en", { maximumFractionDigits: 6 });
const premiumAmount = new Intl.NumberFormat("en", {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});
const blank = "—";

function element<T extends HTMLElement>(id: string): T {
  return document.getElementById(id) as T;
}

const startAge = element<HTMLInputElement>("start-age");
const endAge = element<HTMLInputElement>("end-age");
const interest = element<HTMLInputElement>("interest-rate");
const sumInsured = element<HTMLInputElement>("sum-insured");
const premiumError = element("premium-error");
const annualPremium = element("annual-premium");
const assuranceEpv = element("assurance-epv");
const annuityEpv = element("annuity-epv");

for (const input of [startAge, endAge]) {
  input.min = String(table.minAge);
  input.max = String(table.maxAge);
}
interest.min = String(limits.minInterestPercent);
interest.max = String(limits.maxInterestPercent);
sumInsured.min = String(limits.minSumInsured);

function updatePremium() {
  try {
    const result = calculatePremium(table, {
      startAge: startAge.valueAsNumber,
      endAge: endAge.valueAsNumber,
      interestPercent: interest.valueAsNumber,
      sumInsured: sumInsured.valueAsNumber,
    });
    annualPremium.textContent = premiumAmount.format(result.annualPremium);
    assuranceEpv.textContent = decimal.format(result.assuranceEpv);
    annuityEpv.textContent = decimal.format(result.annuityEpv);
    premiumError.hidden = true;
    premiumError.textContent = "";
  } catch (error) {
    premiumError.textContent = error instanceof Error ? error.message : "Unable to calculate the premium.";
    premiumError.hidden = false;
    annualPremium.textContent = assuranceEpv.textContent = annuityEpv.textContent = blank;
  }
}

const jointTerms = [
  { input: element<HTMLInputElement>("joint"), sign: 1 },
  { input: element<HTMLInputElement>("last-survivor"), sign: 1 },
  { input: element<HTMLInputElement>("person-one"), sign: -1 },
  { input: element<HTMLInputElement>("person-two"), sign: -1 },
];
const jointUnknown = element<HTMLSelectElement>("joint-unknown");
const jointResult = element("joint-result");
const jointResultTitle = element("joint-result-title");
element<HTMLImageElement>("joint-formula").src = jointFormula;

function updateJoint() {
  const unknown = jointTerms[jointUnknown.selectedIndex];
  for (const term of jointTerms) {
    term.input.disabled = term === unknown;
    term.input.labels![0].hidden = term === unknown;
  }
  jointResultTitle.textContent = `${jointUnknown.selectedOptions[0].textContent} EPV`;
  const total = jointTerms.reduce(
    (sum, term) => term === unknown ? sum : sum + term.sign * term.input.valueAsNumber,
    0,
  );
  jointResult.textContent = Number.isFinite(total)
    ? decimal.format(total === 0 ? 0 : -total / unknown.sign)
    : blank;
}

for (const [id, update] of [
  ["premium-form", updatePremium],
  ["joint-form", updateJoint],
] as const) {
  const form = element<HTMLFormElement>(id);
  form.addEventListener("input", update);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    update();
  });
  update();
}

const pageLinks = Array.from(document.querySelectorAll<HTMLAnchorElement>("nav a"));

function showPage() {
  const current = pageLinks.find((link) => link.hash === location.hash) ?? pageLinks[0];
  for (const link of pageLinks) {
    element(link.hash.slice(1)).hidden = link !== current;
    if (link === current) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
}

window.addEventListener("hashchange", showPage);
showPage();
