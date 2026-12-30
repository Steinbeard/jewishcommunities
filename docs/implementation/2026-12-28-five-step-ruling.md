**Status: BUILT BY READING ONLY, 2026-12-28. Not linted, not played.** Daniel's decision ("change the bet din point impact to that more gradual scale"): a Bet Din ruling has five strengths, not three. Changes phases 3 and 6 of [the ruling rework](2026-12-22-bet-din-ruling-rework-plan.md) (the docket's points and the scaling of gains and costs) and the relief amounts of [the court's pressure](../spec/2026-11-29-court-pressure-and-population.md). **The amounts settled changed again on 2026-12-30.**

2026-12-29: a judge who persuades now sways the later ones, so strong and excellent rulings come a little oftener ([numbers](2026-12-29-bet-din-answer-topics-and-sway.md#the-sway)).

# A ruling in five steps

## What a player sees

- The hover on "All three judges agreed" (or two, or none) names one of five rulings, says why, and gives its points.
- The closing option has one line for the strength: "An excellent ruling: the full gain, and a quarter of the cost".
- The hover on the docket bar lists the five, their points and how many waiting cases each settles.
- An excellent ruling clears the most. A narrow one clears a little and adds no points.

## The steps

| | Weak | Narrow | Sound | Strong | Excellent |
|---|---|---|---|---|---|
| `kehillah_din_ruling_step` | 1 | 2 | 3 | 4 | 5 |
| Name in script values | poor | narrow (new) | good | great | excellent (new) |
| Docket points | -1 | 0 | 1 | 2 | 3 |
| Waiting cases settled, since 2026-12-30 | 3 | 7 | 12 | 18 | 25 |
| The court's standing (also while untested) | 0 | 1 | 2 | 5 | 7 |
| Talmudics experience, each judge | none | 1 | 1 | 3 | 4 |
| Gain | half | three quarters | full | full | full |
| Cost | full | full | full | half | a quarter |
| The parties think worse of the court | yes | no | no | no | no |

Daniel gave the points. Until 2026-12-30 a ruling settled a share of what was waiting (5, 15, 25, 35 or 50 percent) or a least number, whichever was more. Now it settles a fixed amount, times the court's authority ([why, and the figures](2026-12-30-court-large-windows.md#1-a-ruling-settles-a-fixed-amount)).

## Where each step comes from

Only judges on the side that won count. All of it was already recorded; nothing new is rolled.

- **Weak:** none of them persuaded.
- **Narrow:** one persuaded, the bench was divided (2 to 1, or three answers), and his argument came from no book.
- **Sound:** one persuaded, and either all three agreed or his argument came from a book he cited.
- **Strong:** two persuaded.
- **Excellent:** all three persuaded, or two did and at least one of those arguments was exceptional. Only a cited book can make an argument exceptional: the chance is the judge's depth in it and his commentaries.

A book that merely held does not make a strong ruling excellent. Judges who own a fitting book nearly always cite it, so almost every strong ruling would have been excellent.

`kehillah_din_set_ruling_step_effect` sets the step when the panel is counted. The bench's opening tally does not matter: the panel's count overwrites it. The tally itself keeps its three values (-100, 45, 150): narrow and sound share the middle one, strong and excellent the top one.

## The docket

- The range is -3 to 9. A weak ruling's -1 counts again; since 2026-12-22 it had counted as 0, though the hover said -1.
- The extra point for each exceptional argument is gone. It would have pushed the range past 9, and the excellent step replaces it.
- **Landmark 5 and strong 3 stay.** Two strong rulings and a sound one are still a landmark, three sound ones still a strong docket.
- **Adequate is -1, was 1.** This keeps the rule that a docket fails only when no ruling was sound or strong: one sound ruling still carries two weak ones. Three weak rulings fail, and so do two weak and a narrow one. In a rough simulation of ordinary judges about 9% of dockets fail (4% before); at 0 it would be 24%, at 1 37%.
- Because 0 now passes, the threshold trigger also asks that a case was heard.
- One consequence: a sitting that heard a single case and ruled it weakly closes as adequate.

## What was left at three

- **The 77 older cases** go through the same panel, so their points, cases settled and standing follow the five steps. Their own Greatness reward and judges' experience (3 or 1) keep three sizes. Their line "For a sound ruling" became "For a ruling that carried", since it now covers a narrow one too.
- **An AI court that sits off the map** draws weak, sound or strong. Nobody argues there, so nothing tells the finer steps apart. Its strong ruling takes the new amounts (35%, at least 14).
- **The activity log** has three texts for each case. Narrow is logged as sound, excellent as strong.
- The parties' opinions of the judge, a loser's answer (accept, grumble, refuse) and case memories read the tally's three bands.

## Left open

- A lone exceptional argument gives a sound ruling, 1 point. Before, it gave 2. To pay it more, let it lift the ruling to strong in `kehillah_din_set_ruling_step_effect`.
- `scripts/kehillah_generate_verdict_screen.py` has the new text, but no longer runs: its list of cited books is out of date with the catalog. Its block for the judges' agreement was generated alone and put into the two files.

## To test

On a disposable save, with a leader who hosts a sitting:

1. `event kehillah_court_debug.2` sets the waiting cases to 60.
2. Before the last judge answers, fire one of `event kehillah_court_debug.11` (weak), `.12` (narrow), `.13` (sound), `.14` (strong), `.15` (excellent). Every ruling comes out so until `.10`. The judges' results are rewritten just before the count, so the rule itself is tested.
3. On the ruling screen, hover over how the judges divided and over the closing option. Name, reason, points and gains should fit the table.
4. `event kehillah_court_debug.1` shows the cases left. From 60: weak 57, narrow 51, sound 45, strong 39, excellent 30.
5. `event kehillah_court_debug.5`, in a sitting, records all five in a row. From 60, about 30, 16, 6, 0, 0.
6. Three excellent rulings: score 9, a landmark. Three narrow: 0, adequate. Two weak and a narrow: -2, failed. A sound and two weak: -1, adequate.
7. The docket bar: no rulings yet, then failing below -1, and its hover with the five lines. Look at the percentages: the format is new in our texts.
8. Without debug: an excellent ruling by two persuasive judges, one of them exceptional; a sound one by a lone judge with a book.
9. `error.log` stays clean while hovering over the closing option.

## Addendum, 2026-12-28 (evening)

Daniel: a lone exceptional argument (one judge persuaded, his argument exceptional) is a **strong** ruling, 2 points, as it was worth before the five steps. `kehillah_din_set_ruling_step_effect` has the branch.
