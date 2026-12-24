**Status:** BUILT 2026-12-24 at Daniel's request ("please build all steps, playtest and ... iterate until the system
feels solid"). Records what step 2 of [three pillars, three behaviours](../spec/2026-12-24-three-pillars-three-behaviours.md)
(its section 5) really does, and where it departs from the spec. The giving rules of 5.3 were built earlier the same day,
with [the appeals](2026-12-24-kehillah-contracts-stage-1b-appeals.md). Seen in game: the cards,
the breakdown, the fair, plunder, "A Full Chest", the charity sermon and an event that changes what the trades earn. Soaked
for four and a half years without a player: of 60 communities, 1 was Struggling, 43 Modest and 16 Comfortable, so the
footing then went down by 30.

# Three pillars, step 2: Affluence as a live reading

## What it reads

**Affluence is what the community is, not what has happened to it.** It keeps no points from events.

- **All the trades together.** Each trade's old limit of 60 is gone. Beyond 250 a point counts for 0.6, so a town of
  twenty workshops isn't automatically Wealthy.
- **Families without work, the charter, war, decrees and debts,** as before.
- **"The Quarter was plundered":** 30 to 100 off for five years. The worst attack counts, not the sum.
- **"Business is good" or "poor":** up to 40% on or off what every trade earns, in gold as well as Affluence. It fades by
  15% a quarter.
- **"Families live on their savings":** when income falls, the fall is felt over about two years. War and
  plunder are felt at once.

## What events do now

| Before | Now |
|---|---|
| A small gain or loss of Affluence | Every trade earns 5, 10 or 20% more or less for a while |
| The Gabbai trades at the fairs | One working trade, by name, earns twice as much for five years |
| A pogrom, a rising or an accusation takes Affluence | The Quarter was plundered |
| A sermon on tzedakah | The families cover more of your next collection, even a poor or tired community |
| The Commercial style and two perks add to gains | Every trade earns 5% more, always |
| A repudiated loan | Business is poor for a while |

- **"A Full Chest"** gives some of the chest back: the community pulls together, and the families cover more of the next
  gift. It used to change a hidden score that nothing read.
- **The yearly ordinances** that moved Affluence each quarter move what the trades earn by 2%.

## What is gone

- **The family wealth score** (0 to 100) and everything that only it fed: the communal assessment, its events and
  opinions, the old settlement and venture rolls, and the old household window. A family has one economic story.
- **A family's means** are now its head's own gold: poor under 5, comfortable from 20, rich from 60 (set from
  the soak: half of all heads held under 5). Court cases about
  a poor or a rich man, and how large a family grows, read that.

## Where it departs from the spec

| Spec | Built | Why |
|---|---|---|
| Small gains and losses become treasury gold | What the trades earn, for a while | Gold in the chest is the leader's. Affluence is everyone's, and this moves both |
| The cap on each trade goes | It goes, but the total bends at 250 | Without it the big towns were all Wealthy within fifteen years |

## Mended on the way

- **The jobs panel's tooltips had blank numbers** since its rows were merged on 2026-12-10, and hovering wrote thousands of
  errors to the log. A text looked up by name inside a tooltip knows neither the window nor its character, so each job's
  tooltip is now the leader's own `Custom()` text (`job_tooltip_texts` in `scripts/kehillah_employment.py`).
- **The welcome of the refugees** ("The Families from the Road") shows its effect on its button.
- **The gold beside each job** has a breakdown, like its Affluence.
- **Without the trade DLC,** the two venture modifiers had paid nothing since the jobs economy. They pay again.
- The fair's message picked one trade for its text and another for the bonus. The trade is now picked first.

## For whoever tests

| Event | What it does |
|---|---|
| `kehillah_pillar_debug.1` | Logs what Affluence reads |
| `kehillah_pillar_debug.2` | Runs the quarterly reading now |
| `kehillah_pillar_debug.5` | Business is good: every trade earns 20% more |
| `kehillah_pillar_debug.6` | The Quarter is plundered |
| `kehillah_pillar_debug.7` | The Gabbai finds new buyers at the fair |

**Known, and left alone:** the old one-off ruling events (`kehillah_bet_din.0004` to `.0604` and the
`kehillah_bet_din_*_events.txt` files) still write to Affluence, but nothing has called them since the ruling rework.
