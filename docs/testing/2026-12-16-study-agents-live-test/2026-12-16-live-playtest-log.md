# Live playtest log, 2026-12-16: study agents, one Yeshiva Visit, egalitarian law

**Status:** PARTIAL. A-G tested live (G blocked); H-K only touched incidentally or BLOCKED for time; L ran but is inconclusive. Tester: subagent, no mod file edited, nothing committed. Game: Worms 1066 (`bm_1066_kehillah_worms`), CK3 PID 9640 started 5:59:31 PM, played to 4 Jul 1067. The 1178 start was not booted.

Method: `ck3_script` effects plus `debug_log` for state; `ck3_click`/`ck3_keys` and downscaled screenshots for rendering. Screenshots are in `screenshots/`. Each `ck3_script` call adds about 1,700 boot-noise lines ("Flag ... is used but is never set") to error.log; ignored. My probe scripts caused some loc/scope errors (`This.`, `scope:scheme`); ignored as test noise.

## A. Study agent slots
- Method: script. Scheme `kehillah_study_torah` started; `kehillah_study_add_agent_slots_effect`, forced a rosh yeshiva as Teacher and a courtier as Chavruta.
- Results: both slots exist (PASS). `force_add_to_agent_slot` works on this self-targeted scheme (PASS). Sync sets `kehillah_chavruta_partner`, `kehillah_study_chavrusa`, `kehillah_study_teacher_agent` to the slot occupants (PASS). `kehillah_study_clear_agent_slots_effect` leaves both slots present and empty (PASS). A plain courtier is rejected as Teacher, accepted as Chavruta (as designed).
- Success chance 26% to 39% and completion "2 months" to "54 days" with both filled. Tooltip shows "Studying with a chavrusa +7%", not a per-agent breakdown.
- **FAIL (UI): the scheme card has no "Show Members" button**, so slots cannot be seen or filled from the Intrigue window. Cause: `is_basic = yes` in `common/schemes/scheme_types/kehillah_study_torah_scheme.txt` (line 46); `gui/kehillah_scheme_widget.gui` shows the button only `visible = Not(IsBasic)`. The Teacher is never shown on the card (only a custom "Chavrusa" portrait). Invitation, acceptance odds and per-agent contribution are unreachable. Screens: 02, 03, 04.

## B. One Yeshiva Visit planner
- Activities list holds one Yeshiva Visit (plus Hunt, Bet Din, Pilgrimage, University Visit): PASS (10).
- "Plan a Yeshiva Visit" is under Community Decisions (F9). "Plan the journey" opens an intro titled **"Host a Yeshiva Visit"** ("Anticipated Rewards from hosting...") and needs a second click to reach the planner; docs say it opens the planner directly (rough edge, wrong "host" wording). (11, 32)
- Purposes "Enroll as a Student" and "Study Books" present and gated: Enroll greyed for an ordained rabbi ("You are a student who may enroll..."), Study Books greyed after a recent return ("Not recently returned from a Yeshiva Visit"). PASS. (12, 13, 33)
- Rough edges: Enroll art is an East-Asian scribe painting; Study Books art a veiled woman; both intents read the same generic line; visit window says "waiting on Activity Guests, -1 remaining" and "You are engaged in the At the Beit Midrash".
- Destination hover at Worms shows the raw key `TRAVEL_POINT_OF_INTEREST_TT_poi_kehillah_yeshiva` (missing localization). (34)

