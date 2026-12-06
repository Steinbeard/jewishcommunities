# Yeshiva academies and reach live check — 2026-12-05

**Status: PASS on checks 1-6 after one small fix (a loc newline that hid the reach line in the renown tooltip, fixed in `ae805504`); check 7 PASS.** Checks 4 (decision) and 3 (the scatter news message at the yearly check) are partly source/trigger-level, see below. Spec: [yeshiva-academies-and-reach](../spec/2026-12-05-yeshiva-academies-and-reach.md), section 9.

## Method

- An earlier attempt the same evening was blocked because another agent's CK3 (Treasury test, PID 9368) was running. A rerun after it exited went ahead.
- xTiger 1.6.10 `ck3-tiger.exe` first: fatal 0, error 1037, warning 2107, no `kehillah_academy*` finding. After the fix: warning 2105 (the two loc lines gone), same errors.
- The `xtiger` MCP tools were not loaded in this session, so a small stdio client drove `xtiger-mcp.exe` directly (`ck3_run_start`, `ck3_script`, `ck3_click`, `ck3_keys`). Two launches, one per bookmark, no crash or hang:
  - `bm_867_kehillah`, playing `d_kehillah_sura`: PID 15076, loaded after 329 s, closed by PID.
  - `bm_1066_kehillah_worms`, playing `d_kehillah_worms`: PID 4136, closed by PID.
- Probes were `ck3_script` files that fire `kehillah_academy_debug.N` and add `debug_log` lines, read from `debug.log`. Screenshots were downscaled to 1024px.
- Both games were throwaway test games.

## Results

| # | Check | Verdict |
|---|---|---|
| lint | xTiger | **PASS.** No academy findings. |
| 1 | 867: `.1`, `.5` | **PASS.** Seated and geonic: Jerusalem (c_jerusalem), Sura (county Kufa), Pumbedita (county Anbar). Sura fame 150 and Pumbedita 145 (read from the title's `kehillah_yeshiva_fame`), both tier 3, reach 18 (the Jewish communities registered, 21 in all, with 19 of Amram's faith, own excluded). Jerusalem tier 2, reach 6. Kairouan tier 2, reach 5. Amram (9000736) and Mattithiah (9000848, holder of `d_kehillah_pumbedita`, has a domicile) both carry `kehillah_gaon_flag` and lead a geonic academy. Jerusalem's holder is Gaon-flagged. Baghdad's holder (9001011, the Exilarch, Yehuda Ben Zutra): no Gaon flag, `kehillah_leads_geonic_academy_trigger` false, tier 0. 9000849 and 9000853 exist and their employer is Mattithiah. 9000850-52 were not probed individually. No crash at start with the new title holder. All records were present at day one, so no quarterly pulse was needed. |
| 2 | 1066: `.1` | **PASS.** Sura, Pumbedita and Jerusalem seated and geonic; Worms not geonic (tier 1, reach 3). |
| 3 | Scatter | **PASS (record and message).** `.2` on Amram's Sura: log "an academy is scattered", the record moved to the scattered list (still geonic-marked), and the "Academy Scattered" message appeared on screen. The scatter was triggered by `.2`, not by a yearly check on a real dissolved community. |
| 4 | Restore | **PASS (event); decision partly.** `.6` opened "The Scholars of an Academy" naming Sura. Option a ("We will carry the academy's name") moved the record back to the seated list marked RESTORED, geonic, tier 3, the leader leading a geonic academy. This tested a restore onto the old seat's own community, not a move to another community. Decision: `kehillah_academy_any_offer_trigger` was true for the last head (Amram), for Pumbedita's holder and for Baghdad's holder, and false for Jerusalem and Kairouan, after Sura was scattered. The decision's full `is_shown` and its window were not opened. |
| 5 | Reach | **PASS.** 867: tier 3 reach 18 of 19 same-faith (own excluded), tier 2 reach 5-6. 1066: tier 0 reach 0 (Modest), tier 1 reach 2-9, tier 2 reach 6. No tier 3 exists at 1066 to compare. Counts rise with tier. |
| 6 | UI | **PASS after fix.** Library, Yeshiva tab: Sura reads "The Academy of Sura" (geonic), Worms reads "The Yeshiva" (plain). Before the fix the renown tooltip showed only the Greatness line; after, it also shows "Students and letters come to it from the communities around it." (Worms, Respected). The Illustrious and Renowned reach texts were not seen rendered. |
| 7 | error.log | **PASS.** No new academy, `KehillahYeshiva`, loc or GUI errors, no tooltip flood, after the fix. Only the `kehillah_academy_debug.*` "orphaned" lines (same as the other `kehillah_yeshiva_debug` ones). Startup noise matched the known baseline (sofer workshop requirements, never-set variables, `activity_kehillah_yeshiva_study`, `Unlocalized text '!'` at window_domicile.gui). The two `fame ... not set` errors came from my own probe, not the mod. |

## Bugs

**Found and fixed (this feature):**
1. `localization/english/kehillah_yeshiva_l_english.yml:84-85`. `KEHILLAH_YESHIVA_GREATNESS_NOTE` was split across two physical lines. CK3 read the second as a bad key (`localization_reader.cpp:445/451` at every start) and the tooltip lost its `KehillahYeshivaReach` line. Changed to `\n`. Fixed in `ae805504`; the 1066 run confirms the text and an empty loc-error log.

**Observed, not fixed:**
- The stale Gaon style: after `.2` scattered Amram's academy, `.1` still reported "root is styled GAON" while "root does not lead a geonic academy". The flag is only refreshed by the next title-holder style pass, so it lags until then. Design-level, probably intended.
- Kairouan's holder (Hananel) is Gaon-flagged. That is the pre-existing Kairouan clause in `kehillah_scripted_effects.txt` (about line 2714), not from the academy work.

