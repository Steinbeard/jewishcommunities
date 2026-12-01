**Status:** PARTIAL LIVE VALIDATION, 2026-12-01. Daniel explicitly requested a Terra agent test and publication of screen captures to the existing GitHub Pages gallery. The fresh experimental Worms campaign loaded and its new pane rendered; startup calculation faults and missing occupied-row controls remain. No gameplay code was changed in this run.

Tested source: shared main checkout, commit `910925cf23b3db4e2d72c26f27545566b0cb2580`, equal to `origin/master` at preflight. Report prepared on a separate documentation branch so the running mod checkout and its branch stayed unchanged. PR87 is merged; this is a new validation unit.

## Observed results

- **PASS:** one isolated boot reached the menu and a fresh Worms 1066 campaign. The experimental Community economy option was selected and applied before campaign creation. Capture01 records this prerequisite.
- **PASS:** Community displays one row of Jobs / People / Plan tabs, replacing the outer Households/Posts split in this rule mode. All three views rendered (02–04). People visibly includes residents in the settling-in grace period;19 able adults are counted. This is not a complete resident/aging/dependency audit.
- **PASS:** native appointment selected Rut as Market Steward. Employment changed 0/19 to 1/19; displayed monthly operating income 0.00 to 0.61, wages 0.04 (05–06). A second appointment of Asher also succeeded. These are displayed estimates, not proof of treasury settlement.
- **FAIL:** occupied rows had no visible Replace/Dismiss controls (06).
- **FAIL:** the engine rejected four generated numeric literals in `common/script_values/kehillah_employment_values.txt`: lines 54–56, `0.16666666666666666`, and line 4783, `0.15000000000000002`. These are real startup parser errors, not validator-version false positives. Supply penalties and native-gold reconciliation cannot be signed off.
- **UNVERIFIED:** a Novice occupation modifier was not confirmed on Rut’s inspected card after Refresh Data (07). Exact stored experience and modifier application were not probed; this view does not prove absence or correct behavior.
- **UNVERIFIED:** Master Dyer candidate count fell 19 to 18 after Rut was hired; after Asher was hired, Gabbai Tzedakah offered 17 candidates. The search field did not accept injected text, so Rut’s exclusion by name and the cross-category one-job rule were not established. Counts are suggestive only. Inconclusive08-office-search was excluded from publication.
- **UNRUN:** console diagnostics `kehillah_employment.90` and `.91`, quarterly payroll conservation/repeat guard, experience progression, Affluence tooltip, actual goods delivery, shortage response, save/reload and developed-community layout. The console did not open; no successful diagnostic execution is claimed. Orphan-event log messages for the intentionally console-only events do not count as a probe.

## Process safety

No CK3 process was running at preflight. Terra launched and rechecked owned PID 11880 with the isolated `festival-observance` user directory and this checkout mounted. No normal-profile mod selection was changed. Terra rechecked ownership, stopped only that process, and confirmed no CK3 remained. No second launch was attempted. The parent agent used source/log reads and inspected saved images; live control/capture was delegated to the Terra model specifically requested by Daniel, superseding the usual Luna preference for this run.

The November 29 full-system restart remains unexplained. This successful isolated boot does not establish its cause or a general crash-free claim. See [the incident record](2026-11-29-employment-launch-incident.md).

## Source checks

16 read-only employment contract/accounting checks pass. The 17th generator-idempotence check was excluded to avoid rewriting runtime files during the live run. xTiger before boot: 0 fatal,665 errors,840 warnings,166 tips,37 untidy. It is a 1.20 validator against 1.21 installed game data. Employment-file findings comprise 16 unknown `trade_market` readers and the copied books sell-price modifier, both matching installed 1.21 source patterns. The latter appears in vanilla `common/buildings/holding_district_buildings/00_city_district_buildings.txt` (e.g. 823). No clean global lint pass is claimed. The four runtime numeric faults above were not detected by these checks.

## Captures and publication

[Seven dated captures](https://steinbeard.github.io/jewishcommunities-playtests/#employment-terra-dec01), with explicit passes, failures and limits, extend the existing gallery. Historical entries remain intact. [Capture manifest](gallery/2026-12-01/captures.json) records original filenames and SHA256 hashes. The originals are game-window-only JPEG data delivered with `.png` filenames; website originals use `.jpg` with identical bytes and separate 1024px JPEG previews. Only 01–07 are archived/published. No desktop, browser or Steam notification is published.

Static publication checks pass: unique anchors, internal navigation, image files, and all seven original-image hashes. The existing viewer’s intentionally empty dynamic placeholders are excluded from missing-link checks. No new browser-interaction QA is claimed for the gallery; deployed assets are verified after publication.

Deployment verified: GitHub Pages build `e24ee5303a161e91202f0c69e004a020a6748eeb` completed successfully. Live HTML contains the new section; all 14 new image URLs load, and all seven full-resolution SHA256 hashes match the original captures. [Review PR #88](https://github.com/Steinbeard/jewishcommunities/pull/88).
