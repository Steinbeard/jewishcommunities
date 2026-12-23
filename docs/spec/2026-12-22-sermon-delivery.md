**Status:** proposal, 2026-12-22. Nothing here is built. It would replace the delivery roll in
[rulings, sermons and gates](2026-11-11-rulings-sermons-and-gates.md) section 3, and change how cited texts count in
[citations and sermons read depth](2026-12-20-citations-and-sermons-read-depth.md) section 2. The base reward by depth,
built 2026-12-21, stays. The model is [the Bet Din ruling rework](../implementation/2026-12-22-bet-din-ruling-rework-plan.md).

# Sermon delivery: three outcomes, and study that counts

## The problem

- **Study does not help a sermon succeed.** The roll is the preacher's Diplomacy, his texts and his traits. A master of
  Midrash falls flat as often as a man who has read the Torah once.
- **Study hardly shows in the reward.** Depth moves the base from 10 to 30, but 14 to 30 all read "moderate" to the player.
- **Texts count twice.** The same bonus raises both the chance and the reward, so the two texts outweigh years of study.
- **There are only two results.** A sermon lands in full or does nothing.
- **The two text options differ little.** The established text is simply better for the sermon; the newer one gains
  only its own standing.

## The proposal in one line

Diplomacy and texts get a sermon heard. Study is what moves people.

## 1. Three outcomes

| Outcome | What it gives |
|---|---|
| **The congregation is moved** | Three times the base reward, as an exceptional argument gives at court |
| **The congregation listens** | The base reward, 10 to 30 by depth |
| **The sermon falls flat** | No reward; 15 stress for the preacher, as now |

Texts no longer add to the reward. They count in the chance only.

## 2. The chances

The numbers are percentage points, and the three outcomes add up to 100.

**The congregation listens**

