**Status:** LIVE CHECK, 2026-12-01 — Community Workplaces side panel loads and works (open, appoint, staffed row in place, collapse, scroll, residents, revoke); minor defects: Replace tooltip reads "Replace you", right-edge controls sit flush against the panel border.

## Method
- Isolated CK3 (`-userdir=.codex/ck3-test/festival-observance`), 1066 "Age of the Rishonim", Isaac ben Eliezer ha-Levi, Kehillah of Worms. Game paused throughout.
- The first launch (PID 21948) did not load the mod: `kehillah_isolated_ck3_test.ps1` writes `dlc_load.json` with a UTF-8 BOM under Windows PowerShell 5.1, so CK3 ignored the mod (the Kehillah bookmark was missing). That game (checked: command line had the festival-observance userdir) was stopped, `dlc_load.json` and the `.mod` file in the profile dir were rewritten BOM-free (outside the repo), and the game was relaunched directly with the same arguments as PID 20972 (created 11:20:10, userdir festival-observance). No repo file was edited. The launcher script should write BOM-free files.
- xTiger screenshots showed a stale/frozen picture for the externally launched game, so input and captures were done with Win32 mouse events and a screen capture of the game window (1936x1119). Game rule "Community economy" already read "Employment economy (experimental)" in the rules list (not changed by me).

## Per-item results
1. Panel open (01-panel-open): PASS. "Community Workplaces" header with a single close X; no second control set. Panel sits left of the Quarter window and overlaps the Quarter's left edge/banner area like the other side panels; the Quarter's own close/buttons are not covered.
2. Summary box: PASS. "0 working · 19 without work · 20 vacancies"; "Net: -0.57 [gold]/month"; "Job income 0.00 · wages -0.00 · upkeep -0.19 · giving -0.38"; "From work: Affluence 0 · Greatness 0 · Stability 0".
3. Sections and rows: PASS. Market (0/3), Craft Row (0/2), Beit Midrash (0/3), more built sections in the middle (not individually captured), Bankers' Row (0/1), Residents last. Header shows arrow, "Name · n/m staffed", right-aligned "+0.00 [gold]/month", pillar line below. Vacant rows: icon, title, "About 0.70 [gold] · Affluence", "Vacant" and "Appoint" button. No raw loc keys or "[...]" seen.
4. Appoint (02-appoint-picker): PASS. Native "Appoint Market Steward" window opened with candidate list. Side effect: the native Court window also opened on the right (it stays open afterwards) and the Quarter window and panel shifted with it.
5. Staffed row (03-staffed-row): PASS. Appointed Batya. Row stayed in the same position (no reorder). Row shows portrait, "Batya", "Novice · 0/100", two round buttons; sub-line "+0.61 [gold] · Affluence 22".
   Before: 0 working / 19 without work / 20 vacancies; Net -0.57; Job income 0.00; wages -0.00; giving -0.38; From work Affluence 0; Market 0/3 +0.00.
   After: 1 working / 18 / 19; Net +0.02; Job income 0.61; wages -0.04; giving -0.36; From work Affluence 22; Market 1/3 +0.61, "Affluence 22 · Stability 0".
6. Replace tooltip (04): hover tooltip appeared but reads "Replace you" (the "you" styled as a link). DEFECT (wording/arg). Picker not opened.
7. Collapsed (05): PASS. Clicking the Market header collapsed it (arrow turned right, header kept 1/3 and +0.61), other sections moved up.
8. Scrolled end (06): PASS. Residents header ("Residents · 19 able to work / 1 working · 18 without work") fully visible with empty padding below.
9. Residents open (07): PASS. Rows with portrait, underlined name and state ("Available for work · settling-in grace period"; Batya shows "Market Steward"). Last row (Rav Chananya) fully visible. Two distinct residents are both named "Dina HaLevi".
10. Dismiss (08-dismiss-confirm, 08b-after-revoke): PASS. Native "Revoke position" confirmation ("Batya's Market Steward position will be revoked ... No Cost"), Cancel/Revoke. After Revoke the Market Steward row returned to Vacant in the same place with "About 0.70 [gold] · Affluence" and all totals back to the "before" numbers (0 working, Net -0.57).
11. Job tooltip (09-hover-job): PASS. Hovering a row showed the Inspector of Weights tooltip (Kosher Market, wage 0.04 gold/month, skill Stewardship, affluence/greatness/stability, aptitude 0/100 effectiveness 0.50).

