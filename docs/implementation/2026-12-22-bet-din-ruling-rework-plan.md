**Status:** phases 1 to 5 built 2026-12-22, not yet live-tested; phase 6 not built. The design is the shared Claude doc "Forty Bet Din cases"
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

## Open

- Whether the other 99 cases stay in the docket on the new rules while the fifteen are built (they can: their answers
  keep the old letter-to-skill mapping) or leave it now.
