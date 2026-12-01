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

## Overview rework check (2026-12-01, later session)
Isolated CK3 PID 21992 (created 12:17:55 PM, `-userdir=C:/Users/Daniel/.codex/ck3-test/festival-observance`), launched via `scripts/kehillah_isolated_ck3_test.ps1 -Visible`; mod loaded, rule "Employment economy (experimental)" confirmed in Game Rules. Isaac ben Eliezer ha-Levi, Worms 1066, paused. Win32 mouse events + window captures (1920x1080). Appointed Tirtzah as Market Steward, dismissed her (Revoke confirm), then stopped only PID 21992 (command line re-verified); 0 ck3.exe remain.
1. Header "Community Economy": PASS. Tab tooltip (16-tab-tooltip) reads "Community Economy: every job by building, who holds it, and what the community earns." PASS.
2. Overview: PARTIAL. Banner = dim stone market arcade with striped awning (not clearly a "European artisans' street", dark). Community name "Kehillah of Worms" is small (~22px), grey, underlined like a link and sits over busy art: "Worms" is hard to read (DEFECT: not large, low contrast). Three dark stat tiles with big numbers and labels Working / Without work / Vacancies: PASS (0/19/20 before, 1/18/19 after appointing). Staffing bar: thin; empty dark-red track at 0, a tiny blue fill at 1/20 (PASS but very thin, easy to miss). Net box: gold icon "Net -0.57 /month" (red) -> "+0.02" (green) after staffing; line "Job income 0.61 · wages 0.04 · upkeep 0.19 · giving 0.36" no minus signs: PASS. Pillar chips: icons present (sprout, open book, pink crown-like) with plain white numbers 0 / 22 / 0 but NOT coloured chips (no green/gold/blue-grey background or tint; icons are tan/white/pink): FAIL vs spec. Pillar tooltip (17): "From work: Affluence 22, Greatness 0, Stability 0. The standing contribution of every staffed job to each pillar..." PASS.
3. Section header building icons: FAIL/weak. The ~44px icon between arrow and name renders as a very faint dark silhouette on the dark header (Market stall, Craft Row anvil, Bankers' Row scales are barely visible, lum ~40 on ~12). Present, not pink/blank, but practically invisible.
4. Residents section: PASS, removed. 15-economy-scroll-end: last section Bankers' Row with Communal Banker row fully visible, empty padding below, no Residents.
5. Alignment: PARTIAL PASS. Measured on 13b/top capture: banner, stat tiles, net box and rows all start at x≈305 and end at x≈823; section header bars end ~4px further right (x≈827). Scrollbar thumb is x≈831-838 (8px wide), so the gap row-right-edge to scrollbar is ~7px (header to scrollbar ~3px); the scrollbar now sits right beside the rows, not over the Quarter frame (frame starts x≈840). Overview boxes line up with the rows on both edges; headers overshoot by ~4px.
6. Staffed (14): numbers, bar and Market header updated (Market 1/3 staffed, +0.61/month, Affluence 22 · Stability 0), row shows portrait, Tirtzah, Novice 0/100, round replace and dismiss buttons. PASS. Dismiss: confirm window, Revoke, everything back to 0/19/20, Net -0.57. PASS.
7. error.log (2664 lines, whole session): 0 lines matching kehillah_wp, kehillah_employment.gui, KehillahEconomyTab, gdp_artisans_street or progressbar. Other noise (not this panel): Unlocalized '!' at gui/window_domicile.gui 2671/2826/3316/3590 (3x each) and 2987 (2x); 1x each unlocalized strings at gui/kehillah_crisis_situation_window.gui:740 and :746 and gui/kehillah_ledger.gui:193; 1x Data error loc 'kehillah_study_torah_desc_general'. The earlier 2578x kehillah_businesses_summary_employment_legacy flood did not appear this run.
Screenshots (png + -small.jpg): 13-economy-overview, 14-economy-staffed, 15-economy-scroll-end, 16-tab-tooltip, 17-pillar-tooltip; 13b-alignment-crop.png (6x crop of the right edge x740-870, y270-700).

## Final overview recheck (2026-12-01, later session)
Isolated CK3 PID 21176 (created 12:28:13 PM, `-userdir=C:/Users/Daniel/.codex/ck3-test/festival-observance`), launched via `scripts/kehillah_isolated_ck3_test.ps1 -Visible`; rule "Employment economy (experimental)" confirmed in Game Rules. Isaac ben Eliezer ha-Levi, Worms 1066, paused; Quarter > Community Economy tab; appointed Milkah as Market Steward, closed the Court window, dismissed her (Revoke confirm; totals back to 0/20/20, Net -0.60). Stopped only PID 21176 (command line re-verified); 0 ck3.exe remain.
- A. Section header icons: PASS. Market (stall), Craft Row (anvil and hammer) and Beit Midrash (open book on lectern) show clearly visible pale-gold glyphs on the dark header bars; Hekdesh also gold. Not faint.
- B. Pillar labels: FAIL. Text reads "Affluence 22   Greatness 0   Stability 0", not clipped, but all three render in the same neutral grey (sampled brightest text pixels RGB 155,153,142, identical to the "Job income ..." line). No green, gold or blue-grey visible. (The red "-0.00" Net value does colour.)
- C. Banner and bar: PASS. Banner shows the market arcade art with no community-name text; the three stat tiles (1 Working / 19 Without work / 19 Vacancies) sit below. The staffing bar under the tiles is visibly thicker than before; at 1/20 staffed a small blue-grey fill sits at the left of a dark-red track.
- error.log (whole session, 2664 lines): 0 lines for kehillah_wp, kehillah_workplaces or kehillah_employment.gui; 0 texture-load failures for the panel. One "Could not find texture" line, for gfx/interface/icons/activity_phases/phase_kehillah_handoff_probe.dds (unrelated activity-phase icon).
Screenshots (png + -small.jpg where noted): 18-overview-final, 19-sections-final, 18b-overview-crop.png (2x crop of overview box and Market header/row).