## Defects and observations
- 04: tooltip text "Replace you".
- 01/03/05: the right-hand controls (Appoint buttons, round replace/dismiss buttons, "/month" figure) end flush against the panel's right border/scrollbar strip with no margin; the dismiss button in 03 touches the border. Not clipped, but tight.
- 06: while scrolled, a partially cut row ("Vacant / Appoint") is visible directly under the summary box (normal scroll clipping, but the cut is abrupt).
- Opening the native appoint picker also opens the Court window and shifts the Quarter right; the Court window stays open after appointing.

## error.log
Whole-session totals (log not separable by action; no entry mentions kehillah_wp or gui/kehillah_employment.gui):
- 2578x `Data error in loc string 'kehillah_businesses_summary_employment_legacy'` (pre-existing/Quarter button area; may be related to the "Employment: 0 working" summary string; not isolated).
- gui/kehillah_businesses.gui:1538 and gui/kehillah_household_economy.gui:34 `Failed converting property 'datacontext'` (3x/2x) with `Character.Self` conversion errors, logged at 11:20:26-46 at load.
- 3-3-3-3-2x `Unlocalized text '!'` at gui/window_domicile.gui lines 2643, 2798, 2959, 3288, 3562.
- 10x each `Badly read script value 0.1666...` in kehillah_employment_values.txt lines 54-56 and 0.15 at line 4783.
- Events kehillah_employment.90 and .91 orphaned; assertion "kehillah_employment_legacy ... database is locked"; 9x loc error `kehillah_study_torah_desc_general`; one D3D swapchain error; duplicate loc key kehillah_crisis_ordinary(_desc) at load; ~hundreds of "flag/variable set but never used" lines.
- Baseline kehillah_initialize_historical_pillars_from_baseline_effect noise not itemised.

## Safety
Initial check: no ck3.exe running. Launched PID 21948 (stopped, verified command line), relaunched PID 20972 (created 11:20:10 AM, userdir festival-observance); stopped only PID 20972 after re-verifying; 0 ck3.exe remain.

## Files
docs/testing/screenshots/2026-12-01-workplace-side-panel/: 01-panel-open, 02-appoint-picker, 03-staffed-row, 04-replace-tooltip-or-picker, 05-collapsed, 06-scrolled-end, 07-residents-open, 08-dismiss-confirm, 08b-after-revoke, 09-hover-job (each .png full resolution plus -small.jpg 1024px).

## Recheck (2026-12-01, later session)
Isolated CK3 PID 16548 (created 11:31:06 AM, `-userdir=C:/Users/Daniel/.codex/ck3-test/festival-observance`), launched with `scripts/kehillah_isolated_ck3_test.ps1 -Visible`; `dlc_load.json` BOM-free, mod loaded (Worms 1066 bookmark present). Rules list: "Community economy" = "Employment economy (experimental)". Started as Isaac ben Eliezer ha-Levi, paused, Quarter > Community tab, appointed Reizel HaLevi as Market Steward, closed the native Court window.
- A. Right margin: PASS. Summary box, "+0.61 /month", Appoint buttons and the round replace/dismiss buttons now end with a visible gap before the panel's right edge/scrollbar strip (10-margin-after).
- B. Tooltips: PASS. Replace button reads "Replace Reizel HaLevi" (11-replace-tooltip); dismiss button reads "Fire Reizel HaLevi" (12-dismiss-tooltip).
- Dismiss: confirm window "Confirm Revoke Court Position ... Reizel HaLevi's Market Steward position will be revoked ... No Cost"; after Revoke the row returned to Vacant, totals back to 0 working / 19 without work / 20 vacancies, Net -0.57.
- error.log: no lines mentioning kehillah_wp, gui/kehillah_employment.gui or COURT_POSITION.
- Safety: re-verified PID 16548 command line (festival-observance) and stopped only it; 0 ck3.exe remain.
- Screenshots: 10-margin-after, 11-replace-tooltip, 12-dismiss-tooltip (png + -small.jpg) in docs/testing/screenshots/2026-12-01-workplace-side-panel/.
