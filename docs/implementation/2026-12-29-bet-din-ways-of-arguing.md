**Status:** the first build is in master since 2026-12-29 (built on the branch `bet-din-ways`), and Daniel played it that day. This note also describes the follow-up he asked for: built and linted 2026-12-29 (no new xTiger reports), not played, on the branch `bet-din-half-study`, not in master.

# Three ways of arguing in the Bet Din

After [the topics and the sway](2026-12-29-bet-din-answer-topics-and-sway.md) the best answer was still mostly the one with the judge's best skill, and it did not matter how he had studied: on the source screen he took whichever button showed the higher number. Now each answer is argued in one way, and that decides which of his study counts for it.

| In the data | What the judge says | What carries it, beside the answer's skill |
|---|---|---|
| `law` | The law is settled. | Pesak on the matter or a code of law. Iyyun or Aggadah by half |
| `reading` | The text can be read another way. | Iyyun or Aggadah on the matter, whichever is deeper. Pesak or a code by half |
| `arrangement` | A practical arrangement that rests on no text. | Nothing he has read. His Stewardship or Diplomacy counts twice |

Each case has one Learning, one Diplomacy and one Stewardship answer.

## The follow-up of 2026-12-29

Daniel played case 61 as an Ashkenazi rabbi with Learning 31, Iyyun III in Talmud Bavli: Nezikin, and Pesak closed to his rite. What he said, and what changed:

- **"I actually do know Nezikin very deeply on damages with Iyyun but that counts for nothing. Pesak isn't even available in my rite!"** Study of the other kind now counts by half (`kehillah_din_other_kind_depth_factor`), where that is worth more than his study of the answer's own kind. It is part of the answer's own source, so the ruling keeps its style. It never makes an argument exceptional. The line on what would help now follows the test behind "Closed" in the Learning window (`kehillah_din_reading_open_trigger`): it does not send him to study what his rite does not teach.
- **"Do we have too many learning challenges?"** The first build argued every answer from a text with Learning: 83 of the 120. The 43 answers that had changed have their old skill back.
- **"I'm finding the tooltips a little confusing."** The game puts a list of odds below every plain line of an option, and another character's effects below that. So the hover showed what the ruling does to the judge, then the odds, then what it does to the litigants, as if that belonged to an unpersuasive ruling. The odds are plain lines now, which keep their written order, and all that the ruling does is one block at the end.
- **"Shouldn't we lose money if it goes to them also?"** An answer can have a `note`, a line above its gains and costs. Only 61.1 has one: the synagogue loses the scroll, and is repaid the price it paid.

## What it changes in earlier notes

- [The ruling rework](2026-12-22-bet-din-ruling-rework-plan.md): the second screen is skipped for an arrangement, and for the rest it opens with the source the answer is argued from. Case 15's ordinance no longer needs an exceptional argument.
- [Topics and sway](2026-12-29-bet-din-answer-topics-and-sway.md): "Rests on <topic>. Your study adds +N." and the odds "before any book is cited" are gone. The hover shows the real chance. An AI judge now looks at his books when he chooses.
- The shared "Forty Bet Din cases" doc is the source for case content. Its skills are right again. It does not say how each answer is argued.

## What a player sees

Case 61, The Missing Torah Scroll, for Daniel's judge as head of a prepared court. S and D stand for the points of his Stewardship and Diplomacy, which we do not know.

"It was stolen from them. It goes home, for the price we paid." (`law`, Learning)

