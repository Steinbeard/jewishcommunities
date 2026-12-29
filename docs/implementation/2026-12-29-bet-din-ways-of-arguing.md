**Status:** built and linted 2026-12-29 (no new xTiger reports), not played. Asked for by Daniel the same day ("a version with your proposed system that rewards different ways of studying"). In master since 2026-12-29 (built on the branch `bet-din-ways`).

# Three ways of arguing in the Bet Din

After [the topics and the sway](2026-12-29-bet-din-answer-topics-and-sway.md) the best answer was still mostly the one with the judge's best skill, and it did not matter how he had studied: on the source screen he took whichever button showed the higher number. Now each answer is argued in one way, and only study of that kind counts in full.

| In the data | What the judge says | What carries it |
|---|---|---|
| `law` | The law is settled. | Learning, and Pesak on the matter or a code of law |
| `reading` | The text can be read another way. | Learning, and Iyyun or Aggadah on the matter, whichever is deeper |
| `arrangement` | A practical arrangement that rests on no text. | Stewardship or Diplomacy, counted twice. No book |

## What it changes in earlier notes

- [The ruling rework](2026-12-22-bet-din-ruling-rework-plan.md): a case no longer has one answer for each skill. The second screen is skipped for an arrangement, and for the rest it opens with the source the answer is argued from. Case 15's ordinance no longer needs an exceptional argument.
- [Topics and sway](2026-12-29-bet-din-answer-topics-and-sway.md): "Rests on <topic>. Your study adds +N." and the odds "before any book is cited" are gone. The hover shows the real chance. An AI judge now looks at his books when he chooses.
- The shared "Forty Bet Din cases" doc is the source for case content and still gives each answer its old skill. It needs updating if Daniel keeps this.

## What a player sees

The hovers below are case 15, The Leaking Mikvah, for the head of the court with Learning 16 and Stewardship 12. He has studied Pesak to depth III in Talmud Bavli: Tahorot, and no Iyyun or Aggadah. The Dayyan prepared the court. A trait against the answer adds the game's own stress line after the odds. The exact look of the game's own lines (odds, piety, opinion, gold) is the game's.

"Close it until the masons have opened the channel." (`law`)

```
Rests on settled law: Mikvah
The argument
  15%  An exceptional ruling
       Your depth in the law of the case: +15
       A larger reward than a ruling that holds, and it may inspire you
  53%  The ruling holds
       Learning 16: +18
       The Dayyan prepared the court: +10
       Studied Pesak III in Talmud Bavli: Tahorot: +15
       Talmud Bavli: Tahorot, which you have read: +10
  32%  Unpersuasive ruling
       Your vote still counts, but it persuades no one
If the court rules this way:
  (minor piety gain; Shimon's opinion of you rises)
  The women of the community resent you
  The mikvah is closed until the masons have opened the channel
A strong ruling lowers the cost. A weak one lowers the gain.
```

"It was full this morning. It stays open, and Leah measures it each night." (`reading`)

```
Rests on another reading: Mikvah
The argument
  38%  The ruling holds
       Learning 16: +18
       The Dayyan prepared the court: +10
       Talmud Bavli: Tahorot, which you have read: +10
  62%  Unpersuasive ruling
       You have not studied Iyyun or Aggadah on Mikvah
       Your vote still counts, but it persuades no one
If the court rules this way:
  (Leah's opinion of you rises; Shimon's falls)
A strong ruling lowers the cost. A weak one lowers the gain.
```

"Line the pool anew, and the community pays." (`arrangement`)

```
Rests on an arrangement, and on no book
The argument
  42%  The ruling holds
       Stewardship 12, counted 2 times: +32
       The Dayyan prepared the court: +10
  58%  Unpersuasive ruling
       Your vote still counts, but it persuades no one
If the court rules this way:
  Stability: Minor bonus
  (the community pays a little gold)
  The mikvah is shut for a week
A strong ruling lowers the cost. A weak one lowers the gain.
```

