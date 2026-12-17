# Second live test, 2026-12-16

**Status:** partial run (Part 1 complete except nothing blocked; Part 2 H, J, L done in part; K, G, I and the 1178 boot NOT RUN). Game: CK3 PID 12788 (started 6:38:09 PM), closed by me at the end. No mod files edited. Baseline for the first test is `docs/testing/2026-12-16-study-agents-live-test/2026-12-16-live-playtest-log.md`. Screenshots are in `screenshots/` (downscaled to 1024px).

Method: Worms 1066 bookmark; the player made enrollable by removing the rabbi trait; fast-forward through `add_destination_progress`, `progress_activity_phase_after`, scheme progress pushes; error.log read from offset 1062918, grouped by message and script location. The "never set / never used" boot noise, `*_probe_*` content and my own `debug_log` loc mistakes are excluded.

## Part 1 (fixes from commit 92b48aa0)

| # | Item | Result |
|---|------|--------|
| 1 | Study scheme card: members button, Chavruta and Teacher slots, invite | PASS. "0 out of 2 Agent slots", Chavruta pool lists 19 characters, invite worked (success 24% to 50%). Teacher pool empty at Worms (no eligible teacher at court). Vars synced after a month. Screens 01-03. |
| 2 | Book visit: course progresses, "Sessions of Study", art, planner Effects, no raw POI key | PASS (POI key not seen visually; loc exists at `kehillah_yeshiva_l_english.yml:26`). Course progressed during the visit. Screens 06, 12. Design note: a whole book is finished in about 3 to 10 days of a visit. |
| 3 | Benches and Partners options | PASS. Own tooltip line, no "BUG: missing perspective", no `missing exact perspective` errors. Screen 09. Names inconsistent: "Rav Chanina" titled, "Yissachar" and "Levi" bare, "Chanina, your chavruta" bare. |
| 4 | Next-book event on a visit | PASS. No "Choose the next book later"; "Take your leave" ends the visit; `kehillah_chavruta_partner`, `kehillah_study_chavrusa`, `kehillah_study_teacher_agent` unset, modifier off. (The scheme itself ended, so "slots empty" is vacuous.) Screens 05, 11. |
| 5 | Copy offer `kehillah_learn_torah_journey.0006` with a course running | PASS. Visit stays active, modifier on, scheme exists. |
| 6 | Term floods and mastery | PARTIAL. No `kehillah_yeshiva_season_mastery_value`, `kehillah_lib_own_library_has_trigger` or "character was null" lines. Mastering increments `var:kehillah_yeshiva_sefarim` and logs to the Activity Log (0, 2, 3). No-teacher note reads correctly (screen 14). FAIL: `kehillah_yeshiva_student_present_trigger` still floods, see Bug 2. |
| 7 | Laws tab icons | PASS. Patriarchal (gold icon) and Egalitarian (locked grey, then lit gold when passed) show real art. Screens 25 and the laws tab. |

## Part 2

### H: study rework (PASS, in part)
- Library window: book card shows Author, Written, Place, Language, a per-reading mastery block (Peshat, Remez, Midrash, Sod with five pips and names "Acquainted / Learned"), a Read check and Reward icons; "All details" opens the full page with Recorded living masters and Held in Other Libraries with "Travel to study" (screens 20, 22).
- "Going deeper" hover shows Earned and Still to earn with icons (screen 21). Locked reading hover (Sod) says how to unlock it, shows lasting reward per level, and names a teacher with "at Carcassonne, not here" (screen 23). Rewards ARE shown with icons, one line each, not grouped under skill headings.
- Moment events seen and rendering: A Fault in the Copy, A Spark, A Way of Reading, A Competing Idea, Beyond Your Teachers (depth step), The Examination, A Scholar's Life, A Book No Longer on the Shelf.
- Not checked: "a rebbe teaching his strongest reading", track chance tooltips beyond the "Chance to master" tooltip (94%, breakdown listed).

