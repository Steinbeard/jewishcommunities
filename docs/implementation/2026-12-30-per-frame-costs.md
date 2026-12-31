# Four numbers worked out every frame

**Status:** built, 2026-12-30. Not played: nothing here has been seen in the game or timed. xTiger adds seven reports, all of the kind it already gives for every variable map (it doesn't know them). Asked for by Daniel, after [the study scheme](2026-12-29-study-scheme-frame-cost.md) turned out to halve the frame rate.

An audit looked for script the game runs again every frame while a window or an event is open. The costs below are its estimates, from counting operations; none was measured.

## 1. The danger chance

**Cost:** about 6 ms a frame in Military > Community Safety, 1.4 ms in the domain tab, 0.6 ms for each card in the realm view, 0.2 ms for each community behind the red mark in the character window.

The chance for a year multiplied the chance for a quarter by itself through four references, so everything was worked out four times. The danger score asked for each of its terms twice, once to see that it is not zero and once to add it. The band then asked for the yearly chance again for each threshold.

**Now** each number is saved as it is worked out and read back: the quarter in the year, each term in `kehillah_danger_value` and the `kehillah_safety_cat_*` values, the yearly chance in the band. A script that evaluated the old and new formulas on 600 random sets of terms found the same values, bands and breakdown rows. For the band, danger is now worked out once and not up to eight times, and its terms 39 times and not 624.

**No band is kept on the title.** Danger has some forty terms, and many change with nothing to tell us: the host going to war, an occupied or raided county, an epidemic, a great holy war, an opinion, a county's faith, a building finished, a modifier running out. A kept band would disagree with the breakdown beside it. `KehillahDangerBand` still asks for the yearly chance once for each of its texts, up to four times.

## 2. The Learn Torah shelf

**Cost:** about 70 ms a frame with a library that holds the whole Tanakh and both Talmuds.

Each row asked for `kehillah_lib_mastery_chance_<work>`. **Now** the chances are worked out when a library is picked and kept on the reader, one variable for each work and a map for books written in play. They are the same script values the study uses, in the same scope. While the shelf is open an empty widget compares what the chances were made from (library, books on it, books mastered, Learning, reading method, teacher, the visiting sage and the rest listed in `kehillah_study_shelf_is_kept_trigger`) and has them worked out again when something differs, also while paused.

**What can lag:** a trait or a language gained while the window stays open. It shows when the window is next opened, or after 30 days. The tooltip on a row is live, and so is the roll.

`common/scripted_effects/kehillah_study_shelf_generated_effects.txt` comes from `scripts/kehillah_study_shelf.py`: run it when a work is added to the catalogue. A test fails if it is out of date.

## 3. The Economy tab and the Budgets window

**Cost:** about 9 ms a frame for the tab, 6-7 ms for the window.

Every line added up every trade again, and every trade looks at its holder. **Now** `kehillah_economy_figures_keep_effect` writes the 73 figures to the community's title, and the windows read the variables. A figure's variable is its value's name with `_kept` for `_value`. The list is in `scripts/kehillah_economy_figures.py`.

The figures are not written by the refresh itself, which also runs for communities nobody is looking at. What changes them only removes the mark `kehillah_economy_figures_kept`, and an empty widget in the open window works them out again on the next frame. The mark goes:

- in `kehillah_employment_refresh_effect`: hiring, dismissal, the quarter's settlement, families moving, the day-one staffing;
- when a budget is set, and when the Newcomers setting changes;
- when a building is finished;
- when either window opens;
- after seven days.

**What can lag:** up to seven days, only while the window stays open and time runs, for what has no hook: a skill, trait or Prosperity changing, a trade route opened. The tooltips are live, so for those days a tooltip can differ from its line.

Still live in the tab: the rows of each job, the "3/5" in a section's heading, and the note shown when no family is listed.

## 4. The trial of the Talmud

**Cost:** about 13 ms a frame while `kehillah_incident.0001` is open.

`kehillah_talmud_burned_effect` took ten works out of the library and counted the library again after each, in six places of the event's options. **Now** the books go in the hidden event `kehillah_incident.0091`, fired at once, with one count after the last. The options keep the line "Every tractate of the Talmud in our library is burned", the prestige, the stress and the charter term. The Talmud trial situation uses the same effect. The count only looks at what is on the shelves, so one count at the end gives what ten gave.

## To check in play

1. **Danger.** Before and after on the same save: the red mark in the character window; the realm view's cards and a community's detail; the chip in the domain tab; the gauge and cards in Military > Community Safety; the safety alert. Same percent, same word, and the tooltip has the same rows in the same order.
2. **Learn Torah.** Pick a full library: every row's percent equals its tooltip's total. Do the same for a book written in play. Change the reading method and the teacher with the window open and paused: the rows follow. Pick another library. Start a study: the chance is the one on the row.
3. **Economy tab.** Every figure equals its tooltip. Paused: dismiss and appoint someone, change the Newcomers setting; the figures follow. Open another leader's community. Nothing should stay at 0.
4. **Budgets window.** Open it from the tab and from the treasury, and once as a leader who holds land. Set a budget: the costs, shares and total follow at once.
5. **`kehillah_incident.0001`.** The option texts are as before. Let the books be taken: the ten orders are gone from the library, Greatness follows, and the trial's own verdict of condemnation does the same.
6. **Frame rate** in each of these, paused, with the [profiler](../testing/2026-12-09-script-performance.md): match `kehillah_danger`, `mastery_chance`, `kehillah_employment`, `kehillah_budget`, `lose_work`.

## How to avoid this

- A visible widget's `text`, `visible` and `enabled` are asked every frame. Put nothing heavier there than reading a variable.
- Heavy numbers may stay in a tooltip or a breakdown: they are asked only on hover.
- An option's effects are rebuilt every frame while the event is open. `hidden_effect` hides them; it doesn't stop them.
- Picks, searches and loops over characters, counties or books go in the event's `immediate`, or in a hidden event fired from the option, with a `custom_tooltip` that says what will happen.
- A script value named twice is worked out twice. Save it with `save_temporary_value_as`, or inside a limit with `save_temporary_scope_value_as`, and read it back.
- A kept number needs a list of what it is made from, something that notices each change, and a refresh when the window opens.

## Found, not fixed

In the audit's order; costs are its estimates, except the first.

- **Studying with a chavruta:** the profiler, not the audit, found that the game works out the chavruta's help five times a frame. Most of that is fixed separately; about 1 ms a frame is left in `common/schemes/agent_types/kehillah_study_agent_types.txt`. The open reading could be stored when a course starts.
- **Windows:** the Learning window tests rows it then hides (`kehillah_lib_aids_code_<work>`, several ms for a great scholar); the Sefarim Ledger works out many small values for each book; the Library window counts missing foundations two or three times when the count is already kept (0.5 ms, 3-5 ms with a heavy book); the suffix on the study scheme's widget (0.5 ms).
- **Event options:** `kehillah_fallen_realm.0001` founds a community (12 ms); `kehillah_yeshiva.0320` picks a gift book (6 ms); `kehillah_olives.0020` loops all living characters (5.5 ms); the Dan rite in `kehillah_eldad` (4 ms); `kehillah_town_lord.0001`, `kehillah_record.0010` (3 ms each); `kehillah_revival.0005` (1.5-3 ms); `kehillah_study_torah.0002` (2 ms, but often seen); the scribes' commission, refuge and refugee events (1-3 ms each).
- **Decisions:** Send Out Settlers may search every county for its preview, perhaps the worst of all; Found a Community (12 ms); the invitation decision (up to 4 ms). How often a decision's preview is rebuilt is not known.
- **Periodic:** the yearly library pulse, the largest yearly job; the quarterly pulse; the yearly election of every rite's head, which an old save may repeat each month; the overdue Bet Din alert, which counts regions before its cheap checks; the missing-foundations alert; the settlers decision's `is_valid`; the household and book-contract pulses; the library check when planning a Learn Torah journey.
- **Errors while a tooltip is built** (a variable set and read in the same effect; candidates, not seen in a log): `kehillah_mob.0102`, the demand for repayment, the Bet Din argument effects, the crisis scene count, the newcomers' fit, the sermon decisions.
