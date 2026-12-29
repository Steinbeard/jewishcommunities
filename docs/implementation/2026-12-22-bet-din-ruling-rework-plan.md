**Status:** all six phases built 2026-12-22, not yet live-tested. The design is the shared Claude doc "Forty Bet Din cases"
(https://claude.ai/artifact/ThnG3EoEaZ25U8mrF5UGob), section "How a ruling succeeds", which Daniel approved on
2026-12-22 together with fifteen cases (2, 7, 13, 14, 16, 18, 27, 28, 33, 44, 68, 69, 74, 100, 114). Supersedes the
argument and citation rules in docs/spec/2026-11-23-bet-din-citation-strength-and-risk.md and the 2026-12-21 values in
common/script_values/kehillah_din_argument_values.txt.

# Bet Din ruling rework: build plan

The game already has the two screens (answer, then citation), a three-way roll (held, middling, failed) and weighted
votes. The rework reshapes those; it does not start over. Each phase ends with xTiger clean, a debug event that logs the
numbers, and a commit.

## 1. The chance and the three outcomes

- Replace `kehillah_din_argument_{a,b,c}_uncapped_value`. No base, no traits. The answer's skill comes from the case
  (each answer names Learning, Diplomacy or Stewardship), not from the letter.
- Skill: +1.25 a point, at most +50 (skill 40). Preparation +10. Clamp 5 to 95.
  **Changed 2026-12-28 (Daniel: "it became thoughtless to just select your best skill"):** +1.5 a point up to
  skill 10, then +0.5 a point, at most +30 (skill 40). Skill 8 gives 12, 16 gives 18, 25 gives 23. Not played. The
  chance of a strong judge is lower by up to 20 points, so study (the book cited and its depth) weighs more.
- Ruling holds: +10 for having read the cited book, +5 a depth, each commentary +1 to +4 by standing, skill, preparation.
- Exceptional ruling: +5 a depth, each commentary 0 to +3 by standing. Never for a lesser book or no book.
- Unpersuasive: the rest. The `random_list` in `kehillah_din_roll_argument_effect` gets these three weights; the middling
  branch becomes the exceptional one.
- Retire the old strength-by-masters and reliability values (`kehillah_bet_din_sources_values.txt`) once nothing reads them.

**Built 2026-12-22.** As planned, with three departures, each to be settled by a later phase:
- The answer's skill still comes from its letter (a Diplomacy, b Learning, c Stewardship). Each case naming its
  own skill comes with the fifteen cases (phase 6).
- Commentaries still count only the strongest one a judge has read, by its catalog size: +1/+2/+3 towards a
  ruling that holds, 0/+1/+2 towards an exceptional one. Stacking by standing needs the catalog generator, and
  comes with the second screen (phase 2).
- An exceptional ruling is stored as a persuasive vote (`kehillah_din_vote_<seat>_success = 1`) with
  `kehillah_din_vote_<seat>_exceptional = 1` and a vote weight of 30 (a ruling that holds weighs 20). Its larger
  reward, the copy for other courts and the docket point come with phases 3 and 4. The strength-by-masters
  weight on votes is untouched until phase 3 replaces weighted votes with the majority.
- The lay-judge penalty (benches) still applies to the chance.

Test (Daniel, in game): `event kehillah_din_argument_debug.2` on a judge logs the chance before a source and,
after the citation screen, each source's chance and exceptional share (`KEHILLAH_DIN_P1` in debug.log). In a
sitting: the answer tooltip shows two outcomes and the skill line (Learning 10 = +13); the citation tooltip shows
"An exceptional ruling", "The ruling holds" and "Unpersuasive ruling", adding to 100, with the book at +10 and
each depth at +5; the judges' panel can read "argued it exceptionally"; error.log stays clean while hovering.

## 2. The second screen

- Four buttons: settled law (best authoritative book for Pesak; codes count here only), another reading (best for Iyyun
  or Aggadah), one lesser book (Obscure to Esteemed, drawn once by weight: +10 base, +10 a shared tenet, +5 a suited
  trait, +10 read in the last 5 years, +5 in 5 to 15), and no book.
- A style button is greyed out only if the judge has read no authoritative book on the case's topics. Rejected books
  (standing 3 or less) never appear.
- Talmud parts count as books by order; the deepest covering part counts. Tooltips: one outcome line and three chance
  bullets, each with its own positive factors (memory: action-tooltip-format).

**Built 2026-12-22.** In the generator (`scripts/kehillah_library_catalog.py`: the pick, `way_pick_lines`, the code
depth) and the hand-written citation effects. The three citation places keep their old names: `grounded` is settled law,
`innovative` another reading, and `conciliatory` now holds the lesser book (the conciliatory style is gone). Departures:
- The lesser-book draw weighs only the base 10 and +10 a tenet the book argues for that the judge's faith holds. The game
  keeps no date of reading and the catalog names no suited traits, so the recency and trait weights wait for that data.
- A code Authoritative in the rite counts at the judge's own Pesak depth in it; a book written in play counts as depth 1.
- The old "analogy" reading and the "little known" weight are gone from the tooltips. The vote weight still carries the
  old citation strength until phase 3.

## 3. The ruling and the docket

- Majority decides. A three-way split goes to the answer whose judge persuaded; if none or several, the head decides.
- Strength: persuaders on the winning side, 2-3 strong, 1 sound, 0 weak.
- A persuader on the losing side is recorded, with half the reward and half the reception.
- The docket fails only if no ruling was sound or strong. Each exceptional ruling counts one extra toward strong or
  landmark.

**Built 2026-12-22.** `kehillah_din_count_argument_panel_effect` counts votes, persuaders and exceptional arguments
per answer; the winner is the most votes, then the most persuaders, then the head's answer. Strength sets the old
tally tiers (strong = great, sound = good, weak = poor), so every case's three ruling branches work unchanged. The
docket's score no longer subtracts for a weak ruling (`kehillah_bet_din_record_case_result_effect` floors each case at
0), so it fails (below 1) only when no ruling was sound or strong; each exceptional argument on the winning side adds 1.
The facts of a case no longer move the tally. Departures:
- Where two judges in a split both persuaded and the head was not one of them, the earlier answer wins, rather than the
  head choosing.
