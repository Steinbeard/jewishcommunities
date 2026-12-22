**Status:** plan, not built (2026-12-22). The design is the shared Claude doc "Forty Bet Din cases"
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

## 2. The second screen

- Four buttons: settled law (best authoritative book for Pesak; codes count here only), another reading (best for Iyyun
  or Aggadah), one lesser book (Obscure to Esteemed, drawn once by weight: +10 base, +10 a shared tenet, +5 a suited
  trait, +10 read in the last 5 years, +5 in 5 to 15), and no book.
- A style button is greyed out only if the judge has read no authoritative book on the case's topics. Rejected books
  (standing 3 or less) never appear.
- Talmud parts count as books by order; the deepest covering part counts. Tooltips: one outcome line and three chance
  bullets, each with its own positive factors (memory: action-tooltip-format).

## 3. The ruling and the docket

- Majority decides. A three-way split goes to the answer whose judge persuaded; if none or several, the head decides.
- Strength: persuaders on the winning side, 2-3 strong, 1 sound, 0 weak.
- A persuader on the losing side is recorded, with half the reward and half the reception.
- The docket fails only if no ruling was sound or strong. Each exceptional ruling counts one extra toward strong or
  landmark.

## 4. Rewards

- Settled law: minor Stability; moderate if exceptional. Another reading: minor Greatness and a chance of inspiration;
  moderate if exceptional. Lesser book: major Greatness and prestige, +5 reception in the rite; a failure costs prestige.
- Shown as sizes, never numbers (memory: pillar-changes-as-sizes).

## 5. Local ordinances

- Five modifiers on the Kehillah leader: The Ransom Limit (7), Bread for Travelers (18), One Levy for All (28), The
  Water Levy (33), Shut on the Sabbath (68). Each has a gain and a cost, lasts ten years or until the leader leaves, at
  most three.
- Offered on the result screen as "Make this the rule of the town" when the case's named answer wins and one of its
  judges was exceptional. Costs major prestige and the householders' opinion; greyed out without the prestige. AI
  leaders decide silently.
- The Second Wife's ketubbah clause leaves the Bet Din for synods.

## 6. The fifteen cases

- Text, answers, per-answer skill, traits (stress and AI weight only), cast and Talmud passages from the doc.
- Sixteen general lines: one per topic group (8) and style (2), spoken when no passage fits.
- Case 14 is redrafted as "The Needle in the Goose"; the game's old case 14 is the barnacle goose.

## Open

- Whether the other 99 cases stay in the docket on the new rules while the fifteen are built (they can: their answers
  keep the old letter-to-skill mapping) or leave it now.
