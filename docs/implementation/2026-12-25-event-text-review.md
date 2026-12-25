# Event text review: what changed

**Status: BUILT 2026-12-25, checked with xTiger and the test suite, NOT yet seen in the game.** Daniel
approved the 613 proposals, except that no event is deleted until he has looked at each removal himself.

## What changed

- **486 rewrites**, 1,387 lines. The rules are in [the writing guide](kehillah-writing-style.md).
- **Portraits** in about 75 events and in 28 court cases: whoever the text is about is now shown. A case
  shows both litigants, and a third person small beside them (the bride, the carter, the boy).
- **Second versions of a text** where the old one was wrong for some players: forced converts and stolen
  children under a Muslim lord, a decree that marks the door and not the coat, a leader who hid in the
  cellar, a community with no Gabbai, more than one stolen child, a Pope who is my own brother or son.
- **Bugs:** the lord who gives us up to the mob is named even when he does not hold the county; the
  defence decision closes once the trial's hearing begins; the end of a term with no head of the academy
  no longer leaves a blank; a confirmed exilarch with a new lord is no longer introduced twice; the
  ransom letter no longer has a blank speaker; a captive who died is spoken of as dead when the work was
  only fair; 21 cases ran "The ruling proposed so far" into the sentence before it; four older cases did
  not say what had been proposed.

`kehillah_generate_ruling_cases.py` writes the third person into the ruling events (`THIRD_PEOPLE`). The
judges' three events of each case are edited by hand and carry the same portraits.

## Second look, same day

Daniel found `kehillah_days.0012` weak, and the first pass had left it alone. It is rewritten as "Honors for Sale".
The other texts the first pass left alone were then read again: 247 events outside the court cases, and 121 study
insights. Sixteen rewrites are proposed on the review page and are **not in the mod**. The insights need no change.
The forty Bet Din cases were not reread, because Daniel edits those in their own doc.

## Left open

- **100 proposed removals** wait on [the review page](https://claude.ai/artifact/SBYrSgsjFCHvmjAiQ15go3).
- `kehillah_crisis.0034` (Verses in the Souk) can probably never appear. It is sent only in a crisis begun by
  the vizier's enemies, only Granada's own chain begins one, and the event is barred while that chain runs.
- The Bet Din benches events (`kehillah_bet_din_benches.*`) belong to the guest judge work and were left alone.

## To test in the game

Set each up with its debug event, or fire it with a test character.

1. `kehillah_children.0001` with one child, then with two or more: the title, "ask for them back", and
   the feast day or Friday line.
2. `kehillah_anusim.0001` and `.0010` under a Muslim lord and under a Christian one.
3. `kehillah_budget.0001` with a Gabbai and without one: no blank name, no empty portrait.
4. `kehillah_mob.0005`: the lord is named and shown.
5. `jewish_holidays.0008` with a rival and a friend: both are shown, and the options name them.
6. `kehillah_jewish_pope.0003` after the chess game and after plain speech.
7. The Talmud trial's hearing: the defence decision is gone.
8. Case 8, 9, 10 or 12 as a visiting judge: "The ruling proposed so far" stands on its own line.
9. Case 16 (two girls) and case 117 (the bride): the small portraits do not cover the text.
10. `kehillah_record.0021`: "my father Isaac", "my departed wife Leah".
