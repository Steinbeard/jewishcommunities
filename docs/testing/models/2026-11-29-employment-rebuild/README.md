**Status:** PROPOSED BALANCE PROTOTYPE, 2026-11-29. This directory is not loaded by CK3. No game rules, saves or screenshots changed.

See [the rebuild spec](../../../spec/2026-11-29-employment-economy-rebuild.md).

- `kehillah_employment_model.json`:65 roles from the current catalogs/legacy building mapping; proposed economic/institutional weights and three illustrative workforce mixes.
- `kehillah-employment-rebuild.html`:self-contained interactive fragment. Uses the same pure model as the checks; no network, dependencies or telemetry. An inline copy is kept in the thread's visualization directory. The host supplies theme utilities; this fragment is not a standalone browser site and has not been published to the playtest gallery.
- The pure calculator is `scripts/kehillah_employment_prototype.js`; tests are `scripts/test_kehillah_employment_prototype.js` and `scripts/test_kehillah_employment_preview.js`.

Run from the repo root:

```text
node scripts/test_kehillah_employment_prototype.js
node scripts/test_kehillah_employment_preview.js
```

Sixteen model checks pass: catalog coverage, finite/nonnegative weights, equal-size profiles, commercial/scholarly/protection distinctions, monotonic aptitude and retained-income incentives, supply/funding failures, recruitment/unemployment/grace/dependents, soft-ceiling independence, no score-band charity cliff, vacancy and invalid-input handling, empty-population safety. An offline DOM harness verifies profile changes, population edits, invalid-state feedback, saved state and element wiring. Browser rendering, native CK3 execution, actual blueprint legality, long-run treasury dynamics and real market-supply/payroll queries remain unverified.

The snapshot uses field-average weights, uniform aptitude and a shared shortage factor for jobs marked supply-dependent. It assumes selected premises exist, does not enforce native annex/specialization/region gates, and excludes nonzero external context/deeds/cushions. Funding is a diagnostic scenario parameter, not a proposed free choice to withhold pay. Grace/dependent inputs are supported by the pure model but omitted from the compact controls; invariants cover both.

Changing source model/data requires regenerating the two embedded payloads and the inline copy together. The current fragment is frozen with the tested source: do not edit only a calculator copy and call it a new game build. This proposal did not replace or add simulated images to the live screenshot gallery.
