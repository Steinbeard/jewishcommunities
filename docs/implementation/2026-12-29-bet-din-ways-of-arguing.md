**Status:** the first build is in master since 2026-12-29 (built on the branch `bet-din-ways`), and Daniel played it that day. This note also describes the follow-up Daniel asked for: built and linted 2026-12-29 (no new xTiger reports), in master since the same day (built on the branch `bet-din-half-study`), and played by a tester that night (`docs/testing/2026-12-29-bet-din-playthrough.md`): every heading of the answers' hovers was missing, so no percentage showed. That is fixed since (see "After the play-test" at the end); the fix is linted, not seen in the game.

# Three ways of arguing in the Bet Din

After [the topics and the sway](2026-12-29-bet-din-answer-topics-and-sway.md) the best answer was still mostly the one with the judge's best skill, and it did not matter how he had studied: on the source screen he took whichever button showed the higher number. Now each answer is argued in one way, and that decides which of his study counts for it.

| In the data | What the judge says | What carries it, beside the answer's skill |
|---|---|---|
| `law` | The law is settled. | Pesak on the matter or a code of law. Iyyun or Aggadah by half |
| `reading` | The text can be read another way. | Iyyun or Aggadah on the matter, whichever is deeper. Pesak or a code by half |
| `arrangement` | A practical arrangement that rests on no text. | Nothing he has read. His Stewardship or Diplomacy counts twice |

Each case has one Learning, one Diplomacy and one Stewardship answer.

## The follow-up of 2026-12-29

Daniel played case 61 as an Ashkenazi rabbi with Learning 31, Iyyun III in Talmud Bavli: Nezikin, and Pesak closed to the rite. What Daniel said, and what changed:

- **"I actually do know Nezikin very deeply on damages with Iyyun but that counts for nothing. Pesak isn't even available in my rite!"** Study of the other kind now counts by half (`kehillah_din_other_kind_depth_factor`), where that is worth more than his study of the answer's own kind. It is part of the answer's own source, so the ruling keeps its style. It never makes an argument exceptional. The line on what would help now follows the test behind "Closed" in the Learning window (`kehillah_din_reading_open_trigger`): it does not send him to study what his rite does not teach.
- **"Do we have too many learning challenges?"** The first build argued every answer from a text with Learning: 83 of the 120. The 43 answers that had changed have their old skill back.
- **"I'm finding the tooltips a little confusing."** The game puts a list of odds below every plain line of an option, and another character's effects below that. So the hover showed what the ruling does to the judge, then the odds, then what it does to the litigants, as if that belonged to an unpersuasive ruling. The odds are plain lines now, which keep their written order, and all that the ruling does is one block at the end.
- **"Shouldn't we lose money if it goes to them also?"** An answer can have a `note`, a line above its gains and costs. Only 61.1 has one: the synagogue loses the scroll, and is repaid the price it paid.
- **"I picked an argument which would utilize one of my readings, and THEN I get to cite other sources?"** One screen for each judge. Choosing an answer cites the book that its hover names, with the chance it shows, and the next judge speaks. A judge who has read nothing on the matter argues from no book. This is its own commit, after the rest, so the rest can be taken without it.

### What went with the source screen

Only for the forty cases. The 77 older ones keep the whole of it.

- The fifth event of each case, its 120 lines on what the judge argued ("I have told the court...", `kehillah_din_ruling_argue_lines.py`) and the texts on what each book he has read could do.
- **Citing the other kind of book.** A player lost nothing by leaving it alone: once study counts by half, the answer's own source was as good or better. A judge who knows the matter only from a code still argues another reading from it.
- **"I need no book for this."** A judge cannot hold a book back. This matters when the host's rite bans the book: he pays with Cherem, or gives another answer. The hover warns him. An AI judge does not look at the ban, as he did not before.
- **The lesser book** (the place `conciliatory`), and all that hung on it: the prestige it gave when it persuaded and took when it failed, the standing it gained in the judge's rite from a ruling (`kehillah_din_lesser_reception_dispatch_effect`), and the leaning of ambitious, arrogant and learned AI judges to it. A ruling in the docket can no longer raise a little-known book. **This was also how a judge cited a book of his own writing before his rite held it Authoritative** (Rashi's Leket Shlomo in the wiki's play-through). Now his own book waits until it is Authoritative, and is cited only if it then stands higher than the other books he has read on the matter. Nothing else asks for that style.