- The benches' lean is still counted into the shown weight, but no longer decides anything.
- The half reward for a persuasive losing judge is phase 4; the panel already says the opinion is recorded.

## 4. Rewards

- Settled law: minor Stability; moderate if exceptional. Another reading: minor Greatness and a chance of inspiration;
  moderate if exceptional. Lesser book: major Greatness and prestige, +5 reception in the rite; a failure costs prestige.
- Shown as sizes, never numbers (memory: pillar-changes-as-sizes).

**Built 2026-12-22.** Rewards are paid when the court rules (`kehillah_din_seat_reward_effect`), not when a judge
speaks, so the losing side can be paid half. Settled law: Stability 4 (minor); another reading: Greatness 4 and a 20%
chance of inspiration; a lesser book: Greatness 31 (major), 100 prestige and +5 reception (+2 on the losing side),
and -50 prestige if it fails. An exceptional argument pays three times as much (moderate) and has a 25% chance of
inspiration (Daniel, 2026-12-22: a spark instead of the ruling being copied for other courts, which is dropped).
The 31 Greatness is the design's "major" and is marked TUNE in `kehillah_bet_din_sources_values.txt`.

## 5. Local ordinances

- Five modifiers on the Kehillah leader: The Ransom Limit (7), Bread for Travelers (18), One Levy for All (28), The
  Water Levy (33), Shut on the Sabbath (68). Each has a gain and a cost, lasts ten years or until the leader leaves, at
  most three.
- Offered on the result screen as "Make this the rule of the town" when the case's named answer wins and one of its
  judges was exceptional. Costs major prestige and the householders' opinion; greyed out without the prestige. AI
  leaders decide silently.
- The Second Wife's ketubbah clause leaves the Bet Din for synods.

**Built 2026-12-22.** Six ordinances, one each for cases 7, 15, 18, 28, 33 and 68 (case 15's Mikvah Penny was
added with the eleven new cases): `common/modifiers/kehillah_ordinance_modifiers.txt`,
`common/scripted_effects/kehillah_din_ordinance_effects.txt`. "Make this the rule of the town." is an option on each
case's ruling event, offered when the doc's answer won with an exceptional argument on its side, and greyed out below
150 prestige. It costs 150 prestige and -15 opinion (five years, decaying) from the leader's adult courtiers of his
faith, lasts ten years, and a fourth replaces the oldest. Its yearly pillar changes run in
`kehillah_quarterly_pillars_effect` (1 a quarter, minor). Departures:
- The answer position is the doc's. Until phase 6 rewrites a case, its answer at that position may not be the one the
  ordinance names.