### J: learning journeys (PARTIAL)
- Term enrolment, "Before the Rosh Yeshiva" arrival with estimate ("by the autumn of 1068", later "ready this season"), "The Next Book", "One of the Talmidim" (Mastery 32 of 30, terms 1 of 2), "The End of the Term" (stay or go home): PASS (screens 13, 16).
- Semicha: PASS. With terms forced to 1, mastery 54 of 30, the event "Semicha" fired ("Yoreh yoreh. Yadin yadin."), the player lost Religious Scholar and gained Rabbi, then "The Customs of Kehillah of Narbonne" offered the Bavli rite with a clear hover ("start practicing the Bavli Rite, increasing Spiritual Fulfillment by 70"). Screens 17, 18. Note: I forced the term counter; the natural term path was not run to the end.
- Disciple: "A Student Stands Out" (Yehuda Leib Margolis) with "Keep him close. He will be my disciple." Learning window Teachers tab lists the Disciple, students at Worms/Troyes, Yeshiva roll 3 of 144, "Students who hold semicha: 1", School section (screens 19, 24).
- Letters (she'elot): "A Community in Need" letter from Parnas Yosef of Kehillah of Paris arrived with clear option tooltips including the two-year appeal window (screen 18-ish, shown during the visit).
- Regency: began on departure, ended on return (notifications "Regency Begins", "dismissed Rebbetzin Chana as Regent").
- NOT tested: three teachers, temple holdings as destinations, student cap, AI guests, pace by traits, "Send to a Yeshiva Abroad".

### K: women students/rabbis and pronouns. NOT RUN (the player died in L and the run ended in Game Over).

### L: egalitarian succession (PASS with caveats)
- The law passed from the laws tab with a clear tooltip (reverts to Patriarchal if the rite's gender doctrine changes; cost 150 prestige). `d_kehillah_worms` gained the variable (screen 25).
- Attempt 1: a woman at court with high Learning but NOT family or officer was not chosen. This is a test-setup error: the pool is close family, court positions and councillors only, per the file header.
- Attempt 2 (daughter of the leader, Learning 40, but an officer rival at 30 to 39 with the +25 officer bonus): the officer won. Expected from the scoring.
- Attempt 3: the leader's daughter Tamar (Learning 60+, rite allows, leader held the egalitarian law): "Parnas Tamar now leads the Kehillah of Worms". PASS. Error.log gained no `kehillah` lines from the succession.
- FAIL / BUG (Bug 3): the player was shown **Game Over** ("With no Player Heir, your line has died out") even though his own daughter, a house member, became the community's leader. The "You have died" window only offers "continue as" for a man here; with Male Preference gender law on the Gender Law slot the player cannot continue as the woman the community chose.
- Fallback to Patriarchal: INCONCLUSIVE. After setting the holder's rite to male-dominated (`change_rite_doctrine`, which also logged `missing localization 'change_rite_doctrine_first'`), the holder still held the egalitarian law and the title variable stayed set. Time would not advance in observer mode, so the engine's yearly or monthly can_keep check never ran. Needs a retest on a played character.
- Side finding: when a succession handed the title from a leader with the egalitarian law to a man whose own rite is male-dominated, the new holder had the men law and the title variable stayed set; the score trigger guards that case, so it is only a loose end.

### G: `kehillah_yeshiva.0344` rite pull. NOT RUN. One related error seen (Bug 6).
### I: slices 1 to 3 and the 1178 boot. NOT RUN (regency only seen as above).

## Bugs (ranked)

1. **Tooltip flood, ~12,000 lines**: `events/kehillah_book_merchant_events.txt` lines 88 and 101 (`kehillah_book_merchant.0001:option`), via `kehillah_bm_buy_effect` (`common/scripted_effects/kehillah_book_merchant_effects.txt` line 471). 11838x that script location; "Event target link 'var' returned an unset scope" 6387x; "Failed to fetch variable for 'kehillah_bm_bought_work' due to not being set" 5919x. Happens while the "A Dealer in Books" event window is open.
2. **Remaining term flood**: `kehillah_yeshiva_student_present_trigger` line 193 (`common/scripted_triggers/kehillah_yeshiva_triggers.txt`): "Failed to fetch variable for 'kehillah_yeshiva_enrolled' due to not being set" 468x (936 location lines). 936x also through `kehillah_visit_term_possible_trigger` (`kehillah_library_journey_triggers.txt` line 108) from `activity_kehillah_learn_torah_journey:is_shown` (`kehillah_learn_torah_journey.txt` line 41). Fix: the `has_variable` guard does not short-circuit in tooltips; use `var:kehillah_yeshiva_enrolled ?=`-safe form or a guard the evaluator respects.
3. **Game Over when the leader's daughter is chosen under egalitarian law**: the player cannot continue as her (see L). Likely the realm Gender Law (Male Preference) filters the player-heir list.
4. **Learning window GUI error**: `gui/kehillah_learning_window.gui:577` "A (flow)container can't have an hbox/vbox as a direct child", 10x.
5. **Loc data error**: `kehillah_book_supply_contract_contract` ("Find Books for [TaskContract.GetEmployer.GetTitledFirstNamePossessive] Library"), 208x.
6. `kehillah_yeshiva_rite_pull_effect` (`kehillah_yeshiva_student_effects.txt` line 165), 1x: "add_known_rite effect [ Character 'Astruc Ibn Ferrizuel of ... is not playable ]".
7. Sofer commission: `kehillah_sf_repair_available_trigger` (`kehillah_sofer_commission_triggers.txt` lines 16 and 17), 3x each, "variable_list_size ... Could not find list from read name flag kehillah_library_worn / kehillah_library_fragile"; `kehillah_sf_found_pool` missing (1x, `kehillah_sofer_commission_events.txt` line 72, `kehillah_sofer_commission_effects.txt` line 55); events lines 38 (7x) and 120 (6x).
8. `kehillah_rival_credit_yearly_effect` (`kehillah_banking_effects.txt` line 43), 1x: "This scope doesn't support variables. Scope: Kalasa Lohara of k_kashmir".
9. Missing trigger loc `rite_has_allowed_gender_for_clergy` (third variant), 1x, in `kehillah_clerical_gender_eligible_trigger` (`kehillah_ordination_triggers.txt` line 366), when the Chavruta or Teacher pool opened.
10. `kehillah_book_request_effects.txt` line 5 / `kehillah_book_merchant_decisions.txt` line 19, 7x (the seek-merchant decision effect; unscoped target errors).
11. Singletons: `kehillah_crisis_struck_start_effect` (`kehillah_crisis_situation_effects.txt` line 725), `kehillah_learn_torah_journey.0006.desc.fallback` references `kehillah_journey_destination_title.GetNameNoTooltip` (errors when the scope is absent), a deformed stretched Chavruta portrait in the Yeshiva Visit window (screen 15).

## Rough edges
- Invite text reads "fills this Chavruta Agent slot ... against Rav Isaac" (against himself).
- Planner travel time is long (8 to 9 months); a visit starts from the home domicile even when the player is already near.
- Book visit finishes whole books in days.
- Names mix titled and bare ("Rav Chanina", "Yissachar", "Chanina, your chavruta").
- Egalitarian reward and track hover lists are one reward per line with icons but are not grouped by skill.
- Pass Egalitarian Law dialog is clear; the laws tab Gender Law slot still says "Male Preference" after the law passes, which reads as contradictory.
- Observer mode (after Game Over) did not advance the date, which blocked the fallback test.

## Not run
K, G, I (slices 1 to 3) and the `bm_1178_kehillah` checklist: the run ended in Game Over at the L test. Needs a new session.
