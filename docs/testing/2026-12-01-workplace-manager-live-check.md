**Status:** CORE UI PASS, 2026-12-01. Daniel approved the Community ledger preview and requested implementation. Terra tested the new main-worktree build in one isolated fresh Worms 1066 campaign with the experimental rule enabled. This supersedes the missing-controls and numeric-parser failures in [the initial Terra check](2026-12-01-employment-terra-playtest.md); broader economic validation remains pending.

## Actual checks

- The 1120×690 Community overlay rendered within the Quarter. Header and controls remain in place across workplace, Residents and Develop views. At 1922×1112 the selected inspector’s text wraps inside its boundary; buttons are visible.
- Selecting Market Steward showed base income 0.70/month and wage 0.04/month. Vacant rows show useful work rather than 0.00 staffed income.
- Native Appoint opened above the manager. Appointing Chava updated the 20-adult cohort from 0 to 1 working, the Market group to 1/3 staffed, the displayed income and expected retained amount, and the inspector to Novice Market Steward, experience 0/100.
- Replace opened the native replacement picker. A replacement was not committed. Native Dismiss confirmation explicitly showed loss of the Novice Market Steward modifier; confirming removed the appointment and restored counts, vacancy and estimates. This is evidence of the active modifier and native control path, not a long-term experience-growth test.
- Workplace collapse, Residents rendering and View workplaces return passed. The list scrolls to the last actual job, Communal Banker, fully visible with bottom padding. A partially visible row at a middle scroll boundary is normal.
- Develop expanded its institution groups. The first rendering exposed a group/role localization-key collision and misleading zero future-product counts. Both were fixed: headings are single-line institution labels; unbuilt plans name future production qualitatively. View Quarter closes the manager and returns to the painting/native construction interface; it does not auto-select or build a slot.
- The financial disclosure opens and closes. The first version exposed note clipping; the second exposed background transparency over underlying text. Final bounded lines, bottom padding and the opaque native popup background passed. The final capture is 13-ledger-opaque, not 09 or 12.
- No Badly read script value / kehillah_employment_values errors recurred. Parent log scans also found no workplace-tagged GUI errors. Existing unrelated startup findings are not claimed fixed.

## Method and source

The shared checkout was edited in place; its branch was preserved and unrelated untracked captures were retained. A fresh feature branch from origin/master carries the code and documentation for review. The directly preceding test/gallery documentation from PR #88 is included so there is one combined review target.

No other CK3 instance was running. Terra launched owned isolated PID 9940 using the separate festival-observance profile, verified the userdir and mod mount, and explicitly applied Employment economy (experimental). After the initial boot the parent froze gameplay definitions. The final development and financial fixes changed only GUI/localization and were visibly picked up by the running game. No second boot or normal-profile selection change occurred. Terra rechecked the PID, closed only that instance and confirmed no CK3 remained. The parent inspected saved captures and read logs; it did not drive the live game.

27 focused checks pass, including regeneration idempotence and regressions for the group/role plan-key collision, unbuilt-output forecasts and bounded opaque financial disclosure. xTiger’s structural baseline comparison is 0 fatal/665 errors/774 warnings after versus 0 fatal/665 errors/840 warnings before; existing 1.20-validator/1.21-market gaps remain. Final shipping validation is recorded below when complete. These are not clean global lint counts.

## Limits

Payroll conservation, quarter settlement/repeat guard, exact one-job exclusion, experience growth over time, save migration, native market goods delivery, shortage response, Affluence tooltip integration, legal full build-out and other screen resolutions/UI scales remain unverified. The new read-only console diagnostic is event kehillah_employment.92; the console route was unavailable, so no probe execution is claimed. The November 29 whole-computer restart remains unexplained.

## Captures

The gallery distinguishes the rebuilt manager from the earlier December 1 experimental pane. Original game-window captures are in screenshots/2026-12-01-workplace-manager. Intermediate 08-develop-expanded, 09-ledger and 12-ledger-final are failed iterations, not the shipping design. The publication manifest identifies the selected final captures and their hashes.

Final shipping xTiger completed with 0 fatal,665 errors,774 warnings,166 tips,37 untidy, matching the post-structure counts. Final source regeneration and all 27 tests passed after the live corrections. Eight curated final captures are published at https://steinbeard.github.io/jewishcommunities-playtests/#workplace-manager-dec01 . Static gallery anchors/assets and original-image hashes pass; deployed-byte verification follows publication.

Publication verified: Pages build `2e092b9fcbf80d4a6aff68fd078bf4a35f9e2f2d` succeeded; live HTML contains the rebuilt-manager section, all 16 new image URLs load, and all eight original-image SHA256 hashes match. [Combined PR #89](https://github.com/Steinbeard/jewishcommunities/pull/89) replaces the now-closed PR #88; neither branch was deleted.