## C. Book visit (Study Books to Cologne)
- Arrival "A Foreign Beit Midrash" renders; chose Talmudics, Seder Moed. Event `kehillah_learn_torah_journey.0030` "Benches and Partners" renders three readers with portraits plus "Read on your own" (PASS; no rosh at Cologne so teacher naming untested). Minor: options say "Shmuel", portrait caption "Rav Shmuel". (17)
- **Bug (medium):** hovering the partner option prints "BUG: 'add_agent_slot': missing exact perspective 'global_past' at file: common/effect_localization/00_scheme_effects.txt line: 4 (add_agent_slot), using 'ADD_AGENT_SLOT' instead". Also logged for `force_add_to_agent_slot`: "missing exact perspective 'third_past' ... line: 10 ... using 'FORCE_ADD_TO_SCHEME_THIRD'". Visible pink text in the tooltip.
- "The Text Before You" names the chavruta ("Shmuel, your chavruta, will read it with you"); chance tooltip "Study partner +8%". PASS.
- **Bug (critical): the scheme stayed "paused because you are traveling" the whole visit**, no progress after ~2 months. `freeze_scheme_when_traveling = yes` (scheme line 54) and `is_travelling` is yes for the whole activity. "Studying Abroad" shows in the phase tooltip (10 days: Base 240, Learning -185, Studying Abroad -60, min 10) but is moot. I pushed with `add_scheme_progress = 1000`. In the term visit (D) progress ran normally though `is_travelling` read yes, so the freeze may depend on the activity type; worth confirming.
- Next-book event "A Course of Study Continues" offers Ketuvim, Halakhot Gedolot, Sefer Yetzirah plus "Take your leave of this house of study", and also "Choose the next book later, at the Beit Midrash" (odd on a visit). Leave ended the visit and the scheme; Conclusion shown. (25)
- **Bug (medium):** after leaving, `kehillah_chavruta_partner` and `kehillah_study_chavrusa` stay set; the visit partnership should end with the visit. Teacher var, library var and visit modifier were cleared.
- Copy-offer `.0006` never appeared; "must not end the visit while the course runs" UNTESTED.
- Incidental: Regency began on departure (Rav Yechezkel as Regent) and ended on return (150 gold). +50 Learning lifestyle XP on return. PASS for the basics.

## D. Term visit (Enroll as a Student to Carcassonne, 8 months)
- Player made an unordained student by script (trait removed; test-game change). Enrol/term triggers returned yes.
- Arrival "Before the Rosh Yeshiva" (Rav Moses, teacher; portraits fine); three book choices. Shows "Mastery toward semicha: 0 of 30. Terms completed: 0 of 2. Pace of study: quick. Semicha: by the spring of 1068" and "Toward semicha: by the spring of 1068, if you stay on the benches". (40)
- `.0030` term version: Rav Moses pairs the player with Rav Vidal; options "Sit down across from Vidal" and "Read on your own". Third portrait caption truncated ("Kohen Tzedek Ben Z..."). PASS. (41)
- "The Text Before You" at the term says "You have no teacher and no commentary for this way of reading" though Rav Moses is the Teacher agent. Probe: teacher var set, both slots filled. Likely wrong text (my `kehillah_depth_rebbe_is_here_trigger` probe was weak: it needs `kehillah_reading_student`). (42)
- `.0031` "The Next Book" names the teacher ("Rav Moses ... pushes another across the table") then Targum Onkelos, then Nevi'im. PASS. (43)
- "A Scholar's Life", "A Way of Reading" and "One of the Talmidim" (mastery 42 of 30, terms 0 of 2) appeared; trait Religious Scholar gained. (44) The scheme ran normally here.
- **Bug:** `kehillah_yeshiva_sefer_mastered_effect` logs "change_variable effect [ Variable not of the 'value' scope type. Type: empty ]" (kehillah_yeshiva_effects.txt line 732: `kehillah_yeshiva_sefarim add = 1` on an unset var; var was MISSING) and "add_activity_log_entry effect [ character was null ]" (`kehillah_yeshiva_log_effect`, line 765). Seforim mastered here stays 0.
- **Bug (log flood):** `kehillah_yeshiva_student_present_trigger` (kehillah_yeshiva_triggers.txt line 191): "Failed to fetch variable for 'kehillah_yeshiva_enrolled' due to not being set" x1176, "Invalid right side during comparison 'domicile_location'" x588, "primary_title trigger [ Failed context switch ]" x330. `kehillah_yeshiva.0304` trigger (events/kehillah_yeshiva_events.txt line 536): "This scope doesn't support variables" x540. Guard with scope/`has_variable` checks.
- Not reached: term end (semicha, stay/leave event), three teachers.