```
Rests on settled law: Damages
54% – The ruling holds:
  • Learning 31: +26
  • The Dayyan prepared the court: +10
  • Studied Iyyun III in Talmud Bavli: Nezikin, counted by half here: +8
  • Talmud Bavli: Nezikin, which you have read: +10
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
- **The source screen**, after the first answer: what he argued, then "I say that the law on this is settled. What do I rest that on?", then what his books do for it. It does not claim study he does not have: "I know the matter from Talmud Bavli: Nezikin. What I have studied there is Iyyun, which helps less to show that the law is settled."
  - "The law is settled." comes first, with the same chance and the same lines as the hover.
  - "There is another way to read this." comes second. Only the book itself counts there.
  - A lesser book, if he has one, and "I need no book for this." come last.

## The numbers

| Script value | | |
|---|---|---|
| `kehillah_din_arrangement_skill_factor` | 2 | how many times an arrangement's skill counts, so at most +60 |
| `kehillah_din_other_kind_depth_factor` | 0.5 | the share of its points that study of the other kind keeps. The text says "by half" in words |
| `kehillah_din_ai_study_weight` | 40 | added to an AI judge's weight for an answer whose own kind he has studied on its topic, to depth 1 or more. The base is 30. Study that counts by half does not move him |

On the source screen an AI judge gives 50 to the answer's own way, 10 to the other and 25 to no book (`AI_OWN`, `AI_OTHER`, `AI_NONE` in the generator). A book cited the other way adds +10 and nothing else.

`scripts/kehillah_din_ways_sim.py` plays 40,000 sittings of three cases under three rules: before the kinds of argument (a35c3adb), the first build (master), and now. How well read the judges are is assumed, as in `kehillah_din_sway_sim.py`. This one also assumes that each judge leans to the law or to analysis and is one or two depths behind in the other. Percent:

| | Weak | Narrow | Sound | Strong | Excellent | Failed | Adequate | Strong | Landmark |
|---|---|---|---|---|---|---|---|---|---|
| Ordinary judges, no kinds | 58.4 | 11.1 | 22.7 | 6.8 | 1.0 | 31.8 | 61.9 | 5.5 | 0.8 |
| Ordinary judges, first build | 54.3 | 18.6 | 19.0 | 7.3 | 0.8 | 32.7 | 61.4 | 5.2 | 0.7 |
| Ordinary judges, now | 56.6 | 17.9 | 18.1 | 6.7 | 0.8 | 35.6 | 59.4 | 4.4 | 0.6 |
| Ordinary judges, a player presides, no kinds | 51.4 | 9.1 | 27.9 | 9.9 | 1.7 | 21.6 | 65.8 | 10.5 | 2.1 |
| Ordinary judges, a player presides, first build | 49.5 | 18.0 | 22.1 | 9.1 | 1.2 | 25.7 | 65.0 | 8.0 | 1.3 |
| Ordinary judges, a player presides, now | 50.7 | 17.6 | 21.6 | 9.0 | 1.1 | 27.0 | 64.5 | 7.4 | 1.1 |
| Learned judges, no kinds | 43.3 | 7.5 | 32.0 | 13.8 | 3.4 | 12.6 | 65.4 | 16.9 | 5.1 |
| Learned judges, first build | 41.7 | 16.0 | 27.0 | 12.6 | 2.6 | 15.9 | 66.3 | 14.5 | 3.3 |
| Learned judges, now | 44.5 | 15.1 | 26.0 | 12.0 | 2.4 | 18.1 | 66.4 | 12.8 | 2.8 |
| Learned judges, a player presides, no kinds | 34.5 | 4.7 | 36.6 | 18.4 | 5.8 | 6.0 | 57.8 | 25.2 | 11.0 |
| Learned judges, a player presides, first build | 35.7 | 12.2 | 31.8 | 16.2 | 4.2 | 9.5 | 62.5 | 20.9 | 7.0 |
| Learned judges, a player presides, now | 37.5 | 11.5 | 31.4 | 15.7 | 3.9 | 10.5 | 63.2 | 20.0 | 6.4 |
| A great scholar plays, prepared court, no kinds | 17.7 | 4.3 | 40.2 | 27.3 | 10.5 | 0.9 | 33.8 | 36.4 | 28.9 |
| A great scholar plays, prepared court, first build | 18.7 | 9.4 | 37.2 | 26.2 | 8.6 | 1.6 | 39.6 | 35.5 | 23.3 |
| A great scholar plays, prepared court, now | 20.1 | 9.2 | 37.3 | 25.0 | 8.3 | 2.1 | 41.6 | 35.0 | 21.3 |

How often each kind is chosen and persuades (chosen / persuades):

| | Law | Reading | Arrangement |
|---|---|---|---|
| Ordinary judges: the AI judges, no kinds | 49 / 21 | 20 / 19 | 31 / 19 |
| Ordinary judges: the AI judges, first build | 51 / 22 | 21 / 22 | 27 / 23 |
| Ordinary judges: the AI judges, now | 51 / 20 | 21 / 19 | 27 / 23 |
| Ordinary judges, a player presides: the player, no kinds | 62 / 30 | 14 / 31 | 23 / 32 |
| Ordinary judges, a player presides: the AI judges, no kinds | 50 / 21 | 20 / 19 | 30 / 18 |
| Ordinary judges, a player presides: the player, first build | 42 / 31 | 20 / 32 | 38 / 29 |
| Ordinary judges, a player presides: the AI judges, first build | 51 / 22 | 21 / 22 | 28 / 23 |
| Ordinary judges, a player presides: the player, now | 48 / 30 | 15 / 33 | 37 / 29 |
| Ordinary judges, a player presides: the AI judges, now | 51 / 21 | 21 / 19 | 28 / 23 |
| Learned judges: the AI judges, no kinds | 49 / 30 | 20 / 29 | 31 / 27 |
| Learned judges: the AI judges, first build | 54 / 31 | 22 / 32 | 23 / 27 |
| Learned judges: the AI judges, now | 55 / 30 | 22 / 27 | 23 / 27 |
| Learned judges, a player presides: the player, no kinds | 70 / 45 | 11 / 46 | 19 / 46 |
| Learned judges, a player presides: the AI judges, no kinds | 52 / 30 | 19 / 28 | 29 / 28 |
| Learned judges, a player presides: the player, first build | 55 / 44 | 27 / 46 | 18 / 32 |
| Learned judges, a player presides: the AI judges, first build | 55 / 31 | 23 / 32 | 22 / 27 |
| Learned judges, a player presides: the player, now | 61 / 43 | 22 / 44 | 17 / 32 |
| Learned judges, a player presides: the AI judges, now | 55 / 30 | 23 / 28 | 22 / 27 |
| A great scholar plays, prepared court: the player, no kinds | 79 / 69 | 10 / 70 | 12 / 66 |
| A great scholar plays, prepared court: the AI judges, no kinds | 54 / 40 | 18 / 38 | 27 / 37 |
| A great scholar plays, prepared court: the player, first build | 65 / 66 | 30 / 68 | 5 / 47 |
| A great scholar plays, prepared court: the AI judges, first build | 56 / 41 | 23 / 41 | 20 / 37 |
| A great scholar plays, prepared court: the player, now | 69 / 65 | 27 / 63 | 4 / 46 |
| A great scholar plays, prepared court: the AI judges, now | 57 / 40 | 23 / 37 | 20 / 37 |

The aim was to stay within about five points of the rules before the kinds. Failed dockets of ordinary judges are 3.8 and 5.4 points up, and the landmarks of the strongest court 7.6 points down. The first build was at 0.9, 4.1 and 5.6. The skills are the reason: an answer from a text now often counts a judge's weaker skill. The new factor cannot mend it: at 0.75 or 1 the landmarks rise by one point. So it stays at 0.5, where the text can say "by half".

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

- `kehillah_din_argue_way_effect` keeps the way on the activity as `kehillah_din_argument_way`. `kehillah_din_choose_argument_effect` clears it first, so the 77 older cases have none and keep their own flow.
- An answer event's `after` rolls and hands on for an arrangement, and otherwise opens the source screen.
- `common/scripted_effects/kehillah_din_ways_effects.txt` has the measure for each answer when the answer screen opens, the study that counts by half, the hovers, and the rule that the other way adds only the book. The measure runs for AI judges too, for their choice.
- A judge who knows a matter only from a code has no book that can be read another way. For a `reading` answer he argues from the code, which counts by half (`kehillah_din_half_pick_innovative_effect`).
- `scripts/kehillah_generate_answer_tooltips.py` writes the lines that name books, and the hover's headings with their chances. Three answers are on screen at once, so each line exists three times. A book's name is found from its flag with `Localize(Concatenate(...))`.
- `scripts/kehillah_generate_ruling_cases.py` writes the source screen's options too, and refuses a case whose answers are all argued the same way or that has not one answer for each skill.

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
5. Answer from settled law. "The law is settled." is the first button, and its chance is the one on the hover. Then the reverse with another reading.
6. Choose an arrangement. No source screen should open, and the next judge should speak at once. `event kehillah_din_argument_debug.1` logs the state. Try it as the third judge as well.
7. Win case 15 with answer 3 and a strong ruling: "Make this the rule of the town." is offered.
8. `error.log` during a sitting, with an answer hovered for some seconds: no new lines about variables not set.
9. The hover for a judge who has read nothing, for one who knows a matter only from a code (case 28, taxes), and for one whose code was written in play.