- "Households who bear the rule" are the leader's adult courtiers of his faith, not a named group.
- The Ransom Limit's "a captive is harder to bring home" and The Water Levy's "neighbor cases come up less often" are
  not built.

Phase 3 fix, same day: a case's ruling event still nudges the tally by up to 8, so a strength now sets the tally far
inside its band (weak -100, sound 45, strong 150).

## 6. The fifteen cases

- Text, answers, per-answer skill, traits (stress and AI weight only), cast and Talmud passages from the doc.
- Sixteen general lines: one per topic group (8) and style (2), spoken when no passage fits.
- Case 14 is redrafted as "The Needle in the Goose"; the game's old case 14 is the barnacle goose.

**Built 2026-12-22.** Twenty-six cases, not fifteen: the doc's 15 plus the 11 drafted that day (5, 15, 47, 66, 67,
72, 75, 76, 115, 116, 117). 115 to 117 are new: event files copied from case 18's layout and a place in the docket.
- Each case is data in `scripts/kehillah_din_ruling_cases_data*.py`; `scripts/kehillah_generate_ruling_cases.py`
  rewrites its three answer events (desc and options; trigger, casting and after kept) and its ruling event, and writes
  its text to `localization/english/kehillah_din_ruling_cases_l_english.yml`. Change a case in its data file and rerun.
- An answer's skill is the case's (the option's LETTER now names the skill, not the position). Traits: "minus" traits
  give stress through vanilla `stress_impact` and lower AI weight; "plus" traits raise it.
- Gains and costs come from `kehillah_din_outcome_effects.txt`, scaled by strength (strong: half the cost; weak: half
  the gain, and both parties think worse of the court). Opinions are not scaled. Pillar sizes: minor 6, medium 18,
  major 40. Case-specific effects are in `kehillah_din_ruling_cases_extra_{a,c,d}_effects.txt`.
- The ruling screen's text was replaced the same day by the verdict screen (`docs/spec/2026-12-22-ruling-and-closing-screens.md`):
  the Talmud lines are now in the hover of the book a judge cited, and the 16 general lines are gone.
- Case topics follow the doc (`scripts/kehillah_din_topics.py`).
- The rewritten cases no longer have hidden facts; the old region, culture and date limits are lifted (case 44 is open to
  every community). Requirements the story needs (a mikvah, a poor fund, a slaughterer) are kept.

Departures:
- Casting: the doc's "Cast:" lines are not built. Every case keeps its old casting (mostly two adults picked by
  `kehillah_bet_din_pick_litigants_effect`), so the text names only the two parties and says nothing about their sex,
  age or kin. Where the doc names a third person (the captive, the convert, the kohen, the old reader), he is unnamed.
  Case 7 casts nobody. Case 44 finds the old reader at ruling time (Chazzan or Tutor aged 60+) and answer 1 replaces him.
- Case 28 is titled "The Letter Under the Lord's Seal" (the doc's title says he is the richest man, which the casting
  does not guarantee).
- Groups the game cannot mark ("the refugees", "the elders", "the careful families", "the poor") are stand-ins: courtiers
  of another culture, aged 50+, zealous, or heads of struggling households.
- Doc effects with no state to change are text only: a week without the mikvah, the next ransom dearer, a family's land.

## Casting (built 2026-12-22, after phase 6)