## What it changes in earlier notes

- [The ruling rework](2026-12-22-bet-din-ruling-rework-plan.md): its second screen, the choice of a source, is gone from the forty cases, and so is the lesser book. Case 15's ordinance no longer needs an exceptional argument.
- [Topics and sway](2026-12-29-bet-din-answer-topics-and-sway.md): "Rests on <topic>. Your study adds +N." and the odds "before any book is cited" are gone. The hover shows the real chance. An AI judge now looks at his books when he chooses.
- The shared "Forty Bet Din cases" doc is the source for case content. Its skills are right again. It does not say how each answer is argued, and it still tells of the second screen.

## What a player sees

Case 61, The Missing Torah Scroll, for Daniel's judge as head of a prepared court. S and D stand for the points of his Stewardship and Diplomacy, which we do not know.

"It was stolen from them. It goes home, for the price we paid." (`law`, Learning)

```
Rests on settled law: Damages
54% – The ruling holds:
  • Learning 31: +26
  • The Dayyan prepared the court: +10
  • Studied Iyyun III in Talmud Bavli: Nezikin, counted by half here: +8
  • You cite Talmud Bavli: Nezikin, which you have read: +10
  • A Traditional ruling. Stability: Minor bonus
46% – Unpersuasive ruling:
  • Your rite does not study Pesak in the Talmud. A code of law on this would count in full
  • Your vote still counts, but it persuades no one
If the court rules this way: (a strong ruling lowers the cost, a weak one lowers the gain)
  • The synagogue loses the scroll, and is repaid the price it paid
  • (minor piety and gold gains; minor prestige loss)
  • (the envoy's opinion of you rises; the buyer loses prestige)
```

"They gave it up for lost. It stays in our ark." (`law`, Stewardship) is the same with "Rests on settled law: Property" and "Stewardship: +S" in place of Learning, so (28 + S)%.

"It is read here one year, and there the next." (`arrangement`, Diplomacy)

```
Rests on an arrangement, and on no book
(10 + 2 × D)% – The ruling holds:
  • Diplomacy, counted 2 times: +(2 × D)
  • The Dayyan prepared the court: +10
(90 - 2 × D)% – Unpersuasive ruling:
  • Your vote still counts, but it persuades no one
If the court rules this way: (a strong ruling lowers the cost, a weak one lowers the gain)
  • Stability: Minor bonus
  • (the chest pays a little gold for the road)
  • (the envoy's opinion of you rises)
```

- A judge with study of the answer's own kind has a first block, "15% – An exceptional ruling:", with "Your depth in the law of the case: +15".
- "Settled law", "another reading" and "an arrangement" are game concepts (`common/game_concepts/kehillah_din_concepts.txt`). Each says what the argument is, what carries it, and what to study for it. Pesak, Iyyun and Aggadah are the Library's own concepts, and those say which kind of answer they carry at court.
- Another reading ends its lines with "An Innovative ruling. Prestige: +50, and a 20% chance of an inspiration for a book of law". The judge earns what the style gives when the court has ruled: in full if it ruled his way, by half if he was outvoted, and three times over if his argument was exceptional.
- The style follows the kind of argument, book or no book, so a judge who persuades from settled law without a book now earns the Stability too. The verdict screen names the style in both cases.
- A book that the host's rite bans or holds under anathema has the source screen's warning, under the line that cites it.

## The numbers

| Script value | | |
|---|---|---|
| `kehillah_din_arrangement_skill_factor` | 2 | how many times an arrangement's skill counts, so at most +60 |
| `kehillah_din_other_kind_depth_factor` | 0.5 | the share of its points that study of the other kind keeps. The text says "by half" in words |
| `kehillah_din_ai_study_weight` | 40 | added to an AI judge's weight for an answer whose own kind he has studied on its topic, to depth 1 or more. The base is 30. Study that counts by half does not move him |

`scripts/kehillah_din_ways_sim.py` plays 40,000 sittings of three cases under four rules: before the kinds of argument (a35c3adb), the first build (master), study by half with the source screen still there, and one screen (this branch). How well read the judges are is assumed, as in `kehillah_din_sway_sim.py`. This one also assumes that each judge leans to the law or to analysis and is one or two depths behind in the other. Percent:

| | Weak | Narrow | Sound | Strong | Excellent | Failed | Adequate | Strong | Landmark |
|---|---|---|---|---|---|---|---|---|---|
| Ordinary judges, no kinds | 58.4 | 11.1 | 22.7 | 6.8 | 1.0 | 31.8 | 61.9 | 5.5 | 0.8 |
| Ordinary judges, first build | 54.3 | 18.6 | 19.0 | 7.3 | 0.8 | 32.7 | 61.4 | 5.2 | 0.7 |
| Ordinary judges, by half | 56.6 | 17.9 | 18.1 | 6.7 | 0.8 | 35.6 | 59.4 | 4.4 | 0.6 |
| Ordinary judges, one screen | 52.1 | 15.1 | 22.9 | 8.7 | 1.2 | 26.8 | 64.3 | 7.8 | 1.2 |
| Ordinary judges, a player presides, no kinds | 51.4 | 9.1 | 27.9 | 9.9 | 1.7 | 21.6 | 65.8 | 10.5 | 2.1 |
| Ordinary judges, a player presides, first build | 49.5 | 18.0 | 22.1 | 9.1 | 1.2 | 25.7 | 65.0 | 8.0 | 1.3 |
| Ordinary judges, a player presides, by half | 50.7 | 17.6 | 21.6 | 9.0 | 1.1 | 27.0 | 64.5 | 7.4 | 1.1 |
| Ordinary judges, a player presides, one screen | 48.1 | 15.9 | 24.4 | 10.0 | 1.6 | 23.0 | 65.4 | 9.8 | 1.8 |
| Learned judges, no kinds | 43.3 | 7.5 | 32.0 | 13.8 | 3.4 | 12.6 | 65.4 | 16.9 | 5.1 |
| Learned judges, first build | 41.7 | 16.0 | 27.0 | 12.6 | 2.6 | 15.9 | 66.3 | 14.5 | 3.3 |
| Learned judges, by half | 44.5 | 15.1 | 26.0 | 12.0 | 2.4 | 18.1 | 66.4 | 12.8 | 2.8 |
| Learned judges, one screen | 36.6 | 10.6 | 32.4 | 16.0 | 4.4 | 9.3 | 62.7 | 20.6 | 7.4 |
| Learned judges, a player presides, no kinds | 34.5 | 4.7 | 36.6 | 18.4 | 5.8 | 6.0 | 57.8 | 25.2 | 11.0 |
| Learned judges, a player presides, first build | 35.7 | 12.2 | 31.8 | 16.2 | 4.2 | 9.5 | 62.5 | 20.9 | 7.0 |
| Learned judges, a player presides, by half | 37.5 | 11.5 | 31.4 | 15.7 | 3.9 | 10.5 | 63.2 | 20.0 | 6.4 |
| Learned judges, a player presides, one screen | 32.8 | 9.1 | 34.3 | 18.1 | 5.6 | 6.9 | 57.6 | 25.2 | 10.3 |
| A great scholar plays, prepared court, no kinds | 17.7 | 4.3 | 40.2 | 27.3 | 10.5 | 0.9 | 33.8 | 36.4 | 28.9 |
| A great scholar plays, prepared court, first build | 18.7 | 9.4 | 37.2 | 26.2 | 8.6 | 1.6 | 39.6 | 35.5 | 23.3 |
| A great scholar plays, prepared court, by half | 20.1 | 9.2 | 37.3 | 25.0 | 8.3 | 2.1 | 41.6 | 35.0 | 21.3 |
| A great scholar plays, prepared court, one screen | 17.3 | 6.6 | 38.0 | 27.3 | 10.9 | 1.2 | 34.3 | 35.3 | 29.2 |

How often each kind is chosen and persuades (chosen / persuades):