- "Settled law", "another reading" and "an arrangement" are game concepts (`common/game_concepts/kehillah_din_concepts.txt`). Each says what the argument is, what carries it, and what to study for it. Pesak, Iyyun and Aggadah are the Library's own concepts, and those now say which kind of answer they carry at court.
- **The source screen**, after the first answer: "I argue that the mikvah must close until the masons have opened the channel." Then: "I say that the law on this is settled. What do I rest that on?" Then what his books do for it, his own way first.
  - "The law is settled." comes first: "This is how you have argued: from settled law. Your Pesak or your code of law counts in full", then the odds.
  - "There is another way to read this." comes second: "You have argued from settled law, so your Iyyun and Aggadah add nothing here. Only the book itself counts", then the odds, with the book's +10.
  - A lesser book, if he has one, and "I need no book for this." come last.
- An arrangement skips the source screen.
- Exceptional odds are left out of a hover when there is no chance of them.
- The styles' own hovers were corrected to match: Traditional rests on settled law, Innovative on another reading, Conciliatory on a book few courts rely on. The old text said that the last drew on the Aggadah, which carries another reading.

## The numbers

| Script value | | |
|---|---|---|
| `kehillah_din_arrangement_skill_factor` | 2 | how many times an arrangement's skill counts, so at most +60 |
| `kehillah_din_ai_study_weight` | 40 | added to an AI judge's weight for an answer whose way he has studied on its topic, to depth 1 or more. The base is 30. It started at 20 |

On the source screen an AI judge gives 50 to the answer's own way, 10 to the other and 25 to no book (`AI_OWN`, `AI_OTHER`, `AI_NONE` in the generator). Before it was 50 to the law and 25 to another reading, whatever he had argued. A book cited the other way adds +10 and nothing else.

`scripts/kehillah_din_ways_sim.py` plays 40,000 sittings of three cases before and after. How well read the judges are is assumed, as in `kehillah_din_sway_sim.py`. This one also assumes that each judge leans to the law or to analysis and is one or two depths behind in the other. For that reason its "before" is lower than the figures in the sway note (28.9 percent landmarks for the strongest court, not 34.3). Percent:

| | Weak | Narrow | Sound | Strong | Excellent | Failed | Adequate | Strong | Landmark |
|---|---|---|---|---|---|---|---|---|---|
| Ordinary judges, before | 58.4 | 11.1 | 22.7 | 6.8 | 1.0 | 31.8 | 61.9 | 5.5 | 0.8 |
| after | 54.3 | 18.6 | 19.0 | 7.3 | 0.8 | 32.7 | 61.4 | 5.2 | 0.7 |
| Ordinary judges, a player presides, before | 51.4 | 9.1 | 27.9 | 9.9 | 1.7 | 21.6 | 65.8 | 10.5 | 2.1 |
| after | 49.5 | 18.0 | 22.1 | 9.1 | 1.2 | 25.7 | 65.0 | 8.0 | 1.3 |
| Learned judges, before | 43.3 | 7.5 | 32.0 | 13.8 | 3.4 | 12.6 | 65.4 | 16.9 | 5.1 |
| after | 41.7 | 16.0 | 27.0 | 12.6 | 2.6 | 15.9 | 66.3 | 14.5 | 3.3 |
| Learned judges, a player presides, before | 34.5 | 4.7 | 36.6 | 18.4 | 5.8 | 6.0 | 57.8 | 25.2 | 11.0 |
| after | 35.7 | 12.2 | 31.8 | 16.2 | 4.2 | 9.5 | 62.5 | 20.9 | 7.0 |
| A great scholar plays, prepared court, before | 17.7 | 4.3 | 40.2 | 27.3 | 10.5 | 0.9 | 33.8 | 36.4 | 28.9 |
| after | 18.7 | 9.4 | 37.2 | 26.2 | 8.6 | 1.6 | 39.6 | 35.5 | 23.3 |

How often each way is chosen and persuades, after (chosen / persuades):

