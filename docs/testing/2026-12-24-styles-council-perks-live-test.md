**Status:** live test, 2026-12-24, 23:03 to 23:18. CK3 1.21.2, debug mode, Worms 1066, master at `5ede900e`. Passed; two debug events fixed after it.

# Styles, council tasks and perks: live test

Scripts set each state and read it back; the windows were then looked at. After that the game ran from September 1066 to April 1070, the first
five months as Isaac of Worms and the rest as an observer. Pictures: [screenshots](screenshots/2026-12-24-styles-council-perks/).

## Seen working
- **Scholars:** a study course and a book run side by side. A second study course is refused.
- **Parnasim:** two Sways run at once. Under the Scholars a second Sway ends the first, so the extra place is the style's own.
- **Study and writing** leave the personal place free. They have their own heading, Study and Writing, in the Intrigue window.
- **Merchants:** the extra Profit Route modifier is given, and the voyages version stays off when Silk and Silver is on.
- **Laws tab:** the three tiles, the summary line and the Parnasim tooltip.
- **Retired tasks:** all four officers who held one moved to its replacement.
- **Council tasks,** before and after giving them:

| Task | Number read | Before | After |
|---|---|---|---|
| Carry Out the Rulings | Refusal of a ruling (the perk already gives -8) | -8 | -15 |
| Carry Out the Rulings | Stability | 0 | +21 |
| Keep Our Counsel | Chance a rival hears | 45 | 36 |
| Foreign Affairs | Larger offers | 0 | +11 |
| Seek Out Sefarim | Price of sefarim | 1.00 | 0.71 |
| Seek Out Sefarim | Bookseller's visit | 0 | +14 |
| Manage Tzedakah | Share of a collection the families pay | 0.54 | 0.66 |
| Prepare the Bet Din | Cases building up | 1.00 | 0.33 |
| Cultivate Goodwill | Danger | not read | -5 |

- **Perks:** all five numbers as designed. Our names show in the Diplomacy, Martial, Stewardship and Learning trees.
- **A feudal king** (France) has vanilla's perk names, Intrigue window, council tasks and Foreign Affairs text.
- **Nobody holds** the retired task Farm the Lord's Revenues; it no longer exists.

## Styles the communities follow
September 1069, of 60: 38 Scholars, 3 Parnasim, 19 Merchants. At the start it was 38, 2 and 20 of the 60 the computer led. Styles bind for ten
years, so this says little about balance yet, but the Parnasim are rare.

## Errors
None from the new work. Two debug events (`kehillah_council_debug` and `kehillah_leadership_debug`) printed blanks when fired from a script, because
their text read `ROOT`; it now reads `THIS`, the form the test scripts used. The changed events were not run again.

Older and harmless, seen again: the tenet effect on characters who are not playable (`kehillah_minds_effects.txt:72`), and a sick guest invited to a
sitting (`kehillah_bet_din_ai_effects.txt:247`). An unset variable in `kehillah_writing_finish_effect` came from the test script, which began a book
without its usual choices.

## Not tested
- Ten years of yearly sittings: whether they grow dull, and whether the court's standing climbs too fast.
- The longer building times in play.
- A game without Silk and Silver, where the Merchants send two voyages.
- A save from before this change, with a study course and a book under way.
- Starting a book while studying under the Parnasim, which should end the study.
