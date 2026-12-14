**Status:** SOURCE BUILT, 2026-12-08. Shared main worktree. Four migration source checks pass; live construction, legacy-save upgrade and succession checks remain UNRUN because the Luna tester had no xTiger MCP tools. Completes the scribal-room portion of [the employment rebuild](../spec/2026-11-29-employment-economy-rebuild.md), without changing its other proposals.

The canonical route is Beit Midrash → Sofer’s Room → Scriptorium. The first tier opens the existing Sofer position; the second also opens the existing Master Copyist position. New historical and developed starts seed the study-house room after ensuring its parent exists. The separate Copyists annex remains defined for saved games but cannot be newly constructed.

Beit Midrash internal capacity is now 2/3/3/4/4, one more slot at each tier. The new scribal branch replaces the retired Copyists choice; the extra slot preserves room for the other scholarly specialties and for old saves which still contain that annex. This is a capacity decision superseding the rebuild's unresolved slot-budget paragraph.

Existing synagogue workshops are retained rather than forcibly removed or rebuilt. Their first tier can still upgrade to the legacy Scriptorium. A legacy workshop blocks constructing a second scribal branch. Domicile-scope compatibility triggers recognize either family, preserving library wear and repair benefits, copying availability, court capacity, trade score and office eligibility. Both Scriptoria use the same tier-sensitive copyist output. The aliases live outside generated files so rerunning the employment generator preserves them.

The existing `kq_sofer_workshop` continuity variable records either family's highest tier. Restoration retains a legacy branch when one is already present; otherwise it restores the canonical Beit Midrash branch. Candidacy cleanup includes both new room IDs. Crisis damage selects the family actually present, and generated named loss lists recognize both study-house room IDs. These paths are source-checked, not a live succession pass.

Validation:

- `python -X utf8 -m unittest scripts/test_kehillah_sofer_migration.py`: 4 pass.
- Employment and crisis-loss generators rerun successfully.
- The wider employment/workplace suite: 34/39 pass. Five unrelated failures remain: old 93-job assertions against the existing 96-job catalog, plus an assertion banning the substring `merchant` which also matches the existing Oil Merchant job. These tests were not relaxed as part of this migration.
- Initial xTiger baseline: 0 fatal, 1,055 errors. The installed validator has existing version mismatches; this is not a clean repository-wide baseline. Final totals are recorded in the PR after validation.
- Luna live test: UNRUN, missing `ck3_script` / `ck3_events` tools. No game instance was controlled.

Pending live checks:

1. Start Worms and a historical learning centre. Verify the room appears under the Beit Midrash, the synagogue has its normal annex space, and the Sofer can be appointed.
2. Build the Scriptorium. Verify the Master Copyist opens and copying, repair discounts and library preservation still work.
3. Load a save with a synagogue workshop: verify its benefits and legacy upgrade, with no duplicate new scribal branch. Check an old Copyists annex still opens its post.
4. In a disposable save, test leadership transfer and crisis damage for each branch. Confirm the correct building tier survives restoration and losses name the actual room.
5. Run `event kehillah_sofer_debug.1` for a read-only facility/office report in `debug.log`, before and after the above actions; compare `error.log` with the boot baseline.