**Pre-existing, seen in the logs:** `kehillah_sofer_workshop_01` add_domicile_building failures, the `Unlocalized text '!'` lines at `gui/window_domicile.gui`, `activity_kehillah_yeshiva_study` guest settings, and a batch of never-set variable warnings.

## Not verified

- A real yearly check scattering a dissolved community's academy (only `.2` was used), and `.3`/`.4` (headless five years).
- A restore that moves a name to a different community, and the 60% renown carry-over to a new seat.
- The decision window's shown/valid state in the UI (only the trigger was evaluated).
- Illustrious and Renowned reach text rendering.
- The first quarterly pulse's effects, the AI she'elot pulse and alumni homes.

## Round 2 (same evening): moves, claim, decision, reach text, time, a real scatter

**Status: PASS on all seven items; no new bugs.** Captures (11): [gallery](https://steinbeard.github.io/jewishcommunities-playtests/#yeshiva-academies-dec05), originals in `C:\Users\Daniel\Documents\ck3-playtest-captures\2026-12-05-yeshiva-academies\`. The gallery commit `f69f7a8` on `gh-pages` is local only: the push to `origin gh-pages` was refused by the tool's permission check, so the site is **not yet live** and the anchor does not resolve until Daniel pushes (or approves a push).

Method: one launch of `bm_867_kehillah` playing `d_kehillah_baghdad` (the Exilarch as the player), PID 19316, closed by PID. The xtiger stdio client drove `ck3_script`, `ck3_click` and `ck3_keys`; a mouse-move shim was used for tooltips. State forced by test scripts is marked below.

1. **Move to another community: PASS.** Exilarch given a yeshiva by script (`kehillah_establish_yeshiva_effect`, fame 10), Sura scattered with `.2`, `.6` on the Exilarch, option a.
   - Baghdad's seat carries `kehillah_yeshiva_name_key = sura`, the geonic mark and the restored mark; its renown is 90 = max(10, 60% of 150).
   - Sura's county holds no scattered record (`.1` lists none).
   - The Exilarch **gets** `kehillah_gaon_flag` (rabbi trait, heads the yeshiva himself, no appointed Rosh) and leads a geonic academy. Clearing the geonic mark by script removed the flag.
   - Seen: the event (names Sura), the "An Academy Scattered" message, and the panel "The Academy of Sura, Renowned" with Head Gaon Yehuda. The restorer gets no "Academy Restored" message (the effect skips him by design, `kehillah_community_news_effects.txt:39-45`), so that message was never seen.
2. **Claim: PASS.** Jerusalem made headless by `.3`; the Exilarch's restored/geonic marks were cleared by script so he could receive, he was linked to Jerusalem as an old student, and Pumbedita's scattered record was cleared so the claim won the offer. The event used the claimed text ("Gaon Saadya keeps the benches, but not the name").
   - Option a: Baghdad takes the Land of Israel name and geonic mark at 150 (his own renown kept, above 60% of 80).
   - Jerusalem keeps its yeshiva under its own county's name at 20 (25% of 80), no geonic mark, headless counter cleared, and Saadya loses the Gaon style.
   - The bad-news message goes to the AI holder, so it was not seen on screen.
3. **Decision: PASS.** "Restore an Academy" is shown in Community Decisions (greyed for the Exilarch, whose academy already carries a restored name). The window renders all lines: Adult, not imprisoned, "Our yeshiva carries only its own name and has a head, or we could found one" (unmet), 100 Prestige and 150 Gold (500 if it founds our yeshiva).
4. **Reach text: PASS.** Renowned ("from far away, across several lands") and Illustrious ("from the whole Jewish world", renown raised by script to tier 3). This was the line the earlier loc fix restored.
5. **Time: PASS.** About 8.5 months of play (1 Jan to 12 Sep 867, three quarters).
   - Persian struggle (FP3): active, phase **Unrest**. Renown fell 1 a quarter in the region: Sura 150 to 147, Pumbedita 145 to 142, Baghdad 150 to 147. Jerusalem, outside the region, rose from 20 to 24.
   - Records kept: the debug-scattered Sura and Pumbedita seats re-registered as plain Kufa and Anbar academies at the quarterly pulse (as the debug event warns); no headless counters.
   - `kehillah_place_alumnus_effect`: no line (no graduate went home in this time).
   - She'elot: two AI she'elot sent (Kairouan to the Exilarch, Bari to Rome). Both senders were within diplomatic range, so none beyond range was seen. The Kairouan one reached the player and was captured.
6. **Real yearly scatter: PASS.** Jerusalem's yeshiva building was removed by script (`remove_domicile_building_no_refund`; no titles or successions touched), the seat read as not alive, and `.4` (yearly check run by hand) moved the record to the scattered list with the message. The living academies were untouched. The natural 1 January pulse was not waited for.
7. **error.log: PASS.** No new academy, yeshiva, loc or GUI lines. New noise is pre-existing: negative `add_gold` in `kehillah_employment_effects.txt:3189/3203/3216`, `pam_effects.txt:14940` tooltips, sofer workshop requirements, and my own `title:`-less probe line.

**Observations (not fixed):**
- A debug-scattered seat (`.2`) leaves a standing yeshiva that re-registers as a plain academy; real scatters happen only when the building is gone, so this is a debug artefact.
- The Gaon style lags a mark change until the next style pass (`.1` can say "styled GAON" for a leader who no longer leads one).
- Starting the game as a non-Gaon Exilarch with no yeshiva, he "cannot receive" until he founds one; the founding gates in `kehillah_academy_can_receive_trigger` were not exercised.

**Not verified:** the 1 January pulse itself, an AI restorer (option weights), alumni going home, and the gallery on the live site (push refused).