| | Law | Reading | Arrangement |
|---|---|---|---|
| Ordinary AI judges | 51 / 22 | 21 / 22 | 27 / 23 |
| An ordinary player | 42 / 31 | 20 / 32 | 38 / 29 |
| Learned AI judges | 54 / 31 | 22 / 32 | 23 / 27 |
| A learned player | 55 / 44 | 27 / 46 | 18 / 32 |
| A great scholar | 65 / 66 | 30 / 68 | 5 / 47 |

The aim was to stay within about five points of the branch's base. The share of failed dockets for ordinary judges rises by 0.9 and 4.1. Landmark dockets for the strongest court fall by 5.6, a little outside. Trial runs with other values (a factor of 2.5 or 3, a study weight of 20 to 60) moved the landmarks by about one point, so the tuning stopped there.

**Narrow rulings nearly double.** A lone judge who persuades on a divided bench makes a sound ruling only if he cited a book, and an arrangement cites none. The five steps were not to change. If it feels wrong in play, that clause is the place to look.

## The ways of the forty cases

The `way` field in `scripts/kehillah_din_ruling_cases_data*.py`, with a line of reason beside every choice that the Talmud passages do not settle. 59 answers are argued from settled law, 24 from another reading and 37 are arrangements. Seventeen cases have one of each. The other 23 have two ways, because that is what their answers are:

- Thirteen have two answers from settled law and an arrangement (4, 5, 28, 47, 61, 67, 69, 76, 79, 80, 100, 106, 109), and so has 29.
- Six have no arrangement (2, 11, 13, 21, 37, 114). In 37 all three passages are plain rules. Answer 3 reads the agreement as half a venture of the man's own, so it is another reading.
- Three have two arrangements (74, 75, 116).

*Was* marks an answer whose skill changed, 43 in all.

| Case | Answer 1 | Answer 2 | Answer 3 |
|---|---|---|---|
| 2 | reading *was Stewardship* | law | law *was Diplomacy* |
| 4 | law *was Diplomacy* | law | arrangement (Stewardship) |
| 5 | law | law *was Diplomacy* | arrangement (Stewardship) |
| 7 | reading *was Diplomacy* | law | arrangement (Stewardship) |
| 11 | law | reading *was Diplomacy* | law *was Stewardship* |
| 13 | reading *was Diplomacy* | law | law *was Stewardship* |
| 14 | reading | law *was Diplomacy* | arrangement (Stewardship) |
| 15 | law | reading *was Diplomacy* | arrangement (Stewardship) |
| 16 | law | reading *was Diplomacy* | arrangement (Stewardship) |
| 18 | reading | arrangement (Stewardship) | law *was Diplomacy* |
| 21 | law | reading *was Diplomacy* | law *was Stewardship* |
| 23 | law | reading *was Stewardship* | arrangement (Diplomacy) |
| 27 | law | reading *was Stewardship* | arrangement (Diplomacy) |
| 28 | law | law *was Diplomacy* | arrangement (Stewardship) |
| 29 | law | arrangement (Stewardship) | law *was Diplomacy* |
| 31 | law | reading *was Stewardship* | arrangement (Diplomacy) |
| 32 | reading *was Diplomacy* | law | arrangement (Stewardship) |
| 33 | reading *was Stewardship* | law | arrangement (Diplomacy) |
| 37 | law | law *was Diplomacy* | reading *was Stewardship* |
| 44 | law | reading *was Diplomacy* | arrangement (Stewardship) |
| 47 | law | law *was Stewardship* | arrangement (Diplomacy) |
| 61 | law | law *was Stewardship* | arrangement (Diplomacy) |
| 66 | law | arrangement (Stewardship) | reading *was Diplomacy* |
| 67 | law | law *was Diplomacy* | arrangement (Stewardship) |
| 68 | reading | law *was Diplomacy* | arrangement (Stewardship) |
| 69 | law | law *was Diplomacy* | arrangement (Stewardship) |
| 72 | law | reading *was Diplomacy* | arrangement (Stewardship) |
| 74 | law | arrangement (Diplomacy) | arrangement (Stewardship) |
| 75 | reading | arrangement (Diplomacy) | arrangement (Stewardship) |
| 76 | law | law *was Diplomacy* | arrangement (Stewardship) |
| 79 | law | law *was Stewardship* | arrangement (Diplomacy) |
| 80 | law | law *was Diplomacy* | arrangement (Stewardship) |
| 100 | law | law *was Stewardship* | arrangement (Diplomacy) |
| 105 | law | reading *was Diplomacy* | arrangement (Stewardship) |
| 106 | law | law *was Stewardship* | arrangement (Diplomacy) |
| 109 | law | law *was Stewardship* | arrangement (Diplomacy) |
| 114 | reading *was Diplomacy* | law *was Stewardship* | law |
| 115 | law | reading *was Diplomacy* | arrangement (Stewardship) |
| 116 | law | arrangement (Diplomacy) | arrangement (Stewardship) |
| 117 | law | reading *was Diplomacy* | arrangement (Stewardship) |