| Factor | Points |
|---|---|
| Base | 25 |
| Diplomacy | 1.25 a point, at most 50 (the court's rate) |
| Each established text | 8 |
| Each newer text | 4 |
| Each text quoted for its ruling | 4 |
| Commentary read on a cited text | 1, 2 or 3 by size |
| Traits | as now, from +10 (Gregarious) to -15 (Shy) |
| Preaching under Niddui, or in full Cherem | -20, or -40, as now |

**The congregation is moved**

| Factor | Points |
|---|---|
| Base | 5 |
| Depth on the subject's part of Scripture | 5 a depth, at most 25 |
| Each newer text | 5 |

**The sermon falls flat:** the rest, never below 5. If the other two add up to more than 95, "listens" is cut to fit, so
study is never wasted. "Listens" itself never drops below 5.

Depth is measured as it is today: Midrash for Rabbanites, Peshat for the rites without it.

**The choice of text now matters.** An established text is safer. A newer one risks more, has a better chance to move
people, and helps the book's own standing.

### Compared with today

No traits, no ban. Both texts are established. "Average" is the pillar gain across all results. Today's figures take the
duel's target skill as 12, as the script's own comment gives it.

| Preacher | Today | Average | Proposed: listens / moved / flat | Average |
|---|---|---|---|---|
| Diplomacy 6, depth 0, no texts | 32% for 10 | 3 | 33 / 5 / 62 | 5 |
| Diplomacy 12, depth 2, two texts with medium commentaries | 60% for 42 | 25 | 60 / 15 / 25 | 19 |
| Diplomacy 20, depth 5, two texts with large commentaries | 80% for 58 | 46 | 65 / 30 / 5 | 47 |

The middle preacher earns less on average but falls flat less often. The master earns the same, with a wider spread: 30
from most sermons, and 90 from nearly one in three.

## 3. Rewards by subject

| Subject | Listens | Moved |
|---|---|---|
| Portion, neighbours, tzedakah | base, to Greatness, Stability or Prosperity | three times the base |
| Time of trouble | base Stability, and stress relief as now | three times the Stability; same stress relief |
| Peace | the lord's respect at the base, for 5 years; outlook +2 | same respect, for 10 years; outlook +4 |
| Maggid, as a guest | Prestige, 3 a point of base | three times that |
| Maggid, appeal for alms | gold, half the base | three times that |

Peace does not triple the lord's respect, because 90 opinion from one sermon would settle the relationship.

**The "126 years" bug is fixed here.** The sermon uses vanilla's `respect_opinion`, which fades by 0.1 a month, so 30
points last 25 years. That is too long, though it does not explain the 126 in the
[live log](../testing/2026-12-21-live-playtest-log.md). A sermon opinion of our own, with a set length, replaces it for
both the peace sermon and the maggid's host.

**Unchanged:** the preacher's Piety and Parshanut experience, the tenet bonuses, and the credit a cited book gets.
All of them apply when the congregation listens or is moved, and none when the sermon falls flat.

**Inspirations.** Today a sermon you preach yourself deepens an inspiration even when it falls flat. Proposed: only when
people listen or are moved. A moved congregation also gives a 25% chance of a new inspiration, as at court.

## 4. What happens afterwards

The follow-up scenes stay, for a player's sermon on neighbours, tzedakah, peace or trouble. The chance changes from 60%
to 40% when people listen, and to 100% when they are moved, so the best result always leads somewhere.

Two scenes need real people. "A Pledge at the Door" has a wool-merchant with no character behind him, and "One Who Stayed
Behind" has a young widow with none. Each should pick a courtier who fits, show the portrait and use the name, as "A
Quarrel Brought to the Bimah" does. With nobody suitable, the scene does not fire.

## 5. What the player sees

- **Who preaches:** each option names that preacher's Diplomacy and deepest study, so the choice can be judged.
- **The subject:** as now, the study it draws on and the size of the ordinary reward.
- **The text:** each option's hover shows what the text adds, under the outcome it helps.
- **The delivery:** three outcomes, each with its own chance and factors, in the format the court uses.
- **The result:** a toast for every outcome.

Draft text for the results:

| Outcome | Toast title | Text |
|---|---|---|
| Moved | The Sermon Moved the Congregation | "Nobody rose to leave when I had finished. They were still repeating it in the street." |
| Listens | The Congregation Listened | "They heard me out, and a few stayed to ask about the verse." |
| Flat | The Sermon Fell Flat | "I lost the thread halfway through, and the back benches began to talk." |

When the Dayyan preaches, the text names the Dayyan instead of using "I".

## 6. The AI

The AI uses the same roll. When a leader and the Dayyan can both preach, the AI now compares Diplomacy only; it should
also count depth. It picks texts as it does today.

## 7. Not in this proposal

- The subjects themselves, who may preach, and how often.
- A follow-up scene for the weekly portion, which has none.
- The Shabbat sermon inside a course of study (`kehillah_study_course.0009`), which keeps its own roll.

## 8. Build order

1. **The roll.** New values in `kehillah_sermon_values.txt`; `kehillah_sermon_roll_effect` becomes a three-way
   `random_list`, with its weights measured in the event's `immediate`. Texts stop adding to
   `kehillah_sermon_amount`. A debug event logs the three chances.
2. **Rewards.** The tripled reward, the sermon opinion, the inspiration rule and the follow-up chances.
3. **Screens.** The tooltips, toasts and both preachers' figures.
4. **The two scenes with real people.**

Each step ends with a clean xTiger run and a commit. Steps 1 and 2 should land together, or sermons are underpaid in
between.

## 9. Checks after building

- The debug event gives the three rows in section 2: 33/5/62, 60/15/25 and 65/30/5.
- Swapping an established text for a newer one takes 4 from "listens" and adds 5 to "moved".
- A Karaite preacher's chance to move people follows Peshat depth.
- A preacher in full Cherem never drops below 5 for "listens".
- A flat sermon deepens no inspiration and gives the cited books no credit.
- The lord's respect shows 5 or 10 years.
- `error.log` stays clean while hovering over every option.

## 10. Choices for Daniel

1. **Texts count in the chance only.** Recommended. Otherwise they still count twice, and hide the effect of study.
2. **Moved pays three times the base.** Recommended, to match the court. Twice would leave the average preacher well
   below today (about 16, against 25).
3. **A flat sermon costs only stress.** Recommended: it already uses up the year's sermon. The alternative is a small
   loss of Prestige.