Each of the 26 cases now casts the people its "Cast:" line in the doc describes. A case's data entry
(`scripts/kehillah_din_ruling_cases_data*.py`) has `cast` (script lines run in the opening event after the
generic two-party pick), `extras` (other people, kept on the sitting as `kehillah_din_cast_<name>` and saved in
every event of the case as `scope:kbd_<name>`), `desc` variants for details that hold only sometimes, and `draw`
(conditions added to the case's docket entry). The shared toolkit is `common/scripted_effects/kehillah_din_casting_effects.txt`
and `common/scripted_triggers/kehillah_din_casting_triggers.txt`; case-specific pieces are in the
`kehillah_din_ruling_cases_extra_{a,b,c,d}` and `kehillah_din_casting_extra_{a,b,c,d}` files.

Built from the doc's "Afterwards" lines, among others: case 2's hidden roll for the missing husband (20% alive),
the remarriage and the brother; case 7's captive (a real prisoner of the community where there is one) and the
captors' answer; case 16's created family and estate; case 44's reader replaced by a younger one; case 74's
scribe losing the post; marriages in 114 and 117; the named lord in 28 and 100; the other town in 69.
Cases 33, 68, 69 and 100 are skipped when nobody fits (a tanner, a gentile partner, another community, a lord).

Not built: case 2's custom cause of death and the bar on Leah's remarriage (they need new definitions); case 15's
mikvah closure has no effect yet; case 33 is tannery-only, has no ten-year test, and charges answer 3 once; case
68's weekly share; case 69 always creates the cantor (no appointment date is kept); case 116's dead man stays a
stranger; betrothals in 114 and 117 are never real game betrothals (adults cannot be betrothed).

Debug: `event kehillah_din_argument_debug.3` limits the docket to cases 2, 7, 18, 33, 44 and 117;
`event kehillah_din_argument_debug.4` clears the limit.

## Addendum 2026-12-22: broad books (Daniel)

**Status:** built, xTiger-clean, not live-tested.

A book that covers 29 or more of the 36 topics is **broad** and gives 8 points for each depth of study at court
instead of 10: 4 to a ruling that holds and 4 to an exceptional one, in either style. The size comes from the topics
alone (`BROAD_TOPICS` in `scripts/kehillah_din_topics.py`); no book covers between 20 and 28. Broad today: the Mishnah,
the Tosefta, Halakhot Gedolot, the Rif, the Mishneh Torah, the Tur and nine others. Every Talmud volume, the She'iltot
and the Karaite codes stay at 10. Books written in play are never broad.

- This **replaces** the rule that counted the Mishnah one depth lower. The Talmud is still cited before the Mishnah
  when their standing is the same (`CITE_WEAKER_WORKS`).
- The judge's source is now the one worth the most points, not the deepest; a tie goes to the Talmud volume.

| Before skill and commentaries | Total | Exceptional part |
|---|---|---|
| Talmud volume, depth 3 | 40 | 15 |
| Mishnah, depth 3 | 34 (was 30) | 12 (was 10) |
| Broad code, Canon, depth 3 | 34 (was 40) | 12 (was 15) |
| Broad code, Authoritative, depth 2 | 26 (was 30) | 8 (was 10) |

Examples that cite Halakhot Gedolot at depth 2 lose 4 points: Meshullam's 45% in cases 18 and 33 is now 41%.

"Broad" is shown on the Library card's court line, in the depth line of the citation tooltip, and beside the genre in a
book's hover. The citation tooltip also now names the Aggadah when that, not Iyyun, is what the judge argues from.

Live test: a judge whose best source is the Mishnah (`event kehillah_din_argument_debug.2` logs the chances) sees
"the Mishnah (broad)" with +4 a depth, and a judge with a broad code sees the same mark; "Broad" opens its tooltip.

## The fourteen that bring the docket to forty (2026-12-22)

**Status: BUILT 2026-12-22 at Daniel's request; xTiger adds nothing in these files; not live-tested.**

Cases 4, 11, 21, 23, 29, 31, 32, 37, 61, 79, 80, 105, 106 and 109, from the doc's "Fourteen more". Data:
`scripts/kehillah_din_ruling_cases_data_e.py` and `_f.py`; casting and rolls:
`common/scripted_effects/kehillah_din_ruling_cases_extra_e_effects.txt`; who may be cast:
`common/scripted_triggers/kehillah_din_casting_extra_e_triggers.txt`.

- **Drawn first.** The docket draws the forty rewritten cases before the 77 older ones. The sitting is marked
  (`kehillah_din_doc_case_left`) while the community can still draw a rewritten case, and an older case waits until it
  cannot. The test is generated from the rewritten cases' own docket triggers (`write_first` in the generator).
- **No question screen.** Cases 2, 4, 5, 7, 11, 13 and 14 used to open on an older screen (`kehillah_din_sources.<n>1`)
  whose text told the old case; case 14's asked about barnacle geese. The docket now fires their opening event directly.
- **Region and date limits** on the fourteen are lifted, as for the first 26, and case 11 no longer needs a Shochet.
- **People and consequences are real:** couples divorce, children change guardian, posts are lost or taken, refugees join
  the court, silver changes hands. Uncertain endings are rolled at once and told in a toast.
- **Odds the doc left open:** the husband writes the bill 60%; the vote 50/50; six, four or two families housed
  25/45/30 (Leah joins the court with four or more); the oath true 65%; the scroll safe 70%; the hand mends 55%; the
  uncle honest 70%.
- **Verdict titles carry no names,** so three differ from the doc: "The Seven Have Chosen" (29), "It Cannot Be Unsaid"
  and "The House Is Sold" (80).
- **Topics:** case 29 also covers Charity and case 31 Prayer, so that their passages can be cited.
- **Ordinance:** The Knife Is Shown (case 11, answer 3): Stability up and Prosperity down, slightly, while it stands.

Live test: `event kehillah_din_argument_debug.6` limits the docket to 4, 11 and 21; `.7` to 23, 29 and 31; `.8` to 32, 37
and 61; `.9` to 79, 80 and 105; `.10` to 2, 106 and 109. `.4` clears the limit.

## Live test checklist (Daniel)

1. Boot to the 1066 bookmark; error.log has no new `kehillah` lines.
2. Hold a Bet Din sitting. On each answer: the flavor line under the option, the skill line in the tooltip matching the
   doc (case 18: answer 1 Learning, 2 Stewardship, 3 Diplomacy), and stress shown for a judge with a "minus" trait.
3. Citation screen: "The law is settled.", "There is another way to read this.", a lesser book when one is read, and
   "I need no book for this."; the three outcome chances add to 100 (phase 1 test above).
4. Ruling screen: the title is the verdict ("Verdict: Let Her Marry"); the first paragraph ends with how the judges divided,
   whose hover gives the strength and docket score; one paragraph for each judge, no answer quoted twice; the book's hover
   shows its standing, and a passage for a Talmud volume that has one; the guests line, if there are guests. Nothing
   scrolls in a rewritten case. The gains and costs are in the option's tooltip, and a weak ruling halves the gain.
5. Judges' rewards: a persuasive judge on the losing side gets half; an exceptional argument sometimes sparks.
6. Ordinance: in case 7, 11, 15, 18, 28, 33 or 68, an exceptional argument for the named answer offers "Make this the rule
   of the town."; greyed out below 150 prestige; the modifier appears on the leader for ten years.
7. Docket: a sitting fails only when no ruling was sound or strong.
8. error.log after hovering every tooltip on all three screens: no floods.

Debug: `event kehillah_din_argument_debug.2` logs the chances (`KEHILLAH_DIN_P1`).

## Open

- Whether the 77 older cases stay in the docket (they do for now, behind the forty) or leave it.

## Addendum, 2026-12-28: the 77 older cases are out of the docket

Daniel: "Those 77 cases were purposely excluded! They haven't been rewritten to higher standards." This settles the open question above. `kehillah_bet_din_draw_case_effect` now always sets the mark that holds the older cases back; when the forty are all heard, the community's memory is cleared and they start again. A case returns to the docket only by being rewritten in the Forty Bet Din cases doc. (For a few minutes on 2026-12-28 commit `4fcc1715` let the older cases be drawn after the forty; that part is undone here, the trigger fix in it stays.)

## Addendum, 2026-12-28: a case's Source shows only to a judge who has read the book

Daniel: "I don't like how in the source it says exactly which Talmud tractate it's in even when I haven't read that tractate! Maybe we can mention what tractate it's in if I read it. Otherwise we could list books I've read on the relevant topics, and the different types of arguments I could draw from them based on my mastery."

- **The gate.** `scripts/kehillah_din_source_gate.py` turns each `kehillah_din_source_<n>` that cites the Mishnah, the Talmud or the Mekhilta (65 of them) into a customizable text. The passage shows if the player has mastered a work it stands in: the Mishnah, or the order of the Talmud its tractate belongs to (Bavli, and for a Mishnah passage also the Yerushalmi). Otherwise: "You have not read the book in which this law is written."
- **What his own reading offers.** Below that line the tooltip names the book that states the law for him (a Traditional ruling), the book he could read another way (Innovative), and says whether a lesser book could serve (Conciliatory), or that he has read nothing on the matter. `kehillah_din_preview_sources_effect` works this out when the case is called, with the same pick the source step uses, so the two never disagree. The lesser book is not named because it is drawn by chance at the source step. Only for a player who presides; a guest sees the first line alone.
- **Left as they were:** the sources that are records and not books (the Genizah cases, the responsa of 1346).
- By reading only; not linted, not played. To check in the game: the tooltip draws its bracketed texts (a `#tooltip:` key with data functions), and the opening logs no errors.
