/* Proposed balance algebra only. This file is not loaded by CK3. */
(function (root) {
  'use strict';
  const families = ['commerce', 'craft', 'scholarship', 'care', 'administration', 'diplomacy', 'defense'];
  const clamp = (n, lo, hi) => Math.max(lo, Math.min(hi, n));
  function calculate(data, state) {
    const p = data.parameters;
    const adults = Number(state.adults);
    const grace = Number(state.grace || 0);
    const dependents = Number(state.dependents || 0);
    const aptitude = Number(state.aptitude);
    const supply = Number(state.supply);
    const funding = Number(state.funding);
    const ceiling = Number(state.ceiling);
    if (![adults, grace, dependents].every(n => Number.isInteger(n) && n >= 0) ||
        ![aptitude, supply, funding, ceiling].every(Number.isFinite) ||
        aptitude < 0 || aptitude > 100 || supply < 0 || supply > 1 || funding < 0 || funding > 1 || ceiling < 0) {
      throw new Error('Use nonnegative whole resident counts and valid aptitude, supply and funding values.');
    }
    const quality = .5 + .75 * aptitude / 100;
    const totals = { affluence: 0, greatness: 0, stability: 0, access: 0, protection: 0, gold: 0 };
    let employed = 0;
    for (const family of families) {
      const roles = data.roles.filter(r => r.family === family);
      const count = Number(state.jobs[family] || 0);
      if (!Number.isInteger(count) || count < 0 || count > roles.length) throw new Error('Staffed jobs must fit the role catalog.');
      employed += count;
      // Family means make this a mix comparison, not a claim that a particular
      // legal native building layout has been chosen or that annex limits pass.
      for (const key of Object.keys(totals)) {
        const mean = roles.reduce((sum, r) => sum + r[key], 0) / roles.length;
        const suppliedMean = roles.reduce((sum, r) => sum + r[key] * (r.needs.length ? supply : 1), 0) / roles.length;
        totals[key] += count * (mean === 0 ? 0 : suppliedMean) * quality * funding;
      }
    }
    if (employed > adults) throw new Error('There are more staffed jobs than adult workers.');
    const unfilledPeople = adults - employed;
    if (grace > unfilledPeople) throw new Error('Grace residents must be among the people without jobs.');
    const longUnemployed = unfilledPeople - grace;
    const unsupportedWorkers = employed * (1 - funding);
    const security = adults ? p.employment_bonus * employed * funding / adults : 0;
    const hardship = p.unemployment_penalty * (longUnemployed + unsupportedWorkers);
    const raw = clamp(p.footing + totals.affluence + security - hardship, 0, 1000);
    const shown = raw <= ceiling ? raw : ceiling + (raw - ceiling) * p.overflow;
    const wageDue = p.wage * employed;
    const wagesPaid = wageDue * funding;
    const upkeep = p.resident_upkeep * (adults + dependents);
    const preAid = totals.gold - wagesPaid - upkeep;
    const unsupported = unfilledPeople + unsupportedWorkers + dependents;
    // Relief efficiency is a separate care service, not every source of Stability.
    const careRoles = data.roles.filter(r => r.family === 'care');
    const careService = Number(state.jobs.care || 0) * careRoles.reduce((s, r) => s + r.stability, 0) / careRoles.length * quality * supply * funding;
    const reliefEfficiency = Math.max(.5, 1 / (1 + careService / 100));
    const reliefNeed = unsupported * p.relief_per_person * reliefEfficiency;
    const givingExpectation = Math.max(reliefNeed, Math.max(preAid, 0) * p.surplus_giving_share);
    const net = preAid - givingExpectation;
    const band = shown >= 950 ? 'Legendary' : shown >= 700 ? 'Flourishing' : shown >= 400 ? 'Healthy' : shown >= 150 ? 'Strained' : 'Crisis';
    return { adults, employed, longUnemployed, grace, quality, security, hardship, raw, shown, band,
      wageDue, wagesPaid, unpaidWages: wageDue - wagesPaid, upkeep, preAid, reliefNeed, givingExpectation,
      net, totals, careService, reliefEfficiency };
  }
  const api = { calculate, families };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.KehillahEmploymentPrototype = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
