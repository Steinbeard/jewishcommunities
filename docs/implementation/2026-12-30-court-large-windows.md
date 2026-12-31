# The Bet Din in large windows, with fixed relief and a closing screen that shows its reasons

**Status: built 2026-12-30 on the branch `bet-din-court-polish`, Daniel's requests after playing the new case flow. Linted: no new xTiger reports. Played in a test game the same day: [the walk through, with what is still awkward](../testing/2026-12-30-bet-din-sitting-playthrough.md). Needs a restart.**

Since 2026-12-31 [the case flow is the only way a case is heard](2026-12-31-bet-din-case-flow-default.md): what this note says of ordinary cases is history, and the strengths in the table below are now worked out from the flow's rules.

Extends [the case flow](2026-12-30-bet-din-argument-flow.md) and changes numbers of [the five steps](2026-12-28-five-step-ruling.md).

## 1. A ruling settles a fixed amount

| | Weak | Narrow | Sound | Strong | Excellent |
|---|---|---|---|---|---|
| Before: the larger of | 3 or 5% | 6 or 15% | 10 or 25% | 14 or 35% | 20 or 50% |
| **Now, at a Respected court** | 3 | 7 | 12 | 18 | 25 |
| Ignored | 2 | 6 | 10 | 14 | 20 |
| Heeded | 3 | 6 | 11 | 16 | 23 |
| Revered | 4 | 9 | 15 | 23 | 31 |

The court's authority is the only modifier, and it never eases more pressure than there is. A landmark docket settles 10 more, as before. The amounts are `kehillah_court_relief_*`, and what a court settles now is `kehillah_court_settles_*_value`: the effects and every hover read those, so they cannot differ.

**Is it enough?** The share was added on 2026-12-19 because a well-run court fell behind: 40 to 50 points came in three years and a strong sitting settled 30 to 40. `python scripts/kehillah_court_pressure_sim.py` works out ten years from the script's own numbers. Pressure before each sitting, from 20 at the start:

| Community | A year adds | Sits | Strong sittings | Sound | Weak |
|---|---|---|---|---|---|
| 10 adults, full jurisdiction, Respected | 7.0 | every 3 years | 41, 21, 21 | 41, 26, 21 | 41, 40, 39 |
| 22 adults, full jurisdiction, Respected | 10.7 | every 3 years | 52, 36, 32 | 52, 48, 44 | 52, 62, 72 |
| 45 adults, full jurisdiction, Respected | 13.4 | every 2 years | 47, 27, 27 | 47, 38, 28 | 47, 52, 56 |
| 45 adults, full jurisdiction, Respected | 13.4 | every 3 years | 60, 52, 45 | | |
| 45 adults, the lord's courts, Heeded | 16.8 | every 2 years | 54, 44, 34 | 54, then about 56 | climbs to 100 |
| 45 adults, the lord's courts, Heeded | 16.8 | every 3 years | 70, 78, 85 | | |

A strong court holds or gains in every case but the last: a large community under the lord's courts must sit at least every second year. A court may sit every year.

## 2. Words on the screens, numbers in the hovers

- Nearly every hover has two levels. The first has the chance as a percentage and the final amounts; what they are made of is one level down, under Details. A button's second line may show its chance.
- A text or a panel says the tier, the strength, the grade or the size in its one set of words. The number is in the hover, as the final amount.
- The tier's word in a sentence opens `kehillah_din_authority_tt`: what each strength of ruling settles at this tier, and in words how far the next one is.
- The scale (`kehillah_court_pressure`, 0 to 100) is Court Pressure everywhere the player sees it, and a ruling eases it by so many points. It was told as a number of waiting cases until the evening of 2026-12-30; Daniel: one ruling cannot resolve 47 cases. Internal names keep the old words.
- Details are a total and rows that come to it, as in the base game's breakdowns (`row`, `flow_details` in `scripts/kehillah_generate_din_screens.py`). The parts of a case's strength are read from the script value itself.

## 3. The windows

`gui/kehillah_din_event_frame.gui` is one frame, 1560 by 750, with three columns: the text and the answers (520), the people (640, 300 for each of two, one alone in the middle), and a column that each screen fills (340).

| Window | Events | Third column |
|---|---|---|
| `kehillah_din_flow_event` | the three cases of the new flow | the book cited, the bench |
| `kehillah_din_court_event` | the opening (`kehillah_bet_din_benches.0002`, `.0003`), what comes between (`.0010`, `.0021`, `.0030`, `.0031`), a guest's verdict (`kehillah_din_guest_verdict.0001`), and the four screens of each of the forty cases in the draw | the bench with its roles; at the opening the court's authority and the waiting cases; at a case the docket |
| `kehillah_din_recap_event` | the closing, `kehillah_bet_din.0099` | what the sitting came to |

In an ordinary case the two parties stand in the middle, the judge is on the bench at the right, and a third person of the case is under *Also Here*. The 77 older cases are never drawn and keep the small window.

## 4. The closing screen

The text is three short paragraphs: how the sitting ended, the court's authority, the pressure on it. The column has the grade, the rulings, and three outcomes, each with a hover that names its causes:

- **Court Authority**: a bar with the four tiers. What was gained since the opening is green, what was lost red, and a line says which way it went and why. Hover: what each ruling added, what Pesak in the cited book added, the docket's own part.
- **Waiting Cases**: the same bar for what waits. Hover: what each ruling settled, the vote behind its strength, the step an accepted book gave, the tier at the time.
- **You as a Judge**: experience, the name earned or nearest, prestige through a book. Hover: from which ruling, which reading and grade, which book and its standing.
- A ruling's own hover has the answer, the vote, and whom Aggadah reconciled.

**How it is kept.** `common/scripted_effects/kehillah_din_screen_effects.txt`. Each ruling is recorded on the player as it is given (`kehillah_din_recap_*_1` to `_3`), and the record is cleared when the next sitting opens. Where the court stood when it was seated is on the activity (`kehillah_court_authority_at_open`, `kehillah_court_pressure_at_open`). A sitting already under way when the mod is updated has no such record: the bars then show only where things stand.

## 5. What the windows cost in each frame

A shown widget works out its text and its conditions in every frame, a hidden one does not. Found by reading, not by profiling:

- **The game's own answer button asks for the whole effect hover of every answer in every frame**, to know whether there is one. An answer in the Bet Din has a long list of effects. `kehillah_din_event_option` always has a hover and asks when it opens.
- **The bench worked out the strength of each judge's case several times in each frame**, and the slot and the open book list did the same for every book. These are kept in variables when they change (`*_kept`, `kehillah_din_flow_row_*`).
- The third columns read only variables. Nothing of the flow is on the main screen, so it costs nothing while no case is open.

## What to look at first in the game (looked at 2026-12-30; see the walk through)

1. The two people in the middle: heads and names inside the window, no overlap.
2. The closing column: does it all fit in 650 without overlap after three rulings.
3. The bars: the change drawn between the two ends, and the four names under them.
4. Long answers on two lines, and a case with five answers (`kehillah_bet_din_benches.0010`).
5. The hover on a tier's word in the opening text.

Tests: `scripts/test_kehillah_din_screens.py`, `scripts/test_kehillah_din_flow.py`. Generator: `scripts/kehillah_generate_din_screens.py`.