## E. Egalitarian leadership law
- Laws tab (F2): "Leadership of the Community", default Patriarchal; tooltips explain; Egalitarian locked with "Your rite's Doctrine on gender is equal or female-dominated", cost 150 prestige. (21, 22)
- `rite = { change_rite_doctrine = doctrine_gender_equal }` unlocked it. Pass dialog readable; prestige 3200 to 3050; header "Egalitarian"; title carries `kehillah_egalitarian_leadership`. PASS. (23, 24)
- Rough edge: both law icons render as pink/grey checkerboard (no `kehillah_leadership_*` .dds in `gfx/interface/icons/laws/`; no error logged).
- Use the `rite` scope in tests; `faith = { add_doctrine }` hits the parent faith.

## F. Retired items
- Decisions list (F9): Write a Sefer, Send Out Settlers, Deliver a Sermon, Seek New Books, Learn Torah, Plan a Yeshiva Visit, Distribute Tzedakah, Seek a Rabbi, Convene the Bet Din, Step Down and Take to the Road. No Go Up for a Yeshiva Term, Return to the Yeshiva, Acquire a Foundational Work. grep of `common/` and `localization/english` for the retired names: nothing. PASS. (31)
- Courtier menu: no Ask to Study Together, no Offer Communal Aid. The interaction is labelled **"End Study Partnership"**, not "End Chavruta". (30)
- "Commission a Copy for the Beit Midrash": not checked in the UI.

## G. kehillah_yeshiva.0344
BLOCKED: not fired (time).

## H. Study rework
Partial only. Seen incidentally: "The Text Before You" chance tooltip (Chance to master 46%; You +26%, This book +5%, Help +5%, Study partner +9%; Depth "not yet studied -> Acquainted"; "Guide to this reading: none"), "A Way of Reading", "A Spark". No blank names or raw `[...]` seen in these. Library window, reward hovers, six moments, rebbe teaching NOT tested.

## I. Learning journeys slices 1-3
Only the regency (see C). Gaonates, 1066 vacant seats, Mount of Olives assembly, 1178 start NOT tested.

## J. Slices 4-6
Term enrol and early term events seen (D). Semicha end, estimate, three teachers, temple destinations, disciples, student cap, AI guests, Learning window, letters, pace-by-traits, Send to a Yeshiva Abroad: NOT tested.

## K. Women students and pronouns
NOT tested.

## L. Egalitarian succession
- Law passed, rite gender_equal, two adult daughters given high-Learning traits (adult, learning >= 14, rite allows). Leader killed by `death` (natural). Rav Yechezkel (43, male, the Dayyan) was chosen; I continued as him. The title variable `kehillah_egalitarian_leadership` remained. (50)
- Probe: neither daughter has higher Learning than the new leader, so this fixture did NOT prove or disprove that a woman is chosen. INCONCLUSIVE. Rerun with a daughter clearly above every candidate. Steps 4-5 not run.

## M. Errors from other content
Untracked probe files: "Unrecognized loc key activity_kehillah_ai_probe_*_desc / activity_kehillah_handoff_probe_*_desc", missing `phase_kehillah_handoff_probe.dds`, orphan `kehillah_handoff_probe_debug.*`. Biblical-genealogy / ancient-leadership files: no specific errors identified. Boot noise (`KehillahFutureTitle_work_*` "Object of type 'character' is not valid", "Flag ... never set") pre-existing.

## Rough edges
1. "Host a Yeshiva Visit" intro and extra click.
2. Raw key in destination tooltip.
3. Enrol/Study Books art off-theme.
4. Pink checkerboard law icons.
5. "End Study Partnership" vs "End Chavruta".
6. "-1 remaining"; "engaged in the At the Beit Midrash".
7. "Choose the next book later, at the Beit Midrash" on a visit.
8. Shmuel / Rav Shmuel; truncated caption.
9. Success tooltip shows old chavrusa factor, not agents.

## Bugs, ranked
1. Book visit scheme frozen while traveling (`freeze_scheme_when_traveling`).
2. No Show Members / agent UI (`is_basic = yes`).
3. Per-tick error floods and sefer-mastered errors in the yeshiva term code (D).
4. Chavruta vars persist after leaving a visit.
5. Visible "BUG: 'add_agent_slot' missing exact perspective" tooltip (`00_scheme_effects.txt` lines 4, 10).
6. Term "Text Before You" says no teacher with one present (verify).
7. Wording, raw key, icons.
8. Unverified: copy-offer .0006; 0344; L; H-K.
