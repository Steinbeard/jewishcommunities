# Shabbat autonomous playtest, 2026-12-18 onward

**Status: FINISHED, 2026-12-19 (19 passes and a stopped twentieth).** An unattended weekend session (Daniel's request, 2026-12-18):
Opus testers play the live game through the xTiger tools; the lead session judges their reports,
fixes what they find, and sends the next tester. The testers were told not to trust ROADMAP for
what should exist, because its backlog notes are known to be stale. Method per
[xtiger-mcp-guide.md](xtiger-mcp-guide.md).

## Before testing

- The shared checkout held 394 uncommitted files from sessions that could not write to `.git`
  (BLOCKERS, 2026-12-16 and 12-17). 286 were committed in seven topical commits and pushed
  (`a8afb868`..`6a6ddcd6`). Files other sessions were still saving were left alone.
- **Left untracked on purpose:** `docs/testing/screenshots/2026-12-15-study-rework` and
  `-study-rework-2` (653 MB of raw PNGs, about 9 MB each) and `sofer-tiger-validation.tmp`.
  Daniel to decide whether the screenshots are downscaled, committed or deleted.
- xTiger on the tree: 1,353 errors, almost all 1.21 trade and district tokens the 1.20 validator
  does not know. It is of little use as a baseline until it is updated; the live `error.log` is.

## Pass 1: Worms 1066 as a new player, 15 Sep 1066 to 22 Dec 1068

**Conditions.** Two boots. Another session rewrote about 130 generated library files twice while
the game ran (16:23 and 16:30-16:35). The first boot hung in hot reload and was killed; the second
froze for 15 minutes, recovered, and its `error.log` then stopped updating. So tooltip error
counts exist only for the first boot, and the second boot may have run half-reloaded files.

### Bugs found

| # | Bug | State |
|---|---|---|
| 1 | Sermon: hovering a topic option logged 2,487 script errors (`kehillah_sermon_pick_portion_effect`) and 829 "Failed to fetch variable 'kehillah_sermon_best'". The text search ran inside `hidden_effect`, which the tooltip still evaluates. | FIXED `e3aefc78`: the search runs from hidden events `.0005` and `.0006`. |
| 2 | Sermon: the delivery tooltip showed "60% chance of:" with nothing under it (the sequel's roll). | FIXED `e3aefc78`. |
| 3 | Community Chest: choosing a budget cost 400 prestige, shown nowhere. Vanilla's effect uses `add_realm_law`, which charges each budget law's pass cost. | FIXED `e3aefc78`: `kehillah_budget_enact_effect` uses `add_realm_law_skip_effects`. |
| 4 | Householder meal: "You lose 10 gold", but gold did not change. `add_gold = -10` is a script error. | FIXED `ffc1cb40`. |
| 5 | Sitting of the Bet Din: the activity list said "Average Cost: No Cost"; the planner charged 100 Piety. | FIXED `ffc1cb40` (`ui_predicted_cost`). |
| 6 | Learn Torah's refund line logged a missing `KEHILLAH_STUDY_OPENING_REFUND_first`. | FIXED `e3aefc78`. |
| 7 | "will send **its** tithe to us" of a person. | FIXED `e3aefc78`. |
| 8 | `kehillah_persian_struggle_debug_check_effect` unknown (inline effect defined after use). | FIXED `e3aefc78`. |
| 9 | Bet Din: in all three cases both litigants got "Ruled Against Me with a Weak Judgment" (-25), even on a ruling labelled Fair. Option tooltips show "Diplomacy Skill ()" with empty parentheses. Consequence lines named rulings the player did not choose. | DIAGNOSED and FIXED in pass 2, below. |
| 10 | Declare War is enabled on the host ruler for the landless leader (Independence War, 0 troops). | FIXED after pass 2, below. |
| 11 | Lifestyle: a focus could not be chosen; "No Lifestyle Chosen" never clears. | NOT A BUG: the focus card's header is the button, its body is not. A UI trap, see pass 2. |
| 12 | Greatness fell from 820 to 745 in a year with nothing on screen to say why. | EXPLAINED in pass 2 (the Beit Midrash's ceiling); the tooltip's sums are still OPEN. |
| 13 | Sermon's text step: "I will preach myself" promises a choice of texts; on the tzedakah topic none was offered. Likely no mastered work fitted the topic, which the player cannot see. | CONFIRMED by design: of the leader's four mastered works only the Torah fits a topic, and only "the portion". Still invisible to the player; OPEN. |
| 14 | Buildings: Sha'ar HaShamayim's tooltip says it unlocks the Darshan; the Darshan's appoint window says "Requires the Great Synagogue". About 11 court posts cannot be filled at the start (missing buildings, all ten courtiers employed). | OPEN. |
| 15 | Text and layout: clipped "Works mastered" / "Foundationa" on the Learning panel; Greatness label truncated to "Flouri..."; "Hardship: -0"; Write a Sefer's Effects box empty; vanilla swan-and-castle art on Deliver a Sermon and Plan a Yeshiva Visit; "Host a Yeshiva Visit" as the window title for a visitor. | OPEN. |
| 16 | Flavor that ignores the situation: a she'elah from Jaén about a Rhine boatman; "walks home with you" while the player was away at Cologne; accusation toasts about Granada and Lunel reaching Worms; six "A Charter Revised" toasts in two months, all about other communities. | OPEN. |

Baseline noise seen on every boot, not yet looked at: about 40 `KehillahFutureTitle_*` custom-loc
keys logging "Object of type 'character' is not valid"; `create_character` "Must specify gender
data" (3); `learn_language` "Already knows language" (13); `add_opinion` given both a monthly
change and a duration; missing texture `phase_kehillah_handoff_probe.dds`; dozens of unknown loc
keys `kehillah_study_torah.<disc>.<work>_tt` on the second boot.

### How it played (the tester's verdict, condensed)

- **Pacing.** The first six weeks are crowded (Bet Din docket, householders, the charter,
  students, sparks). After that, long empty stretches: November-December 1066, and June-December
  1068 with no mod event at all. Once the opening queue is spent the player waits on timers
  (writing took 13 months; the yeshiva visit was set for 11).
- **Pillars.** Stability reached its cap within four months and then did nothing. Prosperity
  barely moved after two buildings. Greatness moved mostly because of one book. The tester never
  understood why the pillars drifted between events.
- **Money.** Personal gold stayed at 25-30 for two years (+0.1 a month) and was never needed.
- **What worked.** The Quarter's art; the book dealer's haggle-and-buy; the writing project's
  mid-course choice and payoff; the Rouen she'elah's "Why they wrote to you"; "Before the Fast";
  "Weigh Their Seat"; "A Community in Need".
- **What felt thin.** The Bet Din (punishes everyone, explains nothing); the she'elah (you pick
  an effort level, never an answer); the yeshiva visit (travel, one failed read, a conclusion
  screen listing no rewards); toasts about other communities; nothing saying what to aim for once
  the opening is done.

## Pass 2: verify and probe, one boot, about 22 minutes

`error.log` stayed live throughout; no hang. The tester killed the leader by script, so the
figures after the succession belong to the successor.

### The first fixes, re-run live

| Fix | Result |
|---|---|
| Sermon | PASS. Every topic and the delivery hovered: no script errors, no empty "60% chance of:". With a fitting work the text step appears, and a second text is offered after the first. |
| Community Chest | PASS. Prestige 1200 through every choice; the laws change (35/55, 55/35, 45/45). |
| Householder meal | PASS. Gold 25 to 15. |
| Bet Din cost in the activity list | PASS. "Average Cost: piety 100". |
| Learn Torah refund line | PASS. Piety came back as 11, not 10; unexplained. |

### What pass 2 found, and what was done

| # | Finding | State |
|---|---|---|
| 17 | **Bet Din opinions were right; the tooltip lied.** The closing events call `kehillah_din_case_party_response_effect` from `immediate`, and the option's "has happened" list is built from the state before `immediate` runs: direction and favour unset, the tally still the last case's. It printed "Ruled Against Me with a Weak Judgment" for both litigants every time. | FIXED: the effect is hidden. The portraits show the real change. |
| 18 | "Diplomacy Skill ()": `kehillah_din_argument_*_factors_tt` read `ROOT.Char`, blank in option tooltips. 6,600 loc errors in one sitting. | FIXED: `GetPlayer`. |
| 19 | **"A Place in the Quarter" (`kehillah_arrival.1`)**: with the event open, 16,747 script errors in twenty seconds. Each option ran the whole admission inside `hidden_effect`, which the tooltip still simulates. | FIXED: options set `var:kehillah_arrival_choice` and fire hidden `kehillah_arrival.10`. The generator `scripts/kehillah_arrival_audiences.py` has the same change, but was **not re-run**; the events file was patched in place. |
| 20 | Declare War on the host: the community is an unlanded tributary, and vanilla's `tributary_independence_war` was open to it (90 prestige, 0 troops against 6,678). | FIXED: an override of that one casus belli excludes Kehillah leaders. Re-copy it when the game updates. |
| 21 | Succession removed the budget laws ("no longer valid"), and nothing restored them until the next yearly prompt. | FIXED: the last budget is remembered on the title; hidden `kehillah_budget.0003` restores it three days after the title changes hands. |
| 22 | The death screen says "No Player Heir!" under the named successor. | OPEN. |
| 23 | Loan Gold checks the leader's own gold ("You do not have 360 gold" with 14 in hand and 203 in the chest), so it is never usable. | OPEN: wants a decision on lending from the chest. |
| 24 | Pillar tooltips do not add up: Greatness "Baseline 670, deeds +115, losses -3" beside a value of 722; Stability 874 - 780 - 14 beside 88. The ceiling's compression is never a line. | FIXED after pass 3: a "Held back by the limit" line (`kehillah_*_ceiling_held_value`), so the lines sum. Not yet seen live. |
| 25 | A pillar in the Crisis band gives a toast and a red label, and nothing to do. It fades alone in about two quarters. | OPEN: design. |
| 26 | The sitting's close says "A failed docket." beside "Cases settled at this sitting: Stability Major bonus" and "Succeeded Intent: Justice". | OPEN. |
| 27 | More tooltip-time errors in the Bet Din's source events (`kehillah_din_bench_add_effect`, `kehillah_din_citation_effects.txt` 583-603): 265 per sitting. | OPEN. |
| 28 | Succession candidate list shows a woman at score -99990 instead of leaving her out. | OPEN. |

### Systems seen for the first time

- **Succession** played through cleanly: the game continued as the successor with no new errors;
  treasury, pillars, buildings and the leadership style carried over. The tester called it the
  strongest of the systems it saw: the candidate list with score breakdowns is readable.
- **Leadership styles** (Laws tab) read well from their hovers. Choosing one enacts at once, with
  no confirmation and no cost shown.
- **Mutual aid**: no community had a need in a fresh 1066 game. With a need opened by script the
  letter and Send Aid worked.
- **Lending** could not be reached (item 23); the Debtors panel only appears once a debtor exists.

## After pass 2: Days of the Community

The dead stretches are structural: nothing recurring reaches a peaceful player more than about
once a year. A first pool of seven everyday events on a quarterly draw was built:
[the spec](../spec/2026-12-18-days-of-the-community.md).

## Pass 3: the new events, and the second batch re-run. Two boots, about 35 minutes

`error.log` stopped recording in both boots: CK3 stops writing after about 100,000 errors, and
the arrival flood below reached that. The year of ordinary play at the end has no error counts.

### Second batch, re-run live

| Fix | Result |
|---|---|
| Bet Din closing tooltip | PASS. No false "Ruled Against Me" lines. The litigants' portraits show the real change. |
| Bet Din "Skill (N)" | PASS. "Learning Skill (36)"; no loc data errors. |
| Arrival: admit with a post | PASS. Yeshayahu Bacharach admitted with his family and holds Tov ha-Ir. |
| Arrival: plain welcome | PASS. The window stayed up with a red cross until clicked again (its trigger fails once she is a courtier). |
| Arrival: no tooltip flood | **FAIL.** The admission errors are gone, but 29,460 errors in 22 seconds remained from `kehillah_jewish_settlement_policy_allowed_trigger` (reads a variable beside its own `has_variable` check; a tooltip evaluates both). FIXED after the pass with `trigger_if`; also guarded the temporary `kh_ros_title` that collided with the saved one. Needs one more live look. |
| No Declare War on the host | PASS. "You do not have a Casus Belli on Kaiser Heinrich IV". |
| Budget through succession | PASS. Salary 55 / military 35 back on the successor within the month. |

### Days of the Community, first run

All seven events loaded without errors, rendered with the right portraits, and did what their
tooltips said (treasury, gold, piety, opinions, pillars and skills checked by probe). Changes
made from the tester's notes:

- **`.0004` could never offer the Shtadlan**: the court post it looked for was retired in v26.
  It now uses the council's chancellor seat. The duel showed "71% - The Due Is Lifted" and a toast.
- **The draw did not spread.** Every event arrived in the first three days of a quarter; the
  delay inside `random_events` had no effect. The pulse now calls the draw through a delayed
  `trigger_event`. Chance raised to 80% and the repeat interval cut to three years, after a
  twelve-month gap in the 18-month test (three events in all).
- **Casting.** An 18-year-old was "a householder with his own table"; the Dayyan stood as the
  man claiming a seat by family right; the Dayyan and study-house tutor was the father who
  "needs another pair of hands". Householders are now 25 or older and not on the council; the
  seat's elder is at least ten years older and clearly less learned; the boy's father is not a
  scholar.
- **Options with an obvious best.** The gift to the lord now costs prestige as well as gold; the
  free "his father's trade" disappoints the boy; teaching one's own child gives more than
  handing him to the Dayyan. `.0005`'s personal payment is still strictly better than the
  chest's when the leader has 25 gold, which he rarely does.
- **`.0007` is now for sons**: the first-lessons custom described is the boys'.

Not changed: two people named Amos in one event (the guest's name is random); the pillar shown
as "Affluence" (that is the Prosperity pillar's display name everywhere).

**The tester's verdict:** `.0002`, `.0003` and `.0004` are worth having; `.0001` is fine but
mild. The pool helps the dead stretches a little and does not remove them (nothing from 3 July
to 17 September 1067).

### New findings from pass 3

| # | Finding | State |
|---|---|---|
| 29 | Succession breaks the tributary contract with the host: "Tributary Invalidated", -37 opinion on the new leader, then a charter re-confirmation. | OPEN: check whether intended. |
| 30 | "Charter Revised" toasts arrive six at a time (5 Dec-3 Jan; 7 Mar-4 Apr 1067). | OPEN. |
| 31 | "Attack on the Quarter", "Community in Crisis" and "Community Scattered" about other communities arrive as toasts the player cannot tell from news of his own quarter. | OPEN. |
| 32 | Planning a Sitting logs 973 tooltip errors: 768 from `kehillah_is_sanhedrin_head_trigger` (`kehillah_synod_triggers.txt:44`, global `kehillah_sanhedrin_seat` unset), 48 from `kehillah_rite_head_triggers.txt:82`, and 1,488 "scope dependent values in localization inside an any trigger" from `kehillah_reform_triggers.txt:20,60`. | OPEN. |
| 33 | "A House Among the Householders" fires once per new courtier, seven in a row for created courtiers. "A Community in Need" twice in five weeks. | OPEN. |
| 34 | `add_dead_character_flag` on a living character (`kehillah_dead_leader_style_on_actions.txt:34`); `remove_character_flag` on a dead scope (6). | OPEN. |

## Pass 4: verification and 26 months of ordinary play (15 Sep 1066 to 12 Nov 1068)

One boot, about 30 minutes. `error.log` stayed live to the end (554,000 lines).

### Verification

| Check | Result |
|---|---|
| Arrival tooltip flood | **FAIL on the second arrival.** The first (a family from another community) logged nothing in 30 seconds of hovering. The second (a wanderer from the road) logged 85,832 errors in two minutes from `kehillah_roster_entry_valid_trigger` (`kehillah_newcomers_triggers.txt:67`): the `crowded`/`household` branch reads `var:kehillah_roster_origin`, which a road family does not have, and a tooltip evaluates every branch. FIXED after the pass with `trigger_if`. Third fix to this event; needs a road arrival to confirm. |
| Pillar tooltip sums | PASS: 704 + 247 - 5 - 182 = 764 against 763 shown. But on day one it showed "Held back by the limit -40" with the pillar below its limit. FIXED after the pass: the line shows only while the pillar stands at or above the limit. |
| Days of the Community spread | PASS: days 34-55 of their quarters. But only four events in 26 months, and five empty quarters in a row. |
| `.0004` Shtadlan | PASS: named, sent, "78% The Due Is Lifted", toast shown. |

### Changes after the pass

- Three more everyday events cast from the council, which every community has, so the draw is
  rarely empty: `.0008` Oil for the Winter (the Gabbai), `.0009` Talk in the Courtyard (the
  Dayyan), `.0010` A Wagon for the Fair (the Shtadlan; a Stewardship roll with the chest's money).
  Repeat interval cut to two years. Not yet seen live.
- Personal-gold costs cut (table 5, gift 8): the leader's gold sat at 5 to 7 for most of two
  years, so those options were never offered.
- `.0003` no longer says the elder's father was promised the seat: the elder cast was a man who
  had arrived five weeks earlier.
- Sitting planner: `kehillah_is_sanhedrin_head_trigger` and
  `kehillah_has_personal_rite_head_trigger` use `trigger_if` (1,536 errors per opening).

### New findings from pass 4 (all OPEN)

| # | Finding |
|---|---|
| 35 | Bet Din: "The benches leaned toward Hold ERROR:[kbd_litigant_a.GetFirstName]'s family to the letter of the agreement." Literal error text on screen after the Dowry ruling. |
| 36 | Bet Din: "The benches leaned toward..." names a ruling no judge argued for in three of six cases, and the minority's in two more. "Has Happened" describes a ruling the player did not choose in four cases, once with a raw number ("costs 2 Stability"). |
| 37 | Bet Din argument odds are 10 points above the listed factors ("Base 38, Learning +20, Talmudic training +6" shown as 74%). |
| 38 | "The Bet Din will not sit again for some years yet" against a twelve-month cooldown. Sermon: "unavailable for 6 months" against "A year has passed". |
| 39 | Gold does not move: +0.1 a month, 5 to 7 for most of two years. Every real cost is the chest's. |
| 40 | Stability reached 955 (Legendary) in 18 months and 992 in 26 with nothing pulling it down. |
| 41 | Longest stretches with nothing to decide: 4.8 months (Nov 1067 to Mar 1068), 4 months, 3 months. |
| 42 | Toasts about other communities: three for Granada on one day ("1 are dead, 1 were forced to convert, and 0 were taken captive."), six "A Charter Revised", distant "New Leadership". |
| 43 | Distribute Tzedakah changes treasury and piety with no notice. Learn Torah charges piety on selecting the book, before confirming. Write a Sefer has an empty Effects box. |
| 44 | Arrival: "She would be coming alone" against a toast "with her family"; every post offered shows "(Poor aptitude)". |
| 45 | Error groups in ordinary play: `kehillah_bet_din_events.txt:3172,3177` into `kehillah_bet_din_scripted_effects.txt:4195` (1,030, "landed_title is not valid"); `kehillah_din_citation_effects.txt:413,477,524,548` (about 160 each); `kehillah_settlers_triggers.txt:148` (147); missing script value `kehillah_track_reward_code_work_tanakh_neviim_` (90); `kehillah_rabbi_book_decisions.txt:56` and `kehillah_writing_spark_generated_effects.txt:770,804` (69 each); `kehillah_reform_triggers.txt:20-60` "scope dependent values in localization inside an any trigger" (about 3,000 per planner opening). |

**The tester's verdict:** there is now a thin game between the big events. The everyday events
read well and ask a real choice between two people, but at under two a year, with gold frozen,
stretches of three to five months with nothing to decide are what play feels like. Most worth
doing next: the Bet Din ruling text (35-37); more everyday events; some pressure on gold and
on Stability.

## Pass 5: the Bet Din after its first fix round, arrivals, new everyday events

Two boots (the first lost its `error.log` to the planner flood below); played to 2 Jan 1069.
Between passes 4 and 5 a source-only fix round changed 163 Bet Din files (commit `620b58c4`).

| Check | Result |
|---|---|
| Argument odds sum to their factors | PASS, six cases; "The Dayyan prepared the court: +10 chance" listed. |
| No `ERROR:` or blank names on ruling screens | PASS. |
| Record option shows the ruling given, sized | PASS for the four standard cases. FAIL for Dowry and Agunah (older-style events): "No immediate effects", and no pillar moved. |
| Ruling and close screens log no errors | PASS: 0 lines; the `landed_title` and unset-variable groups are gone. |
| Closing sentence matches the cooldown | PASS. But the Laws tab said "The Bet Din sits every year" with no style chosen, where the rule is three years. |
| Road arrivals log nothing | PASS: two road arrivals and one from Orleans, 0 lines each. |
| No false "Held back by the limit" on day one | PASS. |
| `.0008`, `.0009`, `.0010` everyday events | PASS on effects. The fair won one time in four; the Shochet text said "He" of a woman; one option label overflowed. Five events in two years; longest gap 6.7 months. |

### Found in pass 5

| # | Finding | State |
|---|---|---|
| 46 | Resting the mouse on the Bet Din entry of the Activities window: about 69,000 lines in two minutes from `kehillah_reform_triggers.txt:20,60`; this stopped `error.log`. | FIXED (`ff264562`): the any-tenet iterators sit behind custom tooltips. Pass 6 to confirm. |
| 47 | Judgment label contradicts the facts text: "(Fair judgment) ... A blanket cancellation punished a valid panel." | FIXED in source (`30780149`): the label is how well the ruling was argued; the text faults a ruling only when it was given. |
| 48 | Failed docket close: bonus in the text, penalty in the tooltip, no change applied. | FIXED in source: one net line, "From next season". Stability moves through its baseline at the quarterly tick, by design. |
| 49 | After a failed docket the activity reports "Succeeded Intent: Justice". | OPEN: `auto_complete = yes` in `kehillah_bet_din_intents.txt`. |
| 50 | Older-style cases (Dowry, Agunah and eleven more) showed and did nothing on a poorly argued ruling. | FIXED in source: consequence lines shown; a poor ruling in cases 1-7 costs a little Greatness (`kehillah_bet_din_legacy_poor_greatness_change`). |
| 51 | Citation options gave no reason for their odds. | FIXED in source: two factor lines. |
| 52 | The bench bonus is discarded when the panel's weight overwrites the tally, the likely cause of three "Weak" labels in a row. | OPEN: a balance question. |
| 53 | A leadership style chosen after a sitting does not shorten that sitting's cooldown. | OPEN. |
| 54 | A filled post (Sofer) was offered to the next arrival. "A Dealer in Books" offered a book its text did not describe. "The Graduating Class" opens with a numeral. A "New Dayyan" toast on day two for a Dayyan already in office. The game paused itself four times with no event. | OPEN. |
| 55 | Community Chest: "Keep the allocations as they are." claimed to enact a new budget. Settlers readiness check: 150 errors. "the The Kehillah". | FIXED (`ff264562`). |

## Pass 6: second Bet Din round verified; lending, crisis, charter, aid and succession played

One boot, 15 Sep 1066 to 7 Nov 1068; `error.log` live throughout. Full notes with exact text were
taken by the tester; the findings are below.

| Check | Result |
|---|---|
| Activities window / planner flood (#46) | PASS: 0 lines. |
| Laws tab, no style | PASS: "The Bet Din sits every three years". |
| Argument and citation odds | PASS. "Your argument: 74 chance" lacks a % sign; 74 + 19 shown as 90 with no word on the cap. |
| Ruling screen (#47) | **FAIL**: labels appear, but no facts paragraph and no benches line in any of three cases; one record line named an inquiry where the text settled the case. |
| Dowry closing (#50) | PASS on the effect (Greatness -4) and its line; no tier line. |
| Sitting close (#48) | Text and tooltip agree, but a failed docket states a Stability **bonus**, and the baseline then fell. |
| `kehillah_din_best` errors | **Still present**, once per case (`kehillah_din_citation_generated_effects.txt:2269,4640,6957`). |
| Community Chest "Keep" (#55) | PASS on the text. No budget law exists before or after at game start ("Unallocated 100%"). |
| Everyday events | Three a year, longest gap 3.5 months; none during a sitting or the crisis. "Oil for the Winter" came in August. |

### Systems played for the first time

| # | Finding | State |
|---|---|---|
| 56 | **Lending.** Unreachable in play: no ruler in the realm was in debt enough, and the leader never has the gold. The interest choice is ignored (always "Interest Free"; acceptance lists both "+25 no interest" and "-15 interest"). 3,072 errors from `kehillah_lending_interactions.txt:95` (`kehillah_charter_cache_lending` unset). The Debtor Roll shows no due date; no repayment or default in 21 months. | OPEN |
| 57 | **Crisis band.** Stability set to 20: one event, "The Community Frays", one option, no effects. Nothing to do. | OPEN |
| 58 | **Attack on the quarter.** About fifteen real choices, most with visible odds: the most playable of the new systems. But "Quarter Struck" fired with the quarter ahead 80 to 79; each Contribute Gold click logs `change_variable ... Type: empty` (`kehillah_crisis_phase_effects.txt:15`) and the row reads "+15 x17" for +1 a click. | OPEN |
| 59 | **Attack text contradicts itself.** "After the Attack": "no deaths, no wounded, no forced conversions, and nothing lost", then "families who carried their wounded", "The fire took the roof of the synagogue and half the houses". Losses never shown: Stability -40, Greatness -10, Prosperity -50, gold -48. "In the Attack's Wake" says few protections after a watch, guards, a refuge and 17 contributions. "slept for 220 nights" after about 60. "Petition the lord's superior" goes to the lord himself. War letters are vanilla ("To the loathsome Rav Isaac"). "Preacher Wolfram of the The Host". | OPEN |
| 60 | **Charter petition.** Opens the vanilla contract window; the trade was accepted and paid for, but the Laws-tab charter panel kept the old terms, and the successor's charter letter re-sealed the old terms. No mod factors in acceptance. | OPEN |
| 61 | **Mutual aid** works (Lunel; favor hook followed). A far community's appeal says "We are among the neighbours they have written to". | OPEN (minor) |
| 62 | **Succession** carried treasury, pillars and posts; score breakdown sums and matches the style. Vanilla text remains: "Preferred by these Vassal Stances", "No Player Heir!", "Tributary Invalidated" (the contract in fact survives), death text "He debug. ... rarely leaving his castle." Stability jumped +50 unexplained. | OPEN |
| 63 | Errors: `kehillah_yeshiva.0340.b.tt` data error (490); `kehillah_host_arrest_triggers.txt:75` null title (34); crisis groups (`kehillah_crisis_effects.txt:353`, `kehillah_crisis_network_effects.txt:72`, `kehillah_crisis_network_events.txt:80`, `kehillah_crisis_situation_effects.txt:686`, `kehillah_accusation_effects.txt:197,261,277`); `kehillah_book_contract_effects.txt:191` (12); `kehillah_quarter_mirror_effects.txt:360` (3). | OPEN |

## Pass 7: the four source-only batches run live (lending, charter, Bet Din round 3, attack)

One boot; no load errors from the new override and replace-loc files; `error.log` live throughout.

| Area | Result |
|---|---|
| Lending | The loop works: the interest choice changes the sum and the acceptance line; the chest pays (2,195 to 1,865) and is repaid; the roll shows "Repayment can be demanded from 15 September, 1068"; no cache errors. **Open:** "(BUG: missing localization 'kehillah_loan_better_terms_tt_global')"; promised 412, owed and repaid 433; repayment logged 1,650 errors through the household credit path (`kehillah_business_effects.txt:2806-2939`, `kh_business_remainder`) and the Quarter gained buildings. |
| Charter petition | Lands on the Laws panel within days; no toast for one's own petition; 0 errors. **Open:** the two new acceptance lines show no numbers; the petition charges the leader's own purse. |
| Succession | Terms survive (Heavy Tribute still in force). "Host Charter to Be Sealed Anew", "A New Leader Takes Office ... Stability: Major bonus"; no "No Player Heir!", no vassal stances, no realm charter spam. **Open:** the successor's letter has no Tribute line; the Succession tab still says "You have no heir. The game will end after you die"; a clipped line on the death screen; the Stability baseline fell 130. |
| Bet Din with 12 guests | "What the facts proved" and "From the benches" on each standard case; record lines fit; close shows a size beside each sentence and the option only the pending penalty; baseline 735.5 to 729.5; "Failed Intent Justice" after a failed docket; 0 errors. **Open:** the Dowry case keeps the old layout; "Judah's father" of a man; a litigant named "Rav"; "the The First Case". |
| Attack (lost) | Losses shown as sizes and correct (Stability -176, Prosperity -220, Greatness -22, purse -148); burial and final summary match; no Contribute Gold errors. **Open:** "In the Attack's Wake" still denies the barred gates and credits chest-paid watchmen; Contribute Gold and "Pay 20 gold" took no gold; a rebuild appeal is opened for the player without notice, so the decision reads "We already have an appeal open"; "the community chest is nearly empty" at 2,322; "The synagogue and its school first" with the synagogue unharmed. |
| Other | Nagid yearly errors (`kehillah_nagid_effects.txt:171,172,407,664-667,826`); two sons both named "Zecharya ben Isaac HaLevi"; "A Letter in the Scroll": the tester read the chest option's "You lose 25" as the purse; the script charges the chest (`remove_treasury_or_gold`), and earlier passes measured it. |

## Pass 8: follow-ups run live; the attack played twice with a normal chest (19 Dec, after midnight)

Two boots; no load errors from the vanilla script-value override or the gui edits; `error.log` live.

| Area | Result |
|---|---|
| Lending | **PASS, ready.** "will owe you 430" in the window, the toast and the roll; repayment +430 exactly; 0 errors; "Loan Repaid" toast and "A Loan Repaid" message; roll row unclipped with "Due 30 September, 1068"; interest-free owed equals the principal. |
| Charter petition | **PASS.** Disabled on day one with its reason; charges the chest 30; every acceptance line numbered and summing; the panel shows the new terms. |
| Succession | Death screen and toasts right; the successor's letter has its Tribute line; the baseline fell 10 (successor was the Dayyan; the earlier -130 was the Shtadlan's seat emptying). **Open:** the charter letter ends at the Tribute line, with no closing sentence or outlook footer; after succession the tab shows "Title lost to Mishael: Not part of my Dynasty" under the named-successor line; the Domain tab's "Living under ..." line goes blank. |
| Attack, full defence | **Lost.** Every action used and 25 contributions (94 of a 185 chest): Held 70 against Struck 25 at the gates, then one "+50 toward Quarter struck" and "Quarter Struck". Texts afterwards matched what was done. Plunder 5. |
| Attack, no defence | Plunder 96 of 219 (44%), purse untouched; Stability 753 to 449, Affluence 487 to 169. Appeal message and lock text right. **Open:** "The Quarter Is Ready: The watch is posted" fired with nothing done; "Redeem the captives" charged the purse; "A Captive to Redeem" then asked the community to ransom its own courtier as a neighbour; red "(!) You can take up this Personal Tenet". |
| Other | `Duplicate localization key 'KEHILLAH_LEARNING_AT'`; `kehillah_yeshiva.0340.b.tt` data error (1,117 on hover); missing loc at `kehillah_mutual_aid_events.txt:176`. |

## Pass 9: last fixes verified on Worms; Fustat 1178 played for fifteen months

Two boots; `error.log` live in both; no load errors from recently changed files.

**Worms, verification.** PASS: the charter letter is complete (the body is a scroll box: the
Tribute line and the outlook footer need scrolling, which is why pass 8 saw it "end at Tribute");
Succession tab after succession (no empty header, no "Titles lost" block); Domain tab "Living
under Kaiser Heinrich IV" the day after; the yeshiva tooltip ("You can reconsider Yefet in 2
years."); the siege-pace line on all three gate options; no "The Quarter Is Ready" with nothing
done; captives ransomed from the chest (155 to 115) and no letter about our own courtier; the
debug start clears the cooldown. No mod errors from any of it.

Found: "There are 1 graves." (FIXED: "Graves dug: 1."); a doubled space in the letter (FIXED); a
second crisis in one game reuses the first one's "The Survivors" text and says "Your
preparations faltered" with watch, guards and gold in place (OPEN: state left from the first
crisis; reached only by the debug restart so far); the second chronicle omits the barred gates
(OPEN).

**Fustat 1178 (Maimonides under Saladin).** Loads cleanly and plays about as well as Worms. The
charter letter is written for a Muslim host and reads well ("In the name of God, the
Compassionate, the Merciful ... people of the covenant"); the Laws panel is "The Dhimma
Covenant". Sermon, Learn Torah and a Sitting all work. "Named Nagid" and "Named Physician"
arrived in December 1179.

| # | Finding | State |
|---|---|---|
| 64 | The study-result window logs about 1,000 lines per completed course: `KehillahDepthStepKey` is empty when no method applies, so the script value name ends in `_`. | FIXED: zero values for those names (`kehillah_track_reward_code_empty_values.txt`; one line per work, to be extended when a work is added). Not run live. |
| 65 | News of Rouen, Paris (accusation, attack, aftermath) reaches the player in Cairo. | By decision: diplomatic range (2026-10-12). Left. |
| 66 | Stability breakdown sums to 826 against a baseline of 786. Greatness "Settles at 708" over a limit of 700. | OPEN. |
| 67 | "Oil for the Winter" in August (Worms) and early October (Cairo). | FIXED: September to January only. A litigant named "Anshel" in Cairo: OPEN (casting pool). |
| 68 | The Laws tab says "Jizya"; the letter and the Domain rows say "Tribute". | OPEN. |
| 69 | Bet Din: "Its standing has risen. The Bet Din is Respected" when it was already Respected; two opposing positions both "Persuaded"; the decision's art shows East Asian officials. | OPEN. |
| 70 | Errors: `kehillah_sofer_commission_events.txt:173` (list not found); `kehillah_exiles_effects.txt:17` (previous_holder); `kehillah_dead_leader_style_on_actions.txt:31` (dead flag on a living consort); "Invalid faith in HandleRite" at succession. | OPEN. |

## Pass 10: fifteen-year soak on Worms (15 Sep 1066 to 22 Dec 1081)

One boot, played at speed 5 by a tester answering every event. `error.log` reached 133,049
lines and was still being written past 100,000 (so the "stops at 100,000" note above is not a
hard rule). No succession: Rav Isaac was alive at 81. A later pass should end the leader's life
on purpose.

| Date | Purse | Chest | Affluence | Stability | Greatness | Baselines A/S/G | Piety | Prestige | Courtiers | Posts filled / vacant | Households |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sep 1066 | 25 | 195 | 462 | 741 | 547 | 462/751/583 | 1150 | 1200 | 10 | 8 / 13 | 1 |
| Oct 1068 | 43 | 172 | 531 | 884 | 707 | 489/787/706 | 1591 | 1413 | 12 | 9 / 12 | 4 |
| Sep 1070 | 86 | 82 | 552 | 1020 | 764 | 538/832/727 | 2103 | 1784 | 15 | 12 / 9 | 4 |
| Oct 1072 | 90 | 84 | 601 | 936 | 1001 | 577/800/897 | 2985 | 2761 | 17 | 16 / 6 | 6 |
| Oct 1074 | 94 | 114 | 611 | 835 | 1032 | 595/728/1010 | 3579 | 2992 | 17 | 17 / 5 | 7 |
| Oct 1076 | 94 | 130 | 621 | 915 | 1043 | 608/675/1055 | 4104 | 3068 | 19 | 19 / 3 | 10 |
| Jan 1079 | 99 | 93 | 620 | 773 | 1157 | 587/578/1158 | 4438 | 3464 | 27 | 22 / 0 | 11 |
| Dec 1081 | 106 | 130 | 588 | 834 | 1074 | 569/654/1135 | 5018 | 3741 | 30 | 23 / 0 | 13 |

Buildings in fifteen years: Beit Midrash 3 to 4 (1071) and Hekdesh 1 to 2 (1079). The tester
did not open the Hekdesh until 1079, so cheap upgrades may have sat unused.

**What the long view shows**

- **New things stop by about year 6.** After the Krakow founding ("An Invitation to Settle",
  1072) and the Metivta, nearly every popup is a repeat: the everyday events return about every
  two years with identical text (Wagon for the Fair 7 times, Talk in the Courtyard 7, Stranger
  Before the Sabbath 7, Oil for the Winter 6, Shochet's Knives 6, Letter in the Scroll 6).
- **Events forget their own outcome.** "The Seat by the Ark" four times about the same seat,
  after it had been given away three times. "A Letter in the Scroll": the same letter in the
  same column after the sheet was paid for. "The Community Chest": "The taxes have come in
  better than we planned for" with the chest at 86, down from 195.
- **Nothing to spend on.** Piety 1150 to 5018 and prestige 1200 to 3741, unused. The purse 25 to
  106; its only outflow was the Stranger's meal. The chest stayed between 65 and 200: enough for
  ransoms and appeal shares, never a building budget.
- **Pillars.** Affluence never left Healthy. Greatness passed its limit of 950 in 1072 and
  stayed above it (to 1157). Stability peaked at 1020 in 1070; its baseline then fell at almost
  every checkpoint (832 to 578) and nothing told the player.
- **Our own community was never accused, attacked, threatened or in crisis in fifteen years**,
  while other communities' attacks arrived as toasts several times a year. No Nagid event, no
  synod.
- **Growth is real but silent.** Courtiers 10 to 30, households 1 to 13, every post filled by
  1079. By 1081 "Ask Families to Leave" was enabled ("More adults are without work than the
  community can support") with no event having raised it.

| # | Finding | State |
|---|---|---|
| 71 | One open aid appeal (`kehillah_crisis_network.0002`) logged about 70,000 lines in 25 seconds: `kehillah_aid_grateful_to_need_trigger` read unset variables in a tooltip. | FIXED `d7ed8b6e`. Not run live. |
| 72 | "add_building ... No building slots available in district" from the Quarter mirror, 74 a year rising to 420 a year (2,712 in all). | FIXED `d7ed8b6e` (first-tier adds wait for a free slot). Why a district is full is OPEN: the generator says its slots always suffice. |
| 73 | A dead study partner: "This scope doesn't support variables ... weak", 1,332 lines on one finished course, about 430 on each later one. | FIXED `d7ed8b6e` (dropped at death). |
| 74 | "Could not fetch title or province from scope 'county'" at `kehillah_sefer_triggers.txt:58` on the yearly pulse, from 1078. | FIXED `d7ed8b6e` (a reader at sea). |
| 75 | "A Place in the Quarter": post offers shown but dead (no highlight, no tooltip, nothing on click) four times of five. | With an agent. |
| 76 | Everyday events repeat and forget (above); the Shochet "year after year" eight days after he arrived; "Though already part of our community" seven weeks after arrival; the same quarrel, unnamed, twice. | With an agent: memory, longer gaps, a larger pool. |
| 77 | Bet Din: "Its standing has risen. The Bet Din is Ignored."; "has fallen ... Heeded"; own courtiers "come from another community"; "Naomi, a visiting scholar" is the Captain of the Watch; the same case twice; backlog light, light, mounting, heavy. | With the Bet Din agent. |
| 78 | Redeemed captives still labelled "Follower of Boss Hereward", "Courtier of Strategos Theodoulos". | With an agent. |
| 79 | Charter changed by toast only; a drop to Licensed Watch between 1069 and 1080 was never announced. "Academy Completed" names "The Academy" for a building queued as "Metivta". | OPEN. |
| 80 | Student letters and "let the shelf choose" repeat the same book (Yerushalmi Moed 4 times). Sermon "Jacob before Esau ... The sermon will stand on Nevi'im." "Elijah's Book of Glosses, a work of Book of Glosses." Learn Torah: "I start Study Scheme against Rav Isaac". Write a Sefer: empty Effects box; 70 to 84 errors per use at `kehillah_writing_spark_generated_effects.txt:710,770,803,804`. | OPEN (study and writing are another session's area). |
| 81 | The sermon sequel's "pledge" pays 20 into the purse though it reads as money for the hekdesh. | OPEN. |

## Pass 11: the pass-10 fixes run live; two forced successions (15 Sep 1066 to 10 Jul 1071)

One boot on Worms. The tester checked each fix from `d7ed8b6e`, `2a53043c`, `4398167b` and
`4f0c2312`, then ended the leader's life by console twice (22 Feb 1070, 20 May 1071) and played
on as each successor. `error.log` 5,719 lines at load, 126,990 at the end; most of the growth is
the tester's own probes and console firings of events whose people did not exist.

**Verified live (PASS)**

- #71 aid appeal: 0 new lines in 20 seconds with an appeal open (was 70,000).
- #73 study result window: 0 new lines (was about 1,000).
- #75 "A Place in the Quarter": with a vacant post and the auto-fill box unticked, the offer is
  clickable and seats the arrival in the post. With the box ticked (the default) and no vacant
  post, the audience shows two options, which is correct.
- #76 everyday events: all twelve new events fired and resolved with readable tooltips and no
  error lines. The Seat stayed away while its holder lived; the Scroll did not repeat a passage;
  the Community Chest opening followed the stored chest in all three cases (no review, lower,
  higher). Pace under one leader: 13 events in 39 months.
- #77 Bet Din: the close sentence agreed with the standing shown before, twice ("still
  Respected, though it has gained some ground"; "has fallen. The Bet Din is now Heeded"); every
  party "from another community" was one; the second sitting drew three new cases.
- #78 redeemed captives: two redeemed, both shown as "Your Courtier / Located in Worms".
- Domain tab: no "100000", no phantom Gabbai Tzedakah line, and the terms sum to the baseline
  in four checks (one off by a single point from rounding).
- `kehillah_sermon.0020` names two real householders in portraits.
- Succession, twice: the death window, the new leader's toast and Stability bonus, and the
  charter letter re-sealed in the successor's name all appeared. Title memory (seat holder,
  scroll sheet, Shochet state, stored budget) carried over.

**Found in pass 11**

| # | Finding | State |
|---|---|---|
| 82 | Everyday events returned 10 to 30 months after their last firing once a new leader took office: the five-year mark was a flag on the leader. | FIXED `af48cd35` (a timed variable on the title). Not run live. |
| 83 | `.0019` A Share of the Wall: "a pledge now, the money after the harvest" never paid. | FIXED `af48cd35` (the chest is paid six months later, with a toast). |
| 84 | `.0020` The Stairs cast the leader's wife as "the oldest councillor". | FIXED `af48cd35` (never the spouse or close family). |
| 85 | `.0001` Knives: "ground on the same stone year after year" a few months after the chest paid for new ones. | FIXED `af48cd35` (stays away 12 years after a new set). |
| 86 | Load error: `kehillah_bet_din_justice_intent` "can not be a default intent, it contains triggers". Older than this run. | FIXED `af48cd35` (is_valid removed; every host passes it). |
| 87 | Dead Nagid: "remove_character_flag: scope is dead" (`kehillah_nagid_effects.txt` rank clear). | FIXED `af48cd35`. |
| 88 | Mob step: "Could not fetch title/province from scope 'county'" (`kehillah_mob_effects.txt:458`), a host on water. | FIXED `af48cd35` (put ashore at the town). The cause is inferred. |
| 89 | Book contract job clear, mother-community judge trigger, Sofer commission `variable_list_size`: unset-variable errors. | FIXED `af48cd35`. |
| 90 | `add_dead_character_flag` on a living character from `on_death` (`kehillah_dead_leader_style_on_actions.txt:34`): the wife is still alive when `on_death` runs, so her style flag is never set this way. | OPEN. |
| 91 | `add_courtier` "already in that court" (`kehillah_yeshiva_student_effects.txt:70`); `add_known_rite` "not playable" at `:168` despite its guard; a range directive inside `kehillah_coin_flip_trigger`. One line each. | OPEN. |
| 92 | After the second death the Succession tab shows only a sentence ("The community has named Boaz ...") and no heir card; after the first it showed the heir. Two "Law Removed" feed items at the second death. | OPEN: not traced. |
| 93 | The death window's text contained "He debug." Possibly from the console kill. The death window says "Rav Yonah", the vacated-post toast "Parnas Yonah". | OPEN. |
| 94 | A new leader who held a council post leaves it empty, and so does the widow: council 6 to 4, and Stability baseline 881 to 737 at the first death (Shtadlan +90 gone, host outlook +68 to +15). | OPEN: design (see BLOCKERS, Shtadlan cliff). |
| 95 | `.0022` says "who settled among us this year" of a man who arrived eleven months earlier; "The Redeemed" says the scholars are "already arguing with her in the study house" of a woman; the Shochet was a woman in both firings of `.0001`. | OPEN: prose and casting, for review. |
| 96 | Console `imprison` opens no ransom need; firing an everyday event by console without its people logs 3 to 16 thousand lines. | Console only; left. |

## Pass 12: Fustat 1178 under a Muslim host, five years and one forced succession (1 Oct 1178 to 14 Oct 1183)

One boot as the Kehillah of Fustat (the leader is Maimonides; Sultan Yusuf is the host). The
tester verified `af48cd35`, played four years, ended the leader's life by console on 6 Nov 1182
and played eleven months as Rav Netaniel. `error.log` 5,708 lines at load, 90,700 at the end,
mostly console noise.

| Date | Purse | Chest | Piety | Prestige | Affluence (baseline) | Stability (baseline) | Greatness (baseline) | Courtiers |
|---|---|---|---|---|---|---|---|---|
| 1 Oct 1178 | 25 | 135 | 750 | 900 | 539 (539) | 794 (794) | 678 (710) | 16 |
| Jan 1180 | 2 | 117 | 955 | 966 | 540 (543) | 877 (858) | 771 (833) | 17 |
| Jan 1182 | 5 | 75 | 1110 | 1208 | 570 (572) | 934 (924) | 784 (911) | 22 |
| 14 Oct 1183 (successor) | 2 | 67 | 441 | 718 | 615 (604) | 970 (955) | 794 (938) | 27 |

**Verified live (PASS)**

- #86: no "can not be a default intent" line at load.
- #82: seventeen `kehillah_days_<id>_recent` marks and `kehillah_days_knives_new` were on the
  title before the death and nine days after it; no everyday event repeated in the next eleven
  months. (None fired at all for the successor in that time, so the draw itself was not seen.)
- #83: the pledge tooltip reads "His share is paid into the chest in six months". The chest rose
  by about the share; the toast itself was not seen.
- Debug events `.3` and `.5` print no loc error.
- Succession: charter letter in the successor's name with the Islamic framing; heir card shown.
  "He debug." in the death window is the console kill's death reason, not mod text (#93 closed).
- Good Muslim-host text: the charter letter ("In the name of God, the Compassionate, the
  Merciful ... people of the covenant"), "Men of Sultan Yusuf have set a table at the gate of our
  street", "Recommend him to Sultan Yusuf".

**Found in pass 12**

| # | Finding | State |
|---|---|---|
| 97 | A Nagid who dies in office stays the realm's holder until the next quarterly pulse; the late clean-up logs `remove_variable` on a dead scope (`kehillah_nagid_effects.txt:172`). | FIXED `d58b596e` (vacated at death). Not run live. |
| 98 | A dead study partner left in the scheme's chavruta slot was bound again each month: about 425 lines in a month (`kehillah_chavruta_effects.txt:44-50`, `kehillah_study_torah_events.txt:231`). | FIXED `d58b596e`. |
| 99 | `add_courtier` "already in that court" (6), `add_known_rite` "not playable" (4), "Undefined event target kehillah_mother_title" (3). Closes #91's first two. | FIXED `d58b596e`. |
| 100 | One charter term named "Jizya: Customary Tribute", "Tribute 20%", "Tribute" and "Tribute Obligation" (#68). | FIXED `83200b2a` (a jizya contract for Muslim hosts). |
| 101 | Sultan Yusuf accepted "Tribute: None" at +73 for 30 gold. | FIXED `83200b2a` (the waived level is never valid under a Muslim host). A design change: see BLOCKERS. |
| 102 | "A Charter Revised" toast: "The lord of the Kehillah of Fustat ... Watch: Host Protection Pledged". Day-one petition block reads as if finished. | FIXED `83200b2a`. No letter still comes with a revision (#79 OPEN). |
| 103 | Loan Gold tooltips: "short of  Gold", "a Loan of  Gold" (vanilla text has no number). The interaction sat under "2 more...". | FIXED `a53a44c5`. |
| 104 | Only three rulers in the world could borrow; the host cannot. Vanilla's rule: in debt, or a warlike or builder AI short of funds with no Treasury. | OPEN: design; options in the lending doc, section 9. |
| 105 | "Declare War" is enabled for a community leader on a foreign ruler. Vanilla holy, claim and de jure wars have no gate for a Kehillah. Not tried. | OPEN: pass 13 lists the casus belli offered. |
| 106 | Bet Din close: "A failed docket ... Stability: Minor penalty" beside "Some of the waiting cases were settled. Stability: Major bonus". | FIXED `d7eda058` (one account; sizes in the tooltip). |
| 107 | The same outsider was complainant in cases 1 and 3 of one sitting. | Hardened `d7eda058`; cause not found. |
| 108 | "The Butcher's Knife" names a communal slaughterer "Yehuda" who does not exist. | FIXED `d7eda058` (drawn only with a Shochet, who is cast). Four other cases describe a party by a role the cast character may not have; listed in the commit's agent notes, not changed. |
| 109 | "Rival Charitable Societies" offered only Berakhot and its facts contradicted its rewarded ruling. | FIXED `d7eda058`. Five other charity cases are still filed under Zeraim and will offer Berakhot: OPEN. |
| 110 | "Failed to read key reference" twice at every Bet Din start (passes 4, 11, 12), no script location. | OPEN: not traced. |
| 111 | Greatness sat near 790 for three years under the Beit Midrash limit of 700 while its baseline rose to 930; nothing prompts the upgrade. Prestige has no use. Purse 1-6 gold all game. | OPEN: design. |
| 112 | The synod is reachable only through the swap icon beside "Intent: Justice" on the sitting planner. | OPEN: design (also in the long-game doc). |
| 113 | Fustat's cast: no Shochet; Gabbai Immanuel "Gans" is Ashkenazi with Minhag Ashkenaz; Maimonides is housed as "Moshe Kimhi"; Samuel ben David of Baghdad is named Nagid under the Abbasid caliph (Baghdad had an Exilarch). | OPEN: history files, for review. |
| 114 | Saladin's war over Egypt gave the Cairo community no event. News toasts from Rome, Rouen, Troyes, Orleans, Speyer, Leon and Northampton arrive in Cairo. | OPEN: design (range is Daniel's 2026-10-12 decision). |
| 115 | The Last Hour (Yom Kippur) dated 6 Aug 1180; the Graduating Class tooltip gives the join-the-court line twice; `kehillah_writing_scheme.txt:37,81` scheme errors (3 lines). | OPEN. |
| 116 | No everyday event for the successor in eleven months; two silent stretches of five months or more before that. | OPEN: watch in pass 13 (17 of 21 events were inside their five-year wait). |

## Pass 13: the pass-12 fixes run live in Fustat; the 867 start at Sura played for four years

Two boots. Boot 1, Fustat (1 Oct 1178 to 3 Jul 1179), checked `83200b2a`, `a53a44c5`, `d7eda058`
and `d58b596e`. Its `error.log` stopped being written at 30.1 MB (about 31 Dec 1178 in the game),
so nothing after that date was logged, the player's death included. Boot 2, the Kehillah of Sura
(1 Jan 867 to 16 Jan 871), is the first playtest of the 867 bookmark: 5,701 lines at load,
39,730 at the end.

**Verified live in Fustat (PASS)**

- #100, #101: "Jizya / Customary Jizya" on the Laws tab, "Jizya 20%" on the Domain row, the letter
  and the contract window; "Jizya Waived" greyed with "A Muslim ruler does not waive a
  community's jizya"; the charge is unchanged (0.2 and 0.3 of income).
- #102: "Sultan Yusuf has revised the charter of the Kehillah of Fustat: Security: Unarmed
  Community (was Licensed Communal Watch)". Day-one wait line and the chest cost on the button.
- #103: Loan Gold first in the list; 94 in the window and both options; no errors.
- #97: `kehillah_nagid_holder` cleared the day the Nagid died; the successor named two months on.
- #107, #108: three cases, six different parties by ID; no Shochet case without a Shochet.
- #105: on the host Declare War is greyed ("You do not have a Casus Belli"); on the king of
  Makuria the only casus belli offered was "(DEBUG) Debug War". The leak looks like a debug-mode
  artifact. One foreign ruler was checked.

**Sura, 867**

| Date | Purse | Chest | Affluence (baseline) | Stability (baseline) | Greatness (baseline) | Piety | Prestige | Courtiers | Posts |
|---|---|---|---|---|---|---|---|---|---|
| 1 Jan 867 | 25 | 135 | 364 (364) | 431 (526) | 853 (905) | 650 | 1200 | 12 | 7 |
| 7 Jan 869 | 41 | 125 | 387 (379) | 462 (624) | 1137 (1100) | 935 | 1221 | 16 | 10 |
| 16 Jan 871 | 52 | 48 | 383 (327) | 462 (581) | 1211 (1086) | 1186 | 1327 | 18 | 10 |

The start loads in under two minutes and the community is set up: Gaon Amram, the charter letter
from Caliph al-Mu'tazz on day four, the posts Resh Kallah and Resh Sidra, "Our yeshiva is a
Metivta", the academy "Established in 225", an Exilarch at Baghdad and no Nagid. Bet Din, study,
the yeshiva, she'elot, arrivals and holidays all ran. Popups: about 13 in 867, 10 in 868, 6 in
869, 4 in 870, with four silent stretches of three to five months.

**Found in pass 13**

| # | Finding | State |
|---|---|---|
| 117 | #98 was incomplete: a dead partner stayed in the study scheme's seat and the scheme's values read him daily, 49,112 lines in 80 days (`kehillah_library_corpus_values.txt:35-140`, `kehillah_writing_mastery_values.txt:149-286`); the course stalled at 46%. Probably what stopped `error.log`. | FIXED `df121f36` (the seat is emptied at the monthly sync). Not run live. |
| 118 | The pass-12 guard `host ?= ...` was not valid script ("untyped trigger", `kehillah_yeshiva_effects.txt:1352`). | FIXED `df121f36`. |
| 119 | No toast when only the jizya level changes; the Laws tab and rate lag up to a quarter. | FIXED `d2df0e8a` for scripted changes. A host using vanilla's own window still waits for the quarterly read. |
| 120 | "The community did not meet the lord's demands" and "The Lord Grows Colder" for a Sultan and a Caliph. | FIXED `d2df0e8a` ("the ruler"). |
| 121 | The Petition cost line shows, and Request Change is enabled, with nothing changed. | Reworded `d2df0e8a`; the enabled button is vanilla's window. |
| 122 | Ruling panel: "ERROR:[kbd_litigant_b.GetSheHe] betrayed a fellow Jew to gentile hands." (`kehillah_bet_din.0051.a`). | FIXED `6a488c85`. |
| 123 | 867: a she'elah about barnacle geese "from the northern sea". | FIXED `6a488c85` (not before 1150; five other cases gated by year, host faith or region in `kehillah_din_era_triggers.txt`). The agunah case now appears only in Germania and Francia because its text names the Rhine. |
| 124 | Parties at a Kufa sitting from Alexandria, Jerusalem, Rome and Balkh; in Fustat from Calatayud. The only test was diplomatic range. | FIXED `6a488c85` (near communities first). |
| 125 | The same student letter (Yehuda, Berakhot) three years running. | FIXED `6a488c85` (not the last letter's work; one work, one letter in five years). |
| 126 | Holidays out of season: Rosh Hashanah 30 Oct 867, Yom Kippur 20 Aug 868 and 4 Aug 870 (and 6 Aug 1180 in pass 12). The windows were three months wide. | FIXED `df121f36`. |
| 127 | The Gaon of Sura sees "No work you have mastered speaks to this case" on nearly every case: he is seeded with Bavli Moed, Bavli Zeraim and the Torah, and 83 of 114 cases are Nezikin or Nashim. | OPEN: for Daniel (`kehillah_depth_background_effects.txt`, `kehillah_depth_seed_named_scholars_effect`). |
| 128 | A well-argued ruling the facts bear out still shows "a minor penalty to Stability": each case charges a fixed pillar cost by which ruling was given. "The Charity Chest" takes 10 from the purse when the court rules for relief, whichever option the player argued. | By design; reads as a contradiction. OPEN: for Daniel. |
| 129 | 867 anachronisms left: "A Wagon for the Fair ... cloth and wine"; the post "Shtadlan"; "prayer book"; Kairouan's leader "Gaon Hananel" (d. 1055); "Gaon Saadya's Dayyan" (b. 882); a litigant "Rav Bonaventura"; Gothic windows in the Bet Din and study art; "Dov Ber" in 1178 Cairo. | OPEN. |
| 130 | Sura: the chest falls 135 to 48 in four years, the purse earns +0.0 a month, and Stability sits 75 to 160 below its baseline throughout. | OPEN: not traced. |
| 131 | "Your Disciple Is Ordained": "Yehuda writes from Kehillah of Sura" of a man at the player's own court. A contract reward line shows ": 2" with no label. The no-interest loan option shows a Piety icon with no amount. | OPEN. |
| 132 | "untyped trigger [Scoped object of type 'character' is not valid]" at `kehillah_yeshiva_events.txt:96,106` and `kehillah_scripted_effects.txt:3248` (2 each); `invalidate_contract` missing a third-person line (`kehillah_task_contract_events.txt:417`). | OPEN. |
| 133 | The failed-docket close text (#106) has still not been seen live: both sittings were adequate. | To check. |

## Pass 14: Worms regression with a succession; Toledo 1178 played for three years

Two boots. Boot 1, Worms (15 Sep 1066 to 6 Sep 1068), checked `d2df0e8a`, `6a488c85` and
`df121f36`. Boot 2, the Kehillah of Toledo under Alfonso VIII (1 Oct 1178 to 1 Feb 1182), is the
first playtest of a Christian Iberian host: 5,715 lines at load, 33,530 at the end.

**The error log has a cap.** In boot 1 `error.log` stopped at 33.65 MB and `debug.log` stopped
taking error lines at about 100,000, while other lines continued; a deliberate error afterwards
was not logged. So one flood blinds the rest of a session. (Pass 10's 133,049-line log was under
the byte size; the earlier "100,000 lines" note and this one are both about the same cap.)

**Verified live (PASS)**

- Christian host unchanged: "Tribute / Customary Tribute", "Tribute 20%", "No Tribute" can be
  asked for (the Kaiser "Will not accept -36").
- #106, #133: a failed docket closed with "The rulings were poorly argued. Its standing has
  fallen. The Bet Din is now Heeded. Even so, the sitting shortened the list of waiting cases."
  and the tooltip "For the court's standing, Stability: Moderate penalty. For the waiting cases
  settled, Stability: Moderate bonus." Seen in Worms and in Toledo.
- #116: the successor at Worms got four everyday events in his first year (Oil for the Winter,
  A Stranger Before the Sabbath, A Boy at His Books, A Wagon for the Fair).
- #126: the only two holiday scenes fell in their months (Yom Kippur 6 Sep 1068, Purim 8 Feb 1180).
- #120: "The Ruler Grows Colder" / "Warmer" in Toledo. One toast per tribute change; the Laws tab
  and rate were right the next day.
- #117 in part: after the partner's death the chavruta seat was empty by the next check and the
  course finished ("Reading Completed").

**Toledo, 1178**

| Date | Purse | Chest | Affluence (baseline) | Stability (baseline) | Greatness (baseline) | Piety | Prestige | Courtiers | Posts |
|---|---|---|---|---|---|---|---|---|---|
| 1 Oct 1178 | 25 | 155 | 481 (481) | 700 (710) | 543 (547) | 750 | 750 | 15 | 11 |
| Feb 1180 | 22 | 57 | 492 (467) | 761 (703) | 558 (500) | 1069 | 929 | 12 | 11 |
| Feb 1182 | 25 | 36 | 505 (491) | 704 (721) | 574 (565) | 1091 | 979 | 14 | 13 |

A "Generous" charter, a level-4 quarter, a stable three years. Local strands that worked: "Men of
Prince-Archbishop Bruno have set a table at the gate of our street", the Iberian Struggle pushed
toward Conciliation by better charter terms, Minhag Sepharad, parties from Calatayud, Saragossa,
Tudela and Gerona. Popups: about 11, 9, 3 and 6 a year, with one silent stretch of over five
months.

**Found in pass 14**

| # | Finding | State |
|---|---|---|
| 134 | The new tribute line in "A Charter Revised" printed "ERROR:ERROR:[kehillah_news_leader.Custom(...)]" (saved scopes inside nested custom loc). | FIXED `d195871a` (static keys per level). Not run live. |
| 135 | A dead character logged 78,690 "doesn't support variables" lines in one burst (`kehillah_writing_mastery_values.txt:291-377`, `kehillah_sefer_triggers.txt:326`), with no script location: the Learning window's spark cards read the mastery of whoever `kehillah_learning_view` points at, every frame. | FIXED `6db299e7` (the view returns to the player when its character dies). The cause is inferred from the GUI file. |
| 136 | Outsider parties at Worms still came from Auxerre, Beziers and Lunel; at Toledo, Lunel twice. | Tightened `6db299e7` (near means "medium", not "large"). |
| 137 | "A Quarter to Rebuild": the greyed "Send our share" shows "(BUG: missing localization 'not_character_named_script_value_greater_or_equal_first' ...)". | FIXED `6db299e7`. |
| 138 | Sura: staffing fills a Rosh Yeshiva under the Gaon, which disqualifies him as head of his rite; the House of David election law is listed on every title. From the Sura analysis. | FIXED `6db299e7`. |
| 139 | The Nagid cannot happen at Toledo: Castile's capital in the game is Madrid, and nothing in the UI mentions a realm office. Same as Worms (Goslar). | OPEN: design; proposal 4 in the long-game doc. |
| 140 | "An Invitation to Settle" at Toledo: "He invites our families to settle in Kingdom of Castile" (already there; no article); "Our petitions at court have finally borne fruit" with no petition made; sending Rav Yehoshua does not say the community loses its only rabbi, after which Bet Din and Sermon were greyed for 17 months with no prompt. | OPEN. |
| 141 | "A Sermon in the Synagogue" (forced conversion sermon by order of King Alfonso) in 1181; such sermons are from 1263 on. "A Place in the Quarter" twice says Madrid's quarter "is crowded" months after four people founded it. "Deliver a Sermon": "unavailable for 6 months" beside "A year has passed since the last sermon". | OPEN. |
| 142 | About 30 news toasts in three years from Rouen, Troyes, Orleans, London, Norwich, Bury St Edmunds, Paris, Rome, Worms; "the The Kehillah of Rouen" and "Kehillah of X" without an article; "We are among the neighbours they have written to" for Troyes, about 1,000 km away. | OPEN: range is Daniel's 2026-10-12 decision; the grammar is not traced. |
| 143 | Holiday scenes are rare: one in two years at Worms, one in three at Toledo; some years draw none. | OPEN: design (the yearly chance is 60% for a player, then one scene of thirteen). |
| 144 | After a succession the dead leader's open study result ("Fundamentals Understood") stayed on screen for the successor with dead options for about two days. | OPEN. |
| 145 | `add_known_tenet` on a non-playable character (`kehillah_sefer_effects.txt:680`); `move_to_pool_at` "already in pool" (`kehillah_mob_events.txt:607`); `add_courtier` "already in the court" at `kehillah_yeshiva_student_effects.txt:76` (the second branch, guarded in `df121f36`; this boot predates nothing, so watch); #90 still open. | OPEN. |
| 146 | A tribute change inside the 120 days after a sealing is silent when made by a debug event or through vanilla's own window; scripted host revisions bypass the quiet period. | By design. |
| 147 | "Zvi and Isaac leave with disputes still being argued outside the court" names the co-judges, not litigants. "A Student Stands Out" five times in two years, the same student twice. Samuel ibn Tibbon holds a post in Toledo (he lived in Lunel). | OPEN. |

## Pass 15: the Sura fixes run live; Granada 1066 played for three years as the Nagid

Two boots, neither reached the error cap. Boot 1, Sura (1 Jan 867 to 4 Nov 868), checked
`6db299e7` and `d195871a` and ran the probes the Sura analysis asked for. Boot 2, the Kehillah of
Granada under Emir Badis (15 Sep 1066 to 16 Nov 1069), is the first playtest of that start. No mod
script error was logged during normal play in either boot.

**Verified live (PASS)**

- #138: nobody holds the Rosh Yeshiva post under the Gaon at Sura or Pumbedita after two
  quarterly pulses; `kehillah_gaon_may_head_rite_trigger` is true; the House of David law is on
  neither title.
- #135: with the Learning window on another scholar, killing her returned the window to "Gaon
  Amram's Learning" with no new error lines (78,690 in pass 14).
- #136: Sura's parties came from the player's court, Basra and Baghdad.
- #134: "Emir Badis has revised the charter of the Kehillah of Granada: Jizya: Heavy Jizya (was
  Customary Jizya)" and the reverse, no "ERROR:".
- The Sura analysis, confirmed: primary title `d_kehillah_sura`; "Stability 442 ... Baseline 568 /
  Held back by the limit -126: above 400, from the Synagogue". After Synagogue II (25 gold, 10
  piety, from the chest) Stability went 448 to 570 in a quarter and its limit to 550. The ledger
  shows taxes 0.48 and expenses 0.20 a month; no tribute or Exilarch-dues line appears anywhere
  in the UI, though the chest's fall fits about 7 a year being taken.

**Granada, 1066**

| Date | Purse | Chest | Affluence | Stability | Greatness | Danger | Piety | Prestige |
|---|---|---|---|---|---|---|---|---|
| 15 Sep 1066 | 25 | 165 | 480 | 710 | 477 | Uneasy 7% | 350 | 900 |
| 31 Jan 1068 | 26 | 168 | 516 | 837 | 554 | Tense 13% | 406 | 968 |
| 16 Nov 1069 | 24 | 35 | 558 | 867 | 585 | Calm 1% | 488 | 1283 |

"The Dhimma Covenant", Generous, with Jizya named correctly. The player is named Nagid and vizier
on 20 Sep 1066 and the jizya goes from 20% to 25%. "Your Father's Office" (22 Sep) is specific and
good. A generic decree crisis, "The Ghiyar", ran 20 Sep 1066 to 19 Jan 1067 and played well (a
real choice, a visible tally, "The Decree Is Withdrawn"). Popups: about 6 a year.

**Found in pass 15**

| # | Finding | State |
|---|---|---|
| 148 | Granada's own 1066 chain (`events/kehillah_granada_events.txt`: the verses, the emir's confidence, the night of 30 December) never ran. "A Copy of the Verses" was queued for 15 Oct and failed its trigger because the ordinary decree crisis, started on day 5, was open; nothing retried. 30 Dec 1066 passed with an eruv repair. | FIXED `b145e1c9` (Granada is reserved for its chain until the night is done, or 1 Mar 1067; the verses may still open their own crisis). Not run live. |
| 149 | The decree's first option, "Joseph petitions the lord to withdraw it": Joseph is the Shtadlan, Joseph Ibn Ezra, not the leader Yosef. | FIXED `b145e1c9` (full name and post). |
| 150 | Hanukkah scene on 14 Nov 1069. A boy named Esav in "A Boy at His Books". | FIXED `e4693bab` (December only; Esav, Lavan, Nimrod and Lot removed from the given-name lists). |
| 151 | Being Nagid and vizier gives the player nothing to do after the first week: one modifier (prestige +1, influence +0.5 a month), no decision, interaction, request or cost. The decree is issued two days after the appointment and the vizier has no option of his own in it. | OPEN: design. |
| 152 | The realm header reads "Suzerain: King Sancho II" under Emir Badis all game. | OPEN: not traced. |
| 153 | The chest went from 14 to -5.93 (25 Mar to 1 Apr 1069) with no event; the tester suspects a vanilla court-physician fee ("You pay 10") charged to the chest. | OPEN. |
| 154 | "News of an Appeal": "the richer communities are asked to ransom her; we were not asked", to the tenth richest community. The rule is an aid budget of at least 10 (or Healthy Affluence), not wealth rank (`kehillah_mutual_aid_triggers.txt:72-80`). | OPEN: wording against rule, for Daniel. |
| 155 | "The Widow Against the Tax Farmer" cast a woman with a living husband; its ruling "collector takes the sum" stands beside the proved fact that the register exempts the holding (as #128). The Bet Din decision picture at Sura shows Chinese officials. "Master Shelomoh of the Sassoon Company" in 868. "Shtadlan in post +90" at Sura in 867. | OPEN. |
| 156 | Sura's Stability breakdown: host's outlook "Well-disposed (15) +32" in 867 and "Indifferent (10) +45" in 868. The chest tooltip lists "Generous -10%" as income and "Monthly Expenses: No values". The Gaonate can be made the primary title with one click. Building cost line "3 months" beside "4 months left". | OPEN. |
| 157 | One line "gfx/interface/icons/situation_types/.dds not found" when the decree situation ended. | OPEN: one harmless line. |
| 158 | Holidays: none in 22 months at Sura; only Hanukkah in three years at Granada (#143). | OPEN. |

## Pass 16: the Granada 1066 chain on the real clock, played well and played passively

Two boots of Granada as Joseph ibn Naghrela; neither reached the error cap. Boot 1 (15 Sep 1066 to
29 Jan 1068) played carefully; boot 2 (to 13 Mar 1067) passively. First time the chain has run on
the real clock.

**Verified live (PASS)**

- #148: on day 1 `kehillah_crisis_debug.29` reports the chain scheduled and the place reserved;
  `kehillah_decree_debug.1` starts no decree. No ordinary incident began before the night in
  either boot. "Your Father's Office" 22 Sep; the verses 15 Oct with "A Crisis Begins in Garnatah".
- #152 not reproduced: the UI shows Emir Badis as suzerain. Badis is himself a tributary of
  Sancho II of Castile (`top_suzerain`), the likely source of the pass-15 reading.
- #153 not reproduced: the chest never went negative. It gains unexplained lumps (+30, +40) that
  its tooltip (+1.8 a month) does not list.

**The two plays**

- Careful: the verses laid before Badis (failed), the watch paid on 5 Nov, "The Emir's Confidence"
  on 19 Nov answered by reminding him of Samuel (75 prestige). Spared reached 101 on 21 Nov:
  "The Quarter Is Spared", "The Crowd Disperses", "After the Danger". Then nothing: 30 Dec passed,
  "For the Moment, Peace" never came, and the place stayed reserved to 1 Mar 1067.
- Passive: Armed reached 100 on 14 Dec and the host rose then ("The Sanhaja Mobilize", a host of
  3,120). "The Palace and the Quarter" on 16 Jan has one option and no effect; from there the
  generic town-mob scenes run. Buried: four, with Joseph's wife; forced to convert: three, with
  his son Azariah; four buildings wrecked; Affluence 184, Stability 510, three courtiers. Joseph
  lived. The aftermath scenes ("The Burial", "The Survivors") are concrete and good.

**Found in pass 16**

| # | Finding | State |
|---|---|---|
| 159 | The spared branch never closed the chain: nothing fired "For the Moment, Peace" or set the night as done. | FIXED `fb8e9449`. Not run live. |
| 160 | "Prepare the Quarter" for the household (the Almeria letter, Lucena for the family or the son) had lost its only entry point. | FIXED `fb8e9449`: a Granada-only option inside the Prepare scene. Unreachable once the preparation is committed; a separate action is proposed. |
| 161 | "Flee, and hide" at the gates showed no result. (Getting away already set the death chance to 0; it was never shown.) "Keep together" in "The Way Out" has no roll but its toast was titled "Failure". | FIXED `fb8e9449`: a toast for each outcome; being found adds to the risk. |
| 162 | `add_dead_character_flag` on a living wife at `kehillah_dead_leader_style_on_actions.txt:34` (#145), which is also why she was styled "Nagid Hannah". | FIXED `fb8e9449`: flagged a day after the death. |
| 163 | "Your efforts have lowered this threat from Grave to Serious" whenever the grade fell. "We had made no preparations" beside "Your preparations faltered". | FIXED `fb8e9449`: by what the player did. |
| 164 | Texts: "A Jew at the King's Side" under an emir; "Jacob has been listening at Emir Badis' court" to the vizier; the gate scene's "the burghers have opened the town" for a host raised inside Granada. | FIXED `fb8e9449` ("A Jew at Court"; a vizier variant; Granada wording for "At the Gates"). The other gate and castle scenes are not reworked. |
| 165 | The deliverance question asked twice ("After the Danger", then "Returning to Ordinary Life" 45 days later). | FIXED `fb8e9449`: the second does not ask again. |
| 166 | The host seemed to improve the charter four times and push the Iberian Struggle +10 toward Conciliation. | Not the host: the charter lines are other communities' yearly audiences. The +10 is not attributed. |
| 167 | The night comes when Armed fills (14 Dec), not on 30 Dec. "The Palace and the Quarter" offers no choice. No situation action uses the vizier; "A Seal from the Court" has the elders go over his head. | OPEN: design; three proposals in BLOCKERS. |
| 168 | The crisis is listed under "Natural Disaster" (known, for the map pin). The header read "Catalysts towards Spared" over hostile catalysts once. Abu Ishaq's name shows a "Tujibid" suffix. Opener title "Crisis: Sinister Verses". Several situation options say "Turns on your X's skill" with no odds. "Stand at the gate yourself" is a prowess duel for a man of 76. | OPEN. |

## Pass 17: Granada fixes verified on both branches; first play of Oria 867

Three boots, none reached the error cap. Boot 1 Granada, good branch on the real clock; boot 2
the Kehillah of Oria under Basileus Basileios (1 Jan 867 to 28 Apr 870), the first Byzantine
host played; boot 3 Granada's bad branch from `kehillah_mob_debug.10`.

**Verified live (PASS)**

- #159: "Granada is spared; the chain is closed" in `debug.log`; "The Crowd Disperses" 14 Nov,
  "For the Moment, Peace" 16 Nov; `kehillah_crisis_debug.29` then reports the night done and the
  place free; nothing on 30 Dec.
- #160: the Granada option in the preparation scene opens a household scene with only the
  Almeria letter (lose 10; 70% secret, 30% found) and the two Lucena options; Lucena is gone once
  the family is sent.
- #164: "A Jew at Court"; "You sit at Emir Badis' court every day, but men guard their words
  before the vizier"; "At the Gate of the Quarter": "No gate was opened to them, for they never
  left the city."
- #161, #163: the found toast shows ("Your hiding place is betrayed"); "The Way Out" toast is not
  "Failure"; "We made nothing ready, and the attack is the worse for it". The get-away toast, the
  "eased" line and the wife's death were not reached.

**Oria, 867**

| Date | Purse | Chest | Affluence | Stability | Greatness | Piety | Prestige |
|---|---|---|---|---|---|---|---|
| Jan 867 | 25 | 135 | 234 | 443 | 405 | 150 | 900 |
| Jan 869 | 20 | 144 | 209 | 453 | 431 | 191 | 989 |
| Apr 870 | 20 | 86 | 208 | 460 | 448 | 276 | 999 |

Danger Calm 1% for three years, no crisis, silences up to four and a half months, income +0.0.
Local and good: Sefer Yetzirah and the Yerushalmi offered for study, a she'elah from Bari, the
tourmarch at the gate. Chest changes all matched events.

**Found in pass 17**

| # | Finding | State |
|---|---|---|
| 169 | The deliverance question still came twice when "Returning to Ordinary Life" preceded "After the Danger". | FIXED `598d03c7` (only "After the Danger" asks). |
| 170 | "What the Kehillah Survived" after a spared Granada: "No one in authority spoke for us", "sent help", and Abu Ishaq "publicly rebuked". The rebuke was real (the emir's choice) but never shown. | FIXED `598d03c7`: the ban is named; "sent help" needs relief; a message tells the leader the agitator's fate. |
| 171 | "Your household can remain at home" and the wife "putting clothes aside" after the family left for Lucena. Almeria spelled three ways. | FIXED `598d03c7`. |
| 172 | `kehillah_mob_debug.10` did not cancel the real schedule: the verses and "The Emir's Confidence" came twice. | FIXED `598d03c7`: both refuse a second showing; the debug night is day 7. |
| 173 | "Sepharad Takes Note: our community's flourishing" while a host stood in arms against the quarter. | FIXED `598d03c7`. |
| 174 | Sending the wife to Lucena: vanilla toast "left her position and your Court after gaining a Title (None of )". | OPEN: her court position is vacated by the move. |
| 175 | A co-judge (Rav Amittai of Bari) judged a case between his wife and his own Gabbai. | FIXED `22ac5fd7`: nobody of a co-judge's household is cast. |
| 176 | "The Widow Against the Tax Farmer" cast a married woman (#155); a ruling the facts fault was not marked (#128); the close named the co-judges as leaving "with disputes" (#147); "Cite The Mishnah." | FIXED `22ac5fd7`: a real widow or no case; "The court ruled against what the facts proved." on all 95 standard rulings (generators not patched for it); "The co-judges, X and Y, take their leave while the parties still argue"; "Cite: The Mishnah." |
| 177 | `kehillah_bet_din.0071` fired once with both litigants unset (`kehillah_bet_din_historical_events.txt:18-19`), probably an AI sitting. | OPEN: `debug.log` now prints "KEHILLAH_BD CAST FAILED" with the character. |
| 178 | "Cannot host another Sitting of the Bet Din for 3 years" before any sitting. | Vanilla's cooldown line on every activity; not changed. A ruling's pillar cost falls on the convening community even when the fund in dispute is another's. |
| 179 | Oria has nothing of Basil I or the baptism decree, though the bookmark's goal is "Protect Oria's people through the emperor's decree"; its charter is Generous with unrestricted study. | OPEN: content, for Daniel. |
| 180 | Oria's families: Sforno, Norzi, Da Pisa (15th-16th century), Ibn Shaprut; a Sephardi heir; "the Ben Shefatiah Company". Quarter art shows half-timbered houses; decision art a swan boat and a Gothic castle. | OPEN. The quarter stands in Lecce because the map has no Oria barony. |
| 181 | Oria: a sermon failed (+12 stress) where the tooltip promised only a bonus. "A Request for Rare Goods" ended "Contract Completed - Failure" 17 days after it was taken, with no event. "Families come: Never - the quarter is crowded" on day 1. "I start Study Scheme against Rav Shefatiah". Write a Sefer's Effects box is empty. | OPEN. |
| 182 | Granada chest: +50 on 15-17 Oct and +50 on 21 Nov, unexplained by any event text. | OPEN. |

## Pass 18: Bet Din fixes verified; Worms played for 25 years (1066 to 1091)

Boot 1 held Bet Din sittings at Worms to check `22ac5fd7`. Boot 2 played Worms from 15 Sep 1066 to
2 Jan 1091 with read-only probes. **Error logging stopped on 5 Sep 1079** (the 100,000-line cap;
about 69,300 of them came in five seconds on 30 Aug 1074, #183) and `debug.log` stopped at 100 MB
in Aug 1089, so there is no error data for 1079-1091 and no script probe after Feb 1087. The
1096 crusade was not reached. Speed: about six real minutes a game year, start and end.

**Verified live (PASS)**

- #175: over about 35 cases no party was a co-judge's spouse, close family or courtier.
- #176: "The court ruled against what the facts proved." only on rulings against the facts; with
  them "The facts bear out the court's ruling."; by inquiry "The court did not rule ahead of the
  facts." "Cite: The Mishnah." / "The Mishnah cited: +19% chance". The failed close names the
  co-judges. No "KEHILLAH_BD CAST FAILED". The Widow case was never drawn.

**Worms over 25 years**

| Date | Leader, age | Purse / chest | Piety / prestige | Courtiers | Danger | Affluence | Stability | Greatness |
|---|---|---|---|---|---|---|---|---|
| Sep 1066 | Isaac HaLevi 66 | 25 / 195 | 650 / 1200 | 24 | 0 | 554 | 787 | 680 |
| Oct 1070 | 70 | 18 / 84 | 1651 / 2248 | 32 | 0 | 576 | 977 | 780 |
| Aug 1074 | 74 | 32 / 94 | 2494 / 2398 | 30 | 82 | 568 | 865 | 785 |
| Sep 1079 | 79 | 41 / 213 | 4550 / 3412 | 14 | 36 | 346 | 748 | 810 |
| Jun 1084 | 84, senile | 45 / 98 | 6252 / 3897 | 15 | 31 | 356 | 680 | 817 |
| Feb 1087 | Rav Levi 54 | 206 / 32 | 1303 / 342 | 18 | 8 | 432 | 811 | 820 |
| Jan 1091 | Levi 57 | 202 / 47 | 2460 / 754 | - | Calm 1% | 459 | 877 | 845 |

World: 61 communities in 1066, 56 in 1087; none Flourishing at the start, 18 Flourishing and 6
Legendary by 1087; no absurd chests or ages.

- **Crises reach the player** (the long-game doc predicted none): "An Accusation" 3 Apr 1078, then
  "The Host's Assault on the Jewish Quarter" (1,320 men; breached; the leader imprisoned, a
  regency; ten dead with his son Noach; two buildings wrecked; Affluence -240). "The Servants'
  Decree" Jul 1083, enforced. Captive-redemption chains in 1080, 1085, 1089 worked.
- **Succession** 28 Jul 1085: Isaac died at 85; Rav Levi, the Dayyan hired in 1079, was chosen
  over Isaac's son. Posts and charter carried over; no stuck popup.
- **Long-game doc predictions:** Stability baseline falls with the backlog CONFIRMED ("Cases
  awaiting the Bet Din (mounting) -90", every close 1079-1088); Greatness above its limit
  CONFIRMED (baseline 1008, limit 700, shown 780-845 for twenty years); Affluence follows posts
  CONFIRMED (Strained for four and a half years after the crisis emptied nine posts); no crisis
  reaches the player REFUTED; Nagid and synod unreachable at Worms CONFIRMED by absence; piety and
  prestige pile up CONFIRMED (650 to 6252; 1200 to 3897); overcrowding without warning CONFIRMED.
- **Repetition:** everyday events every four to five years from 1072, by 1091 five showings each
  of Due at the Gate, Cord Across the Street, Mark in the Pool, Stranger Before the Sabbath, Wagon
  for the Fair, Place in the Quarter; "A Letter from Your Student" 13 times by 1084. The Bet Din
  docket did not repeat a case in 27. Flat from about year 13 to year 20.

**Found in pass 18**

| # | Finding | State |
|---|---|---|
| 183 | "Ask Families to Leave": the option's tooltip ran the whole departure effect every frame (`kehillah_leave_events.txt:67` into `kehillah_leave_effects.txt:130,149`): about 69,300 error lines in five seconds. | FIXED `b1c8286a` (the work runs in a hidden event after the choice). Not run live. |
| 184 | Bet Din and sermon cooldowns reset at succession: a sitting was open four months after the last. | FIXED `9e50efdb` (also marked on the community's title). |
| 185 | The backlog cannot be brought down: growth about 40-48 in three years at eight households against 30-40 settled by a strong docket. | REBALANCED `9e50efdb`: a ruling settles the larger of its fixed amount and a share of what waits (great 40%, good 25%, poor 5%). Great-good-good settles at "light"; three good hold level. For review. |
| 186 | With a senile leader the player's view lost three of three and nothing said why. | FIXED `9e50efdb` (one line under the judges' marks when the ruling goes against the player). |
| 187 | `kehillah_bet_din.0071` errors from the "Hear the case." tooltip (#177 explained); `change_spiritual_fulfillment` on a non-ruler (`kehillah_library_effects.txt:783`); "Its standing has fallen"; five case openings gendered before casting; the same officers as parties in five cases. | FIXED `9e50efdb` (a party is weighted at a tenth for six years). |
| 188 | Two attack scenes with an empty title. The chronicle omitted the leader's imprisonment and his son's death. "Comfort them..." offered seven years after the crisis. "resolved outcome2$" in `debug.log`. | FIXED `b7cbc07b`. |
| 189 | The Market and Craft Row stayed wrecked thirteen years with no prompt. | BUILT `b7cbc07b`: "The Benches Still Stand Empty" 180 days after, yearly, three times; it points to the Quarter view and does not rebuild by script. |
| 190 | "The charter has lapsed" three weeks after the re-seal at succession. | Reworded `b7cbc07b` ("The Old Host Charter Is Void"); the notice is the engine's and cannot be reordered. |
| 191 | Everyday events repeat with identical text; a successor's first two years were quiet. | BUILT `b1c8286a`: the gap grows with showings (5, then 10 years, then fallback only; a new leader waits 2); eleven new events `kehillah_days.0023`-`.0033`; second texts for three; `docs/spec/2026-12-19-everyday-events-growing-gap.md`. Prose unreviewed. |
| 192 | "A Student Stands Out" every 4-12 months; the student letter yearly. | FIXED `b1c8286a` (once in three years, never the same student; a letter per student once in three years, per teacher once in two). |
| 193 | Study-choice screen: `kehillah_study_guidance_generated.txt:159` and about 200 loc data errors each opening. | FIXED `b1c8286a` (generator patched, not re-run). |
| 194 | "Others Come Forward" options without tooltips. | Not reproduced in source; watch. |
| 195 | No build-up toward 1096: crusade danger exists only while a crusade is live. Danger 82 in 1074 is about 8% a quarter. Piety and prestige have no use. The Greatness limit hides twenty years of growth. "Step Down and Take to the Road" names the son, not the merit heir. Decision art for the Bet Din shows a Chinese court. "Before the East" put Yom Kippur in late October. Write a Sefer's Effects box is empty. | OPEN: design and text. |

## Pass 19: the pass-18 builds run live; a blocker found in one of them

One boot of Worms 1066 (re-booted once after the tester's own malformed kill effect caused a Game
Over). The three-year pacing run was not done.

**A blocker shipped in `9e50efdb` and fixed in `f6fdabd9`.** The community's Bet Din mark was set with a
saved scope value as its duration; the engine rejects that at load ("Named value not found:
scope:kbd_community_cooldown_days", `kehillah_bet_din_scripted_effects.txt:4704`) and the mark
never expired, so after one sitting no leader could convene again. xTiger did not report it. It
now uses the named year constants. Not yet re-run live.

**Verified live (PASS)**

- #183: "Ask Families to Leave" hovered ten seconds an option: 0 new lines (69,300 before);
  "Give them their fares and our blessing": gold 165 to 155, courtiers 38 to 34, "3 people went
  to other communities, and 1 took to the road".
- #191: all eleven new everyday events fire with real named characters, right pronouns, chances
  shown the vanilla way and a toast per outcome. In "A Stranger Asks to Join Us" Berengar von
  Mainz took the faith, joined the court and got a house. Second texts show for Due at the Gate
  and Cord Across the Street.
- #193: the study-choice screen opens with no guidance errors.
- #185: a good ruling took the backlog 78.22 to 58.67 (25%); a poor one the fixed 3. #186: the
  why-line on a loss only. #187: no `0071` errors from "Hear the case."
- #184: the successor is blocked from the Bet Din ("The Bet Din has not sat too recently") and
  from the sermon.
- #188, #189, #190: every attack scene titled; "Among the dead was my son, Akabon."; "The
  Benches Still Stand Empty" names the wrecked buildings (fired by console); "The Old Host
  Charter Is Void". #194: "Others Come Forward" does show its tooltips.

**Found in pass 19**

| # | Finding | State |
|---|---|---|
| 196 | The Bet Din's community mark never expires (above). | FIXED `f6fdabd9`. |
| 197 | A community that collapses in Recovery: the closing chronicle's option ran the dissolution in its tooltip every frame, about 450,000 error lines in five seconds (`kehillah_crisis_chronicle_events.txt:145`). | FIXED `f6fdabd9` (hidden `kehillah_crisis_chronicle.0091`). The same move for the mob's bribe and envoy options, `2d761a48`. |
| 198 | A second son killed as a martyr was not named among the kin. | FIXED `2d761a48` (three death paths now record kin). |
| 199 | New events' text: "by the month" for a single payment; a book never named, lent to Nahavand; a debt nothing tracks; two options overflowing; the heir or a grandson cast as a neighbour or rival; a convert of minutes ago cast as a householder. | FIXED `c9115665`. "A Book on Loan" resolves half a year later in `kehillah_days.0127`. |
| 200 | "Graves dug: 10." in prose; "the danger is long past" when shown early. | FIXED `2d761a48`. |
| 201 | Only one accusation pretext exists before the blood-libel year (the storm and the deacon), so a second crisis repeats it. | OPEN: a second text is needed. Later periods now avoid the last charge. |
| 202 | Recovery can end in collapse in three months with no warning beyond two bars; the recovery actions that add to Endure mostly cost gold, and "The Kehillah Comes Apart" is final. | OPEN: proposal, a warning event when Collapse passes about 60 and leads, with one action that costs nothing. |
| 203 | Not reached: a great ruling (40%); "Your argument held, but..."; the leader seized; the year-later returns; the expiry of the sermon and Bet Din marks. The close reads "The Bet Din is still Heeded, but it has lost some ground". | To check. |

## Pass 20 (stopped part-way) and the closing check, 19 Dec evening

The twentieth tester was stopped after one sitting at Worms (15 Sep to 1 Nov 1066). Daniel asked
for a last look at its game before it was closed (PID 10508, started 17:28:39; closed by the lead
session after re-checking both).

- **#196, load:** no "Named value not found" line; PASS.
- **#196, the mark:** `kehillah_bet_din_sat_recently` present on the title after the sitting and
  still present on 12 Nov 1066. **Mechanism check:** three test variables were set on the title
  with named script values as durations. The 1-day and 3-day ones were gone eleven days later;
  the one set with `years = kehillah_bet_din_conference_cooldown_years` (the form the fix uses)
  was still present. So named-value durations do expire. The three-year expiry itself was not
  waited for.
- **#203:** "Your argument held, but the other judges' arguments together outweighed it." seen.
  It is misleading when one judge opposed and one agreed (two votes for the player's option lost
  to one better-argued). OPEN.
- **New, OPEN:** the close said "The rulings were poorly argued" after the player argued all three
  cases well; every Record button showed "minor penalty to Stability" on supported rulings. The
  backlog went 15.67 to 0 (fixed amounts exceeded the shares at that size).
- "A Full Chest" (an everyday event) fired on 12 Nov 1066 with the heir as Gabbai.
- Seven screenshots from this pass are on the report page (`docs/playtest-report`).

The run ends here. A proposal drawn from all twenty passes is in
`docs/iteration/2026-12-19-gameplay-experience-proposal.md`.