Eleven answers have a passage and are arrangements all the same: 4, 5, 16, 23, 47, 61, 79, 80, 105, 106 and 109, answer 3 of each. Each is a payment, a division or a practical step that its passage only allows or touches on. Their passages no longer show. Without this, cases 4, 5, 47, 79, 106 and 109 would be settled law throughout.

## How it is built

- `kehillah_din_argue_way_effect` keeps the way on the activity as `kehillah_din_argument_way`. `kehillah_din_choose_argument_effect` clears it first, so the 77 older cases have none and keep their own flow.
- An answer event's `after` rolls and hands on for an arrangement, and otherwise opens the source screen.
- `common/scripted_effects/kehillah_din_ways_effects.txt` has the measure for each answer when the answer screen opens, the hovers, and the rule that the other way adds only the book. The measure runs for AI judges too, for their choice.
- `scripts/kehillah_generate_answer_tooltips.py` writes the lines that name books. Three answers are on screen at once, so each line exists three times. A book's name is found from its flag with `Localize(Concatenate(...))`.
- `scripts/kehillah_generate_ruling_cases.py` now writes the source screen's options too, and refuses a case whose answers are all argued the same way.
- The three lines in `kehillah_book_gives_generated_l_english.yml` are the output of `kehillah_book_forms.py`. The rest of that run was put back, because the catalog's generator changes some sixty other files on an untouched tree.

## Departures from the brief

- Case 33 has no ordinance on its ruling event, though the plan and the brief name it. `kehillah_ordinance_water_levy_modifier` exists and nothing offers it. Not changed.
- Case 15's ordinance (answer 3, an arrangement) is offered after a strong or excellent ruling. Its hover says so.
- The odds of an AI judge's source were changed (above), beside the two script values.
- A judge who is not qualified loses points. They stand under "Unpersuasive ruling", as they did before, so for him the points under the ruling that holds come to more than the chance.

## To look at in the game

1. `event kehillah_din_argument_debug.11`, then convene. It limits the docket to cases 15, 27 and 116; `.4` clears it. `.3` and `.6` to `.10` give other cases.
2. The hover on each answer. Do the books have names? If a line shows `kehillah_din_link_work_...` or nothing, the lookup by flag has failed. Do the points sum to the chance? Is it too long?
3. Answer from settled law. "The law is settled." is the first button, and its chance is the one on the answer's hover. "There is another way to read this." shows +10 for the book and no depth. Then the reverse with another reading.
4. Choose an arrangement. No source screen should open, and the next judge should speak at once. `event kehillah_din_argument_debug.1` logs the state. Try it as the third judge as well: the ruling should follow.
5. Win case 15 with answer 3 and a strong ruling: "Make this the rule of the town." is offered.
6. `error.log` during a sitting, with an answer hovered for some seconds: no new lines about variables not set.
7. The hover for a judge who has read nothing, for one who knows a matter only from a code (case 28, taxes), and for one whose code was written in play.
8. The Library's hover on Pesak, Iyyun and Aggadah: "At court it carries ...".
