'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { calculate, families } = require('./kehillah_employment_prototype.js');
const root = path.resolve(__dirname, '..');
const data = JSON.parse(fs.readFileSync(path.join(root, 'docs/testing/models/2026-11-29-employment-rebuild/kehillah_employment_model.json'), 'utf8'));
const clone = x => JSON.parse(JSON.stringify(x));
let passed = 0;
function check(name, fn) { fn(); ++passed; console.log('PASS ' + name); }
const commercial = clone(data.scenarios.commercial);
check('all 65 building roles occur once', () => {
  assert.equal(data.roles.length, 65);
  assert.equal(new Set(data.roles.map(r => r.position)).size, 65);
  const business = JSON.parse(fs.readFileSync(path.join(root, 'scripts/kehillah_business_catalog.json'), 'utf8')).businesses;
  const offices = JSON.parse(fs.readFileSync(path.join(root, 'scripts/kehillah_office_catalog.json'), 'utf8')).offices;
  for (const r of business) assert(data.roles.some(x => x.position === `kehillah_business_${r.key}_position`));
  for (const r of offices) assert(data.roles.some(x => x.position === `kehillah_office_${r.key}_position`));
});
check('weights and values are finite and nonnegative', () => {
  for (const r of data.roles) for (const k of ['affluence', 'greatness', 'stability', 'access', 'protection', 'gold']) assert(Number.isFinite(r[k]) && r[k] >= 0);
});
check('three mixes use the same twenty workers', () => {
  for (const s of Object.values(data.scenarios)) { const r = calculate(data, s); assert.equal(r.employed, 20); assert.equal(r.adults, 20); }
});
check('commercial and scholarly identities are distinct', () => {
  const a = calculate(data, commercial), b = calculate(data, data.scenarios.scholarly);
  assert(a.shown > b.shown); assert(a.net > b.net); assert(b.totals.greatness > a.totals.greatness);
});
check('protection has an independent payoff', () => {
  const a = calculate(data, data.scenarios.protected), b = calculate(data, commercial);
  assert(a.totals.protection > b.totals.protection);
});
check('more quality cannot reduce Affluence or retained income', () => {
  let prior;
  for (let aptitude = 0; aptitude <= 100; ++aptitude) {
    const r = calculate(data, { ...commercial, aptitude });
    if (prior) { assert(r.shown >= prior.shown); assert(r.net >= prior.net); }
    prior = r;
  }
});
check('supply shortages reduce affected work', () => {
  const a = calculate(data, commercial), b = calculate(data, { ...commercial, supply: .3 });
  assert(a.shown > b.shown); assert(a.totals.gold > b.totals.gold);
});
check('unfunded nominal appointments do not create prosperity', () => {
  const a = calculate(data, commercial), b = calculate(data, { ...commercial, funding: 0 });
  assert.equal(b.totals.affluence, 0); assert.equal(b.security, 0); assert(a.shown > b.shown);
});
check('unemployed invitations are no Affluence exploit', () => {
  const a = calculate(data, commercial), b = calculate(data, { ...commercial, adults: 25 });
  assert(b.shown < a.shown); assert(b.reliefNeed > a.reliefNeed); assert(b.net < a.net);
});
check('grace cushions new arrivals without erasing their relief needs', () => {
  const a = calculate(data, { ...commercial, adults: 25 }), b = calculate(data, { ...commercial, adults: 25, grace: 5 });
  assert(b.shown > a.shown); assert.equal(b.reliefNeed, a.reliefNeed); assert.equal(b.net, a.net);
});
check('dependent adults are not failed workers', () => {
  const a = calculate(data, commercial), b = calculate(data, { ...commercial, dependents: 2 });
  assert.equal(a.hardship, b.hardship); assert.equal(a.shown, b.shown); assert(b.reliefNeed > a.reliefNeed);
});
check('soft ceiling never limits actual earnings', () => {
  const a = calculate(data, { ...commercial, ceiling: 400 }), b = calculate(data, { ...commercial, ceiling: 100000 });
  assert(a.shown < b.shown); assert.equal(a.net, b.net); assert.equal(a.givingExpectation, b.givingExpectation);
});
check('giving has no score-band tax cliff', () => {
  const a = calculate(data, commercial), b = calculate(data, { ...commercial, ceiling: 150 });
  assert.equal(a.givingExpectation, b.givingExpectation);
  for (let surplus = 0; surplus <= 20; surplus += .01) {
    const retained = x => x - Math.max(.2, data.parameters.surplus_giving_share * x);
    assert(retained(surplus + .01) >= retained(surplus));
  }
});
check('vacant premises alone create no job benefit', () => {
  const jobs = Object.fromEntries(families.map(f => [f, 0]));
  const r = calculate(data, { ...commercial, jobs }); assert.equal(r.totals.affluence, 0); assert.equal(r.totals.gold, 0);
});
check('invalid counts and double employment are rejected', () => {
  assert.throws(() => calculate(data, { ...commercial, adults: 19 }));
  assert.throws(() => calculate(data, { ...commercial, grace: 1 }));
  assert.throws(() => calculate(data, { ...commercial, aptitude: NaN }));
  assert.throws(() => calculate(data, { ...commercial, jobs: { ...commercial.jobs, care: 1000 } }));
});
check('empty population remains finite', () => {
  const jobs = Object.fromEntries(families.map(f => [f, 0]));
  const r = calculate(data, { ...commercial, adults: 0, jobs });
  for (const value of Object.values(r)) if (typeof value === 'number') assert(Number.isFinite(value));
});
console.log(`${passed} prototype checks passed; no CK3 runtime pass is implied.`);
for (const [key, s] of Object.entries(data.scenarios)) {
  const r = calculate(data, s);
  console.log(`${key}: Affluence ${r.shown.toFixed(1)} (${r.band}); income after wages/upkeep/giving ${r.net.toFixed(2)}/month; Greatness ${r.totals.greatness.toFixed(1)}; protection ${r.totals.protection.toFixed(1)}`);
}