| | Law | Reading | Arrangement |
|---|---|---|---|
| Ordinary judges: the AI judges, no kinds | 49 / 21 | 20 / 19 | 31 / 19 |
| Ordinary judges: the AI judges, first build | 51 / 22 | 21 / 22 | 27 / 23 |
| Ordinary judges: the AI judges, by half | 51 / 20 | 21 / 19 | 27 / 23 |
| Ordinary judges: the AI judges, one screen | 51 / 24 | 21 / 23 | 27 / 23 |
| Ordinary judges, a player presides: the player, no kinds | 62 / 30 | 14 / 31 | 23 / 32 |
| Ordinary judges, a player presides: the AI judges, no kinds | 50 / 21 | 20 / 19 | 30 / 18 |
| Ordinary judges, a player presides: the player, first build | 42 / 31 | 20 / 32 | 38 / 29 |
| Ordinary judges, a player presides: the AI judges, first build | 51 / 22 | 21 / 22 | 28 / 23 |
| Ordinary judges, a player presides: the player, by half | 48 / 30 | 15 / 33 | 37 / 29 |
| Ordinary judges, a player presides: the AI judges, by half | 51 / 21 | 21 / 19 | 28 / 23 |
| Ordinary judges, a player presides: the player, one screen | 47 / 30 | 15 / 32 | 38 / 29 |
| Ordinary judges, a player presides: the AI judges, one screen | 51 / 24 | 21 / 23 | 28 / 23 |
| Learned judges: the AI judges, no kinds | 49 / 30 | 20 / 29 | 31 / 27 |
| Learned judges: the AI judges, first build | 54 / 31 | 22 / 32 | 23 / 27 |
| Learned judges: the AI judges, by half | 55 / 30 | 22 / 27 | 23 / 27 |
| Learned judges: the AI judges, one screen | 54 / 37 | 23 / 35 | 23 / 27 |
| Learned judges, a player presides: the player, no kinds | 70 / 45 | 11 / 46 | 19 / 46 |
| Learned judges, a player presides: the AI judges, no kinds | 52 / 30 | 19 / 28 | 29 / 28 |
| Learned judges, a player presides: the player, first build | 55 / 44 | 27 / 46 | 18 / 32 |
| Learned judges, a player presides: the AI judges, first build | 55 / 31 | 23 / 32 | 22 / 27 |
| Learned judges, a player presides: the player, by half | 61 / 43 | 22 / 44 | 17 / 32 |
| Learned judges, a player presides: the AI judges, by half | 55 / 30 | 23 / 28 | 22 / 27 |
| Learned judges, a player presides: the player, one screen | 61 / 43 | 22 / 45 | 17 / 32 |
| Learned judges, a player presides: the AI judges, one screen | 55 / 37 | 23 / 35 | 22 / 27 |
| A great scholar plays, prepared court: the player, no kinds | 79 / 69 | 10 / 70 | 12 / 66 |
| A great scholar plays, prepared court: the AI judges, no kinds | 54 / 40 | 18 / 38 | 27 / 37 |
| A great scholar plays, prepared court: the player, first build | 65 / 66 | 30 / 68 | 5 / 47 |
| A great scholar plays, prepared court: the AI judges, first build | 56 / 41 | 23 / 41 | 20 / 37 |
| A great scholar plays, prepared court: the player, by half | 69 / 65 | 27 / 63 | 4 / 46 |
| A great scholar plays, prepared court: the AI judges, by half | 57 / 40 | 23 / 37 | 20 / 37 |
| A great scholar plays, prepared court: the player, one screen | 69 / 65 | 27 / 64 | 3 / 46 |
| A great scholar plays, prepared court: the AI judges, one screen | 57 / 47 | 23 / 45 | 20 / 37 |

The aim was to stay within about five points of the rules before the kinds, for the failed dockets of ordinary judges and the landmarks of the strongest court. With one screen it does: failed dockets go from 31.8 to 26.8 percent with an AI at the head and from 21.6 to 23.0 with a player, and the landmarks from 28.9 to 29.2. While the source screen stayed, study by half missed it (up 3.8 and 5.4, and down 7.6), because an AI judge there often chose the other source or none. Learned AI judges gain more than the rest: their landmarks go from 5.1 to 7.4 percent. No value was tuned.

**Narrow rulings are more common than before the kinds.** A lone judge who persuades on a divided bench makes a sound ruling only if he cited a book, and an arrangement cites none. If it feels wrong in play, that clause of `kehillah_din_set_ruling_step_effect` is the place to look.

## The ways of the forty cases

The `way` field in `scripts/kehillah_din_ruling_cases_data*.py`, with a line of reason beside every choice that the Talmud passages do not settle. 59 answers are argued from settled law, 24 from another reading and 37 are arrangements. Seventeen cases have one of each. The other 23 have two ways, because that is what their answers are:

- Thirteen have two answers from settled law and an arrangement (4, 5, 28, 47, 61, 67, 69, 76, 79, 80, 100, 106, 109), and so has 29.
- Six have no arrangement (2, 11, 13, 21, 37, 114). In 37 all three passages are plain rules. Answer 3 reads the agreement as half a venture of the man's own, so it is another reading.
- Three have two arrangements (74, 75, 116).

| Case | Answer 1 | Answer 2 | Answer 3 |
|---|---|---|---|
| 2 | reading (Stewardship) | law (Learning) | law (Diplomacy) |
| 4 | law (Diplomacy) | law (Learning) | arrangement (Stewardship) |
| 5 | law (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 7 | reading (Diplomacy) | law (Learning) | arrangement (Stewardship) |
| 11 | law (Learning) | reading (Diplomacy) | law (Stewardship) |
| 13 | reading (Diplomacy) | law (Learning) | law (Stewardship) |
| 14 | reading (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 15 | law (Learning) | reading (Diplomacy) | arrangement (Stewardship) |
| 16 | law (Learning) | reading (Diplomacy) | arrangement (Stewardship) |
| 18 | reading (Learning) | arrangement (Stewardship) | law (Diplomacy) |
| 21 | law (Learning) | reading (Diplomacy) | law (Stewardship) |
| 23 | law (Learning) | reading (Stewardship) | arrangement (Diplomacy) |
| 27 | law (Learning) | reading (Stewardship) | arrangement (Diplomacy) |
| 28 | law (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 29 | law (Learning) | arrangement (Stewardship) | law (Diplomacy) |
| 31 | law (Learning) | reading (Stewardship) | arrangement (Diplomacy) |
| 32 | reading (Diplomacy) | law (Learning) | arrangement (Stewardship) |
| 33 | reading (Stewardship) | law (Learning) | arrangement (Diplomacy) |
| 37 | law (Learning) | law (Diplomacy) | reading (Stewardship) |
| 44 | law (Learning) | reading (Diplomacy) | arrangement (Stewardship) |
| 47 | law (Learning) | law (Stewardship) | arrangement (Diplomacy) |
| 61 | law (Learning) | law (Stewardship) | arrangement (Diplomacy) |
| 66 | law (Learning) | arrangement (Stewardship) | reading (Diplomacy) |
| 67 | law (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 68 | reading (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 69 | law (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 72 | law (Learning) | reading (Diplomacy) | arrangement (Stewardship) |
| 74 | law (Learning) | arrangement (Diplomacy) | arrangement (Stewardship) |
| 75 | reading (Learning) | arrangement (Diplomacy) | arrangement (Stewardship) |
| 76 | law (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 79 | law (Learning) | law (Stewardship) | arrangement (Diplomacy) |
| 80 | law (Learning) | law (Diplomacy) | arrangement (Stewardship) |
| 100 | law (Learning) | law (Stewardship) | arrangement (Diplomacy) |
| 105 | law (Learning) | reading (Diplomacy) | arrangement (Stewardship) |
| 106 | law (Learning) | law (Stewardship) | arrangement (Diplomacy) |
| 109 | law (Learning) | law (Stewardship) | arrangement (Diplomacy) |
| 114 | reading (Diplomacy) | law (Stewardship) | law (Learning) |
| 115 | law (Learning) | reading (Diplomacy) | arrangement (Stewardship) |
| 116 | law (Learning) | arrangement (Diplomacy) | arrangement (Stewardship) |
| 117 | law (Learning) | reading (Diplomacy) | arrangement (Stewardship) |

Eleven answers have a passage and are arrangements all the same: 4, 5, 16, 23, 47, 61, 79, 80, 105, 106 and 109, answer 3 of each. Each is a payment, a division or a practical step that its passage only allows or touches on. Their passages no longer show. Without this, cases 4, 5, 47, 79, 106 and 109 would be settled law throughout.

## How it is built

- When the answer screen opens, `kehillah_din_study_answer_effect` works out the book, the chance and its exceptional share for each answer, for AI judges too. The hover shows them, and `kehillah_din_cite_answer_effect` in the option puts the same ones on the activity, where the verdict, the book's record, the sway and the log of citations have always read them.
- An answer event's `after` rolls and opens the next judge's event. The roll is guarded, because the game also evaluates `after` for the options' tooltips, before anything is set.
- `common/scripted_effects/kehillah_din_ways_effects.txt` has all of it: the measure, the study that counts by half, the citing, and the hovers.
- A judge who knows a matter only from a code has no book that can be read another way. For a `reading` answer he argues from the code, which counts by half (`kehillah_din_half_pick_innovative_effect`).
- `scripts/kehillah_generate_answer_tooltips.py` writes the lines that name books, and the hover's headings with their chances. Three answers are on screen at once, so each line exists three times. A book's name is found from its flag with `Localize(Concatenate(...))`.
- `scripts/kehillah_generate_ruling_cases.py` refuses a case whose answers are all argued the same way or that has not one answer for each skill.

## Departures and limits

- Study by half is compared with the points for depth alone. A judge with Pesak I and Iyyun III has +8 from his Iyyun and keeps the +5 exceptional share of his Pesak.
- With no study of the answer's own kind there is no exceptional share at all. Before, a large commentary alone gave 1 or 2 percent, under a line that spoke of his depth in the law.
- Case 33 has no ordinance on its ruling event, though the plan names it. `kehillah_ordinance_water_levy_modifier` exists and nothing offers it. Not changed.
- Case 15's ordinance (answer 3, an arrangement) is offered after a strong or excellent ruling. Its hover says so.
- A judge who is not qualified loses points. They stand under "Unpersuasive ruling", so for him the points under the ruling that holds come to more than the chance.

## To look at in the game

1. `event kehillah_din_argument_debug.8`, then convene. It limits the docket to cases 32, 37 and 61; `.11` to 15, 27 and 116; `.4` clears it.
2. **The order of an answer's hover.** Is it: what it rests on; each chance with its own lines; "If the court rules this way:" with everything the ruling does, the litigants' lines too? Are the headings free of bullets, and do the chances show as numbers? Where does the stress line stand?
3. Do the books have names? If a line shows `kehillah_din_link_work_...` or nothing, the lookup by flag has failed. Do the points sum to the chance? Is it too long?
4. A judge whose Pesak is closed: his Iyyun "counted by half here", and one line that names a code of law, not Pesak. Then a judge for whom it is open.
5. Give an answer of each kind. No source screen should open, and the next judge should speak at once. `event kehillah_din_argument_debug.1` logs the state. Try it as the third judge as well: the ruling should follow. The verdict names the book the hover named.
6. After a persuasive ruling, the book's card in the Library counts it, and the judge has the Stability or the prestige of its style.
7. Win case 15 with answer 3 and a strong ruling: "Make this the rule of the town." is offered.
8. `error.log` during a sitting, with an answer hovered for some seconds: no new lines about variables not set.
9. The wiki's Bet Din page (`docs/wiki/pages/bet-din.html`, "2. Choose a source") still describes the source screen. Change it when this is merged.
10. The hover for a judge who has read nothing, for one who knows a matter only from a code (case 28, taxes), and for one whose code was written in play.

## After the play-test (2026-12-29)

The tester played two sittings and the Library on `16e0e744`. What it found, and what was done:

- **Fixed, not seen in the game:** the headings of the answers' hovers (kind of argument, the three percentages, "If the court rules this way"). `custom_description_no_bullet = { text = X }` needs an entry X in `common/effect_localization`; `scripts/kehillah_din_headings.py` now writes one for each heading, and `scripts/test_kehillah_din_headings.py` fails when one is missing. Run it after the case generator.
- **Guarded, not seen in the game:** 18 to 33 script errors at each verdict ("Failed to fetch variable for 'kehillah_din_panel_winner'"), from the book record's triggers and the line that stores the case's direction. Both now ask `exists = var:kehillah_din_panel_winner` first.
- **Open, older than this build:** a later judge reads "No ruling has been proposed yet" after others have spoken, because `kehillah_bet_din_case<N>_direction` is set only when the votes are counted. With swaying, a later judge should be told what was argued before him and whether it persuaded.
- **Open:** the verdict's hover leaves out the weak ruling's opinion loss, the prestige of an Innovative argument, the court's standing and court pressure; a guest judge's verdict names no style, book or sway; no hover says that persuading is not the same as winning the vote; AI judges seldom cite a book; the stress line reads as part of an unpersuasive ruling.
